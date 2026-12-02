# 🔥 Pressure Cooker Database

A lightweight, zero-dependency offline pressure cooking reference and macOS application. Built specifically for 65-inch OLED displays viewed from 8–12 feet away.

## Features
- **419 Ingredient Reference Records**: Complete times for beans, grains, rice, vegetables, meats, poultry, seafood, fruit, eggs, and canning.
- **Electric vs Stovetop Timings**: Clear distinction between Instant Pot / electric cookers (11–12 PSI) and traditional stovetop cookers (13–15 PSI).
- **Release Method & Ratios**: Natural pressure release vs quick release indicators, water-to-grain liquid ratios, and frozen cooking adjustments.
- **⭐ My Staples Pinning**: Click any star to save your weekly go-to items to the top for instant 1-click access.
- **Distance Scaling**: Quick toggle buttons for Desk (100%), Living Room (125%), and 9-Foot OLED Standup (155%) typography.
- **macOS App Bundle**: Packaged into `Pressure Cooker.app` with a custom 3D metallic icon and recognized process identity.

## Project Structure
```
Pressure_Cooker_Database/
├── Pressure Cooker.app/        # macOS clickable application bundle
│   └── Contents/
│       ├── Info.plist          # App metadata & icon binding
│       ├── MacOS/PressureCooker# Executable shell launcher
│       └── Resources/          # AppIcon.icns & server.py
├── cooking_times.db            # SQLite database (419 records)
├── cooking_times.json          # Clean structured JSON export
├── 👁️_PRESSURE_COOKER.html     # Standalone 9-foot OLED interface
├── com.musta.pressurecooker.plist # Optional LaunchAgent definition
├── icon_master.png             # 1024x1024 master icon artwork
├── AppIcon.icns                # Multi-resolution macOS icon
└── scripts/
    ├── build_database.py       # Parses WordPress JSON into SQLite & JSON
    ├── generate_html.py        # Generates standalone standing view HTML
    ├── build_icns.py           # Generates AppIcon.icns from icon_master.png
    ├── package_app.py          # Assembles the Pressure Cooker.app bundle
    └── server.py               # Local search & health endpoint server (port 8995)
```

## How to Use
1. **Double-click `Pressure Cooker.app`** in Finder or Dock to launch the search interface.
2. Or open `👁️_PRESSURE_COOKER.html` directly in any web browser.
