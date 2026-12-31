"""Tests of check-secrets.py: a guard that silently stops matching is worse than none.

Run: python -m unittest discover .github/scripts
"""
import importlib.util
import pathlib
import unittest

SPEC = importlib.util.spec_from_file_location("check_secrets", pathlib.Path(__file__).with_name("check-secrets.py"))
guard = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(guard)

KEY = "age1" + "q" * 58
SECRET = "apiVersion: v1\nkind: Secret\nmetadata:\n  name: demo\nstringData:\n  pin: {value}\n"
SOPS = "sops:\n  age:\n    - recipient: {key}\n  mac: ENC[AES256_GCM,data:x]\n"


def problems(path, text, recipients=frozenset({KEY})):
    return [message for _, _, message in guard.check([path], lambda _: text, recipients)]


class Blocked(unittest.TestCase):
    def test_plain_secret(self):
        self.assertTrue(problems("a.yaml", SECRET.format(value="hunter2")))

    def test_secret_decrypted_but_sops_block_left(self):
        self.assertTrue(problems("a.yaml", SECRET.format(value="hunter2") + SOPS.format(key=KEY)))

    def test_secret_in_second_document(self):
        self.assertTrue(problems("a.yaml", "kind: Namespace\n---\n" + SECRET.format(value="hunter2")))

    def test_secret_in_list(self):
        text = "kind: List\nitems:\n  - kind: Secret\n    metadata: {name: demo}\n    data: {pin: aHVudGVyMg==}\n"
        self.assertTrue(problems("a.yaml", text))

    def test_secret_for_another_key(self):
        text = SECRET.format(value="ENC[AES256_GCM,data:x]") + SOPS.format(key="age1" + "z" * 58)
        self.assertTrue(problems("a.yaml", text))

    def test_secret_without_mac(self):
        self.assertTrue(problems("a.yaml", SECRET.format(value="ENC[AES256_GCM,data:x]")))

    def test_unencrypted_vault(self):
        self.assertTrue(problems("secrets.yml", "N8N_DATABASE_PASS: hunter2\n"))

    def test_key_files(self):
        for path in ("age.agekey", "certs/tls.key", ".env", ".env.production", "keys.txt", ".vault_pass", "kubeconfig"):
            self.assertTrue(problems(path, ""), path)

    def test_literal_credentials(self):
        for line in (
            "      - POSTGRES_PASSWORD=summer2026",
            "adminPassword: prom-operator",
            "      - last_fm_api_key=" + "0123456789abcdef" * 2,
            '  "apiKey": "0123456789",',
            "# old: \nSMTP_PASSWORD='summer2026'",
            "      # - TUNNEL_TOKEN=summer2026",
            "$ApiToken = 'summer2026'",
            "bot_token: 12345:abcdef # comment",
            "password: 1234",
            "PASSWORD=pa$sword",
            "PASSWORD=@summer",
            "private_key: |\n  bG9uZy1rZXk",
        ):
            self.assertTrue(problems("a.j2", line), line)

    def test_backup_copy(self):
        self.assertTrue(problems("roles/tandoor/templates/.env.j2.bak", "POSTGRES_PASSWORD=summer2026"))

    def test_value_is_never_printed(self):
        for text in (SECRET.format(value="hunter2"), "password: hunter2"):
            self.assertNotIn("hunter2", " ".join(problems("a.yaml", text)))


class Allowed(unittest.TestCase):
    def test_encrypted_secret(self):
        self.assertFalse(problems("a.yaml", SECRET.format(value="ENC[AES256_GCM,data:x]") + SOPS.format(key=KEY)))

    def test_encrypted_vault(self):
        self.assertFalse(problems("secrets.yml", "$ANSIBLE_VAULT;1.1;AES256\n6162\n"))

    def test_env_template(self):
        self.assertFalse(problems("roles/tandoor/templates/.env.j2", "SECRET_KEY={{TANDOOR_SECRET_KEY}}"))

    def test_references(self):
        for line in (
            "      - POSTGRES_PASSWORD={{N8N_DATABASE_PASS}}",
            "password: ${GRAFANA_PASSWORD}",
            "admin_password: $__file{/etc/secrets/pw}",
            "api_key: !secret todoist",
            "existingSecret: netbox-secret",
            "secretName: wildcard-cert",
            "existingSecretKey: password",
            "passwordKey: redis-password",
            "password: ''",
            "password_key: &anchor",
            "token: /run/secrets/token",
            "password: |\n  {{ GRAFANA_PASSWORD }}",
            "      # - READARR__APIKEY=APIKEY",
            "automountServiceAccountToken: false",
            "token: demo-name  # gitleaks:allow",
            "$token = $env:TODOIST_TOKEN",
            "token = os.environ['TOKEN']",
        ):
            self.assertFalse(problems("a.yaml", line), line)


if __name__ == "__main__":
    unittest.main()
