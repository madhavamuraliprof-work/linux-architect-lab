# Troubleshooting & Incident Notes

Notes from break-and-fix scenarios tested in my local Linux and Docker lab.

## 1. Nginx 502 Bad Gateway
- **What happened:** `curl -k https://madhava.local` returned `502 Bad Gateway` even though Nginx was running.
- **How I checked:** Looked at `/var/log/nginx/error.log` and saw `Connection refused` on the backend port. Verified with `ss -tuln` that the upstream Python process had stopped.
- **Fix:** Restarted the backend container and confirmed `200 OK` response. Added `restart: unless-stopped` in `docker-compose.yml` so it recovers automatically.

## 2. Container Killed with Exit Code 137 (OOMKilled)
- **What happened:** A test container stopped unexpectedly under load.
- **How I checked:** Ran `docker inspect` on the container and saw `OOMKilled: true` and `ExitCode: 137`.
- **Fix:** Recreated the container with a higher memory limit (`--memory="128m"`) instead of the restrictive 20MB cap.

## 3. Disk Full After Deleting Large Files
- **What happened:** `df -h` still showed 100% disk usage after deleting a 2GB log file using `rm`.
- **How I checked:** Used `sudo lsof +L1` to find a background process still holding the deleted file open.
- **Fix:** Stopped that PID (`kill -15 <PID>`), which immediately freed the disk space.

## 4. Vulnerable Package in Alpine Image
- **What happened:** Scanning `my-web:v1` with Trivy flagged 6 HIGH severity issues in `libxml2`.
- **Fix:** Added `RUN apk update && apk upgrade --no-cache` to the `Dockerfile`, rebuilt as `v2`, and rescanned to confirm 0 HIGH/CRITICAL findings.
