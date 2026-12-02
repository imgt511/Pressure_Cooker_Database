#!/usr/bin/env python3
"""
Patch generate_html.py:
1. Exclude 'Altitude Adjustments' from All Items and category list.
2. Add dedicated Altitude Adjustment button in header.
3. Add Altitude modal with dynamic calculation of cooking times.
"""

import sys

def main():
    path = '/Users/weightless/MUSTA_DEVELOPMENT/Pressure_Cooker_Database/scripts/generate_html.py'
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()

    # 1. Update CSS
    old_css_hook = '''    .badge-sea {{
      background: rgba(16, 185, 129, 0.15);
      border: 1px solid rgba(16, 185, 129, 0.4);
      color: #34d399;
      padding: 2px 8px;
      border-radius: 6px;
      font-weight: 700;
      font-size: 0.75rem;
    }}'''

    new_css = '''    .badge-sea {{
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
    }}'''

    if old_css_hook not in text:
        print("CSS hook not found")
        sys.exit(1)
    text = text.replace(old_css_hook, new_css, 1)

    # 2. Update Header
    old_header_hook = '''          <div class="subtitle">
            <span class="badge-device">🍳 Tefal Secure Trendy 6L Stovetop</span>
            <span class="badge-sea">📍 Sea Level (0% Alt. Adjust)</span>
            <span>• 419 Items</span>
          </div>'''

    new_header = '''          <div class="subtitle">
            <span class="badge-device">🍳 Tefal Secure Trendy 6L Stovetop</span>
            <button class="badge-sea-btn" id="altitudeBadgeBtn" onclick="openAltitudeModal()" title="View or adjust cooking elevation">
              📍 Sea Level (0% Alt. Adjust) ⚙️
            </button>
            <span>• <span id="headerTotalItems">411</span> Ingredients</span>
          </div>'''

    if old_header_hook not in text:
        print("Header hook not found")
        sys.exit(1)
    text = text.replace(old_header_hook, new_header, 1)

    text = text.replace('Browse All 419 Ingredients', 'Browse All Ingredients')

    # 3. Add Altitude Modal markup
    old_modal_hook = '''  <!-- 9-Foot OLED Inspector Modal -->'''

    new_alt_modal = '''  <!-- Altitude Adjustment Modal -->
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

  <!-- 9-Foot OLED Inspector Modal -->'''

    if old_modal_hook not in text:
        print("Modal hook not found")
        sys.exit(1)
    text = text.replace(old_modal_hook, new_alt_modal, 1)

    # 4. Add altitude state and functions
    alt_js = '''    const ALTITUDES = [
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
'''

    old_pills_hook = '''    function buildCategoryPills() {{'''
    if old_pills_hook not in text:
        print("buildCategoryPills hook not found")
        sys.exit(1)
    text = text.replace(old_pills_hook, alt_js + '\n    function buildCategoryPills() {{', 1)

    # 5. Update counts in buildCategoryPills
    old_counts_code = '''    function buildCategoryPills() {{
      const counts = {{ "ALL": ITEMS.length }};
      ITEMS.forEach(it => {{
        counts[it.category] = (counts[it.category] || 0) + 1;
      }});'''

    new_counts_code = '''    function buildCategoryPills() {{
      const foodItems = ITEMS.filter(it => it.category !== "Altitude Adjustments");
      const counts = {{ "ALL": foodItems.length }};
      foodItems.forEach(it => {{
        counts[it.category] = (counts[it.category] || 0) + 1;
      }});
      const totalSpan = document.getElementById("headerTotalItems");
      if (totalSpan) totalSpan.textContent = foodItems.length;'''

    if old_counts_code not in text:
        print("counts code not found")
        sys.exit(1)
    text = text.replace(old_counts_code, new_counts_code, 1)

    # 6. Update filter in render()
    old_filter_code = '''      const filtered = ITEMS.filter((item) => {{
        const itemId = `${{item.category}}_${{item.item}}_${{item.subtype}}`;
        const isFav = favorites.has(itemId);
        const customNote = userNotes[itemId] || "";

        // Category check
        if (currentCategory === "STAPLES" && !isFav) return false;
        if (currentCategory !== "ALL" && currentCategory !== "STAPLES" && item.category !== currentCategory) return false;'''

    new_filter_code = '''      const activeAlt = getActiveAltitude();
      updateAltitudeBadge();

      const filtered = ITEMS.filter((item) => {{
        // Never show Altitude Adjustments in main ingredient lists or searches
        if (item.category === "Altitude Adjustments") return false;

        const itemId = `${{item.category}}_${{item.item}}_${{item.subtype}}`;
        const isFav = favorites.has(itemId);
        const customNote = userNotes[itemId] || "";

        // Category check
        if (currentCategory === "STAPLES" && !isFav) return false;
        if (currentCategory !== "ALL" && currentCategory !== "STAPLES" && item.category !== currentCategory) return false;'''

    if old_filter_code not in text:
        print("filter code not found")
        sys.exit(1)
    text = text.replace(old_filter_code, new_filter_code, 1)

    # 7. Update count label in render()
    old_label_code = '''        countLabel.textContent = `Showing ${{filtered.length}} of ${{ITEMS.length}} ingredients`;'''
    new_label_code = '''        const foodTotal = ITEMS.filter(it => it.category !== "Altitude Adjustments").length;
        countLabel.textContent = `Showing ${{filtered.length}} of ${{foodTotal}} ingredients`;'''

    if old_label_code not in text:
        print("label code not found")
        sys.exit(1)
    text = text.replace(old_label_code, new_label_code, 1)

    # 8. Update time formatting in render()
    old_time_code = '''        // Stovetop time formatting
        let stovetopDisplay = item.cooker_stovetop_min || "-";
        if (stovetopDisplay !== "-" && !stovetopDisplay.includes("m") && !stovetopDisplay.includes("Pint")) {{
          stovetopDisplay += " min";
        }}

        // Electric time formatting
        let electricDisplay = item.cooker_electric_min || "-";
        if (electricDisplay !== "-" && !electricDisplay.includes("m") && !electricDisplay.includes("Pint")) {{
          electricDisplay += " min";
        }}'''

    new_time_code = '''        // Stovetop & Electric time formatting with altitude calculation
        let stovetopDisplay = formatCookTimeWithAltitude(item.cooker_stovetop_min, activeAlt.pct);
        let electricDisplay = formatCookTimeWithAltitude(item.cooker_electric_min, activeAlt.pct);'''

    if old_time_code not in text:
        print("time code not found")
        sys.exit(1)
    text = text.replace(old_time_code, new_time_code, 1)

    # 9. Update openNoteModalById
    old_modal_params = '''      document.getElementById("modalParamsBar").innerHTML = `
        <span class="param-badge param-time">⏱️ ${{stovetopDisplay}} Stovetop</span>
        ${{tefalDial}}
        ${{relBadge || ''}}
      `;'''

    new_modal_params = '''      const activeAlt = getActiveAltitude();
      let altModalBadge = "";
      if (activeAlt.pct > 0) {{
        altModalBadge = `<span class="param-badge badge-quick">🏔️ +${{activeAlt.pct}}% Altitude (${{activeAlt.feet.toLocaleString()}} ft)</span>`;
      }}

      document.getElementById("modalParamsBar").innerHTML = `
        <span class="param-badge param-time">⏱️ ${{stovetopDisplay}} Stovetop</span>
        ${{tefalDial}}
        ${{relBadge || ''}}
        ${{altModalBadge}}
      `;'''

    if old_modal_params not in text:
        print("modal params not found")
        sys.exit(1)
    text = text.replace(old_modal_params, new_modal_params, 1)

    # 10. Update escape key
    old_esc_code = '''    window.addEventListener("keydown", (e) => {{
      const modal = document.getElementById("note-modal");
      if (modal && modal.style.display === "flex") {{
        if (e.key === "Escape") {{
          closeNoteModal();
        }} else if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) {{
          saveCurrentNote();
        }}
      }}
    }});'''

    new_esc_code = '''    window.addEventListener("keydown", (e) => {{
      const modal = document.getElementById("note-modal");
      const altModal = document.getElementById("altitude-modal");
      if (e.key === "Escape") {{
        if (altModal && altModal.style.display === "flex") closeAltitudeModal();
        if (modal && modal.style.display === "flex") closeNoteModal();
      }} else if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) {{
        if (modal && modal.style.display === "flex") saveCurrentNote();
      }}
    }});'''

    if old_esc_code not in text:
        print("esc code not found")
        sys.exit(1)
    text = text.replace(old_esc_code, new_esc_code, 1)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)

    print("Successfully patched generate_html.py!")

if __name__ == '__main__':
    main()
