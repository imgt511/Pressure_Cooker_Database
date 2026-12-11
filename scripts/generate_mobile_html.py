#!/usr/bin/env python3
"""
Generate the Sister's iPad & Mobile Web App.
Fully decoupled from the local 65-inch TV application.
Optimized for iOS/iPad Safari, touch navigation, and GitHub Pages deployment.
"""

import json
import os
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
JSON_PATH = os.path.join(PROJECT_DIR, "cooking_times.json")
MOBILE_WEB_DIR = os.path.join(PROJECT_DIR, "mobile_web")
MOBILE_OUT = os.path.join(MOBILE_WEB_DIR, "index.html")
ROOT_INDEX_OUT = os.path.join(PROJECT_DIR, "index.html")

def main():
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    json_str = json.dumps(data, ensure_ascii=False)

    html_content = f"""<!DOCTYPE html>
<html lang="en" data-theme-mode="autumn">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <meta name="apple-mobile-web-app-title" content="Pressure Cook">
  <meta name="theme-color" id="metaThemeColor" content="#d9cdb8">
  <title>🔥 Pressure Cooking Times & Ratios</title>
  <link rel="apple-touch-icon" href="icon_master.png">
  <link rel="manifest" href="manifest.json">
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
      --autumn-card-alpha: 0.84;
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
      padding: 16px;
      min-height: 100vh;
      transition: background 0.2s ease, color 0.2s ease;
      -webkit-font-smoothing: antialiased;
    }}

    .container {{
      max-width: 1400px;
      margin: 0 auto;
      position: relative;
      z-index: 2;
    }}

    /* Autumn Garden Fixed Backdrop & Subtle Motion Layer */
    .autumn-backdrop {{
      position: fixed;
      inset: 0;
      z-index: 0;
      pointer-events: none;
      overflow: hidden;
      display: none;
    }}
    html[data-theme-mode="autumn"] .autumn-backdrop {{
      display: block;
    }}
    .autumn-bg-img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center bottom;
      display: block;
    }}
    .autumn-veil {{
      position: absolute;
      inset: 0;
      background: linear-gradient(
        180deg,
        rgba(250, 244, 230, 0.22) 0%,
        rgba(246, 238, 220, 0.34) 45%,
        rgba(242, 232, 210, 0.42) 100%
      );
    }}
    .autumn-motion-canvas {{
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 1;
      pointer-events: none;
      display: none;
    }}
    html[data-theme-mode="autumn"] .autumn-motion-canvas.motion-on {{
      display: block;
    }}
    @media (prefers-reduced-motion: reduce) {{
      .autumn-motion-canvas {{
        display: none !important;
      }}
    }}

    /* Autumn Garden Warm Frosted Parchment Surfaces & WCAG AA Contrast */
    html[data-theme-mode="autumn"] h1,
    html[data-theme-mode="autumn"] .modal-title,
    html[data-theme-mode="autumn"] .tray-title {{
      font-family: Georgia, "Iowan Old Style", "Palatino Linotype", serif;
      letter-spacing: -0.01em;
    }}
    html[data-theme-mode="autumn"] header,
    html[data-theme-mode="autumn"] .device-bar,
    html[data-theme-mode="autumn"] .results-meta,
    html[data-theme-mode="autumn"] .table-container,
    html[data-theme-mode="autumn"] .theme-tool-tray,
    html[data-theme-mode="autumn"] .app-footer {{
      background: rgba(252, 248, 238, var(--autumn-card-alpha, 0.84));
      backdrop-filter: blur(10px) saturate(1.12);
      -webkit-backdrop-filter: blur(10px) saturate(1.12);
      border-color: rgba(139, 108, 72, 0.30);
      box-shadow: 0 6px 24px rgba(56, 40, 20, 0.14);
    }}
    html[data-theme-mode="autumn"] header {{
      padding: 14px 18px;
      border-radius: 14px;
      border: 1px solid rgba(139, 108, 72, 0.30);
    }}
    html[data-theme-mode="autumn"] .device-bar {{
      padding: 10px 14px;
      border-radius: 12px;
      border: 1px solid rgba(139, 108, 72, 0.30);
    }}
    html[data-theme-mode="autumn"] .results-meta {{
      padding: 8px 14px;
      border-radius: 10px;
      border: 1px solid rgba(139, 108, 72, 0.25);
    }}
    html[data-theme-mode="autumn"] .app-icon {{
      box-shadow: 0 4px 12px rgba(185, 58, 36, 0.28);
    }}
    html[data-theme-mode="autumn"] .search-input {{
      background: rgba(253, 249, 240, min(0.96, calc(var(--autumn-card-alpha, 0.84) + 0.08)));
    }}
    html[data-theme-mode="autumn"] .mode-toggle-group {{
      background: rgba(235, 224, 202, 0.85);
    }}
    html[data-theme-mode="autumn"] .tool-link-btn,
    html[data-theme-mode="autumn"] .customize-btn {{
      background: rgba(252, 248, 238, var(--autumn-card-alpha, 0.84));
      color: #2b2117;
    }}
    html[data-theme-mode="autumn"] .pill {{
      background: rgba(252, 248, 238, var(--autumn-card-alpha, 0.84));
      color: #4a3b2c;
    }}
    html[data-theme-mode="autumn"] .pill.active {{
      background: var(--accent-theme);
      color: #ffffff;
    }}
    html[data-theme-mode="autumn"] .pill-count {{
      background: rgba(90, 68, 42, 0.14);
      color: inherit;
    }}
    html[data-theme-mode="autumn"] .pill.active .pill-count {{
      background: rgba(0, 0, 0, 0.22);
      color: #ffffff;
    }}
    html[data-theme-mode="autumn"] .dial-low {{
      background: rgba(31, 92, 58, 0.14);
      border-color: rgba(31, 92, 58, 0.38);
      color: #1a5234;
    }}
    html[data-theme-mode="autumn"] .dial-high {{
      background: rgba(185, 58, 36, 0.14);
      border-color: rgba(185, 58, 36, 0.38);
      color: #9a2617;
    }}
    html[data-theme-mode="autumn"] .dial-either {{
      background: rgba(180, 114, 14, 0.15);
      border-color: rgba(180, 114, 14, 0.40);
      color: #824d06;
    }}
    html[data-theme-mode="autumn"] .badge-sea-btn {{
      background: rgba(31, 92, 58, 0.12);
      border-color: rgba(31, 92, 58, 0.38);
      color: #1a5234;
    }}
    html[data-theme-mode="autumn"] .badge-sea-btn.active-alt {{
      background: rgba(185, 58, 36, 0.16);
      border-color: rgba(185, 58, 36, 0.45);
      color: #9a2617;
    }}
    html[data-theme-mode="autumn"] .badge-device {{
      background: rgba(252, 248, 238, 0.92);
      color: #3d5a3b;
      border-color: rgba(78, 110, 73, 0.35);
    }}
    html[data-theme-mode="autumn"] th {{
      background: rgba(176, 148, 108, 0.22);
      color: #4a3b2c;
    }}
    html[data-theme-mode="autumn"] td {{
      border-bottom: 1px solid rgba(120, 96, 68, 0.15);
    }}
    html[data-theme-mode="autumn"] tr:hover td {{
      background: rgba(240, 228, 204, 0.55);
    }}
    html[data-theme-mode="autumn"] .col-time {{
      color: #1c5d63;
    }}
    html[data-theme-mode="autumn"] .category-badge-pill {{
      background: rgba(235, 224, 202, 0.85);
      color: #4a3b2c;
    }}
    html[data-theme-mode="autumn"] .custom-note-badge {{
      background: rgba(180, 114, 14, 0.14);
      border-color: rgba(180, 114, 14, 0.42);
      color: #7c4904;
    }}
    html[data-theme-mode="autumn"] .modal-card {{
      background: rgba(253, 249, 240, 0.97);
    }}
    html[data-theme-mode="autumn"] .modal-db-notes,
    html[data-theme-mode="autumn"] .modal-textarea,
    html[data-theme-mode="autumn"] .alt-card,
    html[data-theme-mode="autumn"] .cooker-card,
    html[data-theme-mode="autumn"] .custom-cooker-box,
    html[data-theme-mode="autumn"] .custom-cooker-input,
    html[data-theme-mode="autumn"] .calc-display,
    html[data-theme-mode="autumn"] .calc-btn,
    html[data-theme-mode="autumn"] .ratio-scaler-box {{
      background: rgba(244, 236, 218, 0.88);
      color: #231c15;
    }}
    html[data-theme-mode="autumn"] .mini-timer-pill {{
      background: rgba(252, 248, 238, 0.96);
      color: #231c15;
      border-color: var(--accent-theme);
    }}
    html[data-theme-mode="autumn"] .cat-scroll-btn {{
      background: rgba(252, 248, 238, var(--autumn-card-alpha, 0.84));
      color: #2b2117;
    }}
    html[data-theme-mode="autumn"] .custom-cooker-error {{
      color: #9a2617;
    }}
    html[data-theme-mode="autumn"] .note-row-cue {{
      background: rgba(252, 248, 238, 0.95);
      border-color: rgba(139, 108, 72, 0.45);
      color: #2b2117;
    }}
    html[data-theme-mode="autumn"] .note-row-cue.has-note {{
      background: rgba(252, 248, 238, 0.88);
      border-color: rgba(88, 62, 36, 0.55);
      color: #1e1610;
    }}
    html[data-theme-mode="autumn"] .modal-close-btn {{
      background: rgba(120, 96, 68, 0.14);
    }}
    html[data-theme-mode="autumn"] .btn-delete-note {{
      color: #a8281c;
      border-color: rgba(185, 58, 36, 0.45);
    }}
    html[data-theme-mode="autumn"] .footer-bottom {{
      border-top-color: rgba(120, 96, 68, 0.18);
    }}
    html[data-theme-mode="autumn"] .footer-section a {{
      color: #1c5d63;
    }}

    header {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 14px;
      padding-bottom: 14px;
      border-bottom: 2px solid var(--border);
      margin-bottom: 14px;
    }}

    .title-area {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .app-icon {{
      width: 48px;
      height: 48px;
      border-radius: 12px;
      overflow: hidden;
      background: var(--bg-card);
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 4px 12px rgba(225, 29, 72, 0.35);
      flex-shrink: 0;
    }}
    .app-icon img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    h1 {{
      font-size: 1.4rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      color: var(--text-main);
    }}

    .subtitle {{
      color: var(--text-dim);
      font-size: 0.8rem;
      display: flex;
      align-items: center;
      gap: 6px;
      margin-top: 2px;
      flex-wrap: wrap;
    }}

    .badge-device {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      color: var(--accent-cyan);
      padding: 2px 8px;
      border-radius: 6px;
      font-weight: 700;
      font-size: 0.72rem;
    }}
    .badge-cooker-btn {{
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      font-family: inherit;
      transition: all 0.2s ease;
    }}
    .badge-cooker-btn:hover {{
      border-color: var(--accent-theme);
      background: var(--bg-card-hover);
    }}

    .badge-sea-btn {{
      background: rgba(16, 185, 129, 0.15);
      border: 1px solid rgba(16, 185, 129, 0.45);
      color: #34d399;
      padding: 3px 8px;
      border-radius: 6px;
      font-weight: 700;
      font-size: 0.72rem;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      transition: all 0.2s ease;
      font-family: inherit;
    }}
    .badge-sea-btn:hover {{
      background: rgba(16, 185, 129, 0.25);
    }}
    .badge-sea-btn.active-alt {{
      background: rgba(225, 29, 72, 0.2);
      border-color: var(--accent-theme);
      color: #fda4af;
    }}

    .top-actions {{
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }}

    .tool-link-btn {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background: var(--bg-card);
      border: 1.5px solid var(--border);
      color: var(--text-main);
      padding: 8px 12px;
      border-radius: 10px;
      font-weight: 700;
      font-size: 0.82rem;
      text-decoration: none;
      cursor: pointer;
      transition: all 0.2s ease;
      min-height: 40px;
    }}
    .tool-link-btn:hover {{
      border-color: var(--accent-theme);
      background: var(--bg-card-hover);
    }}

    .customize-btn {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background: var(--bg-card);
      border: 1.5px solid var(--accent-theme);
      color: var(--text-main);
      padding: 8px 12px;
      border-radius: 10px;
      font-weight: 700;
      font-size: 0.82rem;
      cursor: pointer;
      transition: all 0.2s ease;
      min-height: 40px;
    }}
    .customize-btn:hover {{
      background: var(--bg-card-hover);
    }}

    /* Theme Tray */
    .theme-tool-tray {{
      background: var(--bg-card);
      border: 2px solid var(--accent-theme);
      border-radius: 12px;
      padding: 14px 16px;
      margin-bottom: 14px;
      box-shadow: 0 6px 20px rgba(0, 0, 0, 0.35);
      display: flex;
      flex-direction: column;
      gap: 12px;
      transition: all 0.2s ease;
    }}

    .tray-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid var(--border);
      padding-bottom: 8px;
    }}

    .tray-title {{
      font-size: 0.95rem;
      font-weight: 800;
      color: var(--text-main);
      display: flex;
      align-items: center;
      gap: 6px;
    }}

    .tray-controls {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }}

    .mode-toggle-group {{
      display: flex;
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 3px;
      gap: 3px;
    }}

    .theme-mode-btn {{
      background: transparent;
      border: none;
      color: var(--text-dim);
      padding: 6px 12px;
      border-radius: 6px;
      font-weight: 700;
      font-size: 0.8rem;
      cursor: pointer;
      transition: all 0.15s ease;
      font-family: inherit;
    }}

    .theme-mode-btn.active {{
      background: var(--accent-theme);
      color: #fff;
    }}

    .swatches-bar {{
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }}

    .tray-subrow {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding-top: 8px;
      border-top: 1px solid var(--border);
    }}
    .opacity-control {{
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 0.8rem;
      font-weight: 700;
      color: var(--text-dim);
    }}
    .opacity-slider {{
      width: 130px;
      accent-color: var(--accent-theme);
      cursor: pointer;
    }}
    .opacity-val {{
      min-width: 38px;
      text-align: right;
      color: var(--text-main);
      font-weight: 800;
    }}

    .swatch-circle {{
      width: 28px;
      height: 28px;
      border-radius: 50%;
      cursor: pointer;
      position: relative;
      border: 2px solid transparent;
      transition: transform 0.15s ease, border-color 0.15s ease;
      overflow: hidden;
    }}
    .swatch-circle:hover {{
      transform: scale(1.15);
    }}
    .swatch-circle.active {{
      border-color: #ffffff;
      transform: scale(1.15);
      box-shadow: 0 0 8px rgba(255, 255, 255, 0.4);
    }}

    .swatch-split {{
      width: 100%;
      height: 100%;
      display: flex;
    }}
    .swatch-split-left {{
      width: 50%;
      height: 100%;
    }}
    .swatch-split-right {{
      width: 50%;
      height: 100%;
    }}

    /* Device Bar */
    .device-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 14px;
      flex-wrap: wrap;
    }}

    .legend-box {{
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 0.78rem;
      color: var(--text-dim);
      flex-wrap: wrap;
    }}

    .legend-pill {{
      display: inline-block;
      padding: 2px 7px;
      border-radius: 6px;
      font-weight: 700;
      font-size: 0.72rem;
      text-transform: uppercase;
      letter-spacing: 0.03em;
    }}

    .dial-low {{
      background: rgba(16, 185, 129, 0.2);
      border: 1px solid rgba(16, 185, 129, 0.4);
      color: #34d399;
    }}

    .dial-high {{
      background: rgba(225, 29, 72, 0.2);
      border: 1px solid rgba(225, 29, 72, 0.4);
      color: #fda4af;
    }}

    .dial-either {{
      background: rgba(245, 158, 11, 0.2);
      border: 1px solid rgba(245, 158, 11, 0.4);
      color: #fcd34d;
    }}

    .mode-switch {{
      display: flex;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 4px;
      gap: 4px;
    }}

    .switch-btn {{
      background: transparent;
      border: none;
      color: var(--text-dim);
      padding: 8px 14px;
      border-radius: 8px;
      font-weight: 700;
      font-size: 0.82rem;
      cursor: pointer;
      transition: all 0.15s ease;
      font-family: inherit;
    }}

    .switch-btn.active {{
      background: var(--accent-theme);
      color: #ffffff;
      box-shadow: 0 2px 8px rgba(225, 29, 72, 0.4);
    }}

    /* Search & Controls */
    .controls {{
      margin-bottom: 14px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}

    .search-box {{
      position: relative;
      display: flex;
      align-items: center;
      width: 100%;
    }}

    .search-icon {{
      position: absolute;
      left: 14px;
      font-size: 1.1rem;
      color: var(--text-dim);
      pointer-events: none;
    }}

    .search-input {{
      width: 100%;
      background: var(--bg-card);
      border: 2px solid var(--border);
      border-radius: 12px;
      padding: 12px 48px 12px 42px;
      color: var(--text-main);
      font-size: 0.95rem;
      outline: none;
      transition: border-color 0.2s ease, box-shadow 0.2s ease;
      font-family: inherit;
      -webkit-appearance: none;
    }}

    .search-input:focus {{
      border-color: var(--accent-theme);
      box-shadow: 0 0 12px rgba(225, 29, 72, 0.3);
    }}

    .clear-btn {{
      position: absolute;
      right: 12px;
      background: var(--border);
      border: none;
      color: var(--text-main);
      padding: 4px 10px;
      border-radius: 6px;
      font-size: 0.75rem;
      cursor: pointer;
      font-weight: 700;
      display: none;
    }}

    .category-bar-wrap {{
      position: relative;
      display: flex;
      align-items: center;
      gap: 6px;
      width: 100%;
    }}

    .category-pills {{
      flex: 1;
      min-width: 0;
      display: flex;
      gap: 8px;
      overflow-x: auto;
      white-space: nowrap;
      padding: 2px 4px 4px;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
    }}
    .category-pills::-webkit-scrollbar {{
      display: none;
    }}
    .category-pills.fade-right {{
      -webkit-mask-image: linear-gradient(to right, #000 calc(100% - 28px), transparent 100%);
      mask-image: linear-gradient(to right, #000 calc(100% - 28px), transparent 100%);
    }}
    .category-pills.fade-left {{
      -webkit-mask-image: linear-gradient(to right, transparent 0%, #000 28px);
      mask-image: linear-gradient(to right, transparent 0%, #000 28px);
    }}
    .category-pills.fade-both {{
      -webkit-mask-image: linear-gradient(to right, transparent 0%, #000 28px, #000 calc(100% - 28px), transparent 100%);
      mask-image: linear-gradient(to right, transparent 0%, #000 28px, #000 calc(100% - 28px), transparent 100%);
    }}

    .cat-scroll-btn {{
      width: 34px;
      height: 34px;
      min-width: 34px;
      border-radius: 50%;
      border: 1px solid var(--border);
      background: var(--bg-card);
      color: var(--text-main);
      font-size: 1.25rem;
      font-weight: 700;
      line-height: 1;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      transition: opacity 0.15s ease, border-color 0.15s ease, background 0.15s ease;
    }}
    .cat-scroll-btn:hover {{
      border-color: var(--accent-theme);
      background: var(--bg-card-hover);
    }}
    .cat-scroll-btn:disabled {{
      opacity: 0.28;
      cursor: default;
      pointer-events: none;
    }}

    .pill {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      color: var(--text-dim);
      padding: 7px 14px;
      border-radius: 20px;
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s ease;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      flex-shrink: 0;
      font-family: inherit;
    }}

    .pill:hover {{
      border-color: var(--accent-theme);
      color: var(--text-main);
    }}

    .pill.active {{
      background: var(--accent-theme);
      border-color: var(--accent-theme);
      color: #fff;
      font-weight: 700;
    }}

    .pill-count {{
      background: rgba(0, 0, 0, 0.25);
      padding: 1px 6px;
      border-radius: 10px;
      font-size: 0.7rem;
    }}

    .results-meta {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      color: var(--text-dim);
      font-size: 0.8rem;
      margin-bottom: 10px;
      flex-wrap: wrap;
      gap: 6px;
    }}

    /* Table & Card Presentation */
    .table-container {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      overflow: hidden;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25);
    }}

    table {{
      width: 100%;
      border-collapse: collapse;
      text-align: left;
    }}

    th {{
      background: rgba(0, 0, 0, 0.3);
      color: var(--text-dim);
      font-size: 0.75rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      padding: 12px 14px;
      border-bottom: 2px solid var(--border);
      font-weight: 700;
    }}

    td {{
      padding: 14px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.04);
      vertical-align: middle;
      font-size: 0.9rem;
    }}

    tr:hover td {{
      background: var(--bg-card-hover);
    }}

    .star-cell {{
      width: 40px;
      text-align: center;
      cursor: pointer;
      user-select: none;
      font-size: 1.15rem;
      color: var(--text-dim);
      transition: transform 0.15s ease, color 0.15s ease;
    }}

    .star-cell.fav {{
      color: var(--star-gold);
    }}

    .star-cell:hover {{
      transform: scale(1.25);
    }}
    .gold-star-icon {{
      width: 1.15em;
      height: 1.15em;
      display: inline-block;
      vertical-align: -0.18em;
      filter: drop-shadow(0 1.5px 2px rgba(180, 83, 9, 0.48));
      flex-shrink: 0;
    }}

    .col-item {{
      font-weight: 700;
      color: var(--text-main);
    }}

    .item-name {{
      font-size: 0.98rem;
    }}

    .item-subtype {{
      font-size: 0.78rem;
      color: var(--text-dim);
      font-weight: 400;
      margin-top: 2px;
    }}

    .category-badge-pill {{
      display: inline-block;
      font-size: 0.68rem;
      font-weight: 700;
      color: var(--text-dim);
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 4px;
      padding: 1px 6px;
      margin-top: 4px;
    }}

    .col-time {{
      white-space: nowrap;
      font-weight: 800;
      font-size: 1.05rem;
      color: var(--accent-cyan);
    }}

    .col-dial {{
      white-space: nowrap;
    }}

    .col-release {{
      white-space: nowrap;
    }}

    .col-notes {{
      color: var(--text-dim);
      font-size: 0.85rem;
      line-height: 1.45;
      cursor: pointer;
    }}
    td.col-notes {{
      position: relative;
      padding-right: 84px;
    }}
    .note-row-cue {{
      position: absolute;
      right: 12px;
      top: 50%;
      transform: translateY(-50%);
      display: inline-flex;
      align-items: center;
      gap: 3px;
      padding: 3px 9px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--bg-card-hover);
      color: var(--text-main);
      font-size: 0.74rem;
      font-weight: 700;
      line-height: 1.2;
      white-space: nowrap;
      transition: border-color 0.15s ease, background 0.15s ease, transform 0.15s ease;
      pointer-events: none;
    }}
    .note-row-cue.has-note {{
      padding: 2px 7px;
      border-color: rgba(245, 158, 11, 0.55);
      color: #f5e6c8;
    }}
    .quill-icon {{
      width: 22px;
      height: 30px;
      display: block;
    }}
    html[data-theme-mode="light"] .note-row-cue.has-note {{
      color: #1e1610;
      border-color: rgba(88, 62, 36, 0.55);
    }}
    .col-notes:hover .note-row-cue {{
      border-color: var(--accent-theme);
      transform: translateY(-50%) scale(1.04);
    }}

    .col-notes:hover {{
      color: var(--text-main);
    }}

    .custom-note-badge {{
      display: inline-flex;
      align-items: center;
      gap: 4px;
      background: rgba(245, 158, 11, 0.15);
      border: 1px solid rgba(245, 158, 11, 0.4);
      color: #fbbf24;
      padding: 2px 7px;
      border-radius: 6px;
      font-size: 0.75rem;
      margin-top: 5px;
      font-weight: 600;
    }}

    /* Modals */
    .modal-backdrop {{
      position: fixed;
      inset: 0;
      background: rgba(3, 7, 18, 0.85);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      z-index: 9999;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
    }}

    .modal-card {{
      background: var(--bg-card);
      border: 2px solid var(--border);
      border-radius: 14px;
      width: 100%;
      max-width: 600px;
      padding: 20px;
      position: relative;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
      max-height: 90vh;
      overflow-y: auto;
    }}

    .modal-close-btn {{
      position: absolute;
      top: 14px;
      right: 14px;
      background: rgba(255, 255, 255, 0.08);
      border: none;
      color: var(--text-main);
      width: 32px;
      height: 32px;
      border-radius: 50%;
      cursor: pointer;
      font-size: 16px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .modal-title {{
      font-size: 1.25rem;
      font-weight: 800;
      margin-bottom: 8px;
    }}

    .modal-params-bar {{
      display: flex;
      gap: 8px;
      margin-bottom: 14px;
      flex-wrap: wrap;
    }}

    .modal-db-notes {{
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 12px;
      font-size: 0.88rem;
      line-height: 1.5;
      color: var(--text-dim);
      margin-bottom: 14px;
    }}

    .modal-textarea {{
      width: 100%;
      height: 110px;
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 8px;
      color: var(--text-main);
      padding: 10px;
      font-size: 0.9rem;
      font-family: inherit;
      resize: vertical;
      outline: none;
    }}
    .modal-textarea:focus {{
      border-color: var(--accent-theme);
    }}

    .modal-actions {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 14px;
    }}

    .btn-save-note {{
      background: var(--accent-theme);
      border: none;
      color: #fff;
      padding: 8px 16px;
      border-radius: 8px;
      font-weight: 700;
      cursor: pointer;
      font-family: inherit;
    }}

    .btn-delete-note {{
      background: transparent;
      border: 1px solid rgba(239, 68, 68, 0.4);
      color: #f87171;
      padding: 8px 14px;
      border-radius: 8px;
      font-weight: 600;
      cursor: pointer;
      font-family: inherit;
    }}

    /* Altitude Grid */
    .altitude-options-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
      gap: 10px;
      margin-top: 14px;
    }}

    .alt-card {{
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 12px;
      cursor: pointer;
      text-align: center;
      transition: all 0.15s ease;
    }}
    .alt-card:hover, .alt-card.active {{
      border-color: var(--accent-theme);
      background: rgba(225, 29, 72, 0.12);
    }}
    .alt-card-feet {{
      font-weight: 700;
      font-size: 0.95rem;
    }}
    .alt-card-pct {{
      font-weight: 800;
      font-size: 0.82rem;
      color: var(--accent-theme);
      margin-top: 3px;
    }}

    /* Cooker Calibration Modal */
    .cooker-presets-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
      gap: 10px;
      margin-top: 14px;
    }}
    .cooker-card {{
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 11px 12px;
      cursor: pointer;
      text-align: left;
      transition: all 0.15s ease;
      font-family: inherit;
      color: var(--text-main);
    }}
    .cooker-card:hover, .cooker-card.active {{
      border-color: var(--accent-theme);
      background: rgba(225, 29, 72, 0.12);
    }}
    .cooker-card-title {{
      font-weight: 700;
      font-size: 0.9rem;
    }}
    .cooker-card-sub {{
      font-size: 0.76rem;
      color: var(--text-dim);
      margin-top: 3px;
    }}
    .custom-cooker-box {{
      margin-top: 14px;
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px;
    }}
    .custom-cooker-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 8px;
      align-items: center;
    }}
    .custom-cooker-input {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 7px;
      color: var(--text-main);
      padding: 7px 10px;
      font-size: 0.85rem;
      font-family: inherit;
      outline: none;
    }}
    .custom-cooker-input:focus {{
      border-color: var(--accent-theme);
    }}
    .custom-cooker-error {{
      color: #f87171;
      font-size: 0.8rem;
      font-weight: 600;
      margin-top: 6px;
      min-height: 1em;
    }}

    /* Built-in Kitchen Timer & Calculator */
    .timer-display {{
      font-size: 3.1rem;
      font-weight: 800;
      text-align: center;
      font-variant-numeric: tabular-nums;
      letter-spacing: 0.03em;
      margin: 14px 0 4px;
      color: var(--text-main);
      cursor: pointer;
      border-radius: 10px;
      padding: 4px 10px;
      transition: background 0.15s ease;
    }}
    .timer-display:hover {{
      background: rgba(128, 128, 128, 0.12);
    }}
    .timer-display.done {{
      color: var(--accent-theme);
    }}
    .timer-hint {{
      text-align: center;
      font-size: 0.75rem;
      color: var(--text-dim);
      margin-bottom: 12px;
    }}
    .timer-edit-input {{
      display: none;
      width: 180px;
      margin: 14px auto 4px;
      font-size: 2.4rem;
      font-weight: 800;
      text-align: center;
      font-variant-numeric: tabular-nums;
      background: var(--bg-deep);
      border: 2px solid var(--accent-theme);
      border-radius: 10px;
      color: var(--text-main);
      padding: 4px 10px;
      outline: none;
      font-family: inherit;
    }}
    .timer-adj-row, .timer-ctrl-row {{
      display: flex;
      gap: 8px;
      justify-content: center;
      flex-wrap: wrap;
      margin-bottom: 12px;
    }}
    .timer-adj-btn {{
      background: var(--bg-deep);
      border: 1px solid var(--border);
      color: var(--text-main);
      padding: 8px 14px;
      border-radius: 8px;
      font-weight: 700;
      font-size: 0.88rem;
      cursor: pointer;
      font-family: inherit;
    }}
    .timer-adj-btn:hover {{
      border-color: var(--accent-theme);
    }}
    .mini-timer-pill {{
      position: fixed;
      right: 16px;
      bottom: 16px;
      z-index: 9998;
      display: none;
      align-items: center;
      gap: 6px;
      padding: 6px 8px 6px 14px;
      border-radius: 999px;
      background: var(--bg-card);
      border: 2px solid var(--accent-theme);
      color: var(--text-main);
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.32);
      width: auto;
      max-width: calc(100vw - 32px);
    }}
    @keyframes timerRingPulse {{
      0%, 100% {{ transform: scale(1); box-shadow: 0 0 0 0 rgba(225, 29, 72, 0.55); }}
      50% {{ transform: scale(1.06); box-shadow: 0 0 0 10px rgba(225, 29, 72, 0); }}
    }}
    .mini-timer-pill.ringing {{
      border-color: #ef4444;
    }}
    @media (prefers-reduced-motion: no-preference) {{
      .mini-timer-pill.ringing {{
        animation: timerRingPulse 0.9s ease-in-out infinite;
      }}
    }}
    .mini-calc-pill {{
      right: auto;
      left: 16px;
    }}
    .mini-pill-main {{
      background: transparent;
      border: none;
      color: inherit;
      font-weight: 800;
      font-size: 0.92rem;
      font-variant-numeric: tabular-nums;
      cursor: pointer;
      font-family: inherit;
      padding: 2px 4px;
      white-space: nowrap;
    }}
    .mini-pill-close {{
      width: 24px;
      height: 24px;
      border-radius: 50%;
      border: none;
      background: rgba(128, 128, 128, 0.22);
      color: inherit;
      font-size: 0.78rem;
      font-weight: 800;
      line-height: 1;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .mini-pill-close:hover {{
      background: var(--accent-theme);
      color: #fff;
    }}
    .calc-display {{
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 14px;
      font-size: 1.75rem;
      font-weight: 800;
      text-align: right;
      font-variant-numeric: tabular-nums;
      margin: 12px 0;
      overflow-x: auto;
      min-height: 54px;
    }}
    .calc-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 8px;
    }}
    .calc-btn {{
      background: var(--bg-deep);
      border: 1px solid var(--border);
      color: var(--text-main);
      border-radius: 10px;
      padding: 13px 8px;
      font-size: 1.05rem;
      font-weight: 700;
      cursor: pointer;
      font-family: inherit;
    }}
    .calc-btn:hover {{
      border-color: var(--accent-theme);
    }}
    .calc-btn.op {{
      color: var(--accent-theme);
    }}
    .calc-btn.eq {{
      background: var(--accent-theme);
      border-color: var(--accent-theme);
      color: #fff;
    }}
    .ratio-scaler-box {{
      background: var(--bg-deep);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px;
      margin-top: 12px;
    }}
    .ratio-result {{
      margin-top: 12px;
      font-size: 1.1rem;
      font-weight: 800;
      color: var(--accent-theme);
    }}

    /* App Footer & Attribution */
    .app-footer {{
      margin-top: 32px;
      padding: 20px 16px;
      background: var(--bg-card);
      border-top: 1px solid var(--border);
      border-radius: 12px;
      color: var(--text-dim);
      font-size: 0.8rem;
      line-height: 1.55;
    }}
    .footer-content {{
      display: flex;
      flex-direction: column;
      gap: 12px;
    }}
    .footer-section strong {{
      color: var(--text-main);
      display: block;
      margin-bottom: 3px;
      font-size: 0.85rem;
    }}
    .footer-section a {{
      color: var(--accent-theme-secondary);
      text-decoration: underline;
    }}
    .footer-bottom {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 6px;
      padding-top: 10px;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      font-size: 0.75rem;
    }}

    /* Mobile & Tablet Specific Responsiveness */
    @media (max-width: 768px) {{
      body {{
        padding: 10px;
      }}
      header {{
        flex-direction: column;
        align-items: flex-start;
      }}
      .top-actions {{
        width: 100%;
        justify-content: space-between;
      }}
      .tool-link-btn, .customize-btn {{
        flex: 1;
        justify-content: center;
        padding: 8px 6px;
        font-size: 0.75rem;
      }}
      .table-container {{
        overflow-x: auto;
      }}
      table {{
        min-width: 580px;
      }}
    }}
  </style>
</head>
<body>
  <svg aria-hidden="true" style="position:absolute;width:0;height:0;overflow:hidden;">
    <defs>
      <linearGradient id="pcGoldStarGrad" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#ffe566"/>
        <stop offset="55%" stop-color="#f7b519"/>
        <stop offset="100%" stop-color="#d97706"/>
      </linearGradient>
    </defs>
  </svg>
  <div id="autumnBackdrop" class="autumn-backdrop" aria-hidden="true">
    <picture>
      <source media="(orientation: portrait) and (max-width: 900px)" srcset="assets/autumn_bg_portrait.webp">
      <img src="assets/autumn_bg_wide.webp" alt="" class="autumn-bg-img" decoding="async" fetchpriority="high">
    </picture>
    <div class="autumn-veil"></div>
  </div>
  <canvas id="autumnMotionCanvas" class="autumn-motion-canvas" aria-hidden="true"></canvas>
  <div class="container">
    <header>
      <div class="title-area">
        <div class="app-icon"><img src="assets/app_icon.webp" alt="Pressure Cooker" width="48" height="48"></div>
        <div>
          <h1>Pressure Cooking Times & Ratios</h1>
          <div class="subtitle">
            <button type="button" class="badge-device badge-cooker-btn" id="cookerBadgeBtn" onclick="openCookerModal()" title="Choose your pressure cooker or calibrate by PSI/kPa">
              🍳 Stovetop (13–15 PSI) ⚙️
            </button>
            <button class="badge-sea-btn" id="altitudeBadgeBtn" onclick="openAltitudeModal()" title="View or adjust cooking elevation">
              📍 Sea Level (0% Alt. Adjust) ⚙️
            </button>
            <span>• <span id="headerTotalItems">411</span> Ingredients</span>
          </div>
        </div>
      </div>

      <div class="top-actions">
        <button type="button" class="tool-link-btn" onclick="openTimerModal()" title="Open Built-in Kitchen Timer">
          ⏱️ Timer
        </button>
        <button type="button" class="tool-link-btn" onclick="openCalcModal()" title="Open Built-in Calculator & Ratio Scaler">
          🧮 Calculator
        </button>
        <button id="wakeLockBtn" class="tool-link-btn" onclick="toggleScreenWakeLock()" title="Keep screen awake">
          💡 Keep Awake
        </button>
        <button class="customize-btn" onclick="toggleThemeTray()">
          🎨 Theme
        </button>
      </div>
    </header>

    <!-- THEME TOOL TRAY -->
    <div class="theme-tool-tray" id="themeToolTray" style="display: none;">
      <div class="tray-header">
        <div class="tray-title"><span>🎨</span> Customize Colors & Appearance</div>
        <button class="switch-btn" onclick="toggleThemeTray()" style="padding: 3px 8px; font-size: 0.75rem;">▲ Hide</button>
      </div>
      <div class="tray-controls">
        <div class="mode-toggle-group" id="themeModeGroup">
          <button class="theme-mode-btn active" id="btnModeAutumn" onclick="setThemeMode('autumn')">🍂 Autumn Garden</button>
          <button class="theme-mode-btn" id="btnModeDark" onclick="setThemeMode('dark')">🌙 Dark</button>
          <button class="theme-mode-btn" id="btnModeOled" onclick="setThemeMode('oled')">⬛ Pitch Black</button>
          <button class="theme-mode-btn" id="btnModeLight" onclick="setThemeMode('light')">☀️ Light</button>
        </div>
        <button class="theme-mode-btn" id="btnAutumnMotion" onclick="toggleAutumnMotion()" title="Toggle drifting autumn leaves">🍃 Motion: ON</button>
        <div class="swatches-bar" id="swatchesBar"></div>
      </div>
      <div class="tray-subrow">
        <div class="opacity-control">
          <span>🔠 Text Size</span>
          <div class="mode-toggle-group" id="textScaleGroup">
            <button type="button" class="theme-mode-btn active" id="btnScale100" onclick="setTextScale(1.0)">A 100%</button>
            <button type="button" class="theme-mode-btn" id="btnScale125" onclick="setTextScale(1.25)">A+ 125%</button>
            <button type="button" class="theme-mode-btn" id="btnScale155" onclick="setTextScale(1.55)">A++ 155%</button>
          </div>
        </div>
        <div class="opacity-control" id="autumnOpacityWrap">
          <label for="autumnOpacitySlider">🪟 List Opacity</label>
          <input type="range" id="autumnOpacitySlider" class="opacity-slider" min="45" max="98" step="1" value="84" oninput="setAutumnOpacity(this.value)" aria-label="List panel opacity">
          <span id="autumnOpacityVal" class="opacity-val">84%</span>
        </div>
      </div>
    </div>

    <!-- DEVICE BAR -->
    <div class="device-bar">
      <div class="legend-box">
        <strong>Legend:</strong>
        <span><span id="legendLowPill" class="legend-pill dial-low">Low</span> (~50 kPa / Veg & Fish)</span>
        <span><span id="legendHighPill" class="legend-pill dial-high">High</span> (~80–100 kPa / Meat, Grains)</span>
        <span><span class="legend-pill dial-either">Either</span> Indiscriminate</span>
      </div>
      <div class="mode-switch">
        <button type="button" id="tierStovetopBtn" class="switch-btn active" onclick="setCookerTier('stovetop')">🍳 Stovetop</button>
        <button type="button" id="tierElectricBtn" class="switch-btn" onclick="setCookerTier('electric')">⚡ Electric / IP</button>
        <button type="button" id="tierMiniBtn" class="switch-btn" onclick="setCookerTier('mini')">🔌 Mini 9–10 PSI</button>
      </div>
    </div>

    <!-- SEARCH & CATEGORIES -->
    <div class="controls">
      <div class="search-box">
        <span class="search-icon">🔍</span>
        <input type="text" id="searchInput" class="search-input" placeholder="Type ingredient (e.g. Pinto Beans, Groats, Rice, Potatoes, Chicken)..." autofocus>
        <button id="clearBtn" class="clear-btn" onclick="clearSearch()">Clear</button>
      </div>
      <div class="category-bar-wrap">
        <button type="button" class="cat-scroll-btn" id="catScrollLeft" onclick="scrollCategories(-1)" aria-label="Scroll categories left">‹</button>
        <div class="category-pills" id="categoryPills"></div>
        <button type="button" class="cat-scroll-btn" id="catScrollRight" onclick="scrollCategories(1)" aria-label="Scroll categories right">›</button>
      </div>
    </div>

    <div class="table-container">
      <table>
        <thead>
          <tr id="tableHeaderRow">
            <th class="star-cell"><svg class="gold-star-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.4l2.92 5.92 6.53.95-4.72 4.6 1.11 6.5L12 17.3l-5.84 3.07 1.11-6.5-4.72-4.6 6.53-.95L12 2.4z" fill="url(#pcGoldStarGrad)" stroke="#b45309" stroke-width="1.2" stroke-linejoin="round"/></svg></th>
            <th class="col-item">Ingredient / Cut</th>
            <th id="thTime" class="col-time">Stovetop</th>
            <th id="thDial" class="col-dial">Pressure</th>
            <th class="col-release">Release</th>
            <th class="col-notes">Liquid Ratio & Recipe Notes</th>
          </tr>
        </thead>
        <tbody id="tableBody"></tbody>
      </table>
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
          <span>📱 Phone, Tablet & Desktop Ready</span>
        </div>
      </div>
    </footer>
  </div>

  <!-- Built-in Kitchen Timer Modal -->
  <div id="timer-modal" class="modal-backdrop" onclick="onTimerBackdropClick(event)">
    <div class="modal-card" style="max-width: 400px;" onclick="event.stopPropagation()">
      <button class="modal-close-btn" onclick="closeTimerModal()">✕</button>
      <div class="modal-title">⏱️ Kitchen Timer</div>
      <div id="timerDisplay" class="timer-display" onclick="startTimerEdit()" title="Click to type time (e.g. 12 or 12:30)">05:00</div>
      <input id="timerEditInput" type="text" class="timer-edit-input" placeholder="12 or 12:30" onkeydown="onTimerEditKey(event)" onblur="commitTimerEdit()" aria-label="Enter timer minutes or MM:SS">
      <div class="timer-hint">Click time above to type minutes or MM:SS</div>
      <div class="timer-adj-row">
        <button type="button" class="timer-adj-btn" onclick="adjustTimer(-60)">-1m</button>
        <button type="button" class="timer-adj-btn" onclick="adjustTimer(60)">+1m</button>
        <button type="button" class="timer-adj-btn" onclick="adjustTimer(300)">+5m</button>
      </div>
      <div class="timer-ctrl-row">
        <button type="button" id="timerStopAlarmBtn" class="btn-save-note" style="display: none;" onclick="stopTimerAlarm()">🔕 Stop Alarm</button>
        <button type="button" id="timerStartBtn" class="btn-save-note" onclick="toggleTimerRun()">▶ Start</button>
        <button type="button" class="timer-adj-btn" onclick="resetTimer()">↺ Reset</button>
        <button type="button" class="timer-adj-btn" onclick="minimizeTimerModal()">🗕 Minimize</button>
      </div>
    </div>
  </div>
  <div id="miniTimerPill" class="mini-timer-pill">
    <button type="button" id="miniTimerBtn" class="mini-pill-main" onclick="openTimerModal()" title="Open Kitchen Timer">⏱️ 05:00</button>
    <button type="button" class="mini-pill-close" onclick="dismissMiniTimer()" aria-label="Close timer" title="Close timer">✕</button>
  </div>

  <!-- Built-in Calculator & Ratio Scaler Modal -->
  <div id="calc-modal" class="modal-backdrop" onclick="onCalcBackdropClick(event)">
    <div class="modal-card" style="max-width: 380px;" onclick="event.stopPropagation()">
      <button class="modal-close-btn" onclick="closeCalcModal()">✕</button>
      <div class="modal-title">🧮 Kitchen Calculator</div>
      <div class="mode-toggle-group" style="margin-top: 10px;">
        <button type="button" id="tabCalcBtn" class="theme-mode-btn active" onclick="setCalcTab('calc')">Calculator</button>
        <button type="button" id="tabRatioBtn" class="theme-mode-btn" onclick="setCalcTab('ratio')">💧 Ratio Scaler</button>
      </div>
      <div id="calcTabPanel">
        <div id="calcDisplay" class="calc-display">0</div>
        <div class="calc-grid">
          <button type="button" class="calc-btn op" onclick="calcClear()">C</button>
          <button type="button" class="calc-btn op" onclick="calcBack()">⌫</button>
          <button type="button" class="calc-btn op" onclick="calcPress('/')">÷</button>
          <button type="button" class="calc-btn op" onclick="calcPress('*')">×</button>
          <button type="button" class="calc-btn" onclick="calcPress('7')">7</button>
          <button type="button" class="calc-btn" onclick="calcPress('8')">8</button>
          <button type="button" class="calc-btn" onclick="calcPress('9')">9</button>
          <button type="button" class="calc-btn op" onclick="calcPress('-')">−</button>
          <button type="button" class="calc-btn" onclick="calcPress('4')">4</button>
          <button type="button" class="calc-btn" onclick="calcPress('5')">5</button>
          <button type="button" class="calc-btn" onclick="calcPress('6')">6</button>
          <button type="button" class="calc-btn op" onclick="calcPress('+')">+</button>
          <button type="button" class="calc-btn" onclick="calcPress('1')">1</button>
          <button type="button" class="calc-btn" onclick="calcPress('2')">2</button>
          <button type="button" class="calc-btn" onclick="calcPress('3')">3</button>
          <button type="button" class="calc-btn eq" onclick="calcEquals()">=</button>
          <button type="button" class="calc-btn" style="grid-column: span 2;" onclick="calcPress('0')">0</button>
          <button type="button" class="calc-btn" onclick="calcPress('.')">.</button>
          <button type="button" class="calc-btn op" onclick="calcPress('00')">00</button>
        </div>
      </div>
      <div id="ratioTabPanel" style="display: none;">
        <div class="ratio-scaler-box">
          <label style="font-size: 0.82rem; font-weight: 700; display: block; margin-bottom: 6px;">Dry Ingredient Amount (ml, g, or cups):</label>
          <div class="custom-cooker-row" style="margin-top: 0;">
            <input id="ratioAmountInput" type="number" step="any" min="0" value="250" class="custom-cooker-input" style="flex: 1;" oninput="updateRatioScaler()">
            <select id="ratioSelect" class="custom-cooker-input" onchange="onRatioSelectChange()" aria-label="Liquid to dry ratio">
              <option value="1">1:1</option>
              <option value="1.25">1.25:1</option>
              <option value="1.5">1.5:1</option>
              <option value="1.75">1.75:1</option>
              <option value="2" selected>2:1</option>
              <option value="2.5">2.5:1</option>
              <option value="3">3:1</option>
              <option value="4">4:1</option>
              <option value="custom">Custom...</option>
            </select>
          </div>
          <div class="custom-cooker-row" style="margin-top: 8px;">
            <label for="ratioCustomInput" style="font-size: 0.8rem; font-weight: 700; color: var(--text-dim);">Custom 1 :</label>
            <input id="ratioCustomInput" type="number" step="any" min="0" class="custom-cooker-input" style="width: 110px;" placeholder="e.g. 1.9" oninput="onCustomRatioInput()">
          </div>
          <div id="ratioResult" class="ratio-result">💧 Liquid: 500 • 🥣 Total: 750</div>
        </div>
      </div>
      <div class="timer-ctrl-row" style="margin-top: 12px; margin-bottom: 0;">
        <button type="button" class="timer-adj-btn" onclick="minimizeCalcModal()">🗕 Minimize</button>
      </div>
    </div>
  </div>
  <div id="miniCalcPill" class="mini-timer-pill mini-calc-pill">
    <button type="button" id="miniCalcBtn" class="mini-pill-main" onclick="openCalcModal()" title="Open Calculator & Ratio Scaler">💧 500 • Total: 750</button>
    <button type="button" class="mini-pill-close" onclick="dismissMiniCalc()" aria-label="Close calculator" title="Close calculator">✕</button>
  </div>

  <!-- Cooker Calibration Modal -->
  <div id="cooker-modal" class="modal-backdrop" onclick="onCookerBackdropClick(event)">
    <div class="modal-card" onclick="event.stopPropagation()">
      <button class="modal-close-btn" onclick="closeCookerModal()">✕</button>
      <div class="modal-title">🍳 My Pressure Cooker & PSI Calibration</div>
      <p style="color: var(--text-dim); font-size: 0.88rem; margin-top: 4px;">
        Cooking times depend on operating pressure, not brand. Pick a preset or enter your manual&apos;s PSI / kPa.
      </p>
      <div class="cooker-presets-grid" id="cookerPresetsGrid"></div>
      <div class="custom-cooker-box">
        <div style="font-weight: 700; font-size: 0.88rem;">🔧 Calibrate Manually by PSI or kPa</div>
        <div class="custom-cooker-row">
          <input id="customCookerName" type="text" class="custom-cooker-input" style="flex: 1 1 180px;" placeholder="Optional name (e.g. My Ninja 8qt)">
          <input id="customPressureVal" type="number" step="0.1" min="3" max="150" class="custom-cooker-input" style="width: 110px;" placeholder="e.g. 11.6">
          <select id="customPressureUnit" class="custom-cooker-input" aria-label="Pressure unit">
            <option value="psi">PSI</option>
            <option value="kpa">kPa</option>
          </select>
          <button type="button" class="btn-save-note" onclick="applyCustomCooker()">Calibrate Cooker</button>
        </div>
        <label style="display: inline-flex; align-items: center; gap: 6px; margin-top: 8px; font-size: 0.82rem; color: var(--text-dim); cursor: pointer;">
          <input id="customUseDials" type="checkbox"> Show Dial 1 / Dial 2 labels (2-dial stovetop)
        </label>
        <div id="customCookerError" class="custom-cooker-error" role="alert"></div>
      </div>
    </div>
  </div>

  <!-- Altitude Adjustment Modal -->
  <div id="altitude-modal" class="modal-backdrop" onclick="onAltitudeBackdropClick(event)">
    <div class="modal-card" onclick="event.stopPropagation()">
      <button class="modal-close-btn" onclick="closeAltitudeModal()">✕</button>
      <div class="modal-title">🏔️ Altitude Cooking Time Adjustment</div>
      <p style="color: var(--text-dim); font-size: 0.88rem; margin-top: 4px;">
        Atmospheric pressure decreases with elevation. Cooking times increase starting at 3,000 feet.
      </p>
      <div class="altitude-options-grid" id="altitudeOptionsGrid"></div>
    </div>
  </div>

  <!-- Recipe Details & Notes Modal -->
  <div id="note-modal" class="modal-backdrop" onclick="onModalBackdropClick(event)">
    <div class="modal-card" onclick="event.stopPropagation()">
      <button class="modal-close-btn" onclick="closeNoteModal()">✕</button>
      <div class="modal-title" id="modalItemTitle">Ingredient</div>
      <div class="modal-params-bar" id="modalParamsBar"></div>
      <div class="modal-db-notes" id="modalDbNotes"></div>
      <div style="margin-top: 10px;">
        <label style="font-size: 0.85rem; font-weight: 700; display: block; margin-bottom: 6px;">📝 My Custom Notes (Saved on this device):</label>
        <textarea id="modalTextarea" class="modal-textarea" placeholder="Add custom seasoning, liquid tweaks, or personal notes..."></textarea>
      </div>
      <div class="modal-actions">
        <button id="modalDeleteBtn" class="btn-delete-note" onclick="deleteCurrentNote()">Delete Note</button>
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

    // Load favorites and notes from localStorage
    try {{
      const savedFavs = localStorage.getItem("pc_favorites");
      if (savedFavs) favorites = new Set(JSON.parse(savedFavs));
      const savedNotes = localStorage.getItem("pc_user_notes");
      if (savedNotes) userNotes = JSON.parse(savedNotes);
    }} catch(e) {{}}

    // Screen Wake Lock API
    let wakeLockSentinel = null;
    async function toggleScreenWakeLock() {{
      const btn = document.getElementById("wakeLockBtn");
      if (!('wakeLock' in navigator)) {{
        alert("Screen Wake Lock requires HTTPS or iOS Safari 'Add to Home Screen'.");
        return;
      }}
      try {{
        if (wakeLockSentinel !== null) {{
          await wakeLockSentinel.release();
          wakeLockSentinel = null;
          if (btn) {{
            btn.innerHTML = "💡 Keep Awake";
            btn.style.borderColor = "var(--border)";
            btn.style.color = "var(--text-main)";
            btn.style.background = "var(--bg-card)";
          }}
        }} else {{
          wakeLockSentinel = await navigator.wakeLock.request('screen');
          if (btn) {{
            btn.innerHTML = "💡 Awake ON";
            btn.style.borderColor = "var(--accent-amber)";
            btn.style.color = "var(--accent-amber)";
            btn.style.background = "rgba(245, 158, 11, 0.15)";
          }}
          wakeLockSentinel.addEventListener('release', () => {{
            wakeLockSentinel = null;
            if (btn) {{
              btn.innerHTML = "💡 Keep Awake";
              btn.style.borderColor = "var(--border)";
              btn.style.color = "var(--text-main)";
              btn.style.background = "var(--bg-card)";
            }}
          }});
        }}
      }} catch (err) {{
        console.warn("Wake lock error:", err);
      }}
    }}

    document.addEventListener("visibilitychange", async () => {{
      if (wakeLockSentinel !== null && document.visibilityState === "visible") {{
        try {{ wakeLockSentinel = await navigator.wakeLock.request('screen'); }} catch(e) {{}}
      }}
    }});

    // Palettes
    const THEMES = [
      {{ id: "harvest", primary: "#c84b31", secondary: "#4e6e49" }},
      {{ id: "rose", primary: "#e11d48", secondary: "#38bdf8" }},
      {{ id: "amber", primary: "#f59e0b", secondary: "#10b981" }},
      {{ id: "emerald", primary: "#10b981", secondary: "#38bdf8" }},
      {{ id: "cyan", primary: "#06b6d4", secondary: "#f59e0b" }},
      {{ id: "indigo", primary: "#6366f1", secondary: "#ec4899" }},
      {{ id: "violet", primary: "#8b5cf6", secondary: "#06b6d4" }},
      {{ id: "coral", primary: "#f97316", secondary: "#06b6d4" }},
      {{ id: "crimson", primary: "#dc2626", secondary: "#eab308" }}
    ];

    let currentThemeId = localStorage.getItem("pc_theme_id_v2") || "harvest";
    let currentThemeMode = localStorage.getItem("pc_theme_mode_v2") || "autumn";
    let autumnMotionEnabled = localStorage.getItem("pc_autumn_motion") !== "off";
    let autumnOpacityPct = Math.min(98, Math.max(45, parseInt(localStorage.getItem("pc_autumn_opacity") || "84", 10) || 84));
    const _savedScale = parseFloat(localStorage.getItem("pc_text_scale") || "1");
    let currentTextScale = [1.0, 1.25, 1.55].includes(_savedScale) ? _savedScale : 1.0;

    const reducedMotionQuery = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
    let autumnAnimFrame = null;
    let autumnLeaves = [];

    function initAutumnLeaves(w, h) {{
      const palette = ["#d65a3b", "#d9922b", "#e5b842", "#7d9454", "#b0492e"];
      autumnLeaves = Array.from({{ length: 16 }}, () => ({{
        x: Math.random() * w,
        y: Math.random() * h,
        vx: 0.22 + Math.random() * 0.32,
        vy: 0.30 + Math.random() * 0.40,
        size: 6 + Math.random() * 7,
        angle: Math.random() * Math.PI * 2,
        spin: (Math.random() - 0.5) * 0.018,
        swayPhase: Math.random() * Math.PI * 2,
        swayAmp: 0.25 + Math.random() * 0.35,
        alpha: 0.42 + Math.random() * 0.28,
        color: palette[Math.floor(Math.random() * palette.length)]
      }}));
    }}

    function stopAutumnMotion() {{
      if (autumnAnimFrame !== null) {{
        cancelAnimationFrame(autumnAnimFrame);
        autumnAnimFrame = null;
      }}
      const canvas = document.getElementById("autumnMotionCanvas");
      if (canvas) {{
        canvas.classList.remove("motion-on");
        const ctx = canvas.getContext("2d");
        if (ctx) ctx.clearRect(0, 0, canvas.width, canvas.height);
      }}
    }}

    function startAutumnMotion() {{
      const canvas = document.getElementById("autumnMotionCanvas");
      if (!canvas) return;
      if (currentThemeMode !== "autumn" || !autumnMotionEnabled || document.hidden || (reducedMotionQuery && reducedMotionQuery.matches)) {{
        stopAutumnMotion();
        return;
      }}
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const w = window.innerWidth;
      const h = window.innerHeight;
      if (canvas.width !== Math.floor(w * dpr) || canvas.height !== Math.floor(h * dpr)) {{
        canvas.width = Math.floor(w * dpr);
        canvas.height = Math.floor(h * dpr);
      }}
      if (autumnLeaves.length === 0) initAutumnLeaves(w, h);
      canvas.classList.add("motion-on");
      if (autumnAnimFrame !== null) return;

      const ctx = canvas.getContext("2d");
      function tick() {{
        if (currentThemeMode !== "autumn" || !autumnMotionEnabled || document.hidden || (reducedMotionQuery && reducedMotionQuery.matches)) {{
          stopAutumnMotion();
          return;
        }}
        const cw = window.innerWidth;
        const ch = window.innerHeight;
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        ctx.clearRect(0, 0, cw, ch);

        for (let i = 0; i < autumnLeaves.length; i++) {{
          const leaf = autumnLeaves[i];
          leaf.swayPhase += 0.018;
          leaf.x += leaf.vx + Math.sin(leaf.swayPhase) * leaf.swayAmp;
          leaf.y += leaf.vy;
          leaf.angle += leaf.spin;

          if (leaf.y > ch + 24) {{
            leaf.y = -20;
            leaf.x = Math.random() * cw;
          }}
          if (leaf.x > cw + 24) {{
            leaf.x = -20;
          }}

          ctx.save();
          ctx.translate(leaf.x, leaf.y);
          ctx.rotate(leaf.angle);
          ctx.globalAlpha = leaf.alpha;
          ctx.fillStyle = leaf.color;
          ctx.beginPath();
          ctx.ellipse(0, 0, leaf.size, leaf.size * 0.48, 0, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();
        }}
        autumnAnimFrame = requestAnimationFrame(tick);
      }}
      autumnAnimFrame = requestAnimationFrame(tick);
    }}

    function updateMotionButton() {{
      const btn = document.getElementById("btnAutumnMotion");
      if (!btn) return;
      btn.style.display = currentThemeMode === "autumn" ? "inline-flex" : "none";
      const reduced = reducedMotionQuery && reducedMotionQuery.matches;
      const active = autumnMotionEnabled && !reduced;
      btn.textContent = active ? "🍃 Motion: ON" : "🍃 Motion: OFF";
      btn.classList.toggle("active", active);
    }}

    function toggleAutumnMotion() {{
      autumnMotionEnabled = !autumnMotionEnabled;
      try {{ localStorage.setItem("pc_autumn_motion", autumnMotionEnabled ? "on" : "off"); }} catch(e) {{}}
      updateMotionButton();
      startAutumnMotion();
    }}

    window.addEventListener("resize", () => {{
      if (currentThemeMode === "autumn" && autumnMotionEnabled) {{
        autumnLeaves = [];
        startAutumnMotion();
      }}
    }});
    document.addEventListener("visibilitychange", () => {{
      if (document.hidden) stopAutumnMotion();
      else startAutumnMotion();
    }});
    if (reducedMotionQuery && reducedMotionQuery.addEventListener) {{
      reducedMotionQuery.addEventListener("change", () => {{
        updateMotionButton();
        startAutumnMotion();
      }});
    }}

    function applyTheme() {{
      const t = THEMES.find(x => x.id === currentThemeId) || THEMES[0];
      const root = document.documentElement;
      root.dataset.themeMode = currentThemeMode;
      root.style.setProperty("--accent-theme", t.primary);
      root.style.setProperty("--accent-theme-secondary", t.secondary);

      const metaTheme = document.getElementById("metaThemeColor");

      if (currentThemeMode === "autumn") {{
        root.style.setProperty("--bg-deep", "#d9cdb8");
        root.style.setProperty("--bg-card", "rgba(252, 248, 238, 0.86)");
        root.style.setProperty("--bg-card-hover", "rgba(244, 235, 216, 0.92)");
        root.style.setProperty("--border", "rgba(139, 108, 72, 0.30)");
        root.style.setProperty("--text-main", "#231c15");
        root.style.setProperty("--text-dim", "#5c4d3c");
        root.style.setProperty("--star-gold", "#c68617");
        if (metaTheme) metaTheme.setAttribute("content", "#d9cdb8");
      }} else if (currentThemeMode === "oled") {{
        root.style.setProperty("--bg-deep", "#000000");
        root.style.setProperty("--bg-card", "#0a0a0a");
        root.style.setProperty("--bg-card-hover", "#141414");
        root.style.setProperty("--border", "#222222");
        root.style.setProperty("--text-main", "#ffffff");
        root.style.setProperty("--text-dim", "#a3a3a3");
        root.style.setProperty("--star-gold", "#fbbf24");
        if (metaTheme) metaTheme.setAttribute("content", "#000000");
      }} else if (currentThemeMode === "light") {{
        root.style.setProperty("--bg-deep", "#f1f5f9");
        root.style.setProperty("--bg-card", "#ffffff");
        root.style.setProperty("--bg-card-hover", "#f8fafc");
        root.style.setProperty("--border", "#cbd5e1");
        root.style.setProperty("--text-main", "#0f172a");
        root.style.setProperty("--text-dim", "#64748b");
        root.style.setProperty("--star-gold", "#d97706");
        if (metaTheme) metaTheme.setAttribute("content", "#f1f5f9");
      }} else {{
        root.style.setProperty("--bg-deep", "#070a12");
        root.style.setProperty("--bg-card", "#101726");
        root.style.setProperty("--bg-card-hover", "#192338");
        root.style.setProperty("--border", "#22304d");
        root.style.setProperty("--text-main", "#f8fafc");
        root.style.setProperty("--text-dim", "#94a3b8");
        root.style.setProperty("--star-gold", "#fbbf24");
        if (metaTheme) metaTheme.setAttribute("content", "#101726");
      }}

      document.querySelectorAll("#themeModeGroup .theme-mode-btn").forEach(btn => {{
        btn.classList.toggle("active", btn.id === "btnMode" + currentThemeMode.charAt(0).toUpperCase() + currentThemeMode.slice(1));
      }});
      document.querySelectorAll(".swatch-circle").forEach(sw => {{
        sw.classList.toggle("active", sw.dataset.id === currentThemeId);
      }});

      const alphaStr = (autumnOpacityPct / 100).toFixed(2);
      root.style.setProperty("--autumn-card-alpha", alphaStr);
      const opacityWrap = document.getElementById("autumnOpacityWrap");
      if (opacityWrap) opacityWrap.style.display = currentThemeMode === "autumn" ? "flex" : "none";
      const opacitySlider = document.getElementById("autumnOpacitySlider");
      if (opacitySlider) opacitySlider.value = String(autumnOpacityPct);
      const opacityVal = document.getElementById("autumnOpacityVal");
      if (opacityVal) opacityVal.textContent = `${{autumnOpacityPct}}%`;

      root.style.fontSize = `${{Math.round(16 * currentTextScale * 10) / 10}}px`;
      const activeScaleId = "btnScale" + Math.round(currentTextScale * 100);
      document.querySelectorAll("#textScaleGroup .theme-mode-btn").forEach(btn => {{
        btn.classList.toggle("active", btn.id === activeScaleId);
      }});

      updateMotionButton();
      startAutumnMotion();
    }}

    function setAutumnOpacity(pct) {{
      const num = parseInt(pct, 10);
      autumnOpacityPct = Number.isFinite(num) ? Math.min(98, Math.max(45, num)) : 84;
      try {{ localStorage.setItem("pc_autumn_opacity", String(autumnOpacityPct)); }} catch(e) {{}}
      const alphaStr = (autumnOpacityPct / 100).toFixed(2);
      document.documentElement.style.setProperty("--autumn-card-alpha", alphaStr);
      const slider = document.getElementById("autumnOpacitySlider");
      if (slider) slider.value = String(autumnOpacityPct);
      const val = document.getElementById("autumnOpacityVal");
      if (val) val.textContent = `${{autumnOpacityPct}}%`;
    }}

    function setTextScale(scale) {{
      const s = parseFloat(scale);
      currentTextScale = [1.0, 1.25, 1.55].includes(s) ? s : 1.0;
      try {{ localStorage.setItem("pc_text_scale", String(currentTextScale)); }} catch(e) {{}}
      document.documentElement.style.fontSize = `${{Math.round(16 * currentTextScale * 10) / 10}}px`;
      const activeScaleId = "btnScale" + Math.round(currentTextScale * 100);
      document.querySelectorAll("#textScaleGroup .theme-mode-btn").forEach(btn => {{
        btn.classList.toggle("active", btn.id === activeScaleId);
      }});
      updateCategoryScrollButtons();
    }}

    function setThemeMode(m) {{
      currentThemeMode = m;
      try {{ localStorage.setItem("pc_theme_mode_v2", m); }} catch(e) {{}}
      applyTheme();
    }}

    function selectTheme(id) {{
      currentThemeId = id;
      try {{ localStorage.setItem("pc_theme_id_v2", id); }} catch(e) {{}}
      applyTheme();
    }}

    function toggleThemeTray() {{
      const tray = document.getElementById("themeToolTray");
      tray.style.display = tray.style.display === "none" ? "flex" : "none";
    }}

    function buildSwatchesBar() {{
      const bar = document.getElementById("swatchesBar");
      if (!bar) return;
      bar.innerHTML = THEMES.map(t => `
        <div class="swatch-circle ${{t.id === currentThemeId ? 'active' : ''}}" data-id="${{t.id}}" onclick="selectTheme('${{t.id}}')">
          <div class="swatch-split">
            <div class="swatch-split-left" style="background: ${{t.primary}};"></div>
            <div class="swatch-split-right" style="background: ${{t.secondary}};"></div>
          </div>
        </div>
      `).join("");
    }}

    const COOKER_PRESETS = [
      {{ id: "stovetop_std", label: "Stovetop (13–15 PSI)", sub: "Presto, Kuhn Rikon, Fissler, Hawkins", tier: "stovetop", psi: 15, useDialLabels: false }},
      {{ id: "tefal_trendy", label: "Tefal Secure Trendy", sub: "2-Dial Stovetop (Dial 1 / Dial 2)", tier: "stovetop", psi: 14.5, useDialLabels: true }},
      {{ id: "instant_pot", label: "Instant Pot (6–8 qt)", sub: "Duo, Pro, Ultra • 11–12 PSI / 80 kPa", tier: "electric", psi: 11.6, useDialLabels: false }},
      {{ id: "electric_std", label: "Standard Electric", sub: "Ninja Foodi, Breville, Cuisinart, Cosori", tier: "electric", psi: 11.5, useDialLabels: false }},
      {{ id: "ip_mini", label: "Instant Pot Mini (3 qt)", sub: "9–10 PSI / 70 kPa", tier: "mini", psi: 9.5, useDialLabels: false }},
      {{ id: "electric_low", label: "Low-PSI Electric", sub: "Budget / 9–10 PSI / 70 kPa", tier: "mini", psi: 9.5, useDialLabels: false }}
    ];

    let cookerConfig = {{ id: "stovetop_std", tier: "stovetop", label: "Stovetop (13–15 PSI)", psi: 15, useDialLabels: false }};
    try {{
      const savedCooker = localStorage.getItem("pc_cooker_config");
      if (savedCooker) {{
        const parsed = JSON.parse(savedCooker);
        if (parsed && (parsed.tier === "stovetop" || parsed.tier === "electric" || parsed.tier === "mini")) {{
          cookerConfig = parsed;
        }}
      }}
    }} catch(e) {{}}

    function saveCookerConfig() {{
      try {{ localStorage.setItem("pc_cooker_config", JSON.stringify(cookerConfig)); }} catch(e) {{}}
    }}

    function calibratePressureToTier(value, unit) {{
      const num = parseFloat(value);
      if (!Number.isFinite(num) || num <= 0) return null;
      const psi = unit === "kpa" ? num / 6.89476 : num;
      if (!Number.isFinite(psi) || psi < 3 || psi > 25) return null;
      const tier = psi >= 13.0 ? "stovetop" : (psi >= 10.5 ? "electric" : "mini");
      return {{ tier, psi: Math.round(psi * 10) / 10 }};
    }}

    function getTierTimeRaw(item, tier) {{
      if (tier === "electric") return item.cooker_electric_min || item.cooker_stovetop_min || "-";
      if (tier === "mini") return item.cooker_mini_min || item.cooker_electric_min || item.cooker_stovetop_min || "-";
      return item.cooker_stovetop_min || item.cooker_electric_min || "-";
    }}

    function getTierColumnTitle(tier) {{
      if (tier === "electric") return "Electric / IP";
      if (tier === "mini") return "Mini (9–10 PSI)";
      return "Stovetop";
    }}

    function setCookerTier(tier) {{
      const tierDefaults = {{
        stovetop: COOKER_PRESETS[0],
        electric: COOKER_PRESETS[2],
        mini: COOKER_PRESETS[4]
      }};
      const preset = tierDefaults[tier] || COOKER_PRESETS[0];
      cookerConfig = {{ ...preset }};
      saveCookerConfig();
      render();
    }}

    function selectCookerPreset(id) {{
      const preset = COOKER_PRESETS.find(p => p.id === id);
      if (!preset) return;
      cookerConfig = {{ ...preset }};
      saveCookerConfig();
      closeCookerModal();
      render();
    }}

    function applyCustomCooker() {{
      const valEl = document.getElementById("customPressureVal");
      const unitEl = document.getElementById("customPressureUnit");
      const nameEl = document.getElementById("customCookerName");
      const dialsEl = document.getElementById("customUseDials");
      const errEl = document.getElementById("customCookerError");

      const cal = calibratePressureToTier(valEl ? valEl.value : "", unitEl ? unitEl.value : "psi");
      if (!cal) {{
        if (errEl) errEl.textContent = "Enter a valid pressure (3–25 PSI or 21–172 kPa).";
        return;
      }}
      if (errEl) errEl.textContent = "";
      const customName = (nameEl && nameEl.value ? nameEl.value.trim() : "") || "Custom Cooker";
      cookerConfig = {{
        id: "custom",
        tier: cal.tier,
        label: `${{customName}} (${{cal.psi}} PSI)`,
        psi: cal.psi,
        useDialLabels: Boolean(dialsEl && dialsEl.checked)
      }};
      saveCookerConfig();
      closeCookerModal();
      render();
    }}

    function openCookerModal() {{
      const grid = document.getElementById("cookerPresetsGrid");
      if (grid) {{
        grid.innerHTML = COOKER_PRESETS.map(p => `
          <button type="button" class="cooker-card ${{cookerConfig.id === p.id ? 'active' : ''}}" onclick="selectCookerPreset('${{p.id}}')">
            <div class="cooker-card-title">${{p.label}}</div>
            <div class="cooker-card-sub">${{p.sub}}</div>
          </button>
        `).join("");
      }}
      const errEl = document.getElementById("customCookerError");
      if (errEl) errEl.textContent = "";
      const dialsEl = document.getElementById("customUseDials");
      if (dialsEl) dialsEl.checked = Boolean(cookerConfig.useDialLabels);
      document.getElementById("cooker-modal").style.display = "flex";
    }}

    function closeCookerModal() {{
      document.getElementById("cooker-modal").style.display = "none";
    }}

    function onCookerBackdropClick(e) {{
      if (e.target.id === "cooker-modal") closeCookerModal();
    }}

    function updateCategoryScrollButtons() {{
      const el = document.getElementById("categoryPills");
      const leftBtn = document.getElementById("catScrollLeft");
      const rightBtn = document.getElementById("catScrollRight");
      if (!el || !leftBtn || !rightBtn) return;

      const hasOverflow = el.scrollWidth > el.clientWidth + 4;
      leftBtn.style.display = hasOverflow ? "inline-flex" : "none";
      rightBtn.style.display = hasOverflow ? "inline-flex" : "none";

      const canLeft = el.scrollLeft > 4;
      const canRight = el.scrollLeft + el.clientWidth < el.scrollWidth - 4;
      leftBtn.disabled = !canLeft;
      rightBtn.disabled = !canRight;

      el.classList.toggle("fade-both", hasOverflow && canLeft && canRight);
      el.classList.toggle("fade-left", hasOverflow && canLeft && !canRight);
      el.classList.toggle("fade-right", hasOverflow && !canLeft && canRight);
    }}

    function scrollCategories(dir) {{
      const el = document.getElementById("categoryPills");
      if (!el) return;
      const delta = dir * Math.max(220, Math.round((el.clientWidth || 300) * 0.6));
      const reduced = reducedMotionQuery && reducedMotionQuery.matches;
      if (typeof el.scrollBy === "function") {{
        el.scrollBy({{ left: delta, behavior: reduced ? "auto" : "smooth" }});
      }} else {{
        el.scrollLeft += delta;
      }}
      updateCategoryScrollButtons();
    }}

    function toggleFavorite(itemId, e) {{
      e.stopPropagation();
      if (favorites.has(itemId)) {{
        favorites.delete(itemId);
      }} else {{
        favorites.add(itemId);
      }}
      try {{ localStorage.setItem("pc_favorites", JSON.stringify([...favorites])); }} catch(err) {{}}
      render();
    }}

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

    // Altitude Adjustments
    const ALTITUDES = [
      {{ feet: 0, label: "Sea Level", pct: 0 }},
      {{ feet: 3000, label: "3,000 ft", pct: 5 }},
      {{ feet: 4000, label: "4,000 ft", pct: 10 }},
      {{ feet: 5000, label: "5,000 ft", pct: 15 }},
      {{ feet: 6000, label: "6,000 ft", pct: 20 }},
      {{ feet: 7000, label: "7,000 ft", pct: 25 }},
      {{ feet: 8000, label: "8,000 ft", pct: 30 }}
    ];
    let currentAltitudeFeet = 0;
    try {{
      const savedAlt = localStorage.getItem("pc_altitude_feet");
      if (savedAlt !== null) currentAltitudeFeet = parseInt(savedAlt, 10) || 0;
    }} catch(e) {{}}

    function setAltitude(feet) {{
      currentAltitudeFeet = feet;
      try {{ localStorage.setItem("pc_altitude_feet", feet); }} catch(e) {{}}
      closeAltitudeModal();
      render();
    }}

    function openAltitudeModal() {{
      const grid = document.getElementById("altitudeOptionsGrid");
      grid.innerHTML = ALTITUDES.map(a => `
        <div class="alt-card ${{a.feet === currentAltitudeFeet ? 'active' : ''}}" onclick="setAltitude(${{a.feet}})">
          <div class="alt-card-feet">${{a.label}}</div>
          <div class="alt-card-pct">${{a.pct === 0 ? '0% Adjust' : '+' + a.pct + '%'}}</div>
        </div>
      `).join("");
      document.getElementById("altitude-modal").style.display = "flex";
    }}
    function closeAltitudeModal() {{
      document.getElementById("altitude-modal").style.display = "none";
    }}
    function onAltitudeBackdropClick(e) {{
      if (e.target.id === "altitude-modal") closeAltitudeModal();
    }}

    function formatTime(minStr, pct) {{
      if (!minStr || minStr === "-" || minStr.includes("Pint")) return minStr || "-";
      let base = minStr.replace(/min/gi, "").trim();
      if (!pct || pct === 0) return base + " min";
      let num = parseFloat(base);
      if (!isNaN(num)) {{
        let adj = Math.round(num * (1 + pct / 100));
        return `${{adj}} min (+${{pct}}%)`;
      }}
      return base + " min";
    }}

    // Smart Stemming & Search Scoring
    function stemWord(w) {{
      if (!w || w.length <= 2) return w;
      if (w.endsWith("ies") && w.length > 4) return w.slice(0, -3) + "y";
      if (w.endsWith("es") && w.length > 3) return w.slice(0, -2);
      if (w.endsWith("s") && !w.endsWith("ss") && w.length > 2) return w.slice(0, -1);
      return w;
    }}

    function calculateSearchScore(item, q, isFav, note) {{
      if (!q) return isFav ? 100 : 0;
      const rawTokens = q.split(/\\s+/).filter(Boolean);
      const stemmedTokens = rawTokens.map(stemWord);
      const name = (item.item || "").toLowerCase();
      const subtype = (item.subtype || "").toLowerCase();
      const cat = (item.category || "").toLowerCase();
      const notes = (item.notes || "").toLowerCase();
      const liquid = (item.liquid_ratio || "").toLowerCase();
      const userN = (note || "").toLowerCase();
      const corpus = `${{name}} ${{subtype}} ${{cat}} ${{notes}} ${{liquid}} ${{userN}}`;

      for (let i = 0; i < rawTokens.length; i++) {{
        const rt = rawTokens[i];
        const st = stemmedTokens[i];
        if (!corpus.includes(rt) && !corpus.includes(st)) return -1;
      }}

      let score = 0;
      if (name === q) score += 3000;
      if (name.startsWith(q) || name.startsWith(rawTokens[0])) score += 1800;
      if (isFav) score += 500;
      return score + 100;
    }}

    function getItemId(item) {{
      return `${{item.category}}|||${{item.item}}|||${{item.subtype || ''}}`;
    }}

    // Built-in Kitchen Timer
    let timerSeconds = 300;
    let timerInterval = null;
    let timerMinimized = false;
    let sharedAudioCtx = null;
    let alarmInterval = null;
    let alarmRingCount = 0;
    const ALARM_MAX_RINGS = 14;

    function formatTimerMMSS(sec) {{
      const s = Math.max(0, Math.floor(sec));
      const m = Math.floor(s / 60);
      const r = s % 60;
      return `${{String(m).padStart(2, "0")}}:${{String(r).padStart(2, "0")}}`;
    }}

    function getAlarmGainForRing(ringIndex) {{
      const idx = Math.max(0, Math.min(7, ringIndex));
      return Math.round((0.25 + (0.60 * idx) / 7) * 1000) / 1000;
    }}

    function unlockTimerAudio() {{
      try {{
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!AudioCtx) return;
        if (!sharedAudioCtx) sharedAudioCtx = new AudioCtx();
        if (sharedAudioCtx.state === "suspended" && typeof sharedAudioCtx.resume === "function") {{
          sharedAudioCtx.resume().catch(() => {{}});
        }}
      }} catch(e) {{}}
    }}

    function playTimerChime(gainLevel = 0.25) {{
      try {{
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!AudioCtx) return;
        if (!sharedAudioCtx) sharedAudioCtx = new AudioCtx();
        const ctx = sharedAudioCtx;
        if (ctx.state === "suspended" && typeof ctx.resume === "function") {{
          ctx.resume().catch(() => {{}});
        }}
        [880, 1046.5, 1318.5].forEach((freq, idx) => {{
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.type = "triangle";
          osc.frequency.value = freq;
          gain.gain.setValueAtTime(gainLevel, ctx.currentTime + idx * 0.16);
          gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + idx * 0.16 + 0.55);
          osc.connect(gain);
          gain.connect(ctx.destination);
          osc.start(ctx.currentTime + idx * 0.16);
          osc.stop(ctx.currentTime + idx * 0.16 + 0.56);
        }});
      }} catch(e) {{}}
    }}

    function stopTimerAlarm() {{
      if (alarmInterval !== null) {{
        clearInterval(alarmInterval);
        alarmInterval = null;
      }}
      alarmRingCount = 0;
      updateTimerUI();
    }}

    function startTimerAlarm() {{
      stopTimerAlarm();
      alarmRingCount = 0;
      playTimerChime(getAlarmGainForRing(alarmRingCount));
      alarmRingCount += 1;
      alarmInterval = setInterval(() => {{
        if (alarmRingCount >= ALARM_MAX_RINGS) {{
          stopTimerAlarm();
          return;
        }}
        playTimerChime(getAlarmGainForRing(alarmRingCount));
        alarmRingCount += 1;
      }}, 2500);
      updateTimerUI();
    }}

    function updateTimerUI() {{
      const txt = formatTimerMMSS(timerSeconds);
      const isRinging = alarmInterval !== null;
      const disp = document.getElementById("timerDisplay");
      if (disp) {{
        disp.textContent = txt;
        disp.classList.toggle("done", timerSeconds === 0 && timerInterval === null);
      }}
      const stopBtn = document.getElementById("timerStopAlarmBtn");
      if (stopBtn) stopBtn.style.display = isRinging ? "inline-flex" : "none";
      const startBtn = document.getElementById("timerStartBtn");
      if (startBtn) {{
        startBtn.style.display = isRinging ? "none" : "inline-flex";
        startBtn.textContent = timerInterval !== null ? "⏸ Pause" : "▶ Start";
      }}
      const pill = document.getElementById("miniTimerPill");
      const pillBtn = document.getElementById("miniTimerBtn");
      if (pillBtn) pillBtn.textContent = isRinging ? `🔔 ${{txt}}` : `⏱️ ${{txt}}`;
      if (pill) {{
        pill.style.display = timerMinimized ? "inline-flex" : "none";
        pill.classList.toggle("ringing", isRinging);
      }}
    }}

    function dismissMiniTimer() {{
      stopTimerAlarm();
      if (timerInterval !== null) {{
        clearInterval(timerInterval);
        timerInterval = null;
      }}
      timerMinimized = false;
      updateTimerUI();
    }}

    function adjustTimer(deltaSec) {{
      stopTimerAlarm();
      timerSeconds = Math.max(0, timerSeconds + deltaSec);
      updateTimerUI();
    }}

    function toggleTimerRun() {{
      stopTimerAlarm();
      if (timerInterval !== null) {{
        clearInterval(timerInterval);
        timerInterval = null;
        updateTimerUI();
        return;
      }}
      unlockTimerAudio();
      if (timerSeconds <= 0) timerSeconds = 300;
      timerInterval = setInterval(() => {{
        if (timerSeconds > 0) {{
          timerSeconds -= 1;
          updateTimerUI();
          if (timerSeconds === 0) {{
            clearInterval(timerInterval);
            timerInterval = null;
            startTimerAlarm();
          }}
        }}
      }}, 1000);
      updateTimerUI();
    }}

    function resetTimer() {{
      stopTimerAlarm();
      if (timerInterval !== null) {{
        clearInterval(timerInterval);
        timerInterval = null;
      }}
      timerSeconds = 300;
      updateTimerUI();
    }}

    function openTimerModal() {{
      timerMinimized = false;
      updateTimerUI();
      document.getElementById("timer-modal").style.display = "flex";
    }}

    function closeTimerModal() {{
      document.getElementById("timer-modal").style.display = "none";
      if (timerInterval !== null) {{
        timerMinimized = true;
        updateTimerUI();
      }}
    }}

    function minimizeTimerModal() {{
      timerMinimized = true;
      document.getElementById("timer-modal").style.display = "none";
      updateTimerUI();
    }}

    function onTimerBackdropClick(e) {{
      if (e.target.id === "timer-modal") closeTimerModal();
    }}

    function parseTimerInput(str) {{
      const s = String(str || "").trim();
      if (!s) return null;
      if (s.includes(":")) {{
        const parts = s.split(":");
        if (parts.length !== 2) return null;
        const m = parseInt(parts[0], 10);
        const sec = parseInt(parts[1], 10);
        if (!Number.isFinite(m) || !Number.isFinite(sec) || m < 0 || sec < 0 || sec > 59) return null;
        return m * 60 + sec;
      }}
      const mins = parseFloat(s);
      if (!Number.isFinite(mins) || mins < 0) return null;
      return Math.round(mins * 60);
    }}

    function startTimerEdit() {{
      if (timerInterval !== null) {{
        clearInterval(timerInterval);
        timerInterval = null;
        updateTimerUI();
      }}
      const disp = document.getElementById("timerDisplay");
      const inp = document.getElementById("timerEditInput");
      if (!disp || !inp) return;
      inp.value = formatTimerMMSS(timerSeconds);
      disp.style.display = "none";
      inp.style.display = "block";
      inp.focus();
      if (typeof inp.select === "function") inp.select();
    }}

    function commitTimerEdit() {{
      const disp = document.getElementById("timerDisplay");
      const inp = document.getElementById("timerEditInput");
      if (!disp || !inp || inp.style.display === "none") return;
      const parsed = parseTimerInput(inp.value);
      if (parsed !== null) timerSeconds = parsed;
      inp.style.display = "none";
      disp.style.display = "block";
      updateTimerUI();
    }}

    function onTimerEditKey(e) {{
      if (e.key === "Enter") {{
        e.preventDefault();
        commitTimerEdit();
      }} else if (e.key === "Escape") {{
        const disp = document.getElementById("timerDisplay");
        const inp = document.getElementById("timerEditInput");
        if (inp) inp.style.display = "none";
        if (disp) disp.style.display = "block";
      }}
    }}

    // Built-in Kitchen Calculator & Ratio Scaler
    let calcExpr = "0";
    let activeCalcTab = "calc";
    let calcMinimized = false;

    function updateMiniCalcPill() {{
      const pill = document.getElementById("miniCalcPill");
      const pillBtn = document.getElementById("miniCalcBtn");
      if (!pill) return;
      if (!calcMinimized) {{
        pill.style.display = "none";
        return;
      }}
      if (pillBtn) {{
        if (activeCalcTab === "ratio") {{
          const res = computeRatioValues();
          pillBtn.textContent = res ? `💧 ${{res.liquid}} • Total: ${{res.total}}` : "💧 Ratio Scaler";
        }} else {{
          pillBtn.textContent = `🧮 ${{calcExpr}}`;
        }}
      }}
      pill.style.display = "inline-flex";
    }}

    function dismissMiniCalc() {{
      calcMinimized = false;
      updateMiniCalcPill();
    }}

    function updateCalcDisplay() {{
      const d = document.getElementById("calcDisplay");
      if (d) d.textContent = calcExpr;
      updateMiniCalcPill();
    }}

    function calcClear() {{
      calcExpr = "0";
      updateCalcDisplay();
    }}

    function calcBack() {{
      calcExpr = calcExpr.length > 1 ? calcExpr.slice(0, -1) : "0";
      updateCalcDisplay();
    }}

    function calcPress(ch) {{
      const ops = "+-*/";
      if (calcExpr === "0" && !ops.includes(ch) && ch !== ".") {{
        calcExpr = ch === "00" ? "0" : ch;
      }} else if (ops.includes(ch) && ops.includes(calcExpr.slice(-1))) {{
        calcExpr = calcExpr.slice(0, -1) + ch;
      }} else {{
        calcExpr += ch;
      }}
      updateCalcDisplay();
    }}

    function evaluateArithmetic(expr) {{
      const tokens = expr.match(/\\d+(?:\\.\\d+)?|[+\\-*/]/g);
      if (!tokens || tokens.join("") !== expr) return null;
      const values = [];
      const ops = [];
      const prec = {{ "+": 1, "-": 1, "*": 2, "/": 2 }};
      function applyOp() {{
        const op = ops.pop();
        const b = values.pop();
        const a = values.pop();
        if (a === undefined || b === undefined) return false;
        if (op === "+") values.push(a + b);
        else if (op === "-") values.push(a - b);
        else if (op === "*") values.push(a * b);
        else if (op === "/") {{
          if (b === 0) return false;
          values.push(a / b);
        }}
        return true;
      }}
      for (const tok of tokens) {{
        if (tok in prec) {{
          while (ops.length && prec[ops[ops.length - 1]] >= prec[tok]) {{
            if (!applyOp()) return null;
          }}
          ops.push(tok);
        }} else {{
          const num = parseFloat(tok);
          if (!Number.isFinite(num)) return null;
          values.push(num);
        }}
      }}
      while (ops.length) {{
        if (!applyOp()) return null;
      }}
      if (values.length !== 1 || !Number.isFinite(values[0])) return null;
      return Math.round(values[0] * 100000) / 100000;
    }}

    function calcEquals() {{
      const res = evaluateArithmetic(calcExpr);
      calcExpr = res === null ? "Error" : String(res);
      updateCalcDisplay();
    }}

    function setCalcTab(tab) {{
      activeCalcTab = tab === "ratio" ? "ratio" : "calc";
      const isCalc = activeCalcTab === "calc";
      document.getElementById("calcTabPanel").style.display = isCalc ? "block" : "none";
      document.getElementById("ratioTabPanel").style.display = isCalc ? "none" : "block";
      document.getElementById("tabCalcBtn").classList.toggle("active", isCalc);
      document.getElementById("tabRatioBtn").classList.toggle("active", !isCalc);
      if (!isCalc) updateRatioScaler();
      updateMiniCalcPill();
    }}

    function onRatioSelectChange() {{
      const sel = document.getElementById("ratioSelect");
      const customInp = document.getElementById("ratioCustomInput");
      if (sel && sel.value !== "custom" && customInp) {{
        customInp.value = "";
      }}
      updateRatioScaler();
    }}

    function onCustomRatioInput() {{
      const sel = document.getElementById("ratioSelect");
      const customInp = document.getElementById("ratioCustomInput");
      if (sel && customInp && customInp.value.trim() !== "") {{
        sel.value = "custom";
      }}
      updateRatioScaler();
    }}

    function computeRatioValues() {{
      const amt = parseFloat((document.getElementById("ratioAmountInput") || {{}}).value);
      const selVal = (document.getElementById("ratioSelect") || {{}}).value;
      const customVal = (document.getElementById("ratioCustomInput") || {{}}).value;
      const ratio = selVal === "custom" ? parseFloat(customVal) : parseFloat(selVal);
      if (!Number.isFinite(amt) || amt < 0 || !Number.isFinite(ratio) || ratio < 0) return null;
      const liquid = Math.round(amt * ratio * 100) / 100;
      const total = Math.round((amt + liquid) * 100) / 100;
      return {{ liquid, total }};
    }}

    function updateRatioScaler() {{
      const out = document.getElementById("ratioResult");
      if (!out) return;
      const res = computeRatioValues();
      if (!res) {{
        out.textContent = "💧 Liquid: — • 🥣 Total: —";
        updateMiniCalcPill();
        return;
      }}
      out.textContent = `💧 Liquid: ${{res.liquid}} • 🥣 Total: ${{res.total}}`;
      updateMiniCalcPill();
    }}

    function openCalcModal() {{
      calcMinimized = false;
      updateCalcDisplay();
      updateRatioScaler();
      updateMiniCalcPill();
      document.getElementById("calc-modal").style.display = "flex";
    }}

    function closeCalcModal() {{
      calcMinimized = false;
      document.getElementById("calc-modal").style.display = "none";
      updateMiniCalcPill();
    }}

    function minimizeCalcModal() {{
      calcMinimized = true;
      document.getElementById("calc-modal").style.display = "none";
      updateMiniCalcPill();
    }}

    function onCalcBackdropClick(e) {{
      if (e.target.id === "calc-modal") closeCalcModal();
    }}

    // Note Modal
    function openNoteModal(item) {{
      currentModalItem = item;
      const itemId = getItemId(item);
      document.getElementById("modalItemTitle").textContent = item.item + (item.subtype ? ` (${{item.subtype}})` : '');
      document.getElementById("modalParamsBar").innerHTML = `
        <span class="badge-device">Category: ${{item.category}}</span>
        <span class="badge-device">Stovetop: ${{item.cooker_stovetop_min || '-'}}m</span>
        <span class="badge-device">Electric/IP: ${{item.cooker_electric_min || '-'}}m</span>
        <span class="badge-device">Mini 9–10 PSI: ${{item.cooker_mini_min || '-'}}m</span>
        <span class="badge-device">Release: ${{item.release_method || '-'}}</span>
      `;
      document.getElementById("modalDbNotes").innerHTML = `
        <strong>Liquid Ratio:</strong> ${{item.liquid_ratio || 'Standard liquid requirements.'}}<br><br>
        <strong>Recipe Notes:</strong> ${{item.notes || 'None'}}
      `;
      document.getElementById("modalTextarea").value = userNotes[itemId] || "";
      document.getElementById("note-modal").style.display = "flex";
    }}
    function closeNoteModal() {{
      document.getElementById("note-modal").style.display = "none";
      currentModalItem = null;
    }}
    function onModalBackdropClick(e) {{
      if (e.target.id === "note-modal") closeNoteModal();
    }}
    function isLocalServer() {{
      try {{
        const h = window.location && window.location.hostname;
        return h === "127.0.0.1" || h === "localhost";
      }} catch(e) {{
        return false;
      }}
    }}

    function syncNoteToLocalServer(itemId, note) {{
      if (!isLocalServer() || typeof fetch !== "function") return;
      fetch("/api/notes", {{
        method: "POST",
        headers: {{ "Content-Type": "application/json" }},
        body: JSON.stringify({{ item_id: itemId, note: note }})
      }}).catch(() => {{}});
    }}

    function syncNotesFromLocalServer() {{
      if (!isLocalServer() || typeof fetch !== "function") return;
      fetch("/api/notes")
        .then(r => r.ok ? r.json() : null)
        .then(serverNotes => {{
          if (!serverNotes || typeof serverNotes !== "object") return;
          userNotes = {{ ...userNotes, ...serverNotes }};
          try {{ localStorage.setItem("pc_user_notes", JSON.stringify(userNotes)); }} catch(e) {{}}
          render();
        }})
        .catch(() => {{}});
    }}

    function saveCurrentNote() {{
      if (!currentModalItem) return;
      const itemId = getItemId(currentModalItem);
      const val = document.getElementById("modalTextarea").value.trim();
      if (val) {{
        userNotes[itemId] = val;
      }} else {{
        delete userNotes[itemId];
      }}
      try {{ localStorage.setItem("pc_user_notes", JSON.stringify(userNotes)); }} catch(e) {{}}
      syncNoteToLocalServer(itemId, val);
      closeNoteModal();
      render();
    }}
    function deleteCurrentNote() {{
      if (!currentModalItem) return;
      const itemId = getItemId(currentModalItem);
      delete userNotes[itemId];
      try {{ localStorage.setItem("pc_user_notes", JSON.stringify(userNotes)); }} catch(e) {{}}
      syncNoteToLocalServer(itemId, "");
      closeNoteModal();
      render();
    }}

    // Render loop
    function render() {{
      const q = currentQuery.trim().toLowerCase();
      const alt = ALTITUDES.find(a => a.feet === currentAltitudeFeet) || ALTITUDES[0];
      const altPct = alt.pct;
      document.getElementById("altitudeBadgeBtn").textContent = `📍 ${{alt.label}} (${{altPct}}% Alt. Adjust) ⚙️`;

      const badgeEmoji = cookerConfig.tier === "electric" ? "⚡" : (cookerConfig.tier === "mini" ? "🔌" : "🍳");
      const cookerBadge = document.getElementById("cookerBadgeBtn");
      if (cookerBadge) cookerBadge.textContent = `${{badgeEmoji}} ${{cookerConfig.label}} ⚙️`;

      const tierStovetopBtn = document.getElementById("tierStovetopBtn");
      const tierElectricBtn = document.getElementById("tierElectricBtn");
      const tierMiniBtn = document.getElementById("tierMiniBtn");
      if (tierStovetopBtn) tierStovetopBtn.classList.toggle("active", cookerConfig.tier === "stovetop");
      if (tierElectricBtn) tierElectricBtn.classList.toggle("active", cookerConfig.tier === "electric");
      if (tierMiniBtn) tierMiniBtn.classList.toggle("active", cookerConfig.tier === "mini");

      const thTime = document.getElementById("thTime");
      if (thTime) thTime.textContent = getTierColumnTitle(cookerConfig.tier);
      const thDial = document.getElementById("thDial");
      if (thDial) thDial.textContent = cookerConfig.useDialLabels ? "Dial" : "Pressure";

      const legendLow = document.getElementById("legendLowPill");
      const legendHigh = document.getElementById("legendHighPill");
      if (legendLow) legendLow.textContent = cookerConfig.useDialLabels ? "Dial 1" : "Low";
      if (legendHigh) legendHigh.textContent = cookerConfig.useDialLabels ? "Dial 2" : "High";

      // Category Pills
      const foodItems = ITEMS.filter(it => it.category !== "Altitude Adjustments");
      const counts = {{ "ALL": foodItems.length }};
      foodItems.forEach(it => {{
        counts[it.category] = (counts[it.category] || 0) + 1;
      }});

      let staplesCount = 0;
      foodItems.forEach(it => {{
        if (favorites.has(getItemId(it))) staplesCount++;
      }});

      const categories = [
        "Beans & Legumes", "Meat & Poultry", "Vegetables",
        "Rice", "Grains & Oats", "Fish & Seafood", "Fruit",
        "Eggs", "Pressure Canning"
      ];

      const pillsHtml = `
        <button class="pill ${{currentCategory === 'STAPLES' ? 'active' : ''}}" onclick="selectCategory('STAPLES')">
          ${{STAR_GOLD_SVG}} My Staples <span class="pill-count">${{staplesCount}}</span>
        </button>
        <button class="pill ${{currentCategory === 'ALL' ? 'active' : ''}}" onclick="selectCategory('ALL')">
          All Items <span class="pill-count">${{counts['ALL']}}</span>
        </button>
        ${{categories.map(c => `
          <button class="pill ${{currentCategory === c ? 'active' : ''}}" onclick="selectCategory('${{c}}')">
            ${{c}} <span class="pill-count">${{counts[c] || 0}}</span>
          </button>
        `).join("")}}
      `;
      const pillsEl = document.getElementById("categoryPills");
      const prevScrollLeft = pillsEl ? pillsEl.scrollLeft : 0;
      pillsEl.innerHTML = pillsHtml;
      if (pillsEl) pillsEl.scrollLeft = prevScrollLeft;
      updateCategoryScrollButtons();

      // Filter and score
      let scored = [];
      foodItems.forEach(it => {{
        const itemId = getItemId(it);
        const isFav = favorites.has(itemId);
        const uNote = userNotes[itemId] || "";

        if (!q) {{
          if (currentCategory === "STAPLES" && !isFav) return;
          if (currentCategory !== "ALL" && currentCategory !== "STAPLES" && it.category !== currentCategory) return;
        }}

        const score = calculateSearchScore(it, q, isFav, uNote);
        if (score >= 0) scored.push({{ item: it, score, isFav, uNote }});
      }});

      if (q) {{
        scored.sort((a, b) => b.score - a.score);
      }}

      const tbody = document.getElementById("tableBody");
      tbody.innerHTML = scored.map(s => {{
        const it = s.item;
        const itemId = getItemId(it);
        const timeText = formatTime(getTierTimeRaw(it, cookerConfig.tier), altPct);
        let dialClass = "dial-either";
        let dialLabel = cookerConfig.useDialLabels ? "High / Low" : "Either";
        const d = (it.pressure_level || "").toLowerCase();
        if (d.includes("high") || d.includes("15") || d.includes("dial 2")) {{
          dialClass = "dial-high";
          dialLabel = cookerConfig.useDialLabels ? "Dial 2" : "High";
        }} else if (d.includes("low") || d.includes("dial 1")) {{
          dialClass = "dial-low";
          dialLabel = cookerConfig.useDialLabels ? "Dial 1" : "Low";
        }}

        return `
          <tr>
            <td class="star-cell ${{s.isFav ? 'fav' : ''}}" onclick="toggleFavorite('${{itemId}}', event)">
              ${{s.isFav ? STAR_GOLD_SVG : '☆'}}
            </td>
            <td class="col-item">
              <div class="item-name">${{it.item}}</div>
              ${{it.subtype ? `<div class="item-subtype">${{it.subtype}}</div>` : ''}}
              ${{(currentCategory === 'ALL' || q) ? `<div class="category-badge-pill">${{it.category}}</div>` : ''}}
            </td>
            <td class="col-time">${{timeText}}</td>
            <td class="col-dial"><span class="legend-pill ${{dialClass}}">${{dialLabel}}</span></td>
            <td class="col-release">${{it.release_method || '-'}}</td>
            <td class="col-notes" onclick="openNoteModalById('${{itemId}}')" title="${{s.uNote ? 'Edit note' : 'Add note'}}">
              ${{it.liquid_ratio ? `<div>💧 ${{it.liquid_ratio}}</div>` : ''}}
              ${{it.notes ? `<div style="margin-top: 3px;">${{it.notes}}</div>` : ''}}
              ${{s.uNote ? `<div class="custom-note-badge">📝 ${{s.uNote}}</div>` : ''}}
              <span class="note-row-cue ${{s.uNote ? 'has-note' : ''}}" aria-hidden="true">${{s.uNote ? QUILL_SVG : '+ Note'}}</span>
            </td>
          </tr>
        `;
      }}).join("");
    }}

    const STAR_GOLD_SVG = `<svg class="gold-star-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.4l2.92 5.92 6.53.95-4.72 4.6 1.11 6.5L12 17.3l-5.84 3.07 1.11-6.5-4.72-4.6 6.53-.95L12 2.4z" fill="url(#pcGoldStarGrad)" stroke="#b45309" stroke-width="1.2" stroke-linejoin="round"/></svg>`;

    const QUILL_SVG = `<svg class="quill-icon" viewBox="0 0 28 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M25.5 2.5C20.5 3.2 15.5 7.2 12.2 12.6L14.5 13.8L10.6 15.4C8.9 18.5 7.8 21.6 7.3 24.4L10.8 23.2L13.4 20.6C18.6 18.4 23.8 11.8 25.5 2.5Z" fill="currentColor"/><path d="M7.6 24.2L3.2 33.4L10.6 26.8L8.8 25.2L7.6 24.2Z" fill="currentColor" opacity="0.88"/><path d="M5.4 29.8L23.2 5.4" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" opacity="0.55"/></svg>`;

    function openNoteModalById(id) {{
      const found = ITEMS.find(it => getItemId(it) === id);
      if (found) openNoteModal(found);
    }}

    document.getElementById("searchInput").addEventListener("input", (e) => {{
      currentQuery = e.target.value;
      document.getElementById("clearBtn").style.display = currentQuery ? "block" : "none";
      render();
    }});
    document.getElementById("categoryPills").addEventListener("scroll", updateCategoryScrollButtons);
    window.addEventListener("resize", updateCategoryScrollButtons);

    buildSwatchesBar();
    applyTheme();
    render();
    syncNotesFromLocalServer();
  </script>
</body>
</html>
"""

    with open(MOBILE_OUT, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Also mirror to root index.html for zero-config GitHub Pages hosting
    shutil.copy(MOBILE_OUT, ROOT_INDEX_OUT)

    print(f"✅ Generated Sister's iPad / Mobile Web App: {MOBILE_OUT}")
    print(f"✅ Mirrored to root index.html for GitHub Pages: {ROOT_INDEX_OUT}")

if __name__ == "__main__":
    main()
