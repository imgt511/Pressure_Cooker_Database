#!/usr/bin/env python3
"""
Convert icon_master.png to standard macOS AppIcon.icns.
"""

import subprocess
import os
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
MASTER_PNG = os.path.join(PROJECT_DIR, "icon_master.png")
ICONSET_DIR = os.path.join(PROJECT_DIR, "AppIcon.iconset")
ICNS_OUT = os.path.join(PROJECT_DIR, "AppIcon.icns")

SIZES = [
    (16, 1), (16, 2),
    (32, 1), (32, 2),
    (128, 1), (128, 2),
    (256, 1), (256, 2),
    (512, 1), (512, 2)
]

def main():
    if not os.path.exists(MASTER_PNG):
        print(f"Error: {MASTER_PNG} does not exist.")
        return

    if os.path.exists(ICONSET_DIR):
        shutil.rmtree(ICONSET_DIR)
    os.makedirs(ICONSET_DIR, exist_ok=True)

    for base_sz, scale in SIZES:
        actual_sz = base_sz * scale
        if scale == 1:
            fname = f"icon_{base_sz}x{base_sz}.png"
        else:
            fname = f"icon_{base_sz}x{base_sz}@2x.png"

        out_path = os.path.join(ICONSET_DIR, fname)
        cmd = [
            "sips",
            "-z", str(actual_sz), str(actual_sz),
            MASTER_PNG,
            "--out", out_path
        ]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    # Run iconutil
    cmd_icns = ["iconutil", "-c", "icns", ICONSET_DIR, "-o", ICNS_OUT]
    subprocess.run(cmd_icns, check=True)

    # Clean up iconset temp folder
    shutil.rmtree(ICONSET_DIR)
    print(f"✅ AppIcon.icns successfully generated at: {ICNS_OUT}")

if __name__ == "__main__":
    main()
