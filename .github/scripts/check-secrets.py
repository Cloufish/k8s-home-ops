#!/usr/bin/env python3
"""Fail when a tracked file holds a readable credential. Complements gitleaks,
which looks for known token formats and random-looking strings, and so misses
a decrypted file or a password such as "summer2026".

Checks every file git tracks:
1. Kubernetes Secrets are encrypted with SOPS, for the age keys in .sops.yaml
2. Ansible secrets files (secrets.yml, vault.yml) are encrypted with ansible-vault
3. Files that hold private keys (*.agekey, *.pem, .env, ...) are not committed
4. Keys named like a credential (password, api_key, token...) have no literal value

Never prints a value, because CI logs of a public repository are public.
A line that is fine as it is can end with the comment `gitleaks:allow`, which
gitleaks honours too.
"""
import pathlib
import re
import subprocess
import sys

import yaml

ALLOW = "gitleaks:allow"
VAULT_FILE = re.compile(r"(^|/)(secrets?|vault)\.ya?ml$")
KEY_FILE = re.compile(
    r"(^|/)(\.env(\.(?!j2$|example$)[\w-]+)?|keys\.txt|kubeconfig|id_(rsa|ed25519|ecdsa)|\.?vault[_-]pass\w*(\.txt)?)$"
    r"|\.(agekey|pem|key|p12|pfx|kdbx)$"
)
CONFIG_FILE = re.compile(r"\.(ya?ml|j2|env|ini|conf|cfg|toml|json|sh|ps1|py)(\.(bak|backup|old|orig))?$")

# The name has to end in one of these, so secretName, passwordKey and
# existingSecret (names of Secrets, not credentials) don't match
CREDENTIAL = re.compile(
    r"""^[\s\-#"'$]*(?:export\s+|env:)?
    (?P<key>[\w.\-]*?(?:
        passw(?:or)?d | passphrase | pepper
      | (?:api|access|secret|private|encryption|preshared|signing|auth)[_\-]?key
      | (?:client|api|app|auth|cookie|shared|jwt|session|webhook)[_\-]?secret
      | token
    ))["']?\s*(?:=|:\s)\s*(?P<value>.+?)\s*$""",
    re.I | re.X,
)
# References and expressions: Jinja, shell, Flux, Grafana, Home Assistant and YAML tags
REFERENCE = re.compile(
    r"""\{\{|\$\{|\$\(|^\$\w|^ENC\[|^!(secret|vault|env_var)\b|^[&*]\w+$|^[\[{]|^<[\w -]+>$|^%\w|^/[\w./-]+$|\w\(|^os\.|^args\."""
)
PLACEHOLDER = re.compile(r"^(true|false|yes|no|null|none|~|x+|\*+|change[_-]?me|example|redacted|your[_-].*)$", re.I)


def literal_credentials(text):
    """Yield (line number, key) for each credential that has a literal value."""
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        match = CREDENTIAL.match(line)
        if not match or ALLOW in line or match["key"].lower().startswith("existing"):
            continue
        value = re.sub(r"\s+#.*$", "", match["value"]).strip().strip("\"',").strip()
        if re.fullmatch(r"[|>][+-]?\d?", value):  # block scalar, the value is on the next line
            value = lines[number].strip() if number < len(lines) else ""
        if not value or value.startswith("#") or REFERENCE.search(value) or PLACEHOLDER.match(value):
            continue
        if value.lower() in match["key"].lower():  # READARR__APIKEY=APIKEY
            continue
        yield number, match["key"]


def secret_problems(text, recipients):
    """Return what is wrong with the Kubernetes Secrets in a YAML file."""
    if not re.search(r"^[\s-]*[\"']?kind[\"']?:\s*[\"']?Secret\b", text, re.M):
        return []
    try:
        documents = list(yaml.safe_load_all(text))
    except yaml.YAMLError:
        return ["holds a Secret but is not valid YAML, so its encryption can't be checked"]
    items = []
    for doc in documents:
        if isinstance(doc, dict):
            items += [i for i in doc.get("items") or [] if isinstance(i, dict)] if doc.get("kind") == "List" else [doc]
    problems = []
    for doc in items:
        if doc.get("kind") != "Secret":
            continue
        name = (doc.get("metadata") or {}).get("name", "?")
        fields = {f"{part}.{k}": v for part in ("data", "stringData") for k, v in (doc.get(part) or {}).items()}
        # SOPS leaves empty values as they are
        readable = [k for k, v in fields.items() if v not in (None, "") and not str(v).startswith("ENC[")]
        if readable:
            problems.append(f"Secret {name} is not encrypted: {', '.join(sorted(readable))}")
        elif fields and any(v not in (None, "") for v in fields.values()):
            sops = doc.get("sops") or {}
            used = {r.get("recipient") for r in sops.get("age") or []}
            if not sops.get("mac"):
                problems.append(f"Secret {name} has no SOPS signature (mac)")
            if recipients and used != recipients:
                problems.append(f"Secret {name} is encrypted for other age keys than .sops.yaml lists")
    return problems


def check(files, read, recipients=frozenset()):
    """Return [(path, line, message)] for the given files."""
    found = []
    for path in files:
        if KEY_FILE.search(path):
            found.append((path, 1, "this kind of file holds keys and must not be committed"))
            continue
        if not CONFIG_FILE.search(path):
            continue
        text = read(path)
        if VAULT_FILE.search(path):
            if not text.startswith("$ANSIBLE_VAULT;") and "\nsops:" not in text:
                found.append((path, 1, "not encrypted, run: ansible-vault encrypt " + path))
            continue
        found += [(path, 1, message) for message in secret_problems(text, recipients)]
        found += [
            (path, number, f"{key} has a literal value, move it to an encrypted file")
            for number, key in literal_credentials(text)
        ]
    return found


def main():
    root = pathlib.Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    # Read from the index, which is what a commit would publish, not the working copy
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
    files = [f for f in files if f and pathlib.PurePath(f).name not in ("check-secrets.py", "test_check_secrets.py")]

    def read(path):
        return subprocess.check_output(["git", "show", f":{path}"], cwd=root).decode("utf-8", "replace")

    recipients = frozenset(re.findall(r"\bage1[a-z0-9]{58}\b", read(".sops.yaml"))) if ".sops.yaml" in files else frozenset()
    found = check(files, read, recipients)
    for path, line, message in found:
        print(f"::error file={path},line={line}::{message}")
    print(f"{len(files)} files checked, {len(found)} problems")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
