# Containerized Python API + PostgreSQL Stack

A local 3-tier setup running an HTTP API behind an Nginx HTTPS reverse proxy, backed by a PostgreSQL database.

## Request Flow
Client (HTTPS :443) -> Nginx Reverse Proxy -> Python API (:8000) -> PostgreSQL (:5432, pgdata volume)

## Components
- **Nginx:** Handles TLS termination on port 443 using a self-signed certificate and forwards requests to port 8000.
- **Python API (`app.py`):** Connects to PostgreSQL using `psycopg2` and logs each request to a `visits` table.
- **PostgreSQL (`postgres:16-alpine`):** Stores visit counts persistently in a Docker named volume (`pgdata`).

## How to Run
```bash
docker compose up -d --build
curl -k https://madhava.local
```
