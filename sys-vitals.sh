#!/bin/bash
set -euo pipefail

echo "=========================================="
echo "   🩺 SYSTEM VITALS DASHBOARD (LIVE)     "
echo "=========================================="
echo "⏱️  Uptime: $(uptime -p)"
echo ""
echo "🧠 MEMORY STATUS:"
free -h | grep -E "Mem|Swap"
echo ""
echo "💾 DISK STATUS (/):"
df -h /
echo ""
echo "🔥 TOP 3 MEMORY CONSUMERS:"
ps aux --sort=-%mem | head -n 4
echo "=========================================="
