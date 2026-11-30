# 📖 MASTER POCKET CHEAT SHEET — PHASE II & III (LEVELS 6 – 13)
**Author:** Madhava | **Purpose:** Quick reference for Automation, Kernel Debugging, Networking, Web/DB, Docker, Ansible, Monitoring & Terraform. *(No memorisation needed!)*

---

## 🤖 Level 6: Bash & Python Automation
- `set -euo pipefail` : Stop script immediately on any error (`-e`), undefined variable (`-u`), or broken pipe (`pipefail`).
- `bash -x script.sh` : Debug mode—prints every line before executing it.
- `tar -czf backup.tar.gz folder/` : Compress a folder into a `.tar.gz` archive.
- `sha256sum file.tar.gz > file.sha256` : Create a digital fingerprint to verify file integrity.
- `crontab -e` : Schedule automated scripts (`* * * * *` = Min Hour Day Month Weekday).

## ⚙️ Level 7: Systemd & Boot Recovery
- `sudo systemctl daemon-reload` : Reload systemd after editing a `.service` file.
- `sudo systemctl enable --now app.service` : Start service immediately and auto-start on boot.
- `sudo journalctl -u app.service -f` : Watch live logs of a specific service.
- **GRUB2 Root Recovery:** Press `e` at boot ➔ replace `ro` with `rw init=/bin/bash` ➔ `Ctrl+X` ➔ `passwd root` ➔ `sync` ➔ reboot.

## 🩺 Level 8: Process & Kernel Debugging
- `ps aux` / `top` / `free -h` : Check running processes, live CPU load, and free RAM.
- `vmstat 1` : Watch real-time memory, swap, CPU, and disk I/O every second.
- `sudo lsof +L1` : **Ghost Disk Full Fix**—find deleted files still held open by running processes (`kill -9 <PID>`).
- `sudo strace -p <PID>` : Spy on live kernel system calls made by a stuck process.

## 🛡️ Level 9: Networking, Firewalls & SSH Hardening
- `ip -brief a` / `ip r` : View IP addresses cleanly and check default gateway route.
- `ss -tuln` : View all open listening TCP/UDP ports (`22`, `80`, `443`, `5432`).
- `sudo tcpdump -i any port 80` : Capture live network packets on a port.
- `sudo ufw allow 22/tcp && sudo ufw enable` : Enable firewall while keeping SSH port open.
- `ssh-keygen -t ed25519` : Generate modern, unbreakable SSH key pair (`~/.ssh/authorized_keys`).

## 🌐 Level 10: Web (`Nginx`), SSL (`OpenSSL`) & Database (`PostgreSQL`)
- `curl -I http://localhost` : Check HTTP status headers only (`200 OK`, `502 Bad Gateway`).
- `sudo nginx -t && sudo systemctl reload nginx` : Test Nginx syntax before safely reloading.
- `sudo tail -n 10 /var/log/nginx/error.log` : Check why Nginx threw a `502 Bad Gateway` (`Connection refused` = backend app died).
- `sudo -u postgres psql` : Enter PostgreSQL database prompt (`CREATE DATABASE architect_db;`, `\l` to list, `\q` to quit).

## 📦 Level 11: Containers (`Docker` & `Docker Compose`)
- `sudo docker build -t my-web:v1 .` : Build a Docker Image from a `Dockerfile`.
- `sudo docker run -d -p 8081:80 --name web-box my-web:v1` : Run a container in background (`-d`) mapping host port `8081` to container port `80`.
- `sudo docker ps -a` / `sudo docker rm -f web-box` : List all containers / force remove a container.
- `sudo docker compose up -d` / `down` : Start or stop multi-container apps defined in `docker-compose.yml`.
- `sudo docker inspect <box> --format='{{.State.OOMKilled}} | {{.State.ExitCode}}'` : Check if container died from Out-Of-Memory (`ExitCode: 137`).

## 🚀 Level 12: Fleet Automation, Monitoring & Cloud IaC
- **Ansible (Config Management):**
  - `ansible -i inventory.ini my_servers -m ping` : Test SSH connectivity to all managed servers (`pong`).
  - `ansible-playbook -i inventory.ini setup_web.yml` : Apply idempotent server tasks (`changed=0` if already configured).
- **Prometheus (Monitoring):**
  - Runs on `Port 9090` scraping `/metrics` endpoints every 15s (`/-/healthy` = `200 OK`).
- **Terraform (Infrastructure as Code):**
  - `terraform init` : Download required cloud/local provider plugins.
  - `terraform plan` : Preview changes and detect **Configuration Drift** before applying.
  - `terraform apply -auto-approve` : Provision or self-heal missing infrastructure.
