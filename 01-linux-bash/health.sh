#!/bin/bash
echo "======SYSTEM HEALTH======"
echo "===RUNNING TIME==="
uptime -p
echo "===MEMORY==="
free -h |head -n 2
echo "===STORAGE==="
df -h /
echo "===WARNING==="
disk=$(df -h / |tail -n 1 |awk '{print$5}'|tr -d '%')
if [ $disk -gt 80 ] ; then 
 echo "storage is near full :$disk%"
else
 echo "storage is in safe limit :$disk%"
fi
