#!/usr/bin/env python3
import sys

def main():
    path = '/Users/weightless/MUSTA_DEVELOPMENT/Pressure_Cooker_Database/scripts/generate_html.py'
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()

    old_target = """    function buildSwatchesBar() {{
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
    }}"""

    new_target = """    function buildSwatchesBar() {{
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
    }}"""

    if old_target not in text:
        print("Target not found!")
        sys.exit(1)

    text = text.replace(old_target, new_target, 1)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)

    print("Replaced buildSwatchesBar with escaped braces successfully!")

if __name__ == '__main__':
    main()
