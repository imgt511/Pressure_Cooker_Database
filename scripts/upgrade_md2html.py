#!/usr/bin/env python3
"""
Upgrade /Users/weightless/MUSTA_DEVELOPMENT/JsonHtmlTransition/json_html_converter.py
to include the Google Chrome style Theme Tool Tray across all generated standing HTML views.
"""

import sys

def main():
    target_path = '/Users/weightless/MUSTA_DEVELOPMENT/JsonHtmlTransition/json_html_converter.py'
    with open(target_path, 'r', encoding='utf-8') as f:
        text = f.read()

    # 1. Add CSS for Theme Tool Tray to SHARED_HEAD_CSS
    tray_css = """
    /* Google Chrome Style Theme Tool Tray */
    .theme-tool-tray {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px 20px;
      margin-bottom: 24px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25);
      transition: background 0.2s ease, border-color 0.2s ease;
    }

    .tray-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .tray-title {
      font-size: calc(13px * var(--font-scale));
      font-weight: 700;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .tray-controls {
      display: flex;
      align-items: center;
      gap: 16px;
      flex-wrap: wrap;
    }

    .mode-toggle-group {
      display: inline-flex;
      background: var(--bg);
      padding: 4px;
      border-radius: 8px;
      border: 1px solid var(--border);
      gap: 4px;
    }

    .theme-mode-btn {
      background: transparent;
      border: none;
      color: var(--muted);
      font-size: calc(12px * var(--font-scale));
      font-weight: 700;
      padding: 6px 12px;
      border-radius: 6px;
      cursor: pointer;
      transition: all 0.2s ease;
      font-family: inherit;
    }

    .theme-mode-btn:hover {
      color: var(--text);
    }

    .theme-mode-btn.active {
      background: var(--card-bg);
      color: var(--accent);
      box-shadow: 0 2px 8px rgba(0,0,0,0.3);
    }

    .swatches-bar {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .swatch-item {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 4px;
      cursor: pointer;
    }

    .swatch-circle {
      width: 28px;
      height: 28px;
      border-radius: 50%;
      border: 2px solid transparent;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.4);
      transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .swatch-item:hover .swatch-circle {
      transform: scale(1.18);
    }

    .swatch-circle.active {
      border-color: #ffffff;
      box-shadow: 0 0 12px var(--accent-glow);
      transform: scale(1.15);
    }

    .swatch-label {
      font-size: 10px;
      color: var(--muted);
      font-weight: 600;
      white-space: nowrap;
    }
"""

    css_marker = 'SHARED_HEAD_CSS = """'
    if css_marker not in text:
        print("css_marker not found")
        sys.exit(1)
    text = text.replace(css_marker, css_marker + tray_css, 1)

    # 2. Add THEME_TOOL_TRAY_HTML constant before HtmlStatusRenderer
    theme_tray_constant = '''THEME_TOOL_TRAY_HTML = """  <!-- Google Chrome Style Theme Tool Tray -->
  <div class="theme-tool-tray" id="themeToolTray">
    <div class="tray-header">
      <div class="tray-title">
        <span>🎨</span> Customize Appearance & Color Palette
      </div>
      <button class="btn" onclick="toggleThemeTray()" style="padding: 4px 10px; font-size: 12px; cursor: pointer;">
        ▲ Hide Tray
      </button>
    </div>

    <div class="tray-controls">
      <!-- Display Mode Buttons -->
      <div class="mode-toggle-group">
        <button class="theme-mode-btn" id="btnModeDark" onclick="setThemeMode('dark')">🌙 Dark</button>
        <button class="theme-mode-btn" id="btnModeOled" onclick="setThemeMode('oled')">⬛ True OLED</button>
        <button class="theme-mode-btn" id="btnModeLight" onclick="setThemeMode('light')">☀️ Light</button>
      </div>

      <!-- 8 Chrome Two-Tone Swatches -->
      <div class="swatches-bar" id="swatchesBar">
        <!-- Injected dynamically via JavaScript -->
      </div>
    </div>
  </div>
"""

'''
    class_marker = 'class HtmlStatusRenderer:'
    if class_marker not in text:
        print("class_marker not found")
        sys.exit(1)
    text = text.replace(class_marker, theme_tray_constant + class_marker, 1)

    # 3. Add Theme JS Engine to SHARED_SCRIPT_JS
    theme_js = """
    // ============================================================
    // GOOGLE CHROME STYLE THEME ENGINE
    // ============================================================
    const PALETTES = [
      {
        id: "phosphor",
        name: "Phosphor Green",
        accent: "#3fb950",
        secondary: "#86efac",
        dark:  { bgDeep: "#090d12", bgCard: "#121820", bgHover: "#18222d", border: "#263342", text: "#f0f6fc", dim: "#8b9bb0" },
        oled:  { bgDeep: "#000000", bgCard: "#09120c", bgHover: "#0e1f14", border: "#163a23", text: "#ffffff", dim: "#86efac" },
        light: { bgDeep: "#f0fdf4", bgCard: "#ffffff", bgHover: "#dcfce7", border: "#bbf7d0", text: "#14532d", dim: "#16a34a" }
      },
      {
        id: "cobalt",
        name: "Cobalt Blue",
        accent: "#3b82f6",
        secondary: "#93c5fd",
        dark:  { bgDeep: "#060e1d", bgCard: "#0c1a33", bgHover: "#122444", border: "#1d396d", text: "#eff6ff", dim: "#93c5fd" },
        oled:  { bgDeep: "#000000", bgCard: "#081224", bgHover: "#0f1f3d", border: "#193361", text: "#ffffff", dim: "#93c5fd" },
        light: { bgDeep: "#eff6ff", bgCard: "#ffffff", bgHover: "#dbeafe", border: "#bfdbfe", text: "#1e3a8a", dim: "#2563eb" }
      },
      {
        id: "amber",
        name: "Warm Amber",
        accent: "#f59e0b",
        secondary: "#fcd34d",
        dark:  { bgDeep: "#140e04", bgCard: "#241808", bgHover: "#33230c", border: "#523a15", text: "#fffbeb", dim: "#fcd34d" },
        oled:  { bgDeep: "#000000", bgCard: "#191004", bgHover: "#261a08", border: "#453010", text: "#ffffff", dim: "#fcd34d" },
        light: { bgDeep: "#fffbeb", bgCard: "#ffffff", bgHover: "#fef3c7", border: "#fde68a", text: "#78350f", dim: "#d97706" }
      },
      {
        id: "amethyst",
        name: "Amethyst Purple",
        accent: "#a855f7",
        secondary: "#d8b4fe",
        dark:  { bgDeep: "#0f061b", bgCard: "#1b0c2e", bgHover: "#271241", border: "#431e71", text: "#faf5ff", dim: "#d8b4fe" },
        oled:  { bgDeep: "#000000", bgCard: "#130722", bgHover: "#200d38", border: "#37185c", text: "#ffffff", dim: "#d8b4fe" },
        light: { bgDeep: "#faf5ff", bgCard: "#ffffff", bgHover: "#f3e8ff", border: "#e9d5ff", text: "#581c87", dim: "#9333ea" }
      },
      {
        id: "sunset",
        name: "Sunset Orange",
        accent: "#f97316",
        secondary: "#fdba74",
        dark:  { bgDeep: "#150803", bgCard: "#251007", bgHover: "#36170b", border: "#592613", text: "#fff7ed", dim: "#fdba74" },
        oled:  { bgDeep: "#000000", bgCard: "#1a0904", bgHover: "#291007", border: "#481e0e", text: "#ffffff", dim: "#fdba74" },
        light: { bgDeep: "#fff7ed", bgCard: "#ffffff", bgHover: "#ffedd5", border: "#fed7aa", text: "#7c2d12", dim: "#ea580c" }
      },
      {
        id: "crimson",
        name: "Crimson Red",
        accent: "#f43f5e",
        secondary: "#fda4af",
        dark:  { bgDeep: "#140508", bgCard: "#22090e", bgHover: "#2f0e15", border: "#4e1723", text: "#fff1f2", dim: "#fda4af" },
        oled:  { bgDeep: "#000000", bgCard: "#19060a", bgHover: "#260a10", border: "#44111d", text: "#ffffff", dim: "#fda4af" },
        light: { bgDeep: "#fff1f2", bgCard: "#ffffff", bgHover: "#ffe4e6", border: "#fecdd3", text: "#881337", dim: "#9f1239" }
      },
      {
        id: "cyan",
        name: "Electric Cyan",
        accent: "#06b6d4",
        secondary: "#67e8f9",
        dark:  { bgDeep: "#041116", bgCard: "#091e26", bgHover: "#0e2a36", border: "#174758", text: "#ecfeff", dim: "#67e8f9" },
        oled:  { bgDeep: "#000000", bgCard: "#06151c", bgHover: "#0b232e", border: "#123c4a", text: "#ffffff", dim: "#67e8f9" },
        light: { bgDeep: "#ecfeff", bgCard: "#ffffff", bgHover: "#cffafe", border: "#a5f3fc", text: "#164e63", dim: "#0891b2" }
      },
      {
        id: "slate",
        name: "Graphite Slate",
        accent: "#94a3b8",
        secondary: "#cbd5e1",
        dark:  { bgDeep: "#0b0f14", bgCard: "#141b23", bgHover: "#1e2632", border: "#2e3a4a", text: "#f8fafc", dim: "#94a3b8" },
        oled:  { bgDeep: "#000000", bgCard: "#0e1217", bgHover: "#171d25", border: "#242b36", text: "#ffffff", dim: "#94a3b8" },
        light: { bgDeep: "#f8fafc", bgCard: "#ffffff", bgHover: "#f1f5f9", border: "#cbd5e1", text: "#0f172a", dim: "#475569" }
      }
    ];

    let currentThemeMode = "dark";
    let currentPaletteId = "phosphor";
    let themeTrayVisible = true;

    try {
      const savedTheme = localStorage.getItem("musta_standing_view_theme");
      if (savedTheme) {
        const parsed = JSON.parse(savedTheme);
        if (parsed.mode) currentThemeMode = parsed.mode;
        if (parsed.palette) currentPaletteId = parsed.palette;
        if (parsed.trayVisible !== undefined) themeTrayVisible = parsed.trayVisible;
      }
    } catch(e) {}

    function applyTheme() {
      const root = document.documentElement;
      const pal = PALETTES.find(p => p.id === currentPaletteId) || PALETTES[0];
      const modeKey = (currentThemeMode === "oled" || currentThemeMode === "light") ? currentThemeMode : "dark";
      const cfg = pal[modeKey];

      root.style.setProperty("--bg", cfg.bgDeep);
      root.style.setProperty("--card-bg", cfg.bgCard);
      root.style.setProperty("--card-hover", cfg.bgHover);
      root.style.setProperty("--border", cfg.border);
      root.style.setProperty("--text", cfg.text);
      root.style.setProperty("--muted", cfg.dim);
      root.style.setProperty("--accent", pal.accent);
      root.style.setProperty("--accent-glow", pal.accent + "55");

      const btnDark = document.getElementById("btnModeDark");
      const btnOled = document.getElementById("btnModeOled");
      const btnLight = document.getElementById("btnModeLight");
      if (btnDark) btnDark.classList.toggle("active", currentThemeMode === "dark");
      if (btnOled) btnOled.classList.toggle("active", currentThemeMode === "oled");
      if (btnLight) btnLight.classList.toggle("active", currentThemeMode === "light");

      buildSwatchesBar();

      const tray = document.getElementById("themeToolTray");
      if (tray) {
        tray.style.display = themeTrayVisible ? "flex" : "none";
      }

      try {
        localStorage.setItem("musta_standing_view_theme", JSON.stringify({
          mode: currentThemeMode,
          palette: currentPaletteId,
          trayVisible: themeTrayVisible
        }));
      } catch(e) {}
    }

    function setThemeMode(mode) {
      currentThemeMode = mode;
      applyTheme();
    }

    function setPalette(palId) {
      currentPaletteId = palId;
      applyTheme();
    }

    function toggleThemeTray() {
      themeTrayVisible = !themeTrayVisible;
      const tray = document.getElementById("themeToolTray");
      if (tray) {
        tray.style.display = themeTrayVisible ? "flex" : "none";
      }
      try {
        const saved = JSON.parse(localStorage.getItem("musta_standing_view_theme") || "{}");
        saved.trayVisible = themeTrayVisible;
        localStorage.setItem("musta_standing_view_theme", JSON.stringify(saved));
      } catch(e) {}
    }

    function buildSwatchesBar() {
      const bar = document.getElementById("swatchesBar");
      if (!bar) return;
      const modeKey = (currentThemeMode === "oled" || currentThemeMode === "light") ? currentThemeMode : "dark";
      bar.innerHTML = PALETTES.map(p => {
        const bgPreview = p[modeKey].bgCard;
        const isActive = p.id === currentPaletteId;
        return `
          <div class="swatch-item" onclick="setPalette('${p.id}')" title="${p.name}">
            <div class="swatch-circle ${isActive ? 'active' : ''}" data-id="${p.id}" style="background: linear-gradient(135deg, ${p.accent} 50%, ${bgPreview} 50%);"></div>
            <span class="swatch-label">${p.name}</span>
          </div>
        `;
      }).join("");
    }

    window.addEventListener('DOMContentLoaded', () => {
      applyTheme();
    });
"""

    js_marker = 'SHARED_SCRIPT_JS = """'
    if js_marker not in text:
        print("js_marker not found")
        sys.exit(1)
    text = text.replace(js_marker, js_marker + theme_js, 1)

    # 4. Update HtmlStatusRenderer.TEMPLATE
    # Add Customize button in controls-group, and add {theme_tool_tray_html} after </header>
    old_status_header = '''    <div class="controls-group">
      <button class="btn dist-btn" onclick="setDistance('4ft', this)">4 ft Close</button>
      <button class="btn dist-btn" onclick="setDistance('7ft', this)">7.6 ft Sitting</button>
      <button class="btn dist-btn active" onclick="setDistance('11ft', this)">11 ft Standing</button>
      <a href="PROJECT_STATUS.md" class="btn btn-action" target="_blank">📄 View Source .md</a>
    </div>
  </header>'''

    new_status_header = '''    <div class="controls-group">
      <button class="btn btn-action" id="customizeToggleBtn" onclick="toggleThemeTray()">🎨 Customize Theme</button>
      <button class="btn dist-btn" onclick="setDistance('4ft', this)">4 ft Close</button>
      <button class="btn dist-btn" onclick="setDistance('7ft', this)">7.6 ft Sitting</button>
      <button class="btn dist-btn active" onclick="setDistance('11ft', this)">11 ft Standing</button>
      <a href="PROJECT_STATUS.md" class="btn btn-action" target="_blank">📄 View Source .md</a>
    </div>
  </header>

{theme_tool_tray_html}'''

    if old_status_header not in text:
        print("old_status_header not found")
        sys.exit(1)
    text = text.replace(old_status_header, new_status_header, 1)

    # 5. Update HtmlStatusRenderer.render to pass theme_tool_tray_html
    old_status_format = '''        return cls.TEMPLATE.format(
            shared_head_css=SHARED_HEAD_CSS,
            shared_script_js=SHARED_SCRIPT_JS,
            escaped_project=escaped_project,'''

    new_status_format = '''        return cls.TEMPLATE.format(
            shared_head_css=SHARED_HEAD_CSS,
            shared_script_js=SHARED_SCRIPT_JS,
            theme_tool_tray_html=THEME_TOOL_TRAY_HTML,
            escaped_project=escaped_project,'''

    if old_status_format not in text:
        print("old_status_format not found")
        sys.exit(1)
    text = text.replace(old_status_format, new_status_format, 1)

    # 6. Update MarkdownDocumentRenderer.TEMPLATE
    old_doc_header = '''    <div class="controls-group">
      <button class="btn dist-btn" onclick="setDistance('4ft', this)">4 ft Close</button>
      <button class="btn dist-btn" onclick="setDistance('7ft', this)">7.6 ft Sitting</button>
      <button class="btn dist-btn active" onclick="setDistance('11ft', this)">11 ft Standing</button>
      <a href="{escaped_raw_filename}" class="btn btn-action" target="_blank">📄 View Source .md</a>
    </div>
  </header>'''

    new_doc_header = '''    <div class="controls-group">
      <button class="btn btn-action" id="customizeToggleBtn" onclick="toggleThemeTray()">🎨 Customize Theme</button>
      <button class="btn dist-btn" onclick="setDistance('4ft', this)">4 ft Close</button>
      <button class="btn dist-btn" onclick="setDistance('7ft', this)">7.6 ft Sitting</button>
      <button class="btn dist-btn active" onclick="setDistance('11ft', this)">11 ft Standing</button>
      <a href="{escaped_raw_filename}" class="btn btn-action" target="_blank">📄 View Source .md</a>
    </div>
  </header>

{theme_tool_tray_html}'''

    if old_doc_header not in text:
        print("old_doc_header not found")
        sys.exit(1)
    text = text.replace(old_doc_header, new_doc_header, 1)

    # 7. Update MarkdownDocumentRenderer.render to pass theme_tool_tray_html
    old_doc_format = '''        return cls.TEMPLATE.format(
            shared_head_css=SHARED_HEAD_CSS,
            shared_script_js=SHARED_SCRIPT_JS,
            mermaid_script=cls.MERMAID_SCRIPT'''

    new_doc_format = '''        return cls.TEMPLATE.format(
            shared_head_css=SHARED_HEAD_CSS,
            shared_script_js=SHARED_SCRIPT_JS,
            theme_tool_tray_html=THEME_TOOL_TRAY_HTML,
            mermaid_script=cls.MERMAID_SCRIPT'''

    if old_doc_format not in text:
        print("old_doc_format not found")
        sys.exit(1)
    text = text.replace(old_doc_format, new_doc_format, 1)

    with open(target_path, 'w', encoding='utf-8') as f:
        f.write(text)

    print("Successfully upgraded json_html_converter.py with Google Chrome theme engine!")

if __name__ == '__main__':
    main()
