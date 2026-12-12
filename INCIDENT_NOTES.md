# Real Incident & Troubleshooting Notes

## Incident 1: Git Push Failing with "Could not resolve host: github.com"
- **Symptom:** `git push` failed with DNS resolution failure (`Could not resolve host`).
- **Diagnosis:** Verified raw IP connectivity using `ping -c 3 8.8.8.8` (0% packet loss), confirming the issue was DNS/NAT resolution rather than internet loss.
- **Fix:** Restarted the VMware NAT Service on the host machine and re-ran `git push`.

## Incident 2: GitHub Actions Workflow Push Rejected (403 Refusing Workflow Scope)
- **Symptom:** Pushing `.github/workflows/ci.yml` failed with `refusing to allow a Personal Access Token to create or update workflow without workflow scope`.
- **Diagnosis:** Checked PAT permissions and verified `Workflows: Read and write` scope was missing.
- **Fix:** Updated the Fine-Grained PAT with `Workflows: Read and write` permission and pushed cleanly.

## Incident 3: Bash File Check Bug (`-f=$1` vs `-f "$1"`)
- **Symptom:** `log_check.sh` reported `File Exist` even when an invalid filename was passed.
- **Diagnosis:** Identified `-f=$1` was evaluated as a non-empty string instead of a file-existence test.
- **Fix:** Corrected syntax to `if [ ! -f "$1" ]; then` and wrapped `grep` execution inside the `else` block with `exit 1` on missing files.

## Cloud Lab Validation: Live Kubernetes Self-Healing Verification (Killercoda)
- **Action:** Cloned `linux-architect-lab` onto a live cloud Kubernetes controlplane and applied `03-docker-stack/k8s-deployment.yaml` (`replicas: 2`).
- **Verification:** Confirmed `madhava-web` deployment reached `2/2 AVAILABLE` (`Running`). Manually deleted pod `madhava-web-6bd858c6f9-7z7v7` and observed Kubernetes ReplicaSet automatically recreate replacement pod `madhava-web-6bd858c6f9-d2cjt` (`1/1 Running`) within 1 second.

## Cloud Lab Validation: Live Observability & Auto-Recovery Verification
- **Action:** Deployed multi-container stack (`web`, `db`, `prometheus`, `grafana`) on Killercoda cloud and built self-healing watchdog `03-docker-stack/auto_recover.py`.
- **Verification:** Confirmed live metrics visualization on Grafana (`Port 3000`) and verified automated container restart (`subprocess.run`) with incident logging (`recovery.log`) upon HTTP endpoint failure.
