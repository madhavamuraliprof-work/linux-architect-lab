# 🏛️ THE STACKED LINUX, CLOUD & AI INFRASTRUCTURE BLUEPRINT (v11.0 — 2026 Edition)
**Student:** Madhava (BTech CSE 2026) | **GitHub Repo:** `madhavamuraliprof-work/linux-architect-lab`  
**Current Position:** **Stage 1 — Level 10, Step 3** (`PostgreSQL` Database) | **Stage 1 Progress:** ~70% Complete

---

## 🧠 CRITICAL MENTOR & LEARNING RULES (STRICTLY ENFORCED)
If you are an AI teaching me, you MUST strictly follow these 6 rules:
1. **Treat Me Like a Complete Beginner (Zero Prior Knowledge):** Never assume I know basic commands, shortcuts, or technical jargon. Explain everything from absolute zero.
2. **Explain "What", "Why", "How" + Real-World Industry Use Case:** Before asking me to run ANY command, explain what it stands for, why we use it, its key `-options`, and **how real IT companies use it in production**.
3. **One Small Step at a Time (No Overwhelm):** Teach only **1 or 2 simple commands** per message.
4. **Manual Commands First, Scripts Much Later:** Let me understand and practice commands manually before automating them.
5. **Hands-On + Chaos Labs:** Explain the tool clearly, let me type and test it myself, and end every level with a **Real-World Project** and a **Chaos Lab (Break & Fix)**.
6. **Clean Ladder Execution:** Do NOT mix Stage 2 or Stage 3 topics into Stage 1 until Stage 1 (Levels 1–13) is 100% finished.

---

## 🟢 STAGE 1: THE CORE FOUNDATION (Levels 1 – 13 — *Current Focus*)
*Complete all 13 levels cleanly before touching Stage 2 or Stage 3.*

### Phase I: Linux & Security Foundations (Levels 1 – 5) — **[COMPLETE ✅]**
- [x] **Level 1: The File Explorer** — `pwd`, `ls -li`, `cd`, `mkdir -p`, `touch`, `cp`, `mv`, `rm`, `ln -s`, Broken Symlink Chaos Lab.
- [x] **Level 2: The Text Detective** — `cat`, `wc -l`, `head`, `tail`, `grep -iE`, `find -o`, Hidden File Chaos Lab.
- [x] **Level 3: The Data Plumber** — `>`, `>>`, `2>`, `|`, `tee`, `cut`, `awk`, `sed -E`, `sort -nr`, `uniq -c`, Security Audit & Data Cleaning Chaos Lab.
- [x] **Level 4: The Security Guard** — `whoami`, `id`, `chmod` (`600` & `2770` SetGID), `useradd`, `passwd`, `chown`, `groupadd`, `usermod -aG`, `setfacl`, `getfacl`, `chage`, `sudo`, Multi-Team Vault & Locked File Chaos Lab.
- [x] **Bonus Module: Git & GitHub Professional Mastery** — `init`, `branch`, `switch`, `diff`, `merge`, `.gitignore`, `rm --cached`, `push`, Public Portfolio Repo.
- [x] **Level 5: The Disk Mechanic** — `lsblk`, `df -h`, `du -sh`, `dd`, `losetup`, `fdisk`, `mkfs.ext4`, `mount`, `blkid`, `/etc/fstab`, `mount -a`, LVM Storage Pool & Live Resizing, Chaos Lab 5.

### Phase II: Automation & Kernel Internals (Levels 6 – 8) — **[COMPLETE ✅]**
- [x] **Level 6: The Robot Maker (Bash & Python Automation)** — `#!/bin/bash`, `chmod +x`, Variables, `$1`, `if-else`, `for` loops, `set -euo pipefail`, Python SysAdmin Basics (`disk_guard.py`), `tar`, `sha256sum`, `crontab`, `auto-backup-bot.sh`, Chaos Lab 6 (`bash -x`).
- [x] **Level 7: The Engine Master (Systemd & Boot)** — `systemctl`, `journalctl`, `enable`, `sysctl`, SELinux/AppArmor, Project 7 Self-Healing Service (`heartbeat.service`), Chaos Lab 7 (GRUB2 Root Password Recovery).
- [x] **Level 8: The Deep Doctor (Process & Kernel Debugging)** — `ps aux`, `top`, `free -h`, `vmstat`, `lsof`, `strace`, Project 8 (`sys-vitals.sh`), Chaos Lab 8 ("Ghost Disk Full" via `lsof +L1`).

### Phase III: Networking, Web, Containers & Cloud (Levels 9 – 13) — **[IN PROGRESS 🟠]**
- [x] **Level 9: The Fortress Guard (Networking, Firewalls & SSH Hardening)** — `ip a`, `ip r`, `ss -tuln`, `tcpdump`, `ufw` firewall, `ssh-keygen` (`ed25519`), `sshd_config`, Project 9 (`server_audit.sh`), Chaos Lab 9 (Firewall Lockout Recovery).
- [🟠] **Level 10: The Web & Database Builder** *(Current Level)*
  - [x] **Step 1:** `Nginx` Web Server & `curl -I` HTTP diagnostics.
  - [x] **Step 2:** HTTPS / SSL Certificate generation (`OpenSSL` & Port `443`).
  - [ ] **Step 3:** `PostgreSQL` Database setup (`psql`, `architect_db`) *(Next Session!)*.
  - [ ] **Project 10 & Chaos Lab 10:** Nginx HTTPS Reverse Proxy + **502 Bad Gateway Chaos Lab**.
- [ ] **Level 11: The Box Packer (Containers & Docker)**
  - *Learn:* `Docker`, `Dockerfile`, `Docker Compose`, persistent volumes.
  - *Project 11 & Chaos Lab 11:* Containerize a web + database stack & fix an **Out-of-Memory (`OOMKilled`)** container crash.
- [ ] **Level 12: The Fleet Commander, Cloud & IaC**
  - *Learn:* `Ansible` (configuration management), `Prometheus & Grafana` (live monitoring), **AWS Cloud** (EC2, VPC, Security Groups, EBS, IAM), **GitHub Actions (CI/CD)**, & **Terraform (IaC)**.
  - *Project 12 & Chaos Lab 12:* Automated AWS server deployment + **Cloud Lockout Chaos Lab**.
- [ ] **Level 13: The Grand Finale (Production Simulation & Career Launch)**
  - *Goal:* Timed 2.5-hour **Hands-On Break-Fix Mock Challenge** + organizing and polishing all 13 documented projects on GitHub via **OpenCode**.

> **🎯 JOBS UNLOCKED AT END OF STAGE 1 (Apply Immediately!):**  
> **Linux System Administrator** • **Junior Cloud Engineer (AWS)** • **Junior DevOps Engineer** • **Cloud Support Associate** *(₹4.5 – ₹8.5 LPA)*

---

## 🟡 STAGE 2: THE SRE & DEVSECOPS MULTIPLIER (+2 Weeks — *Stacked After Level 13*)
*Only unlock after Stage 1 is 100% complete.*
- [ ] **Upgrade A (Container Security):** Scan Level 11 Docker images with **`Trivy`** and enforce non-root container users.
- [ ] **Upgrade B (Kubernetes Core):** Deploy the Level 11 app onto a local **`k3s` / `minikube`** cluster (Pods, Deployments, Services, `CrashLoopBackOff` fix).
- [ ] **Upgrade C (AWS FinOps & IAM):** Add **AWS Budgets** cost alerts and strict **IAM Least Privilege** policies to the Level 12 Terraform setup.

> **🎯 NEW JOBS UNLOCKED AT END OF STAGE 2:**  
> **Associate Site Reliability Engineer (SRE)** • **DevSecOps Engineer** • **Cloud Security Engineer** *(₹7 – ₹13 LPA)*

---

## 🔴 STAGE 3: THE AI INFRASTRUCTURE CAPSTONE (+2 Weeks — *Stacked After Stage 2*)
*Only unlock after Stage 2 is 100% complete.*
- [ ] **Capstone Upgrade:** Deploy a containerized **Open-Source LLM (`Ollama`) + `Python FastAPI` + `PostgreSQL`** behind an **Nginx HTTPS Reverse Proxy with Rate Limiting** on AWS, scanned by **Trivy**, and monitored via **Grafana**.

> **🎯 TOP-TIER JOBS UNLOCKED AT END OF STAGE 3:**  
> **AI Infrastructure Engineer** • **MLOps Engineer** • **AI SecOps Engineer** *(₹10 – ₹18+ LPA)*
