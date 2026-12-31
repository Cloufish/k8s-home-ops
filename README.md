<div align="center">

## My Home Operations repository

_... managed by Flux and GitHub Actions_ :robot:

</div>

<br>

This repository is for configuring and managing my cluster.
And to learn more K8s concepts and GitOps, DevOps
I'll try to create my own [Helm Charts](https://github.com/Cloufish/helm-charts)

### INFRASTRUCTURE

<table>
    <tr>
        <th>Logo</th>
        <th>Name</th>
        <th>Description</th>
    </tr>
        <tr>
        <td><img alt="NGINX Ingress Controller logo" width="32" src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/nginx.svg"></td>
        <td><a href="https://docs.nginx.com/nginx-ingress-controller/">NGINX Ingress Controller</a></td>
        <td> Ingress Controller implementation for NGINX that can load balance WebSocket, gRPC, TCP, and UDP applications.</td>
    </tr>
    <tr>
        <td><img alt="Cert Manager logo" width="32" src="https://cdn.jsdelivr.net/gh/walkxcode/dashboard-icons/svg/cert-manager.svg"></td>
        <td><a href="https://cert-manager.io/">Cert Manager</a></td>
        <td>X.509 certificate management for Kubernetes.</td>
    </tr>
    <tr>
        <td><img alt="Flannel logo" width="32" src="https://raw.githubusercontent.com/flannel-io/flannel/refs/heads/master/logos/flannel-glyph-color.png"></td>
        <td><a href="https://github.com/flannel-io/flannel">Flannel</a></td>
        <td>My CNI of choice, used on all clusters</td>
    </tr>
    <tr>
        <td><img alt="Cloudflare Zero Trust logo" width="32" src="https://cdn.jsdelivr.net/gh/walkxcode/dashboard-icons/png/cloudflare-zero-trust.png"></td>
        <td><a href="https://developers.cloudflare.com/cloudflare-one/">Cloudflare Zero Trust</a></td>
        <td>Used for private tunnels to expose public services (without requiring a public IP).</td>
    </tr>
    <tr>
        <td><img alt="CloudNativePG logo" width="32" src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/postgresql.svg"></td>
        <td><a href="https://cloudnative-pg.io/">CloudNativePG</a></td>
        <td>Database operator for running PostgreSQL clusters</td>
    </tr>
    <tr>
        <td><img alt="OAuth2-Proxy logo" width="32" src="https://oauth2-proxy.github.io/oauth2-proxy/img/logos/OAuth2_Proxy_icon.svg"></td>
        <td><a href="https://oauth2-proxy.github.io/oauth2-proxy">OAuth2-Proxy</a></td>
        <td>Simple Middleware that provides authentication using Identity Providers like Google and GitHub</td>
    </tr>
    <tr>
        <td><img alt="Authelia (**Coming soon**) logo" width="32" src="https://www.authelia.com/favicon.svg"></td>
        <td><a href="https://www.authelia.com/">Authelia (**Coming soon**)</a></td>
        <td>Authelia is a 2FA & SSO authentication server dedicated to application and user security.</td>
    </tr>
    <tr>
        <td><img alt="SOPS and AGE Encryption logo" width="32" src="https://getsops.io/favicons/favicon.ico"></td>
        <td><a href="https://getsops.io/">SOPS and AGE Encryption</a></td>
        <td>Used to encrypt secrets used by this repository</td>
    </tr>
    <tr>
        <td><img alt="Flux CD logo" width="32" src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/flux-cd.svg"></td>
        <td><a href="https://fluxcd.io/">Flux CD</a></td>
        <td>My GitOps solution of choice. For K8s administrators, it's better than ArgoCD.</td>
    </tr>
    <tr>
        <td><img alt="Prometheus Operator logo" width="32" src="https://prometheus-operator.dev/favicon.svg"></td>
        <td><a href="https://prometheus-operator.dev/">Prometheus Operator</a></td>
        <td>Manages deploying Prometheus, Grafana, and AlertManager in my cluster</td>
    </tr>
    <tr>
    <td><img alt="Loki logo" width="32" src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/loki.svg"></td>
    <td><a href="https://grafana.com/oss/loki/">Loki</a></td>
    <td>Log aggregation system, queried from Grafana</td>
    </tr>
    <tr>
        <td><img alt="Grafana Alloy logo" width="32" src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/alloy.svg"></td>
        <td><a href="https://grafana.com/oss/alloy/">Grafana Alloy</a></td>
        <td>Telemetry collector that ships Pod logs to Loki</td>
    </tr>
    <tr>
        <td><img alt="Karma logo" width="32" src="https://raw.githubusercontent.com/prymitive/karma/main/ui/public/favicon.ico"></td>
        <td><a href="https://github.com/prymitive/karma">Karma</a></td>
        <td>Dashboard for viewing and silencing AlertManager alerts</td>
    </tr>
    <tr>
        <td><img alt="Renovate logo" width="32" src="https://www.svgrepo.com/download/374041/renovate.svg"></td>
        <td><a href="https://github.com/renovatebot/renovate">Renovate</a></td>
        <td>Automated dependency updates through pull requests on GitHub</td>
    </tr>
    <tr>
        <td><img alt="Longhorn logo" width="32" src="https://github.com/longhorn/website/blob/master/static/favicon.png"></td>
        <td><a href="https://longhorn.io/">Longhorn</a></td>
        <td>A distributed block storage system for Kubernetes with built-in Backups and Snapshots mechanism</td>
    </tr>
    <tr>
        <td><img alt="AWS S3 Bucket logo" width="32" src="https://a.b.cdn.console.awsstatic.com/a/v1/DKY2SIL5N3MJQCULDNOQE7TKLNQIUXRSOHBJKJGQAHLZO7TLH3TQ/icon/c0828e0381730befd1f7a025057c74fb-43acc0496e64afba82dbc9ab774dc622.svg"></td>
        <td><a href="https://aws.amazon.com/s3/">AWS S3 Bucket</a></td>
        <td>For Storing Backups in the Cloud</td>
    </tr>
    <tr>
        <td><img alt="TrueNAS Core logo" width="32" src="https://www.truenas.com/wp-content/uploads/2020/08/cropped-TN-favicon-100x100.png"></td>
        <td><a href="https://www.truenas.com/">TrueNAS Core</a></td>
        <td>For Storing Backups on-premise with NFSv4 Protocol</td>
    </tr>
    <tr>
        <td><img alt="Reloader logo" width="32" src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/reloader.svg"></td>
        <td><a href="https://docs.stakater.com/reloader/">Reloader</a></td>
        <td>Reloader can watch changes in ConfigMap and Secret and do rolling upgrades on Pods</td>
    </tr>
    <tr>
        <td><img alt="Reflector logo" width="32" src="https://raw.githubusercontent.com/emberstack/kubernetes-reflector/main/assets/helm_icon.png"></td>
        <td><a href="https://github.com/emberstack/kubernetes-reflector">Reflector</a></td>
        <td>Mirrors Secrets and ConfigMaps across namespaces, e.g. the wildcard TLS certificate</td>
    </tr>
    <tr>
        <td><img alt="Goldilocks logo" width="32" src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/goldilocks.svg"></td>
        <td><a href="https://github.com/FairwindsOps/goldilocks">Goldilocks</a></td>
        <td>Recommends CPU and memory requests for workloads, based on Vertical Pod Autoscaler data</td>
    </tr>
    <tr>
        <td><img alt="Descheduler logo" width="32" src="https://raw.githubusercontent.com/kubernetes-sigs/descheduler/master/assets/logo/descheduler-stacked-color.png"></td>
        <td><a href="https://github.com/kubernetes-sigs/descheduler">Descheduler</a></td>
        <td>Evicts Pods from unbalanced nodes so the scheduler can place them better</td>
    </tr>
    <tr>
        <td><img alt="Headlamp logo" width="32" src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/headlamp.svg"></td>
        <td><a href="https://headlamp.dev/">Headlamp</a></td>
        <td>Web UI for browsing and managing the cluster</td>
    </tr>
</table>

### STEPS TO DEPLOY NEW APPLICATION

1. Define the `${APP_app_name}` variable in `clusters/production/apps.yaml` in `postBuild.substitute`
2. Copy the existing application implementation in `apps/base/APP` and `apps/base/production` (OR `apps/base/staging`)
3. Change the name of variables inside `release.yaml` by highlighting the APP keyword and using the shortcut Ctrl + Shift + L

### STEPS TO DEPLOY NEW INFRASTRUCTURE APPLICATION/CONTROLLER

- When deploying infrastructure app, there's no distinction between production and staging.  

1. You define your HelmRelease inside `infrastructure/controllers/release.yaml`  
2. You need to add a resource to your release.yaml inside `infrastructure/controllers/kustomization.yaml`  
3. Additional Resources need to be inside `infrastructure/configs/` and also need to be added to `infrastructure/configs/kustomization.yaml`

### HOW TO DECRYPT, ENCRYPT SECRETS WITH SOPS AND AGE

1. Proceed with the initial guide <https://fluxcd.io/flux/guides/mozilla-sops/>
   > The following instructions are for WSL. If you are working on Linux, then it's better to use the VSCode Extension for SOPS. However, VSCode installed on Windows didn't detect SOPS in the WSL environment, and also on Windows
2. Put your generated keys with `age` inside the default folder for SOPS keys, which is `$HOME/.config/sops/age/age.agekey`
3. Configure the config file for `.sops.yaml` (Already in the repository). Put there your **public** `age` key
4. In your `$HOME/.bashrc` set `export SOPS_AGE_KEY_FILE="$HOME/.config/sops/age/age.agekey"`
5. Use `sops decrypt secrets.yaml --output=secrets.yaml` or `sops encrypt secrets.yaml --output=secrets.yaml`
6. However, **even better option** is to use a VSCode Extension to do this automatically (This is tricky in a Windows environment)

### BEFORE YOUR FIRST COMMIT

Commits are checked for secrets before they leave the PC. Set it up once in each clone, also in WSL:

```shell
pipx install pre-commit
pre-commit install
```

CI repeats the check on every push, but this repository is public: a secret that reaches GitHub is leaked, even if the commit is removed later. Change the secret itself.

### TODO

- [ ] NetBox
    - [ ] Document Network configuration
        - [ ] Add pfSense DHCP range
        - [ ] Add DNS names to the remaining IPs (pfSense, switch, Keenetic, `truenas.home`)
        - [ ] Plan the VLANs and their prefixes in NetBox first, then configure pfSense and the switch from it
    - [ ] Document services
        - [ ] Move the hand-made Longhorn BackupTarget `truenas-nfs` into Git (`infrastructure/configs/`)
        - [ ] Active Directory on the Windows servers (DNS 53, Kerberos 88, LDAP 389)
        - [ ] TrueNAS drives as inventory items on `pve-nas` with model, serial, bay and warranty date
    - [ ] Automation
        - [ ] Weekly drift check: pfSense ARP table and DHCP leases vs NetBox IPs (unknown devices, NetBox IPs that never answer)
    - [ ] Test restoring the NetBox database from its S3 backup
- [ ] Test Ansible playbooks again for k8s Provisioning
- [ ] Create human-written documentation on WikiJS
- [ ] **Authelia**
- [ ] Networking
    - [ ] VLANs
    - [ ] Port Forwarding
    - [ ] VPN
- [ ] Documentation of HomeLab on WikiJS
- [ ] Blog on AWS
    - [ ] Local/dev mirror of the Blog
- [ ] Integrate Coding LLM into VSCode

## Planned Purchases (from most important to least)

- **Once you do the above To-Do List**

### Home Automation

Total Cost

- 1xRaspberry Pi with Camera Module
- 3x Sensors
- 2x Light Automation Kit
- 2x Smart Speakers or try to implement existing ones into smart
- Door Lock Detection System
- Tablet Wall Mount
- 2x Smart Power Outlet
- 2x Temperature Sensors

#### Use Cases of Home Automation

- Automate Passive Language Learning through automatic Podcasts when arriving to a room
- Automate Transcription of Podcasts
- Peace of mind
- Home Assistant
