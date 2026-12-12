# Linux, Networking, Container & Cloud Ops Lab

Hands-on engineering repository documenting my self-built Linux administration, networking, security automation, containerized infrastructure, CI/CD, and observability workflows.

## Architecture & Repository Structure

- **`01-linux-bash/`** — Automated Linux system health monitoring (`health.sh`), log triage (`log_check.sh`, `log_parser.py`), `systemd` service verification (`service_check.sh`), and SHA-256 verified archive backups (`improvedbackup.sh`).
- **`02-networking-nginx/`** — UFW host firewall hardening (`firewall-setup.sh`), multi-endpoint HTTP availability checker (`url_check.py`), and Nginx HTTPS reverse proxy configuration (`reverse_proxy.conf`).
- **`03-docker-stack/`** — Multi-container stack (`docker-compose.yml`) combining a custom Python API (`app.py`) with PostgreSQL 16 (`Named Volume` persistence), Prometheus (`prometheus.yml`), Grafana dashboards, self-healing auto-recovery watchdog (`auto_recover.py`), and Kubernetes Deployment manifests (`k8s-deployment.yaml`).
- **`04-iac-automation/`** — Ansible Nginx configuration playbook (`nginx_setup.yml`), Terraform AWS EC2 provisioning template (`main.tf`), and Python `boto3` EC2 status checker (`aws_ec2_check.py`).
- **`.github/workflows/ci.yml`** — Automated GitHub Actions CI pipeline running Bash/Python syntax validation, Docker image builds, and Trivy (`CRITICAL`/`HIGH`) container vulnerability scanning on every push.
- **`INCIDENT_NOTES.md`** — Real break-and-fix troubleshooting documentation covering DNS/NAT failures, PAT permission errors, Bash debugging, and live Kubernetes/Grafana cloud lab validations.

## Live Cloud Lab Verification (`screenshots/`)

![Kubernetes Scaling Verification](screenshots/01-k8s-scaling-4pods.jpg)
![Kubernetes ImagePullBackOff Triage](screenshots/02-k8s-imagepullbackoff-error.jpg)
![Kubernetes Rollout Undo Recovery](screenshots/03-k8s-rollout-undo-fixed.jpg)
