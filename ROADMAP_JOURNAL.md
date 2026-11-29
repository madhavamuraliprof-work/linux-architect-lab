# 🏛️ THE UNIVERSAL LINUX ARCHITECT BLUEPRINT & JOURNAL (v8.1 — 2026 Edition)
**Student:** Madhava | **GitHub Repo:** `madhavamuraliprof-work/linux-architect-lab`  
**Updated:** November 29, 2026

---

## 🧠 CRITICAL RULES FOR ANY AI MENTOR (READ FIRST!)
If you are an AI teaching me (or my teammate), you MUST strictly follow these 6 rules:
1. **Treat Me Like a Complete Beginner (Zero Prior Knowledge):** Never assume I know basic commands, shortcuts, or technical jargon. Explain everything from absolute zero.
2. **Explain "What", "Why", "How" + Real-World Industry Use Case:** Before asking me to run ANY command, explain what it stands for, why we use it, its key `-options`, and **how real IT companies use it in production**.
3. **One Small Step at a Time (No Overwhelm):** Teach only **1 or 2 simple commands** per message.
4. **Manual Commands First, Scripts Much Later:** Do NOT jump into Bash/Python scripting in Levels 1–5. Let me practice every command manually by hand first.
5. **Zero Copy-Paste for Practice + Chaos Labs:** Explain the tool clearly, let me type and test it myself, and end every level with a **Real-World Project** and a **Chaos Lab (Break & Fix)**.
6. **2026 Industry Best Practices Always:** Teach real-world security, troubleshooting, and cloud best practices alongside every topic.

---

## 📍 CURRENT PROGRESS & LOGBOOK
- **Current Position:** **Level 8 — Step 1** (`ps aux`, `top` — Process & Kernel Debugging).
- **Completed Levels (7.5 / 13 + Git Mastery — ~55% Complete!):**
  - [x] **Level 1: The File Explorer** (`pwd`, `ls -li`, `cd`, `mkdir -p`, `touch`, `cp`, `mv`, `rm`, `ln -s`, Broken Symlink Chaos Lab).
  - [x] **Level 2: The Text Detective** (`cat`, `wc -l`, `head`, `tail`, `grep -iE`, `find -o`, Hidden File Chaos Lab).
  - [x] **Level 3: The Data Plumber** (`>`, `>>`, `2>`, `|`, `tee`, `cut`, `awk`, `sed -E`, `sort -nr`, `uniq -c`, Security Audit & Data Cleaning Chaos Lab).
  - [x] **Level 4: The Security Guard** (`whoami`, `id`, `chmod 600` & `2770`, `useradd`, `passwd`, `chown`, `groupadd`, `usermod -aG`, `setfacl`, `getfacl`, `chage`, `sudo`, Multi-Team Vault & Locked File Chaos Lab).
  - [x] **Bonus Module: Git & GitHub Professional Mastery** (`init`, `branch`, `switch`, `diff`, `merge`, `.gitignore`, `rm --cached`, `push`, Public Repo & PAT Security).
  - [x] **Level 5: The Disk Mechanic** (`lsblk`, `df -h`, `du -sh`, `dd`, `losetup`, `fdisk`, `mkfs.ext4`, `mount`, `blkid`, `/etc/fstab`, `mount -a`, LVM Storage Pool & Live Resizing, Chaos Lab 5).
  - [x] **Level 6: The Robot Maker** (`#!/bin/bash`, `chmod +x`, Variables, `$1`, `if-else`, `for` loops, `set -euo pipefail`, Python `disk_guard.py`, `tar`, `sha256sum`, `crontab`, `auto-backup-bot.sh`, Chaos Lab 6 `bash -x`).
  - [x] **Level 7: The Engine Master** (`systemctl`, `journalctl`, `enable`, `sysctl`, `SELinux`/`AppArmor`, Project 7 Self-Healing `heartbeat.service`, Chaos Lab 7 GRUB2 Root Password Recovery).
- **Logbook:**
  - *2026-11-29:* Completed Level 7! Built a self-healing systemd service (`Restart=always`) and recovered a lost `root` password via GRUB2 (`init=/bin/bash`). Starting Level 8.

---

## 🗺️ THE 13-LEVEL + GIT MASTERY ROADMAP (2026 Job-Ready Edition)

### 🟢 PHASE I: MANUAL COMMANDS & GIT MASTERY (Levels 1 – 5) — **[COMPLETE ✅]**
- [x] **Level 1: The File Explorer** — Folders, files, shortcuts (`ln -s`), Broken Symlink Chaos Lab.
- [x] **Level 2: The Text Detective** — Reading & searching (`cat`, `head`, `tail`, `grep`, `find`), Hidden File Chaos Lab.
- [x] **Level 3: The Data Plumber** — Pipes (`|`), redirection (`>`, `>>`, `2>`), `cut`, `awk`, `sed`, `sort`, `uniq`, Security Audit & Data Cleaning Chaos Lab.
- [x] **Level 4: The Security Guard** — Users, groups, permissions (`chmod` 4-2-1 & `2770` SetGID, `chown`, `setfacl`, `chage`, `sudo`), Multi-Team Vault & Locked File Chaos Lab.
- [x] **Bonus Module: Git & GitHub Professional Mastery** — `branch`, `switch`, `diff`, `merge`, `.gitignore`, `rm --cached`, `push`.
- [x] **Level 5: The Disk Mechanic** — Hard drives (`lsblk`, `df -h`, `du -sh`), virtual disks (`dd`, `losetup`), partitions (`fdisk`), filesystems (`mkfs.ext4`), mounting (`mount`, `/etc/fstab`), LVM live-resizing, Chaos Lab 5.

---

### 🟡 PHASE II: AUTOMATION & INTERNALS (Levels 6 – 8) — **[IN PROGRESS 🟡]**
- [x] **Level 6: The Robot Maker (Bash & Python Automation)** — Bash scripts (`set -euo pipefail`, `if-else`, `for`), Python SysAdmin basics (`disk_guard.py`), `tar`, `sha256sum`, `crontab`, `auto-backup-bot.sh`, Chaos Lab 6 (`bash -x`).
- [x] **Level 7: The Engine Master (Boot, Systemd & SELinux)** — `systemctl`, `journalctl`, `sysctl`, SELinux/AppArmor, Project 7 Self-Healing Service, Chaos Lab 7 GRUB2 Root Password Reset.
- [ ] **Level 8: The Deep Doctor (Process & Kernel Debugging)** *(Current Level)*
  - *Learn:* System health (`ps aux`, `top`/`htop`, `vmstat`), stopping stuck processes (`kill`), kernel debugging (`lsof`, `strace`).
  - *Project 8:* `sys-vitals` — Live CLI system resource & bottleneck monitor.
  - *Chaos Lab 8 ("Ghost Disk Full"):* Find and kill a process holding a deleted file open via `lsof` that causes 100% disk usage.

---

### 🔴 PHASE III: NETWORKING, CLOUD & CAREER LAUNCH (Levels 9 – 13)
*(Note: Spin up Rocky Linux / Fedora Server VM at Level 9)*
- [ ] **Level 9: The Fortress Guard (Networking, Firewalls & SSH Hardening)** — IP networking (`ip a`, `ip r`, `ss`), `tcpdump`, firewalls (`ufw`/`firewalld`), SSH key hardening (`ssh-keygen`, `sshd_config`), Firewall Lockout Chaos Lab.
- [ ] **Level 10: The Web & Database Builder (Nginx, SSL/TLS & PostgreSQL)** — Reverse proxy (`Nginx`), databases (`PostgreSQL`), HTTPS security (`OpenSSL`), **502 Bad Gateway Chaos Lab**.
- [ ] **Level 11: The Box Packer (Containers & Docker)** — Portable containers (`Docker`, `Dockerfile`, `Docker Compose`, Volumes), **Out-of-Memory (OOM) Container Chaos Lab**.
- [ ] **Level 12: The Fleet Commander, Cloud & IaC (Ansible, AWS, CI/CD & Terraform)** — Multi-server automation (`Ansible`), live monitoring (`Prometheus & Grafana`), **AWS Cloud** (EC2, VPC, Security Groups, EBS, IAM), plus **GitHub Actions (CI/CD)** & **Terraform (IaC) Intro**, Cloud Lockout Chaos Lab.
- [ ] **Level 13: The Grand Finale (RHCSA Readiness & Career Launch)** — Timed 2.5-hour hands-on break-fix simulation (**RHCSA Mock Exam**) and publishing all 13 documented projects to GitHub (organized via OpenCode).
