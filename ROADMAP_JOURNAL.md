# 🏛️ THE STACKED LINUX, CLOUD & AI INFRASTRUCTURE BLUEPRINT (v11.0 — 2026 Edition)
**Student:** Madhava (BTech CSE 2026) | **GitHub Repo:** `madhavamuraliprof-work/linux-architect-lab`  
**Current Position:** **Stage 1 COMPLETE (100% ✅)** | **Next:** Confidence Mini-Drill ➔ **Stage 2 (Trivy Security + Kubernetes)**

---

## 🟢 STAGE 1: THE CORE FOUNDATION (Levels 1 – 13) — **[100% COMPLETE ✅]**
- [x] **Level 1: The File Explorer** — Filesystems, permissions, symlinks (`ln -s`), Broken Symlink Chaos Lab.
- [x] **Level 2: The Text Detective** — `cat`, `wc -l`, `head`, `tail`, `grep -iE`, `find`, Hidden File Chaos Lab.
- [x] **Level 3: The Data Plumber** — Streams, pipes (`|`), `cut`, `awk`, `sed -E`, `sort`, `uniq`, Security Audit Chaos Lab.
- [x] **Level 4: The Security Guard** — Users, groups, `chmod` (`600` & `2770` SetGID), `chown`, `setfacl`, `chage`, `sudo`, Vault Chaos Lab.
- [x] **Bonus Module: Git & GitHub Mastery** — `branch`, `switch`, `diff`, `merge`, `.gitignore`, `rm --cached`, Public Portfolio Repo.
- [x] **Level 5: The Disk Mechanic** — `fdisk`, `mkfs.ext4`, `/etc/fstab`, LVM live storage resizing, Chaos Lab 5.
- [x] **Level 6: The Robot Maker** — Bash (`set -euo pipefail`), Python (`disk_guard.py`), `tar`, `sha256sum`, `crontab`, Chaos Lab 6.
- [x] **Level 7: The Engine Master** — `systemctl`, `journalctl`, `sysctl`, SELinux/AppArmor, Self-Healing Service, GRUB2 Chaos Lab.
- [x] **Level 8: The Deep Doctor** — `ps aux`, `top`, `free -h`, `vmstat`, `lsof +L1` (Ghost Disk Full), `strace`.
- [x] **Level 9: The Fortress Guard** — `ip`, `ss`, `tcpdump`, `ufw`, `ed25519` SSH hardening, `server_audit.sh`, Firewall Chaos Lab.
- [x] **Level 10: The Web & Database Builder** — `Nginx` HTTPS Reverse Proxy (`OpenSSL`), `PostgreSQL`, `502 Bad Gateway` Chaos Lab.
- [x] **Level 11: The Box Packer** — `Docker`, `Dockerfile`, `Docker Compose`, Volumes, `OOMKilled (137)` Chaos Lab.
- [x] **Level 12: The Fleet Commander, Cloud & IaC** — `Ansible`, `Prometheus`, `AWS CLI`, `GitHub Actions`, `Terraform` Drift Chaos Lab.
- [x] **Level 13: The Grand Finale** — 15-Minute Multi-Layer Break-Fix Grand Challenge + GitHub Portfolio & Pocket Cheat Sheets.

---

## 🟡 STAGE 2: THE SRE & DEVSECOPS MULTIPLIER (+2 Weeks — *Up Next*)
- [ ] **Upgrade A (Container Security):** Scan Docker images with **`Trivy`** and enforce non-root container users.
- [ ] **Upgrade B (Kubernetes Core):** Deploy containerized apps onto local **`k3s` / `minikube`** (Pods, Deployments, Services, `CrashLoopBackOff` fix).
- [ ] **Upgrade C (AWS FinOps & IAM):** Add **AWS Budgets** cost alerts and strict **IAM Least Privilege** policies to Terraform.

## 🔴 STAGE 3: THE AI INFRASTRUCTURE CAPSTONE (+2 Weeks — *Final Tier*)
- [ ] **Capstone Upgrade:** Deploy a containerized **Open-Source LLM (`Ollama`) + `Python FastAPI` + `PostgreSQL`** behind an **Nginx HTTPS Reverse Proxy with Rate Limiting**, scanned by **Trivy**, and monitored via **Grafana**.
