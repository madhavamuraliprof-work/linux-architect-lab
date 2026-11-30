# Linux, Networking & Container Infrastructure Lab

Practical scripts, containerized deployments, and infrastructure-as-code setups built while practicing Linux system administration and cloud operations.

## Repository Layout

- `flagship-production-stack/` - 3-tier containerized Python HTTP API and PostgreSQL database running behind an Nginx HTTPS reverse proxy.
- `01-linux-automation/` - Bash and Python utilities for automated backups, disk threshold alerts, server security audits, and file scouting.
- `02-docker-iac-labs/` - Multi-container Docker Compose setups, Ansible configuration playbooks, and Terraform infrastructure templates.
- `INCIDENT_POSTMORTEMS.md` - Root-cause analysis and fixes for simulated production failures (Nginx 502 errors, OOMKilled 137, unlinked file descriptors, and container CVE patching).
- `docs/` - Personal study roadmap and command reference notes.

## Running the Flagship Stack

```bash
cd flagship-production-stack
docker compose up -d --build
curl -k https://madhava.local
```
