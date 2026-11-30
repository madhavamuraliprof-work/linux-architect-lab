#!/bin/bash
echo "======SYSTEM HEALTH======"
echo "===RUNNING TIME==="
uptime -p
echo "===MEMORY==="
free -h |head -n 2
echo "===STORAGE==="
df -h / 
