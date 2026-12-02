#!/usr/bin/env python3
"""
Generate the 9-Foot OLED Standing View HTML interface.
Defaulted to 'My Staples' view.
Includes:
- Google Chrome Style In-Page Theme Tool Tray with 8 two-tone circular swatches,
  Dark, True OLED Pitch Black, and Light modes with instant live preview.
- 9-Foot OLED Recipe & Notes Inspector Modal (Daemon Radar Style).
"""

import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
JSON_PATH = os.path.join(PROJECT_DIR, "cooking_times.json")
HTML_OUT = os.path.join(PROJECT_DIR, "👁️_PRESSURE_COOKER.html")
INDEX_OUT = os.path.join(PROJECT_DIR, "index.html")

def main():
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    json_str = json.dumps(data, ensure_ascii=False)

    html_content = f"""<!DOCTYPE html>
<html lang="en" class="distance-living">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <meta name="theme-color" content="#101726">
  <title>🔥 Pressure Cooking Times & Ratios</title>
  <link rel="apple-touch-icon" href="icon_master.png">
  <style>
    :root {{
      --bg-deep: #070a12;
      --bg-card: #101726;
      --bg-card-hover: #192338;
      --border: #22304d;
      --text-main: #f8fafc;
      --text-dim: #94a3b8;
      --accent-theme: #e11d48;
      --accent-theme-secondary: #38bdf8;
      --accent-amber: #f59e0b;
      --accent-cyan: #38bdf8;
      --accent-green: #10b981;
      --accent-red: #ef4444;
      --star-gold: #fbbf24;
      --font-scale: 1.0;
    }}

    html.distance-normal {{ --font-scale: 1.0; }}
    html.distance-living {{ --font-scale: 1.25; }}
    html.distance-oled   {{ --font-scale: 1.55; }}
    html {{
      font-size: calc(16px * var(--font-scale));
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      background: var(--bg-deep);
      color: var(--text-main);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 1rem;
      line-height: 1.5;
      padding: 24px;
      min-height: 100vh;
      transition: background 0.2s ease, color 0.2s ease;
    }}

    .container {{
      max-width: 1600px;
      margin: 0 auto;
    }}

    header {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      padding-bottom: 16px;
      border-bottom: 2px solid var(--border);
      margin-bottom: 16px;
    }}

    .title-area {{
      display: flex;
      align-items: center;
      gap: 16px;
    }}

    .app-icon {{
      width: 54px;
      height: 54px;
      border-radius: 14px;
      overflow: hidden;
      background: var(--bg-card);
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 4px 14px rgba(225, 29, 72, 0.4);
      transition: background 0.2s ease;
    }}
    .app-icon img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    h1 {{
      font-size: 1.75rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      color: var(--text-main);
    }}

    .subtitle {{
      color: var(--text-dim);
      font-size: 0.85rem;
      display: flex;
      align-items: center;
      gap: 8px;
      margin-top: 2px;
    }}

    .badge-device {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      color: var(--accent-cyan);
      padding: 2px 8px;
      border-radius: 6px;
      font-weight: 700;
      font-size: 0.75rem;
    }}

    .badge-sea {{
      background: rgba(16, 185, 129, 0.15);
      border: 1px solid rgba(16, 185, 129, 0.4);
      color: #34d399;
      padding: 2px 8px;
      border-radius: 6px;
      font-weight: 700;
      font-size: 0.75rem;
    }}

    .badge-sea-btn {{
      background: rgba(16, 185, 129, 0.15);
      border: 1px solid rgba(16, 185, 129, 0.45);
      color: #34d399;
      padding: 4px 10px;
      border-radius: 6px;
      font-weight: 700;
      font-size: 0.78rem;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      transition: all 0.2s ease;
      font-family: inherit;
    }}
    .badge-sea-btn:hover {{
      background: rgba(16, 185, 129, 0.25);
      border-color: #34d399;
      transform: translateY(-1px);
    }}
    .badge-sea-btn.active-alt {{
      background: rgba(225, 29, 72, 0.2);
      border-color: var(--accent-theme);
      color: #fda4af;
    }}

    .altitude-options-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
      gap: 12px;
      margin-top: 16px;
    }}

    .alt-card {{
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px;
      cursor: pointer;
      text-align: center;
      transition: all 0.2s ease;
    }}

    .alt-card:hover {{
      border-color: var(--accent-theme);
      transform: translateY(-2px);
    }}

    .alt-card.active {{
      border-color: var(--accent-theme);
      background: rgba(225, 29, 72, 0.12);
      box-shadow: 0 0 16px rgba(225, 29, 72, 0.25);
    }}

    .alt-card-feet {{
      font-weight: 700;
      font-size: 1.05rem;
      color: var(--text-main);
    }}

    .alt-card-pct {{
      font-weight: 800;
      font-size: 0.9rem;
      color: var(--accent-theme);
      margin-top: 4px;
    }}

    .alt-card-desc {{
      font-size: 0.75rem;
      color: var(--text-dim);
      margin-top: 4px;
    }}

    .top-actions {{
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }}

    .kitchen-tools {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .tool-link-btn {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: var(--bg-card);
      border: 1.5px solid var(--border);
      color: var(--text-main);
      padding: 8px 14px;
      border-radius: 10px;
      font-weight: 700;
      font-size: 0.85rem;
      text-decoration: none;
      cursor: pointer;
      transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.2);
    }}

    .tool-link-btn:hover {{
      border-color: var(--accent-theme);
      color: #ffffff;
      background: var(--bg-card-hover);
      transform: translateY(-1px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
    }}

    .category-badge-pill {{
      display: inline-block;
      font-size: 0.7rem;
      font-weight: 700;
      color: var(--text-dim);
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 4px;
      padding: 1px 6px;
      margin-top: 4px;
    }}

    .distance-toggle {{
      display: flex;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 4px;
      gap: 4px;
    }}

    .dist-btn {{
      background: transparent;
      border: none;
      color: var(--text-dim);
      padding: 8px 14px;
      border-radius: 8px;
      font-weight: 600;
      font-size: 0.8rem;
      cursor: pointer;
      transition: all 0.15s ease;
    }}

    .dist-btn.active {{
      background: var(--accent-amber);
      color: #000;
      font-weight: 700;
      box-shadow: 0 2px 8px rgba(245, 158, 11, 0.4);
    }}

    /* Customize Chrome Button */
    .customize-btn {{
      display: flex;
      align-items: center;
      gap: 6px;
      background: var(--bg-card);
      border: 1.5px solid var(--accent-theme);
      color: var(--text-main);
      padding: 8px 14px;
      border-radius: 10px;
      font-weight: 700;
      font-size: 0.85rem;
      cursor: pointer;
      transition: all 0.15s ease;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
    }}

    .customize-btn:hover {{
      background: var(--bg-card-hover);
      box-shadow: 0 0 12px rgba(225, 29, 72, 0.35);
    }}

    /* ============================================================
       GOOGLE CHROME STYLE IN-PAGE THEME TOOL TRAY
       ============================================================ */
    .theme-tool-tray {{
      background: var(--bg-card);
      border: 2px solid var(--accent-theme);
      border-radius: 14px;
      padding: 16px 20px;
      margin-bottom: 18px;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
      display: flex;
      flex-direction: column;
      gap: 14px;
      transition: all 0.2s ease;
    }}

    .tray-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid var(--border);
      padding-bottom: 10px;
    }}

    .tray-title {{
      font-size: 1.05rem;
      font-weight: 800;
      color: var(--text-main);
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .tray-controls {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
    }}

    .mode-toggle-group {{
      display: flex;
      gap: 8px;
      background: var(--bg-deep);
      border: 1px solid var(--border);
      padding: 4px;
      border-radius: 10px;
    }}

    .theme-mode-btn {{
      background: transparent;
      border: none;
      color: var(--text-dim);
      padding: 8px 14px;
      border-radius: 8px;
      font-weight: 700;
      font-size: 0.82rem;
      cursor: pointer;
      transition: all 0.15s ease;
    }}

    .theme-mode-btn.active {{
      background: var(--accent-theme);
      color: #fff;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
    }}

    /* Chrome Circular Swatches */
    .swatches-bar {{
      display: flex;
      align-items: center;
      gap: 14px;
      flex-wrap: wrap;
    }}

    .swatch-item {{
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 5px;
      cursor: pointer;
    }}

    .swatch-circle {{
      width: 44px;
      height: 44px;
      border-radius: 50%;
      border: 3px solid transparent;
      box-shadow: 0 3px 8px rgba(0, 0, 0, 0.35);
      transition: transform 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease;
    }}

    .swatch-circle:hover {{
      transform: scale(1.12);
    }}

    .swatch-circle.active {{
      border-color: #fff;
      box-shadow: 0 0 0 3px var(--accent-theme);
      transform: scale(1.08);
    }}

    .swatch-label {{
      font-size: 0.72rem;
      color: var(--text-dim);
      font-weight: 600;
      text-align: center;
    }}

    /* Device Bar & Legend */
    .device-bar {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 10px 18px;
      margin-bottom: 18px;
      gap: 12px;
      font-size: 0.88rem;
    }}

    .device-status {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 12px;
    }}

    .legend-box {{
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 0.8rem;
      color: var(--text-dim);
    }}

    .legend-item {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }}

    .legend-pill {{
      padding: 2px 6px;
      border-radius: 4px;
      font-size: 0.72rem;
      font-weight: 800;
    }}

    .mode-switch {{
      display: flex;
      gap: 8px;
    }}

    .switch-btn {{
      background: var(--bg-deep);
      border: 1px solid var(--border);
      color: var(--text-dim);
      padding: 6px 12px;
      border-radius: 8px;
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
    }}

    .switch-btn.active {{
      background: #2563eb;
      color: #fff;
      border-color: #3b82f6;
    }}

    /* Controls Bar */
    .controls {{
      display: flex;
      flex-direction: column;
      gap: 14px;
      margin-bottom: 18px;
    }}

    .search-box {{
      position: relative;
      display: flex;
      align-items: center;
    }}

    .search-input {{
      width: 100%;
      background: var(--bg-card);
      border: 2px solid var(--border);
      border-radius: 12px;
      padding: 16px 20px 16px 52px;
      font-size: 1.25rem;
      color: var(--text-main);
      font-weight: 500;
      outline: none;
      transition: border-color 0.2s ease;
    }}

    .search-input:focus {{
      border-color: var(--accent-theme);
      box-shadow: 0 0 0 4px rgba(225, 29, 72, 0.15);
    }}

    .search-icon {{
      position: absolute;
      left: 18px;
      font-size: 1.3rem;
      color: var(--text-dim);
      pointer-events: none;
    }}

    .clear-btn {{
      position: absolute;
      right: 16px;
      background: #334155;
      border: none;
      color: #fff;
      padding: 6px 12px;
      border-radius: 8px;
      font-size: 0.8rem;
      cursor: pointer;
      display: none;
    }}

    /* Category Filter Pills */
    .category-pills {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }}

    .pill {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      color: var(--text-dim);
      padding: 8px 16px;
      border-radius: 20px;
      font-size: 0.85rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s ease;
      display: flex;
      align-items: center;
      gap: 6px;
    }}

    .pill:hover {{
      background: var(--bg-card-hover);
      color: var(--text-main);
    }}

    .pill.active {{
      background: var(--accent-theme);
      color: #fff;
      border-color: var(--accent-theme);
    }}

    .pill.staples.active {{
      background: var(--accent-amber);
      color: #000;
      border-color: #f59e0b;
      font-weight: 700;
    }}

    .pill-count {{
      background: rgba(0,0,0,0.3);
      padding: 2px 7px;
      border-radius: 10px;
      font-size: 0.75rem;
    }}

    /* Results Header */
    .results-meta {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
      color: var(--text-dim);
      font-size: 0.85rem;
    }}

    /* Table Layout */
    .table-container {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 14px;
      overflow: hidden;
      box-shadow: 0 8px 24px rgba(0,0,0,0.3);
    }}

    table {{
      width: 100%;
      border-collapse: collapse;
      text-align: left;
    }}

    th {{
      background: var(--bg-card);
      padding: 14px 16px;
      color: var(--text-dim);
      font-weight: 700;
      font-size: 0.82rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      border-bottom: 2px solid var(--border);
      position: sticky;
      top: 0;
      z-index: 10;
      white-space: nowrap;
    }}

    td {{
      padding: 14px 16px;
      border-bottom: 1px solid var(--border);
      vertical-align: top;
    }}

    tr:hover td {{
      background: var(--bg-card-hover);
    }}

    .star-cell {{
      width: 36px;
      text-align: center;
      cursor: pointer;
      font-size: 1.35rem;
      user-select: none;
      color: #475569;
      transition: transform 0.1s ease, color 0.1s ease;
      padding-top: 16px;
      white-space: nowrap;
    }}

    .star-cell.active {{
      color: var(--star-gold);
      transform: scale(1.15);
    }}

    .col-item {{
      width: 22%;
      min-width: 170px;
    }}

    .col-time {{
      width: 110px;
      white-space: nowrap;
    }}

    .col-dial {{
      width: 115px;
      white-space: nowrap;
    }}

    .col-release {{
      width: 120px;
      white-space: nowrap;
    }}

    .col-notes {{
      width: auto;
      min-width: 340px;
      cursor: pointer;
    }}

    .item-name {{
      font-weight: 700;
      color: var(--text-main);
      font-size: 1.15rem;
      line-height: 1.3;
    }}

    .item-subtype {{
      font-size: 0.82rem;
      color: var(--accent-amber);
      font-weight: 600;
      margin-top: 2px;
    }}

    .time-tefal {{
      font-size: 1.45rem;
      font-weight: 800;
      color: var(--accent-cyan);
      white-space: nowrap;
    }}

    .time-electric {{
      font-size: 1.0rem;
      font-weight: 600;
      color: var(--text-dim);
      white-space: nowrap;
    }}

    .tefal-dial-badge {{
      display: inline-block;
      padding: 4px 9px;
      border-radius: 6px;
      font-size: 0.82rem;
      font-weight: 800;
      white-space: nowrap;
      text-align: center;
    }}

    .dial-high {{
      background: rgba(239, 68, 68, 0.18);
      color: #f87171;
      border: 1px solid rgba(239, 68, 68, 0.4);
    }}

    .dial-low {{
      background: rgba(16, 185, 129, 0.18);
      color: #34d399;
      border: 1px solid rgba(16, 185, 129, 0.4);
    }}

    .dial-either {{
      background: rgba(245, 158, 11, 0.18);
      color: #fbbf24;
      border: 1px solid rgba(245, 158, 11, 0.4);
    }}

    .badge {{
      display: inline-block;
      padding: 4px 8px;
      border-radius: 6px;
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      white-space: nowrap;
    }}

    .badge-natural {{
      background: rgba(16, 185, 129, 0.18);
      color: #34d399;
      border: 1px solid rgba(16, 185, 129, 0.4);
    }}

    .badge-quick {{
      background: rgba(239, 68, 68, 0.18);
      color: #f87171;
      border: 1px solid rgba(239, 68, 68, 0.4);
    }}

    /* Notes preview styling */
    .notes-cell {{
      font-size: 0.92rem;
      color: var(--text-dim);
      line-height: 1.45;
      transition: background 0.15s ease;
      border-radius: 8px;
      position: relative;
    }}

    .notes-cell:hover {{
      background: rgba(245, 158, 11, 0.08);
    }}

    .user-note-card {{
      margin-top: 8px;
      background: rgba(245, 158, 11, 0.1);
      border: 1px solid rgba(245, 158, 11, 0.4);
      border-radius: 8px;
      padding: 8px 12px;
      transition: all 0.15s ease;
    }}

    .user-note-card:hover {{
      border-color: var(--accent-amber);
      background: rgba(245, 158, 11, 0.18);
    }}

    .user-note-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 3px;
      font-size: 0.78rem;
      color: var(--accent-amber);
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }}

    .user-note-text {{
      color: #fef3c7;
      font-size: 0.98rem;
      font-weight: 500;
      white-space: pre-wrap;
      line-height: 1.4;
    }}

    .note-action-pill {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      margin-top: 8px;
      background: rgba(245, 158, 11, 0.15);
      border: 1px solid rgba(245, 158, 11, 0.45);
      color: #fbbf24;
      padding: 5px 12px;
      border-radius: 6px;
      font-size: 0.8rem;
      font-weight: 700;
      transition: all 0.15s ease;
    }}

    .note-action-pill:hover {{
      background: rgba(245, 158, 11, 0.3);
      color: #fff;
    }}

    /* 9-Foot OLED Inspector Modal (Daemon Radar Style) */
    #note-modal {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      background: rgba(4, 7, 15, 0.88);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      z-index: 9999;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 24px;
    }}

    .modal-card {{
      background: var(--bg-card);
      border: 2px solid var(--accent-amber);
      border-radius: 20px;
      max-width: 960px;
      width: 100%;
      padding: 34px 38px;
      box-shadow: 0 0 50px rgba(245, 158, 11, 0.35), 0 20px 40px rgba(0,0,0,0.85);
      display: flex;
      flex-direction: column;
      gap: 18px;
      position: relative;
    }}

    .modal-close-btn {{
      position: absolute;
      top: 22px;
      right: 24px;
      background: var(--bg-deep);
      border: 1px solid var(--border);
      color: var(--text-main);
      font-size: 20px;
      font-weight: 700;
      width: 44px;
      height: 44px;
      border-radius: 10px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: all 0.2s;
    }}

    .modal-close-btn:hover {{
      background: #ef4444;
      border-color: #ef4444;
      color: #fff;
    }}

    .modal-header-top {{
      display: flex;
      flex-direction: column;
      gap: 6px;
      padding-right: 50px;
    }}

    .modal-title {{
      font-size: 2.1rem;
      font-weight: 800;
      color: var(--text-main);
      letter-spacing: -0.02em;
      line-height: 1.2;
    }}

    .modal-params-bar {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 12px;
      margin-top: 4px;
    }}

    .param-badge {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 14px;
      border-radius: 8px;
      font-size: 0.95rem;
      font-weight: 700;
    }}

    .param-time {{
      background: rgba(56, 189, 248, 0.18);
      color: #38bdf8;
      border: 1px solid rgba(56, 189, 248, 0.4);
      font-size: 1.2rem;
      font-weight: 800;
    }}

    .modal-db-notes {{
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px 20px;
      font-size: 1.05rem;
      color: var(--text-main);
      line-height: 1.5;
    }}

    .modal-editor-section {{
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}

    .modal-editor-label {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      color: var(--accent-amber);
      font-weight: 800;
      font-size: 1.05rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }}

    .modal-textarea {{
      width: 100%;
      background: var(--bg-deep);
      border: 2px solid var(--border);
      border-radius: 12px;
      padding: 16px 20px;
      color: var(--text-main);
      font-family: inherit;
      font-size: 1.25rem;
      line-height: 1.5;
      min-height: 160px;
      resize: vertical;
      outline: none;
      box-sizing: border-box;
      transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }}

    .modal-textarea:focus {{
      border-color: var(--accent-amber);
      box-shadow: 0 0 16px rgba(245, 158, 11, 0.25);
    }}

    .modal-actions {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 6px;
    }}

    .btn-save-note {{
      background: #10b981;
      color: #000;
      font-weight: 800;
      font-size: 1.15rem;
      padding: 12px 28px;
      border: none;
      border-radius: 10px;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 8px;
      transition: all 0.15s ease;
      box-shadow: 0 4px 14px rgba(16, 185, 129, 0.35);
    }}

    .btn-save-note:hover {{
      background: #34d399;
      transform: translateY(-1px);
    }}

    .btn-delete-note {{
      background: transparent;
      color: #f87171;
      border: 1px solid rgba(239, 68, 68, 0.4);
      padding: 10px 18px;
      border-radius: 8px;
      font-size: 0.95rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.15s ease;
    }}

    .btn-delete-note:hover {{
      background: rgba(239, 68, 68, 0.2);
    }}

    .empty-state {{
      text-align: center;
      padding: 60px 20px;
      color: var(--text-dim);
    }}

    .empty-icon {{
      font-size: 3rem;
      margin-bottom: 12px;
    }}

    .btn-show-all {{
      margin-top: 14px;
      background: #2563eb;
      color: #fff;
      font-weight: 700;
      font-size: 1rem;
      padding: 10px 20px;
      border: none;
      border-radius: 8px;
      cursor: pointer;
    }}

    /* App Footer & Attribution */
    .app-footer {{
      margin-top: 40px;
      padding: 24px 20px;
      background: var(--bg-card);
      border-top: 1px solid var(--border);
      border-radius: 14px;
      color: var(--text-dim);
      font-size: 0.82rem;
      line-height: 1.6;
    }}
    .footer-content {{
      display: flex;
      flex-direction: column;
      gap: 14px;
    }}
    .footer-section strong {{
      color: var(--text-main);
      display: block;
      margin-bottom: 4px;
      font-size: 0.88rem;
    }}
    .footer-section a {{
      color: var(--accent-theme-secondary);
      text-decoration: underline;
    }}
    .footer-bottom {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 8px;
      padding-top: 12px;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      font-size: 0.78rem;
    }}

    /* Mobile & Tablet Responsiveness */
    @media (max-width: 768px) {{
      body {{
        padding: 12px;
        font-size: 15px;
      }}
      header {{
        flex-direction: column;
        align-items: flex-start;
        gap: 12px;
      }}
      .title-area {{
        gap: 12px;
      }}
      h1 {{
        font-size: 1.35rem;
      }}
      .subtitle {{
        flex-wrap: wrap;
        font-size: 0.75rem;
      }}
      .top-actions {{
        width: 100%;
        justify-content: space-between;
      }}
      .kitchen-tools {{
        flex-grow: 1;
      }}
      .tool-link-btn {{
        padding: 6px 10px;
        font-size: 0.8rem;
      }}
      .search-input {{
        padding: 12px 16px 12px 44px;
        font-size: 1rem;
      }}
      .search-icon {{
        left: 14px;
        font-size: 1.1rem;
      }}
      .category-pills {{
        overflow-x: auto;
        white-space: nowrap;
        padding-bottom: 6px;
        -webkit-overflow-scrolling: touch;
      }}
      .pill {{
        padding: 6px 12px;
        font-size: 0.8rem;
      }}
      .device-bar {{
        flex-direction: column;
        align-items: flex-start;
        gap: 10px;
      }}
      .mode-switch {{
        width: 100%;
      }}
      .switch-btn {{
        flex: 1;
        text-align: center;
      }}
      .table-container {{
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
      }}
      table {{
        min-width: 650px;
      }}
      .modal-box {{
        width: 95%;
        padding: 16px;
      }}
    }}
  </style>
</head>
<body class="distance-living">
  <div class="container">
    <header>
      <div class="title-area">
        <div class="app-icon" id="headerAppIcon"><img src="assets/app_icon.webp" alt="Pressure Cooker" width="54" height="54"></div>
        <div>
          <h1>Tefal Secure Trendy Cooking Database</h1>
          <div class="subtitle">
            <span class="badge-device">🍳 Tefal Secure Trendy 6L Stovetop</span>
            <button class="badge-sea-btn" id="altitudeBadgeBtn" onclick="openAltitudeModal()" title="View or adjust cooking elevation">
              📍 Sea Level (0% Alt. Adjust) ⚙️
            </button>
            <span>• <span id="headerTotalItems">411</span> Ingredients</span>
          </div>
        </div>
      </div>

      <div class="top-actions">
        <div class="kitchen-tools">
          <a href="https://www.google.com/search?q=timer" target="_blank" rel="noopener noreferrer" class="tool-link-btn" title="Open Google Timer in a new tab">
            ⏱️ Timer
          </a>
          <a href="https://www.google.com/search?q=calculator" target="_blank" rel="noopener noreferrer" class="tool-link-btn" title="Open Google Calculator in a new tab">
            🧮 Calculator
          </a>
        </div>

        <button class="customize-btn" id="customizeToggleBtn" onclick="toggleThemeTray()">
          🎨 Customize Theme
        </button>

        <div class="distance-toggle">
          <button class="dist-btn" data-dist="normal" onclick="setDistance('normal')">Desk (100%)</button>
          <button class="dist-btn active" data-dist="living" onclick="setDistance('living')">Living (125%)</button>
          <button class="dist-btn" data-dist="oled" onclick="setDistance('oled')">9-Foot OLED (155%)</button>
        </div>
      </div>
    </header>

    <!-- IN-PAGE GOOGLE CHROME STYLE THEME TOOL TRAY (Prominent & Accessible) -->
    <div class="theme-tool-tray" id="themeToolTray">
      <div class="tray-header">
        <div class="tray-title">
          <span>🎨</span> Customize Appearance & Color Palette
        </div>
        <button class="switch-btn" onclick="toggleThemeTray()" style="padding: 4px 10px; font-size: 0.75rem;">
          ▲ Hide Tray
        </button>
      </div>

      <div class="tray-controls">
        <!-- Display Mode Buttons -->
        <div class="mode-toggle-group">
          <button class="theme-mode-btn active" id="btnModeDark" onclick="setThemeMode('dark')">🌙 Dark</button>
          <button class="theme-mode-btn" id="btnModeOled" onclick="setThemeMode('oled')">⬛ True OLED</button>
          <button class="theme-mode-btn" id="btnModeLight" onclick="setThemeMode('light')">☀️ Light</button>
        </div>

        <!-- 8 Chrome Two-Tone Swatches -->
        <div class="swatches-bar" id="swatchesBar">
          <!-- Injected via JavaScript -->
        </div>
      </div>
    </div>

    <div class="device-bar">
      <div class="device-status">
        <div class="legend-box">
          <strong style="color: var(--text-main);">Legend:</strong>
          <span class="legend-item"><span class="legend-pill dial-low">Dial 1</span> Low (~50 kPa / Veg & Fish)</span>
          <span class="legend-item"><span class="legend-pill dial-high">Dial 2</span> High (~80-100 kPa / Meat, Beans & Grains)</span>
          <span class="legend-item"><span class="legend-pill dial-either">Indiscriminate</span> Either setting</span>
        </div>
      </div>
      <div class="mode-switch">
        <button id="viewTefalBtn" class="switch-btn active" onclick="setViewMode('tefal')">Tefal Stovetop</button>
        <button id="viewAllBtn" class="switch-btn" onclick="setViewMode('all')">Compare with Electric/IP</button>
      </div>
    </div>

    <div class="controls">
      <div class="search-box">
        <span class="search-icon">🔍</span>
        <input type="text" id="searchInput" class="search-input" placeholder="Type ingredient (e.g. Pinto Beans, Black Beans, Rice, Brisket, Potatoes)..." autofocus>
        <button id="clearBtn" class="clear-btn" onclick="clearSearch()">Clear</button>
      </div>

      <div class="category-pills" id="categoryPills">
        <!-- Injected via JavaScript -->
      </div>
    </div>

    <div class="results-meta">
      <div id="resultsCount">Loading ingredients...</div>
      <div>⭐ Star pins to <strong>My Staples</strong> • 🗨️ Click notes to open <strong>OLED Pop-out Inspector</strong></div>
    </div>

    <div class="table-container">
      <table>
        <thead>
          <tr id="tableHeaderRow">
            <th class="star-cell">⭐</th>
            <th class="col-item">Ingredient / Cut</th>
            <th class="col-time">Time</th>
            <th class="col-dial">Dial</th>
            <th id="thElectric" class="col-time" style="display: none;">Electric</th>
            <th class="col-release">Release</th>
            <th class="col-notes">Liquid Ratio & Recipe Notes</th>
          </tr>
        </thead>
        <tbody id="tableBody">
          <!-- Rendered via JS -->
        </tbody>
      </table>
      <div id="emptyState" class="empty-state" style="display: none;">
        <div class="empty-icon">⭐</div>
        <h3 id="emptyTitle">No items in My Staples</h3>
        <p id="emptyDesc">Click the star next to any ingredient to pin your weekly staples here.</p>
        <button class="btn-show-all" onclick="selectCategory('ALL')">Browse All Ingredients</button>
      </div>
    </div>

    <!-- Application Footer & Legal Attribution -->
    <footer class="app-footer">
      <div class="footer-content">
        <div class="footer-section">
          <strong>📖 Source Attribution & Culinary Reference</strong>
          Cooking timing matrices and liquid ratios adapted from the published culinary references of <a href="https://www.hippressurecooking.com/pressure-cooking-times/" target="_blank" rel="noopener noreferrer">Hip Pressure Cooking</a> by Laura Pazzaglia.
        </div>
        <div class="footer-section">
          <strong>⚖️ Independent Non-Commercial Notice</strong>
          This application is an independent, non-commercial culinary tool built for home cooks. Not affiliated with, sponsored by, or endorsed by Hip Pressure Cooking, Groupe SEB (Tefal), or Instant Brands. Cooking times and ratios are factual kitchen data. Always verify minimum liquid volumes for your cooker model.
        </div>
        <div class="footer-bottom">
          <span>✨ Ad-Free • Clean Fast Kitchen Utility</span>
          <span>📱 iPhone, iPad Safari & Desktop Ready</span>
        </div>
      </div>
    </footer>
  </div>

  <!-- Altitude Adjustment Modal -->
  <div id="altitude-modal" class="modal-backdrop" onclick="onAltitudeBackdropClick(event)" style="display: none; position: fixed; inset: 0; background: rgba(3, 7, 18, 0.85); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); z-index: 9999; align-items: center; justify-content: center; padding: 20px;">
    <div class="modal-card" style="max-width: 680px; width: 100%;" onclick="event.stopPropagation()">
      <button class="modal-close-btn" onclick="closeAltitudeModal()" title="Close (Esc)">✕</button>

      <div class="modal-header-top">
        <div class="modal-title">🏔️ Altitude Cooking Time Adjustment</div>
        <p style="color: var(--text-dim); font-size: 0.95rem; margin-top: 6px;">
          Atmospheric pressure decreases with altitude, lowering boiling temperatures. Hip Pressure Cooking guidelines recommend adding cooking time starting at 3,000 feet.
        </p>
      </div>

      <div class="altitude-options-grid" id="altitudeOptionsGrid">
        <!-- Rendered dynamically -->
      </div>

      <div style="margin-top: 20px; padding: 12px 16px; background: rgba(0,0,0,0.3); border-radius: 8px; border: 1px solid var(--border); font-size: 0.85rem; color: var(--text-dim); line-height: 1.5;">
        🏢 <strong>Pattaya Baseline:</strong> 15th floor at sea level is approximately 150 ft (45m). Zero adjustment required. Selecting an elevation above will automatically recalculate every cooking time across the database.
      </div>
    </div>
  </div>

  <!-- 9-Foot OLED Inspector Modal -->
  <div id="note-modal" onclick="onModalBackdropClick(event)">
    <div class="modal-card" onclick="event.stopPropagation()">
      <button class="modal-close-btn" onclick="closeNoteModal()" title="Close (Esc)">✕</button>

      <div class="modal-header-top">
        <div class="modal-title" id="modalItemTitle">Ingredient</div>
        <div class="modal-params-bar" id="modalParamsBar">
          <!-- Badges injected dynamically -->
        </div>
      </div>

      <div class="modal-db-notes" id="modalDbNotes">
        <!-- Database guidance -->
      </div>

      <div class="modal-editor-section">
        <div class="modal-editor-label">
          <span>📝 My Custom Recipe & Notes</span>
          <span style="font-size: 0.8rem; color: var(--text-dim); text-transform: none; font-weight: 500;">Tip: Press <strong>Cmd + Enter</strong> to save</span>
        </div>
        <textarea id="modalTextarea" class="modal-textarea" placeholder="Type your custom liquid ratios, soaking times, seasoning, or stovetop cooking tweaks..."></textarea>
      </div>

      <div class="modal-actions">
        <button id="modalDeleteBtn" class="btn-delete-note" onclick="deleteCurrentNote()">Delete Custom Note</button>
        <button class="btn-save-note" onclick="saveCurrentNote()">💾 Save Notes</button>
      </div>
    </div>
  </div>

  <script>
    const ITEMS = {json_str};

    let currentCategory = "ALL";
    let currentQuery = "";
    let viewMode = "tefal";
    let favorites = new Set();
    let userNotes = {{}};
    let currentModalItem = null;

    // ============================================================
    // THEME ENGINE (Google Chrome Style)
    // ============================================================
    const PALETTES = [
      {{
        id: "tefal",
        name: "Tefal Red",
        accent: "#f43f5e",
        secondary: "#fda4af",
        dark:  {{ bgDeep: "#140508", bgCard: "#22090e", bgHover: "#2f0e15", border: "#4e1723", text: "#fff1f2", dim: "#fda4af" }},
        oled:  {{ bgDeep: "#000000", bgCard: "#19060a", bgHover: "#260a10", border: "#44111d", text: "#ffffff", dim: "#fda4af" }},
        light: {{ bgDeep: "#fff1f2", bgCard: "#ffffff", bgHover: "#ffe4e6", border: "#fecdd3", text: "#881337", dim: "#9f1239" }}
      }},
      {{
        id: "cobalt",
        name: "Cobalt Blue",
        accent: "#3b82f6",
        secondary: "#93c5fd",
        dark:  {{ bgDeep: "#060e1d", bgCard: "#0c1a33", bgHover: "#122444", border: "#1d396d", text: "#eff6ff", dim: "#93c5fd" }},
        oled:  {{ bgDeep: "#000000", bgCard: "#081224", bgHover: "#0f1f3d", border: "#193361", text: "#ffffff", dim: "#93c5fd" }},
        light: {{ bgDeep: "#eff6ff", bgCard: "#ffffff", bgHover: "#dbeafe", border: "#bfdbfe", text: "#1e3a8a", dim: "#2563eb" }}
      }},
      {{
        id: "emerald",
        name: "Emerald Green",
        accent: "#10b981",
        secondary: "#6ee7b7",
        dark:  {{ bgDeep: "#04140b", bgCard: "#092415", bgHover: "#0f331e", border: "#174d2f", text: "#f0fdf4", dim: "#86efac" }},
        oled:  {{ bgDeep: "#000000", bgCard: "#06190e", bgHover: "#0d2b19", border: "#144228", text: "#ffffff", dim: "#86efac" }},
        light: {{ bgDeep: "#f0fdf4", bgCard: "#ffffff", bgHover: "#dcfce7", border: "#bbf7d0", text: "#14532d", dim: "#16a34a" }}
      }},
      {{
        id: "amber",
        name: "Warm Amber",
        accent: "#f59e0b",
        secondary: "#fcd34d",
        dark:  {{ bgDeep: "#140e04", bgCard: "#241808", bgHover: "#33230c", border: "#523a15", text: "#fffbeb", dim: "#fcd34d" }},
        oled:  {{ bgDeep: "#000000", bgCard: "#191004", bgHover: "#261a08", border: "#453010", text: "#ffffff", dim: "#fcd34d" }},
        light: {{ bgDeep: "#fffbeb", bgCard: "#ffffff", bgHover: "#fef3c7", border: "#fde68a", text: "#78350f", dim: "#d97706" }}
      }},
      {{
        id: "amethyst",
        name: "Amethyst Purple",
        accent: "#a855f7",
        secondary: "#d8b4fe",
        dark:  {{ bgDeep: "#0f061b", bgCard: "#1b0c2e", bgHover: "#271241", border: "#431e71", text: "#faf5ff", dim: "#d8b4fe" }},
        oled:  {{ bgDeep: "#000000", bgCard: "#130722", bgHover: "#200d38", border: "#37185c", text: "#ffffff", dim: "#d8b4fe" }},
        light: {{ bgDeep: "#faf5ff", bgCard: "#ffffff", bgHover: "#f3e8ff", border: "#e9d5ff", text: "#581c87", dim: "#9333ea" }}
      }},
      {{
        id: "sunset",
        name: "Sunset Orange",
        accent: "#f97316",
        secondary: "#fdba74",
        dark:  {{ bgDeep: "#150803", bgCard: "#251007", bgHover: "#36170b", border: "#592613", text: "#fff7ed", dim: "#fdba74" }},
        oled:  {{ bgDeep: "#000000", bgCard: "#1a0904", bgHover: "#291007", border: "#481e0e", text: "#ffffff", dim: "#fdba74" }},
        light: {{ bgDeep: "#fff7ed", bgCard: "#ffffff", bgHover: "#ffedd5", border: "#fed7aa", text: "#7c2d12", dim: "#ea580c" }}
      }},
      {{
        id: "cyan",
        name: "Electric Cyan",
        accent: "#06b6d4",
        secondary: "#67e8f9",
        dark:  {{ bgDeep: "#041116", bgCard: "#091e26", bgHover: "#0e2a36", border: "#174758", text: "#ecfeff", dim: "#67e8f9" }},
        oled:  {{ bgDeep: "#000000", bgCard: "#06151c", bgHover: "#0b232e", border: "#123c4a", text: "#ffffff", dim: "#67e8f9" }},
        light: {{ bgDeep: "#ecfeff", bgCard: "#ffffff", bgHover: "#cffafe", border: "#a5f3fc", text: "#164e63", dim: "#0891b2" }}
      }},
      {{
        id: "slate",
        name: "Graphite Slate",
        accent: "#94a3b8",
        secondary: "#cbd5e1",
        dark:  {{ bgDeep: "#0b0f14", bgCard: "#141b23", bgHover: "#1e2632", border: "#2e3a4a", text: "#f8fafc", dim: "#94a3b8" }},
        oled:  {{ bgDeep: "#000000", bgCard: "#0e1217", bgHover: "#171d25", border: "#242b36", text: "#ffffff", dim: "#94a3b8" }},
        light: {{ bgDeep: "#f8fafc", bgCard: "#ffffff", bgHover: "#f1f5f9", border: "#cbd5e1", text: "#0f172a", dim: "#475569" }}
      }}
    ];

    let currentThemeMode = "dark";
    let currentPaletteId = "tefal";
    let themeTrayVisible = true;

    // Load saved settings
    try {{
      const savedTheme = localStorage.getItem("pc_theme_settings");
      if (savedTheme) {{
        const parsed = JSON.parse(savedTheme);
        currentThemeMode = parsed.mode || "dark";
        currentPaletteId = parsed.palette || "tefal";
        if (parsed.trayVisible !== undefined) {{
          themeTrayVisible = parsed.trayVisible;
        }}
      }}
    }} catch(e) {{}}

    function applyTheme() {{
      const root = document.documentElement;
      const pal = PALETTES.find(p => p.id === currentPaletteId) || PALETTES[0];
      const modeKey = (currentThemeMode === "oled" || currentThemeMode === "light") ? currentThemeMode : "dark";
      const cfg = pal[modeKey];

      // Dynamically apply background, card, hover, border, and text colors matching Chrome theme
      root.style.setProperty("--bg-deep", cfg.bgDeep);
      root.style.setProperty("--bg-card", cfg.bgCard);
      root.style.setProperty("--bg-card-hover", cfg.bgHover);
      root.style.setProperty("--border", cfg.border);
      root.style.setProperty("--text-main", cfg.text);
      root.style.setProperty("--text-dim", cfg.dim);
      root.style.setProperty("--accent-theme", pal.accent);
      root.style.setProperty("--accent-theme-secondary", pal.secondary);

      const btnDark = document.getElementById("btnModeDark");
      const btnOled = document.getElementById("btnModeOled");
      const btnLight = document.getElementById("btnModeLight");
      if (btnDark) btnDark.classList.toggle("active", currentThemeMode === "dark");
      if (btnOled) btnOled.classList.toggle("active", currentThemeMode === "oled");
      if (btnLight) btnLight.classList.toggle("active", currentThemeMode === "light");

      // Re-render swatches so their two-tone split preview reflects current mode background
      buildSwatchesBar();

      const tray = document.getElementById("themeToolTray");
      if (tray) {{
        tray.style.display = themeTrayVisible ? "flex" : "none";
      }}

      try {{
        localStorage.setItem("pc_theme_settings", JSON.stringify({{
          mode: currentThemeMode,
          palette: currentPaletteId,
          trayVisible: themeTrayVisible
        }}));
      }} catch(e) {{}}
    }}

    function setThemeMode(mode) {{
      currentThemeMode = mode;
      applyTheme();
    }}

    function setPalette(palId) {{
      currentPaletteId = palId;
      applyTheme();
    }}

    function toggleThemeTray() {{
      themeTrayVisible = !themeTrayVisible;
      const tray = document.getElementById("themeToolTray");
      if (tray) {{
        tray.style.display = themeTrayVisible ? "flex" : "none";
      }}
      try {{
        const saved = JSON.parse(localStorage.getItem("pc_theme_settings") || "{{}}");
        saved.trayVisible = themeTrayVisible;
        localStorage.setItem("pc_theme_settings", JSON.stringify(saved));
      }} catch(e) {{}}
    }}

    function buildSwatchesBar() {{
      const bar = document.getElementById("swatchesBar");
      if (!bar) return;
      const modeKey = (currentThemeMode === "oled" || currentThemeMode === "light") ? currentThemeMode : "dark";
      bar.innerHTML = PALETTES.map(p => {{
        const bgPreview = p[modeKey].bgCard;
        const isActive = p.id === currentPaletteId;
        return `
          <div class="swatch-item" onclick="setPalette('${{p.id}}')" title="${{p.name}}">
            <div class="swatch-circle ${{isActive ? 'active' : ''}}" data-id="${{p.id}}" style="background: linear-gradient(135deg, ${{p.accent}} 50%, ${{bgPreview}} 50%);"></div>
            <span class="swatch-label">${{p.name}}</span>
          </div>
        `;
      }}).join("");
    }}

    // ============================================================
    // DATA & APP LOGIC
    // ============================================================

    // Load favorites from localStorage
    try {{
      const saved = localStorage.getItem("pc_favorites");
      if (saved) {{
        JSON.parse(saved).forEach(id => favorites.add(id));
      }}
    }} catch(e) {{
      console.warn("localStorage unavailable for favorites:", e);
    }}

    // Load user custom notes from localStorage
    try {{
      const savedNotes = localStorage.getItem("pc_user_notes");
      if (savedNotes) {{
        userNotes = JSON.parse(savedNotes);
      }}
    }} catch(e) {{
      console.warn("localStorage unavailable for notes:", e);
    }}

    // Attempt sync with server if running
    fetch("http://127.0.0.1:8997/api/notes")
      .then(r => r.json())
      .then(serverNotes => {{
        if (serverNotes && Object.keys(serverNotes).length > 0) {{
          userNotes = Object.assign({{}}, serverNotes, userNotes);
          saveNotesLocal();
          render();
        }}
      }})
      .catch(() => {{ /* Offline file mode */ }});

    function saveNotesLocal() {{
      try {{
        localStorage.setItem("pc_user_notes", JSON.stringify(userNotes));
      }} catch(e) {{}}
    }}

    function openNoteModalById(itemId) {{
      const item = ITEMS.find(it => `${{it.category}}_${{it.item}}_${{it.subtype}}` === itemId);
      if (!item) {{
        console.error("Item not found for id:", itemId);
        return;
      }}

      currentModalItem = item;

      document.getElementById("modalItemTitle").innerHTML = `${{escapeHtml(item.item)}} ${{item.subtype ? '<span style=\"color: var(--accent-amber); font-size: 1.2rem;\">(' + escapeHtml(item.subtype) + ')</span>' : ''}}`;

      let stovetopDisplay = item.cooker_stovetop_min || "-";
      if (stovetopDisplay !== "-" && !stovetopDisplay.includes("m") && !stovetopDisplay.includes("Pint")) {{
        stovetopDisplay += " min";
      }}

      const tefalDial = getTefalDialBadge(item.pressure_level);

      const relLower = (item.release_method || "").toLowerCase();
      let relBadge = "";
      if (relLower.includes("natural")) {{
        relBadge = `<span class="param-badge badge-natural">${{escapeHtml(item.release_method)}}</span>`;
      }} else if (relLower.includes("normal") || relLower.includes("quick")) {{
        relBadge = `<span class="param-badge badge-quick">${{escapeHtml(item.release_method)}}</span>`;
      }} else if (item.release_method) {{
        relBadge = `<span class="param-badge badge-natural">${{escapeHtml(item.release_method)}}</span>`;
      }}

      const activeAlt = getActiveAltitude();
      let altModalBadge = "";
      if (activeAlt.pct > 0) {{
        altModalBadge = `<span class="param-badge badge-quick">🏔️ +${{activeAlt.pct}}% Altitude (${{activeAlt.feet.toLocaleString()}} ft)</span>`;
      }}

      document.getElementById("modalParamsBar").innerHTML = `
        <span class="param-badge param-time">⏱️ ${{stovetopDisplay}} Stovetop</span>
        ${{tefalDial}}
        ${{relBadge || ''}}
        ${{altModalBadge}}
      `;

      let dbNotesHtml = "";
      if (item.liquid_ratio) dbNotesHtml += `<div>💧 <strong>Standard Liquid Ratio:</strong> ${{escapeHtml(item.liquid_ratio)}}</div>`;
      if (item.frozen_note) dbNotesHtml += `<div>❄️ <strong>Frozen Instructions:</strong> ${{escapeHtml(item.frozen_note)}}</div>`;
      if (item.notes) dbNotesHtml += `<div>📋 <strong>Database Guidance:</strong> ${{escapeHtml(item.notes)}}</div>`;
      if (!dbNotesHtml) dbNotesHtml = `<div style="color: #94a3b8;">Standard pressure cooking instructions apply.</div>`;

      document.getElementById("modalDbNotes").innerHTML = dbNotesHtml;

      const textarea = document.getElementById("modalTextarea");
      textarea.value = userNotes[itemId] || "";

      document.getElementById("modalDeleteBtn").style.display = userNotes[itemId] ? "block" : "none";

      const modal = document.getElementById("note-modal");
      modal.style.display = "flex";
      setTimeout(() => textarea.focus(), 60);
    }}

    function closeNoteModal() {{
      const modal = document.getElementById("note-modal");
      if (modal) modal.style.display = "none";
      currentModalItem = null;
    }}

    function onModalBackdropClick(event) {{
      if (event.target.id === "note-modal") {{
        closeNoteModal();
      }}
    }}

    function saveCurrentNote() {{
      if (!currentModalItem) return;
      const itemId = `${{currentModalItem.category}}_${{currentModalItem.item}}_${{currentModalItem.subtype}}`;
      const text = document.getElementById("modalTextarea").value.trim();

      if (text) {{
        userNotes[itemId] = text;
      }} else {{
        delete userNotes[itemId];
      }}

      saveNotesLocal();

      // Sync to SQLite if online
      fetch("http://127.0.0.1:8997/api/notes", {{
        method: "POST",
        headers: {{ "Content-Type": "application/json" }},
        body: JSON.stringify({{ item_id: itemId, note: text }})
      }}).catch(() => {{}});

      closeNoteModal();
      render();
    }}

    function deleteCurrentNote() {{
      if (!currentModalItem) return;
      if (!confirm("Delete your custom note for this recipe?")) return;
      const itemId = `${{currentModalItem.category}}_${{currentModalItem.item}}_${{currentModalItem.subtype}}`;
      delete userNotes[itemId];
      saveNotesLocal();

      fetch("http://127.0.0.1:8997/api/notes", {{
        method: "POST",
        headers: {{ "Content-Type": "application/json" }},
        body: JSON.stringify({{ item_id: itemId, note: "" }})
      }}).catch(() => {{}});

      closeNoteModal();
      render();
    }}

    // Keyboard navigation
    window.addEventListener("keydown", (e) => {{
      const modal = document.getElementById("note-modal");
      const altModal = document.getElementById("altitude-modal");
      if (e.key === "Escape") {{
        if (altModal && altModal.style.display === "flex") closeAltitudeModal();
        if (modal && modal.style.display === "flex") closeNoteModal();
      }} else if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) {{
        if (modal && modal.style.display === "flex") saveCurrentNote();
      }}
    }});

    function escapeHtml(str) {{
      if (!str) return "";
      return String(str).replace(/&/g, "&amp;")
                .replace(/</g, "&lt;")
                .replace(/>/g, "&gt;")
                .replace(/"/g, "&quot;")
                .replace(/'/g, "&#039;");
    }}

    function saveFavorites() {{
      try {{
        localStorage.setItem("pc_favorites", JSON.stringify(Array.from(favorites)));
      }} catch(e) {{}}
    }}

    function toggleFavorite(id, event) {{
      event.stopPropagation();
      if (favorites.has(id)) {{
        favorites.delete(id);
      }} else {{
        favorites.add(id);
      }}
      saveFavorites();
      render();
    }}

    function setViewMode(mode) {{
      viewMode = mode;
      document.getElementById("viewTefalBtn").classList.toggle("active", mode === "tefal");
      document.getElementById("viewAllBtn").classList.toggle("active", mode === "all");
      document.getElementById("thElectric").style.display = (mode === "all") ? "" : "none";
      render();
    }}

    function setDistance(mode) {{
      document.documentElement.classList.remove("distance-normal", "distance-living", "distance-oled");
      document.documentElement.classList.add(`distance-${{mode}}`);
      document.body.className = `distance-${{mode}}`;
      document.querySelectorAll('.dist-btn').forEach(btn => {{
        btn.classList.toggle('active', btn.dataset.dist === mode);
      }});
      try {{ localStorage.setItem("pc_distance", mode); }} catch(e) {{}}
    }}

    // Restore saved distance
    try {{
      const savedDist = localStorage.getItem("pc_distance");
      if (savedDist) {{ setDistance(savedDist); }}
    }} catch(e) {{}}

    function clearSearch() {{
      const input = document.getElementById("searchInput");
      input.value = "";
      currentQuery = "";
      document.getElementById("clearBtn").style.display = "none";
      render();
      input.focus();
    }}

    function selectCategory(cat) {{
      currentCategory = cat;
      render();
    }}

    const ALTITUDES = [
      {{ feet: 0, label: "Sea Level / 15th Fl", pct: 0, desc: "Pattaya baseline (0-2,999 ft)" }},
      {{ feet: 3000, label: "3,000 feet", pct: 5, desc: "+5% cooking time" }},
      {{ feet: 4000, label: "4,000 feet", pct: 10, desc: "+10% cooking time" }},
      {{ feet: 5000, label: "5,000 feet", pct: 15, desc: "+15% cooking time" }},
      {{ feet: 6000, label: "6,000 feet", pct: 20, desc: "+20% cooking time" }},
      {{ feet: 7000, label: "7,000 feet", pct: 25, desc: "+25% cooking time" }},
      {{ feet: 8000, label: "8,000 feet", pct: 30, desc: "+30% cooking time" }},
      {{ feet: 9000, label: "9,000 feet", pct: 35, desc: "+35% cooking time" }},
      {{ feet: 10000, label: "10,000 feet", pct: 40, desc: "+40% cooking time" }}
    ];

    let currentAltitudeFeet = 0;
    try {{
      const savedAlt = localStorage.getItem("pc_altitude_feet");
      if (savedAlt !== null) {{
        currentAltitudeFeet = parseInt(savedAlt, 10) || 0;
      }}
    }} catch (e) {{}}

    function getActiveAltitude() {{
      return ALTITUDES.find(a => a.feet === currentAltitudeFeet) || ALTITUDES[0];
    }}

    function openAltitudeModal() {{
      buildAltitudeGrid();
      const modal = document.getElementById("altitude-modal");
      if (modal) modal.style.display = "flex";
    }}

    function closeAltitudeModal() {{
      const modal = document.getElementById("altitude-modal");
      if (modal) modal.style.display = "none";
    }}

    function onAltitudeBackdropClick(event) {{
      if (event.target.id === "altitude-modal") {{
        closeAltitudeModal();
      }}
    }}

    function setAltitude(feet) {{
      currentAltitudeFeet = feet;
      try {{
        localStorage.setItem("pc_altitude_feet", feet);
      }} catch (e) {{}}
      updateAltitudeBadge();
      closeAltitudeModal();
      render();
    }}

    function updateAltitudeBadge() {{
      const alt = getActiveAltitude();
      const btn = document.getElementById("altitudeBadgeBtn");
      if (!btn) return;
      if (alt.feet === 0) {{
        btn.innerHTML = `📍 Sea Level (0% Alt. Adjust) ⚙️`;
        btn.className = "badge-sea-btn";
      }} else {{
        btn.innerHTML = `🏔️ ${{alt.feet.toLocaleString()}} ft (+${{alt.pct}}% Alt.) ⚙️`;
        btn.className = "badge-sea-btn active-alt";
      }}
    }}

    function buildAltitudeGrid() {{
      const grid = document.getElementById("altitudeOptionsGrid");
      if (!grid) return;
      grid.innerHTML = ALTITUDES.map(a => `
        <div class="alt-card ${{a.feet === currentAltitudeFeet ? 'active' : ''}}" onclick="setAltitude(${{a.feet}})">
          <div class="alt-card-feet">${{a.label}}</div>
          <div class="alt-card-pct">${{a.pct === 0 ? '0% Adjustment' : '+' + a.pct + '% Cook Time'}}</div>
          <div class="alt-card-desc">${{a.desc}}</div>
        </div>
      `).join("");
    }}

    function formatCookTimeWithAltitude(rawMinStr, altPct) {{
      if (!rawMinStr || rawMinStr === "-" || rawMinStr.includes("Pint")) {{
        return rawMinStr || "-";
      }}
      let baseStr = rawMinStr.replace(/min/gi, "").trim();
      if (!altPct || altPct === 0) {{
        return baseStr + " min";
      }}
      if (baseStr.includes("-")) {{
        const parts = baseStr.split("-").map(p => parseFloat(p.trim()));
        if (parts.length === 2 && !isNaN(parts[0]) && !isNaN(parts[1])) {{
          const adj1 = Math.round(parts[0] * (1 + altPct / 100));
          const adj2 = Math.round(parts[1] * (1 + altPct / 100));
          return `${{adj1}}-${{adj2}} min <span style="font-size:0.75rem; color:var(--accent-theme); font-weight:600;">(+${{altPct}}%)</span>`;
        }}
      }}
      const num = parseFloat(baseStr);
      if (!isNaN(num)) {{
        let adj = num * (1 + altPct / 100);
        adj = adj % 1 === 0 ? adj : Math.round(adj * 10) / 10;
        return `${{adj}} min <span style="font-size:0.75rem; color:var(--accent-theme); font-weight:600;">(+${{altPct}}%)</span>`;
      }}
      return baseStr + " min";
    }}

    function buildCategoryPills() {{
      const foodItems = ITEMS.filter(it => it.category !== "Altitude Adjustments");
      const counts = {{ "ALL": foodItems.length }};
      foodItems.forEach(it => {{
        counts[it.category] = (counts[it.category] || 0) + 1;
      }});
      const totalSpan = document.getElementById("headerTotalItems");
      if (totalSpan) totalSpan.textContent = foodItems.length;

      const container = document.getElementById("categoryPills");
      container.replaceChildren();

      // Staples pill
      const staplesBtn = document.createElement("button");
      staplesBtn.className = `pill staples ${{currentCategory === "STAPLES" ? "active" : ""}}`;
      staplesBtn.innerHTML = `⭐ My Staples <span class="pill-count">${{favorites.size}}</span>`;
      staplesBtn.onclick = () => selectCategory("STAPLES");
      container.appendChild(staplesBtn);

      // All pill
      const allBtn = document.createElement("button");
      allBtn.className = `pill ${{currentCategory === "ALL" ? "active" : ""}}`;
      allBtn.innerHTML = `All Items <span class="pill-count">${{counts["ALL"]}}</span>`;
      allBtn.onclick = () => selectCategory("ALL");
      container.appendChild(allBtn);

      const order = [
        "Beans & Legumes",
        "Meat & Poultry",
        "Vegetables",
        "Rice",
        "Grains & Oats",
        "Fish & Seafood",
        "Fruit",
        "Eggs",
        "Pressure Canning"
      ];

      order.forEach(cat => {{
        if (!counts[cat]) return;
        const btn = document.createElement("button");
        btn.className = `pill ${{currentCategory === cat ? "active" : ""}}`;
        btn.innerHTML = `${{cat}} <span class="pill-count">${{counts[cat]}}</span>`;
        btn.onclick = () => selectCategory(cat);
        container.appendChild(btn);
      }});
    }}

    function getTefalDialBadge(pressureLevel) {{
      const p = (pressureLevel || "").toLowerCase();
      if (p.includes("low") && !p.includes("high")) {{
        return `<span class="tefal-dial-badge dial-low">Dial 1</span>`;
      }} else if (p.includes("high") && p.includes("low")) {{
        return `<span class="tefal-dial-badge dial-either">Indiscriminate</span>`;
      }} else if (p.includes("high")) {{
        return `<span class="tefal-dial-badge dial-high">Dial 2</span>`;
      }}
      return `<span class="tefal-dial-badge dial-high">Dial 2</span>`;
    }}

    function stemWord(w) {{
      if (!w || w.length <= 2) return w;
      if (w.endsWith("ies") && w.length > 4) return w.slice(0, -3) + "y";
      if (w.endsWith("es") && w.length > 3) return w.slice(0, -2);
      if (w.endsWith("s") && !w.endsWith("ss") && w.length > 2) return w.slice(0, -1);
      return w;
    }}

    function calculateSearchScore(item, q, isFav, customNote) {{
      if (!q) return isFav ? 100 : 0;

      const rawTokens = q.split(/\s+/).filter(Boolean);
      const stemmedTokens = rawTokens.map(stemWord);

      const itemName = (item.item || "").toLowerCase();
      const itemWords = itemName.replace(/[\-–—,\./\(\)]+/g, " ").split(/\s+/).filter(Boolean);
      const stemmedItemWords = itemWords.map(stemWord);

      const subtype = (item.subtype || "").toLowerCase();
      const category = (item.category || "").toLowerCase();
      const notes = (item.notes || "").toLowerCase();
      const liquid = (item.liquid_ratio || "").toLowerCase();
      const userNote = (customNote || "").toLowerCase();

      const corpus = `${{itemName}} ${{subtype}} ${{category}} ${{notes}} ${{liquid}} ${{userNote}}`;

      for (let i = 0; i < rawTokens.length; i++) {{
        const rt = rawTokens[i];
        const st = stemmedTokens[i];

        const tokenMatch = corpus.includes(rt) ||
                           corpus.includes(st) ||
                           itemWords.some(w => w.startsWith(rt) || w.startsWith(st)) ||
                           stemmedItemWords.some(w => w.startsWith(rt) || w.startsWith(st));

        if (!tokenMatch) return -1;
      }}

      let score = 0;

      // 1. Full item name exact match
      if (itemName === q || itemName === stemmedTokens.join(" ")) {{
        score += 3000;
      }}

      // 2. Item name starts with query or first token (e.g. "oa" on "Oat Groat")
      if (itemName.startsWith(q) || itemName.startsWith(rawTokens[0]) || itemName.startsWith(stemmedTokens[0])) {{
        score += 1800;
      }}

      // 3. Word in item name starts with token
      for (let i = 0; i < rawTokens.length; i++) {{
        const rt = rawTokens[i];
        const st = stemmedTokens[i];
        if (itemWords.some(w => w.startsWith(rt) || w.startsWith(st))) {{
          score += 900;
        }}
        if (itemName.includes(rt) || itemName.includes(st)) {{
          score += 400;
        }}
      }}

      // 4. Subtype match
      if (subtype && rawTokens.some(rt => subtype.includes(rt))) {{
        score += 200;
      }}

      // 5. Starred favorite bonus
      if (isFav) {{
        score += 250;
      }}

      return score;
    }}

    function render() {{
      buildCategoryPills();

      const tbody = document.getElementById("tableBody");
      const empty = document.getElementById("emptyState");
      const countLabel = document.getElementById("resultsCount");
      const q = currentQuery.toLowerCase().trim();

      const activeAlt = getActiveAltitude();
      updateAltitudeBadge();

      const scoredItems = [];

      for (let i = 0; i < ITEMS.length; i++) {{
        const item = ITEMS[i];
        if (item.category === "Altitude Adjustments") continue;

        const itemId = `${{item.category}}_${{item.item}}_${{item.subtype}}`;
        const isFav = favorites.has(itemId);
        const customNote = userNotes[itemId] || "";

        // Category filter:
        if (!q) {{
          if (currentCategory === "STAPLES" && !isFav) continue;
          if (currentCategory !== "ALL" && currentCategory !== "STAPLES" && item.category !== currentCategory) continue;
        }} else {{
          // If searching, search ALL items when currently on STAPLES so user never hits a blank wall
          if (currentCategory === "STAPLES") {{
            // Search all items
          }} else if (currentCategory !== "ALL" && item.category !== currentCategory) {{
            continue;
          }}
        }}

        const score = calculateSearchScore(item, q, isFav, customNote);
        if (score >= 0) {{
          scoredItems.push({{ item, score, itemId, isFav, customNote }});
        }}
      }}

      // Sort by relevance score descending, then alphabetical
      scoredItems.sort((a, b) => {{
        if (b.score !== a.score) {{
          return b.score - a.score;
        }}
        return a.item.item.localeCompare(b.item.item);
      }});

      const filtered = scoredItems.map(si => si.item);

      if (q) {{
        countLabel.textContent = `Found ${{filtered.length}} ingredient${{filtered.length === 1 ? '' : 's'}} matching "${{currentQuery}}"`;
      }} else if (currentCategory === "STAPLES") {{
        countLabel.textContent = `Showing ${{filtered.length}} weekly staples (click any ingredient's star to add/remove)`;
      }} else {{
        const foodTotal = ITEMS.filter(it => it.category !== "Altitude Adjustments").length;
        countLabel.textContent = `Showing ${{filtered.length}} of ${{foodTotal}} ingredients`;
      }}

      if (filtered.length === 0) {{
        tbody.replaceChildren();
        empty.style.display = "block";
        if (currentCategory === "STAPLES" && !q) {{
          document.getElementById("emptyTitle").textContent = "No items in My Staples";
          document.getElementById("emptyDesc").textContent = "Click the star next to any ingredient to pin your weekly staples here.";
        }} else {{
          document.getElementById("emptyTitle").textContent = "No ingredients found";
          document.getElementById("emptyDesc").textContent = `No ingredients matched "${{currentQuery}}". Try a shorter prefix or different spelling.`;
        }}
        return;
      }}

      empty.style.display = "none";

      tbody.innerHTML = filtered.map((item) => {{
        const itemId = `${{item.category}}_${{item.item}}_${{item.subtype}}`;
        const isFav = favorites.has(itemId);
        const customNote = userNotes[itemId];

        const relLower = (item.release_method || "").toLowerCase();
        let relBadge = "";
        if (relLower.includes("natural")) {{
          relBadge = `<span class="badge badge-natural">${{item.release_method}}</span>`;
        }} else if (relLower.includes("normal") || relLower.includes("quick")) {{
          relBadge = `<span class="badge badge-quick">${{item.release_method}}</span>`;
        }} else if (item.release_method) {{
          relBadge = `<span class="badge badge-natural">${{item.release_method}}</span>`;
        }}

        const tefalDial = getTefalDialBadge(item.pressure_level);

        // Stovetop & Electric time formatting with altitude calculation
        let stovetopDisplay = formatCookTimeWithAltitude(item.cooker_stovetop_min, activeAlt.pct);
        let electricDisplay = formatCookTimeWithAltitude(item.cooker_electric_min, activeAlt.pct);

        // Standard Database Notes
        let notesHtml = "";
        if (item.liquid_ratio) notesHtml += `<div>💧 <strong>Liquid:</strong> ${{escapeHtml(item.liquid_ratio)}}</div>`;
        if (item.frozen_note) notesHtml += `<div>❄️ <strong>Frozen:</strong> ${{escapeHtml(item.frozen_note)}}</div>`;
        if (item.notes) notesHtml += `<div style="margin-top: 2px;">${{escapeHtml(item.notes)}}</div>`;

        // User Custom Notes Box
        let userNotesHtml = "";
        if (customNote) {{
          userNotesHtml = `
            <div class="user-note-card">
              <div class="user-note-header">
                <span>📝 <strong>My Notes</strong></span>
                <span style="font-size: 0.72rem; color: var(--accent-amber);">Click to expand 🔎</span>
              </div>
              <div class="user-note-text">${{escapeHtml(customNote)}}</div>
            </div>
          `;
        }} else {{
          userNotesHtml = `
            <div class="note-action-pill">
              ✏️ + Add Note / Pop-out 🔎
            </div>
          `;
        }}

        return `
          <tr>
            <td class="star-cell ${{isFav ? 'active' : ''}}" onclick="toggleFavorite('${{escapeHtml(itemId)}}', event)">
              ${{isFav ? '★' : '☆'}}
            </td>
            <td class="col-item">
              <div class="item-name">${{escapeHtml(item.item)}}</div>
              ${{item.subtype ? `<div class="item-subtype">${{escapeHtml(item.subtype)}}</div>` : ''}}
              ${{(currentCategory === "ALL" || q) ? `<div class="category-badge-pill">${{escapeHtml(item.category)}}</div>` : ''}}
            </td>
            <td class="col-time">
              <div class="time-tefal">${{stovetopDisplay}}</div>
            </td>
            <td class="col-dial">${{tefalDial}}</td>
            <td class="col-time" style="display: ${{viewMode === 'all' ? '' : 'none'}};">
              <div class="time-electric">${{electricDisplay}}</div>
            </td>
            <td class="col-release">${{relBadge || '-'}}</td>
            <td class="notes-cell col-notes" data-item-id="${{escapeHtml(itemId)}}">
              ${{notesHtml || '<span style="color:#64748b;">Standard instructions</span>'}}
              ${{userNotesHtml}}
            </td>
          </tr>
        `;
      }}).join("");
    }}

    // Attach Event Delegation for notes cell click
    document.getElementById("tableBody").addEventListener("click", (e) => {{
      if (e.target.closest(".star-cell")) return;

      const notesCell = e.target.closest(".notes-cell");
      if (notesCell) {{
        const itemId = notesCell.getAttribute("data-item-id");
        if (itemId) {{
          openNoteModalById(itemId);
        }}
      }}
    }});

    // Search input listener
    document.getElementById("searchInput").addEventListener("input", (e) => {{
      currentQuery = e.target.value;
      document.getElementById("clearBtn").style.display = currentQuery ? "block" : "none";
      render();
    }});

    // Build the 8 Chrome-style swatches
    buildSwatchesBar();

    // Apply saved theme on boot
    applyTheme();

    // Initial render - defaults to STAPLES
    render();
  </script>
</body>
</html>
"""

    with open(HTML_OUT, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"✅ Restored 9-Foot OLED TV standing view HTML: {HTML_OUT}")

if __name__ == "__main__":
    main()
