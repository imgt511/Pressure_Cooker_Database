#!/usr/bin/env python3
"""
Assemble the macOS .app bundle for Pressure Cooker.
"""

import os
import shutil
import stat

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
APP_BUNDLE = os.path.join(PROJECT_DIR, "Pressure Cooker.app")
CONTENTS_DIR = os.path.join(APP_BUNDLE, "Contents")
MACOS_DIR = os.path.join(CONTENTS_DIR, "MacOS")
RESOURCES_DIR = os.path.join(CONTENTS_DIR, "Resources")

LAUNCHER_SCRIPT = """#!/bin/bash
# Pressure Cooker Application Launcher
# Provides recognized process identity for macOS Activity Monitor & Daemon Radar

APP_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PYTHON="/opt/homebrew/bin/python3"
[ ! -x "$PYTHON" ] && PYTHON="/usr/bin/python3"

# Resolve server script whether running in /Applications or project folder
if [ -f "$APP_DIR/Resources/server.py" ]; then
    TARGET_SCRIPT="$APP_DIR/Resources/server.py"
elif [ -f "/Users/weightless/MUSTA_DEVELOPMENT/Pressure_Cooker_Database/scripts/server.py" ]; then
    TARGET_SCRIPT="/Users/weightless/MUSTA_DEVELOPMENT/Pressure_Cooker_Database/scripts/server.py"
else
    TARGET_SCRIPT="$(cd "$APP_DIR/../.." && pwd)/scripts/server.py"
fi

PORT=8997
TARGET_URL="http://127.0.0.1:$PORT"

# Start local server if not running
if ! lsof -i :$PORT >/dev/null 2>&1; then
    nohup "$PYTHON" "$TARGET_SCRIPT" >/dev/null 2>&1 &
    sleep 0.5
fi

# Open in a new independent full-screen Chrome window (dedicated Space), or focus if already open
osascript <<EOF >/dev/null 2>&1 || open -na "Google Chrome" --args --new-window "$TARGET_URL"
tell application "Google Chrome"
    activate
    set targetURL to "$TARGET_URL"
    repeat with w in windows
        set tabIdx to 1
        repeat with t in tabs of w
            if URL of t starts with targetURL then
                set active tab index of w to tabIdx
                set index of w to 1
                return
            end if
            set tabIdx to tabIdx + 1
        end repeat
    end repeat
    set newWin to make new window
    set URL of active tab of newWin to targetURL
    delay 0.5
    try
        tell application "System Events"
            tell process "Google Chrome"
                click menu item "Enter Full Screen" of menu "View" of menu bar 1
            end tell
        end tell
    end try
end tell
EOF
exit 0
"""

INFO_PLIST = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleExecutable</key>
    <string>PressureCooker</string>
    <key>CFBundleIconFile</key>
    <string>AppIcon</string>
    <key>CFBundleIdentifier</key>
    <string>com.musta.pressurecooker</string>
    <key>CFBundleName</key>
    <string>Pressure Cooker</string>
    <key>CFBundleDisplayName</key>
    <string>Pressure Cooker</string>
    <key>CFBundlePackageType</key>
    <string>APPL</string>
    <key>CFBundleShortVersionString</key>
    <string>1.0</string>
    <key>CFBundleVersion</key>
    <string>1</string>
    <key>LSMinimumSystemVersion</key>
    <string>12.0</string>
    <key>LSUIElement</key>
    <false/>
</dict>
</plist>
"""

LAUNCH_AGENT_PLIST = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.musta.pressurecooker</string>
    <key>ProgramArguments</key>
    <array>
        <string>{MACOS_DIR}/PressureCooker</string>
    </array>
    <key>RunAtLoad</key>
    <false/>
    <key>KeepAlive</key>
    <false/>
    <key>WorkingDirectory</key>
    <string>{PROJECT_DIR}</string>
    <key>StandardErrorPath</key>
    <string>/tmp/pressure_cooker.err</string>
    <key>StandardOutPath</key>
    <string>/tmp/pressure_cooker.out</string>
</dict>
</plist>
"""

def main():
    os.makedirs(MACOS_DIR, exist_ok=True)
    os.makedirs(RESOURCES_DIR, exist_ok=True)

    # Write Info.plist
    with open(os.path.join(CONTENTS_DIR, "Info.plist"), "w", encoding="utf-8") as f:
        f.write(INFO_PLIST)

    # Write Launcher
    launcher_path = os.path.join(MACOS_DIR, "PressureCooker")
    with open(launcher_path, "w", encoding="utf-8") as f:
        f.write(LAUNCHER_SCRIPT)

    # Make launcher executable
    st = os.stat(launcher_path)
    os.chmod(launcher_path, st.st_mode | stat.S_IEXEC | stat.S_IXGRP | stat.S_IXOTH)

    # Copy AppIcon.icns
    src_icns = os.path.join(PROJECT_DIR, "AppIcon.icns")
    if os.path.exists(src_icns):
        shutil.copy2(src_icns, os.path.join(RESOURCES_DIR, "AppIcon.icns"))

    # Also copy server script to Resources for self-containment
    src_server = os.path.join(PROJECT_DIR, "scripts", "server.py")
    if os.path.exists(src_server):
        shutil.copy2(src_server, os.path.join(RESOURCES_DIR, "server.py"))

    # Write LaunchAgent template in project directory
    agent_path = os.path.join(PROJECT_DIR, "com.musta.pressurecooker.plist")
    with open(agent_path, "w", encoding="utf-8") as f:
        f.write(LAUNCH_AGENT_PLIST)

    print(f"✅ Successfully built application bundle: {APP_BUNDLE}")
    print(f"✅ Created LaunchAgent configuration: {agent_path}")

if __name__ == "__main__":
    main()
