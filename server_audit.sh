#!/bin/bash
set -euo pipefail

echo "🛡️ LEVEL 9: NETWORK & FORTRESS AUDIT"
echo "1. Server IP Address:"
ip -brief a

echo ""
echo "2. Active Firewall Status:"
sudo ufw status

echo ""
echo "3. Open Listening Ports:"
ss -tuln

echo ""
echo "4. SSH Service Status:"
systemctl is-active ssh
echo "✅ Fortress Audit Complete!"
