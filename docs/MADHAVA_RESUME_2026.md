# MADHAVA MURALI
**Location:** Kerala, India (Open to Relocation / Remote)  
**GitHub:** ://github.com | **Email:** madhavamuraliprof@gmail.com  
**Target Roles:** Junior DevOps Engineer | Linux System Administrator | Cloud Support Associate

---

## SUMMARY
BTech Computer Science & Engineering graduate (2026) with hands-on experience in Linux system administration, networking, containerized 3-tier deployments, and incident troubleshooting. Built and hardened local multi-container applications using Docker, Nginx HTTPS reverse proxies, PostgreSQL, and CI/CD pipelines.

---

## TECHNICAL SKILLS
- **Operating Systems & Linux:** Debian/Kali Linux, Systemd service management, LVM storage, File permissions/ACLs, Process signals, Kernel debugging (`strace`, `lsof`, `journalctl`).
- **Networking & Security:** TCP/UDP, DNS resolution (`dig`, `nslookup`, `/etc/hosts`), HTTP/HTTPS, OpenSSL TLS, `ufw` firewall, SSH hardening, Trivy container vulnerability scanning.
- **Containers & Infrastructure:** Docker, Docker Compose (bridge networking, named volumes), Ansible playbooks, Terraform basics, AWS CLI & EC2/IAM fundamentals.
- **Automation & CI/CD:** Bash scripting, Python automation (`psycopg2`, `os`, `shutil`), Git branching/conflict resolution, GitHub Actions CI workflows.

---

## HANDS-ON INFRASTRUCTURE PROJECTS

### 1. Containerized 3-Tier Web & Database Stack (`flagship-production-stack`)
- Architected a 3-tier local production stack running a Python HTTP API and PostgreSQL 16 database behind an Nginx HTTPS reverse proxy (`Port 443`).
- Configured Docker Compose bridge networking, service dependencies, and persistent named volumes (`pgdata`) to preserve database state across container restarts.
- Hardened Alpine container base images with automated package upgrades (`apk upgrade --no-cache`) and verified zero `HIGH`/`CRITICAL` CVEs using Trivy.

### 2. SRE Troubleshooting & Incident Postmortem Lab (`INCIDENT_POSTMORTEMS.md`)
- **Nginx 502 Bad Gateway:** Diagnosed upstream connection refusals via `/var/log/nginx/error.log` and `ss -tuln`; restored backend availability and added automatic restart policies.
- **Container OOMKilled (Exit 137):** Identified memory-limit termination using `docker inspect` and tuned container memory ceilings to prevent kernel kills.
- **Unlinked Open File Descriptors:** Resolved phantom 100% disk usage by identifying deleted-but-open files with `lsof +L1` and terminating holding PIDs cleanly via `SIGTERM`.

### 3. Linux Server Administration & CI Automation (`01-linux-automation`)
- Built Bash and Python utilities for automated checksum-verified backups, disk threshold alerting, and SSH security audits.
- Configured a GitHub Actions CI workflow (`ci-check.yml`) to automatically validate shell script syntax (`bash -n`) on every repository push.

---

## EDUCATION
**Bachelor of Technology (BTech) in Computer Science & Engineering** — Graduating 2026
