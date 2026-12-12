import time
import urllib.request
import subprocess

URL = "http://localhost:8085"

while True:
    try:
        code = urllib.request.urlopen(URL, timeout=3).getcode()
        print(f"[OK] Service healthy (HTTP {code})")
    except Exception as e:
        print(f"[ALERT] Service down ({e})! Triggering auto-recovery...")
        subprocess.run(["docker", "compose", "restart", "web"])
        with open("recovery.log", "a") as log:
            log.write(f"Auto-restarted web container due to: {e}\n")
    time.sleep(10)
