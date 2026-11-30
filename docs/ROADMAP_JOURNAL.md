# Linux, Cloud & Infrastructure Mastery Blueprint (v16.0 — Feb 2027 Target Edition)

- **Student:** Madhava Murali (BTech CSE 2026)
- **Repository:** `madhavamuraliprof-work/linux-architect-lab`
- **Target Application Window:** After February 2027 (2.5 Months of Deep, Hobby-Driven Mastery)
- **Learning Rules:** 1 Small Step at a Time | Zero Byheart/Memorisation | 10-Year-Old Analogies + Deep Internals | Plain-Text Human Style | Weekly Reality Check

---

## PHASE 1: FOUNDATIONS & 4 IN-DEPTH PILLARS — [COMPLETE]
- [x] **Core Labs (Levels 1–13):** Linux filesystems, log parsing (`awk`/`sed`/`grep`), permissions/ACLs, LVM, Bash/Python automation, Systemd/GRUB2, `lsof +L1` & `strace`, `ufw`/SSH hardening, Nginx HTTPS reverse proxy, PostgreSQL, Docker/Compose, Ansible, Prometheus, AWS CLI, Terraform, and Trivy CVE patching (`0 HIGH/CRITICAL`).
- [x] **Pillar 1 (Deep Networking & DNS):** TCP vs UDP, 3-Way Handshake, HTTP status codes (`200/301/401/403/500/502/503`), DNS records (`A/AAAA/CNAME/MX/TXT`), `/etc/hosts` vs `/etc/resolv.conf`, `ip r`, `ss -tuln`.
- [x] **Pillar 2 (Deep Linux Internals):** Signals (`SIGTERM 15`, `SIGKILL 9`, `SIGHUP 1`), Inodes, Hard Links vs Soft Links, File Descriptors (`0/1/2`), Systemd unit anatomy (`[Unit]`, `[Service]`, `[Install]`).
- [x] **Pillar 3 (Deep Docker Architecture):** `bridge` vs `host` vs `none` networking, embedded container DNS, Named Volumes vs Bind Mounts, image layers & build cache.
- [x] **Pillar 4 (Deep Git & CI/CD):** `merge` vs `rebase`, `reset` vs `revert`, conflict resolution, live GitHub Actions CI pipeline (`ci-check.yml`).

---

## PHASE 2: PORTFOLIO & INTERVIEW BASELINE — [COMPLETE]
- [x] **Flagship Project 1 (Base 3-Tier Stack):** Nginx HTTPS (`:443`) -> Python API (`:8000`) -> PostgreSQL 16 (`pgdata` volume) with live database visit persistence.
- [x] **SRE Incident Postmortems (`INCIDENT_POSTMORTEMS.md`):** Documented 4 real troubleshooting cases (502 Bad Gateway, OOMKilled 137, unlinked file descriptors, Trivy CVE patching).
- [x] **Repository Cleanup & ATS Resume:** Organized clean folder layout (`01-linux-automation`, `02-docker-iac-labs`, `flagship-production-stack`, `docs`), plain-text READMEs, 1-page ATS resume, and completed 2 live mock interviews (`9.5/10`).

---

## PHASE 3: DEEP HOBBY MASTERY (DECEMBER 2026 – FEBRUARY 2027)

### Month 1 (December 2026): Production Hardening & Observability
- [ ] **Upgrade 1.1 (Container Security):** Convert `flagship-api` Dockerfile to run as a non-root user (`adduser -D appuser`) and fix `docker-compose.yml` with `build: .` and `healthcheck:`.
- [ ] **Upgrade 1.2 (Nginx Hardening):** Add HTTP rate limiting (`limit_req_zone`) and security headers (`X-Frame-Options`, `X-Content-Type-Options`) to protect against brute-force/DDoS bursts.
- [ ] **Upgrade 1.3 (Live Monitoring Stack):** Add Prometheus + Grafana containers to `flagship-production-stack` to visualize live API requests, container RAM/CPU, and database health.
- [ ] **Upgrade 1.4 (Automated DB Backups):** Build a scheduled `pg_dump` backup script with SHA-256 verification and retention cleanup.

### Month 2 (January 2027): Kubernetes (`k3s`) & IaC Deep Dive
- [ ] **Upgrade 2.1 (`k3s` Lightweight Cluster):** Install `k3s` (`70MB` binary), understand Control Plane vs Worker Node architecture, and inspect system pods.
- [ ] **Upgrade 2.2 (Declarative YAML Manifests):** Write clean `Deployment`, `Service` (`ClusterIP` / `NodePort`), `ConfigMap`, and `Secret` manifests for the Flagship API.
- [ ] **Upgrade 2.3 (Self-Healing & Rolling Updates):** Test pod deletion recovery, zero-downtime rolling image updates (`v2 -> v3`), and rollback (`kubectl rollout undo`).
- [ ] **Upgrade 2.4 (Terraform & Ansible Mastery):** Build reusable Terraform modules and multi-step Ansible roles with idempotency verification.

### Month 3 (February 2027): Cloud Deployment & Final Job Readiness
- [ ] **Flagship Project 2 (Live Cloud Deployment):** Deploy the hardened stack onto an AWS Free-Tier EC2 instance with strict Security Groups, IAM least-privilege roles, AWS Budgets cost alerts, and automated GitHub Actions CD.
- [ ] **AI Infrastructure Capstone:** Integrate a lightweight local/API LLM gateway with rate limiting and latency logging.
- [ ] **Final Mock Interviews & Applications (Late Feb 2027):** Complete Round 3 system-design mock interview, update resume with live cloud URL, and begin applying to Junior DevOps, Linux Admin, and Cloud Support roles.
