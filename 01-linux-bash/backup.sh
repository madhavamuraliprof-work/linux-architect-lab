#!/bin/bash
TARGET="$1"

if [ ! -d "$TARGET" ]; then
    echo "ERROR: Directory '$TARGET' not found."
    exit 1
fi

ARCHIVE="backup-$(date +%F).tar.gz"
tar -czf "$ARCHIVE" "$TARGET"
sha256sum "$ARCHIVE" > "${ARCHIVE}.sha256"
echo "Backup created: $ARCHIVE"
sha256sum -c "${ARCHIVE}.sha256"
