# Project Contract: Pressure Cooker Database

## Track Classification
- **Track**: Track A (Quick One-Shot Utility / `function`) & Lightweight macOS App Bundle
- **Target URL**: https://www.hippressurecooking.com/pressure-cooking-times/
- **Project Location**: `/Users/weightless/MUSTA_DEVELOPMENT/Pressure_Cooker_Database`

## Scope & Intent
1. Extract structured cooking times, pressure levels, water ratios, and release methods from Hip Pressure Cooking.
2. Store the data in a clean, local SQLite database (`cooking_times.db`) and lightweight JSON export (`cooking_times.json`).
3. Build an ad-free, 9-foot OLED standing view HTML interface (`👁️_PRESSURE_COOKER.html`) with instant search, viewing distance scaling, and favorites pin system.
4. Package the application into a standalone macOS `.app` bundle (`Pressure Cooker.app`) with custom 3D metallic icon (`AppIcon.icns`) following the MUSTA App Wrapper Protocol.

## Preflight Gates & Acceptance Criteria
- [x] Maintainer Merge Standard: Clean, zero-bloat standard library implementation, long-term maintainable.
- [x] Zero Bloat: 0 external pip dependencies; uses built-in Python `sqlite3`, `json`, `html`, and `http.server`.
- [x] Offline Reliability: Standing View HTML operates 100% offline with instant search, category filters, and localStorage favorites.
- [x] Respectful Extraction: Single batch fetch via WordPress REST API, cached locally in `scripts/page_1215.json`, zero repeated polling.
- [x] macOS App Wrapper Standard: Wrapped in `Pressure Cooker.app` with `Info.plist`, `AppIcon.icns`, and `PressureCooker` launcher executable. Identifiable by macOS and Daemon Radar.
