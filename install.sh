#!/usr/bin/env bash
set -e

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PLIST_NAME="com.antigravity.fireshipcompanion.plist"
TARGET_PLIST="$HOME/Library/LaunchAgents/$PLIST_NAME"
PYTHON_BIN="$(which python3)"

echo "🔥 Installing Fireship Mac Companion..."
echo "Directory: $DIR"
echo "Python: $PYTHON_BIN"

mkdir -p "$HOME/Library/LaunchAgents"

# Unload existing if running
launchctl unload "$TARGET_PLIST" 2>/dev/null || true

cat <<EOF > "$TARGET_PLIST"
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.antigravity.fireshipcompanion</string>
    <key>ProgramArguments</key>
    <array>
        <string>$PYTHON_BIN</string>
        <string>$DIR/fireship_companion.py</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
    <key>StandardOutPath</key>
    <string>$DIR/companion.log</string>
    <key>StandardErrorPath</key>
    <string>$DIR/companion_err.log</string>
</dict>
</plist>
EOF

launchctl load "$TARGET_PLIST"

echo "✅ Fireship Mac Companion successfully installed and running!"
echo "It will automatically start on login and run silently in the background."
echo "Audio will ONLY play when your headphones or AirPods are connected."
