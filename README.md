# 🏛️ Linux, Cloud & Infrastructure Architect Lab (2026)
**Author:** Madhava (BTech CSE 2026) | **Focus:** Linux Administration, Automation, Networking, Containers & Cloud IaC

## 🚀 Completed Engineering Milestones (Levels 1 – 12)
- **Linux & Security Foundations (Levels 1–5):** Filesystems, Log Parsing (`awk`/`sed`/`grep`), ACLs & SetGID Vaults, Git Workflows, LVM Live Disk Resizing.
- **Automation & Kernel Internals (Levels 6–8):** Bash (`set -euo pipefail`) & Python SysAdmin Bots, Systemd Self-Healing Services, GRUB2 Recovery, `lsof`/`strace` Debugging.
- **Networking & Hardening (Level 9):** `ip`/`ss`/`tcpdump`, `ufw` Firewall, `ed25519` SSH Key Hardening, Automated Security Audits.
- **Web, SSL & Databases (Level 10):** Nginx HTTPS Reverse Proxy (`OpenSSL`), PostgreSQL (`architect_db`), `502 Bad Gateway` Incident Recovery.
- **Containers (Level 11):** Custom Dockerfiles, Multi-Container `Docker Compose` + Volumes, `OOMKilled (Exit Code 137)` Memory Debugging.
- **Fleet Automation, Monitoring & Cloud IaC (Level 12):** Idempotent `Ansible` Playbooks, `Prometheus` Live Metrics, `AWS CLI`, `Terraform` IaC Drift Recovery.

## 💥 Documented Break-and-Fix Chaos Labs
- **Ghost Disk Full (`lsof +L1`):** Identified and terminated deleted-yet-open file descriptors holding disk space.
- **GRUB2 Root Recovery:** Remounted read-only root filesystem (`init=/bin/bash`) to restore administrative access.
- **502 Bad Gateway & Firewall Lockout:** Diagnosed upstream upstream connection failures via Nginx error logs and restored SSH access.
- **Container OOMKilled (`137`) & Terraform Drift:** Diagnosed memory limit crashes via `docker inspect` and recovered deleted infrastructure via `terraform apply`.
