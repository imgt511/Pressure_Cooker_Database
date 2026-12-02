#!/usr/bin/env python3
"""
Patch generate_html.py with comprehensive Google Chrome style theme palettes:
- Every palette dynamically updates --bg-deep, --bg-card, --bg-card-hover, --border,
  --text-main, --text-dim, and --accent-theme across all three modes (dark, light, oled).
- Swatches bar dynamically displays two-tone circles showing accent + matching background.
"""

import sys

def main():
    path = '/Users/weightless/MUSTA_DEVELOPMENT/Pressure_Cooker_Database/scripts/generate_html.py'
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()

    # Search for PALETTES definition up to applyTheme
    old_theme_chunk = '''    const PALETTES = [
      {{ id: "tefal", name: "Tefal Red", c1: "#e11d48", c2: "#38bdf8" }},
      {{ id: "cobalt", name: "Cobalt", c1: "#2563eb", c2: "#38bdf8" }},
      {{ id: "amber", name: "Amber", c1: "#f59e0b", c2: "#fbbf24" }},
      {{ id: "emerald", name: "Emerald", c1: "#10b981", c2: "#34d399" }},
      {{ id: "amethyst", name: "Amethyst", c1: "#8b5cf6", c2: "#c084fc" }},
      {{ id: "sunset", name: "Sunset", c1: "#ea580c", c2: "#fb923c" }},
      {{ id: "cyan", name: "Cyan", c1: "#06b6d4", c2: "#67e8f9" }},
      {{ id: "slate", name: "Slate", c1: "#64748b", c2: "#94a3b8" }}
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

      if (currentThemeMode === "light") {{
        root.style.setProperty("--bg-deep", "#f1f5f9");
        root.style.setProperty("--bg-card", "#ffffff");
        root.style.setProperty("--bg-card-hover", "#f8fafc");
        root.style.setProperty("--border", "#cbd5e1");
        root.style.setProperty("--text-main", "#0f172a");
        root.style.setProperty("--text-dim", "#64748b");
      }} else if (currentThemeMode === "oled") {{
        root.style.setProperty("--bg-deep", "#000000");
        root.style.setProperty("--bg-card", "#080b12");
        root.style.setProperty("--bg-card-hover", "#121824");
        root.style.setProperty("--border", "#1e293b");
        root.style.setProperty("--text-main", "#ffffff");
        root.style.setProperty("--text-dim", "#94a3b8");
      }} else {{
        root.style.setProperty("--bg-deep", "#070a12");
        root.style.setProperty("--bg-card", "#101726");
        root.style.setProperty("--bg-card-hover", "#192338");
        root.style.setProperty("--border", "#22304d");
        root.style.setProperty("--text-main", "#f8fafc");
        root.style.setProperty("--text-dim", "#94a3b8");
      }}

      root.style.setProperty("--accent-theme", pal.c1);
      root.style.setProperty("--accent-theme-secondary", pal.c2);

      const btnDark = document.getElementById("btnModeDark");
      const btnOled = document.getElementById("btnModeOled");
      const btnLight = document.getElementById("btnModeLight");
      if (btnDark) btnDark.classList.toggle("active", currentThemeMode === "dark");
      if (btnOled) btnOled.classList.toggle("active", currentThemeMode === "oled");
      if (btnLight) btnLight.classList.toggle("active", currentThemeMode === "light");

      document.querySelectorAll(".swatch-circle").forEach(sw => {{
        sw.classList.toggle("active", sw.dataset.id === currentPaletteId);
      }});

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
    }}'''

    new_theme_chunk = '''    const PALETTES = [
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
    }}'''

    if old_theme_chunk not in text:
        print("Theme chunk not found!")
        sys.exit(1)

    text = text.replace(old_theme_chunk, new_theme_chunk, 1)

    # Now update buildSwatchesBar to render two-tone split swatches with accent + card background
    old_swatches_func = '''    function buildSwatchesBar() {{
      const bar = document.getElementById("swatchesBar");
      if (!bar) return;
      bar.innerHTML = PALETTES.map(p => `
        <div class="swatch-item" onclick="setPalette('${{p.id}}')" title="${{p.name}}">
          <div class="swatch-circle ${{p.id === currentPaletteId ? 'active' : ''}}" data-id="${{p.id}}" style="background: linear-gradient(135deg, ${{p.c1}} 50%, ${{p.c2}} 50%);"></div>
          <span class="swatch-label">${{p.name}}</span>
        </div>
      `).join("");
    }}'''

    new_swatches_func = '''    function buildSwatchesBar() {{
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
    }}'''

    if old_swatches_func not in text:
        print("Swatches func not found!")
        sys.exit(1)

    text = text.replace(old_swatches_func, new_swatches_func, 1)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)

    print("Successfully patched generate_html.py with dynamic background palettes!")

if __name__ == '__main__':
    main()
