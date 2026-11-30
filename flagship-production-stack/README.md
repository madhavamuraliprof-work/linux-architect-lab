# 🚀 Flagship Project 1: Production Containerized Web & Database Stack
**Architect:** Madhava (BTech CSE 2026) | **Status:** LIVE & Security Hardened ✅

## 🏗️ System Architecture Diagram
```text
[ Client / Browser ]
         │  (HTTPS / Port 443 + OpenSSL TLS)
         ▼
[ Nginx Reverse Proxy ]  <-- Terminates SSL & forwards traffic
         │  (HTTP / Port 8000)
         ▼
[ Docker Compose Bridge Network ]
   ├──► [ flagship-api (Python 3.12 Alpine) ]  <-- Patched & Trivy Hardened
   │           │  (Embedded Container DNS: DB_HOST=flagship-db)
   │           ▼
   └──► [ flagship-db (PostgreSQL 16 Alpine) ]
               │
               ▼
        [ Named Volume: pgdata ]  <-- Persistent Storage
```

## 🛠️ Key Engineering Features Implemented
- **Zero-Downtime Reverse Proxy:** Configured `Nginx` over HTTPS (`Port 443`) forwarding requests cleanly to upstream containerized services.
- **Multi-Container Orchestration:** Defined isolated bridge networking, restart policies (`unless-stopped`), and persistent `pgdata` volumes using `Docker Compose`.
- **DevSecOps Hardening:** Built minimal `python:3.12-alpine` images with `apk upgrade --no-cache` to eliminate `HIGH`/`CRITICAL` CVEs.
