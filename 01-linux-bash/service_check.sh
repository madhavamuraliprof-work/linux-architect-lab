#!/bin/bash
SERVICE="$1"

if [ -z "$SERVICE" ]; then
    echo "Usage: ./service_check.sh <service-name>"
    exit 1
fi

if systemctl is-active --quiet "$SERVICE"; then
    echo "OK: $SERVICE is running"
else
    echo "ALERT: $SERVICE is NOT running"
    exit 1
fi

