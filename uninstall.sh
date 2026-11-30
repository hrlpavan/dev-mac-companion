#!/usr/bin/env bash
set -e

PLIST_NAME="com.antigravity.fireshipcompanion.plist"
TARGET_PLIST="$HOME/Library/LaunchAgents/$PLIST_NAME"

echo "Stopping and uninstalling Fireship Mac Companion..."
launchctl unload "$TARGET_PLIST" 2>/dev/null || true
rm -f "$TARGET_PLIST"
pkill -f fireship_companion.py 2>/dev/null || true

echo "✅ Uninstalled successfully."
