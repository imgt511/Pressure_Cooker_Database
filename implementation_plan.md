# Web Deployment & Public Accessibility Plan

## Executive Summary
Transition the Tefal Pressure Cooker Database from a local desktop server (`http://127.0.0.1:8995`) into a publicly accessible, zero-cost static web application. The design is now transitioned away from private 65-inch TV/OLED attributes into a responsive universal tool for normal users across iPhone, iPad Safari, Android, and desktop computers.

---

## 1. UI Transition: From TV Setup to Universal Web App

### What Was Removed:
* **TV Distance Toggles**: Removed "Desk (100%)", "Living (125%)", and "9-Foot OLED (155%)".
* **OLED-Specific Jargon**: Replaced "9-Foot OLED Pop-out Inspector" with "Recipe Details & Notes", and "True OLED" with "Pitch Black".
* **Fixed Television Sizing**: Replaced hardcoded font scaling with standard responsive CSS breakpoints.

### What Was Added for Normal People & Mobile Devices:
* **iOS / iPad Touch Standards**: Generous 44px+ tap targets, fluid scrolling, and category filter pills.
* **Responsive Breakpoints**:
  * **iPhone / Android Phones**: Stacked card view for compact vertical screens.
  * **iPad / Tablets (Portrait & Landscape)**: Full multi-column kitchen table.
  * **Laptops & Desktops**: Wide widescreen grid with quick keyboard navigation.
* **Kitchen Tools**: Direct one-tap buttons for **Google Timer** and **Google Calculator**.
* **Screen Wake Lock (`💡 Keep Awake`)**: Prevents iPads and phones from dimming and locking while cooking with messy hands.
* **Apple Web App Ready (PWA)**: Meta tags enable "Add to Home Screen" on iPad/iPhone Safari for a full-screen, ad-free app experience.

---

## 2. Future Roadmap: Google TV & Android TV Publishing

While the immediate priority is mobile and desktop web accessibility, Google TV support is maintained in the roadmap:

* **Current Status**: Accessible on Google TV today via Android TV web browsers (such as *JioPages* or *TV Bro*).
* **Future TV Enhancements (Phase 5)**:
  1. **D-Pad Remote Navigation**: Add keyboard/remote event listeners (`ArrowUp`, `ArrowDown`, `ArrowLeft`, `ArrowRight`, `Enter`) so users can navigate ingredients and categories purely using a standard TV remote control without a mouse cursor.
  2. **Spatial Focus Rings**: High-contrast glowing focus borders around the active card or row.
  3. **TV Overscan Margins**: 5% TV-safe margins around edges to prevent cut-off on various television brands.
  4. **PWA / Android TV Wrapper**: Wrap the static PWA into a lightweight Android TV APK using Bubblewrap/TWA for official Google Play Store TV listing if desired.

---

## 3. Potential Problems & Real-World Solutions

When releasing a culinary reference to normal people and family members, seven practical challenges arise:

| # | Potential Problem | Root Cause | Built-In Solution |
| :--- | :--- | :--- | :--- |
| **1** | **Cooker Model Confusion** | Stovetop cookers (12-15 PSI) cook 15-25% faster than Electric cookers (Instant Pot, 10-11 PSI). | **Prominent Header Toggle**: Dedicated `🍳 Stovetop` and `⚡ Electric / Instant Pot` buttons clearly separate timing benchmarks. |
| **2** | **Minimum Liquid Burn Error** | Stovetop 6L pots require at least 1 cup (250 ml) liquid to generate steam. Low-ratio recipes (e.g. oat groats 1/3 cup) can scorch if cooked without enough base liquid. | **Explicit Culinary Warnings**: Built-in notices on oat groats, beans, and grains instructing users never to use less than 1 cup total pot liquid. |
| **3** | **Measurement Units** | US cooks use cups and tablespoons; international cooks use milliliters and grams. | **Dual Units**: Liquid ratios provide both Imperial and Metric measurements (e.g. `3 cups (750 ml)`). |
| **4** | **Altitude Variations** | Water boils at lower temperatures at higher elevations, requiring longer cooking times (starting at 3,000 ft). | **Interactive Altitude Adjuster**: Header button lets mountain users click their elevation (up to 10,000 ft) to automatically recalculate every time. |
| **5** | **Device Sync (iPad vs iPhone)** | Notes and favorite stars are stored in browser `localStorage`. Notes taken on an iPad will not automatically appear on an iPhone. | **Phase 4 Sync Roadmap**: Add one-click "Export / Import Notes" JSON backup, followed by optional zero-login cloud sync. |
| **6** | **Screen Sleep While Cooking** | Mobile screens sleep after 30-60 seconds, forcing cooks with greasy hands to touch their devices. | **`💡 Keep Awake` API**: Screen Wake Lock API keeps the display active while cooking. |
| **7** | **Legal & Food Safety Liability** | Risk of copyright complaints from source or users undercooking meats (poultry/pork). | **Legal Attribution & Disclaimer**: Complete footer citing *Hip Pressure Cooking* plus explicit USDA food safety warnings. |

---

## 4. Legal & Ethical Framework (Public Web Offering)

### A. The Legal Standard (Facts vs. Creative Work)
* **Facts Cannot Be Copyrighted**: Under international copyright law (*Feist Publications v. Rural Telephone Service*), raw cooking times (18 minutes), pressure settings (High / Dial 2), and water ratios (1:3) are non-copyrightable factual data in the public domain.
* **Creative Expression Is Protected**: Blog stories, proprietary photos, and site styling are protected.
* **Our Implementation**: Strictly extracts and presents functional culinary parameters without copying creative prose, ads, or original photographs.

### B. The 4-Point Public Clearance Protocol
1. **Prominent Attribution**: Footer prominently links to Laura Pazzaglia's *Hip Pressure Cooking*.
2. **Direct Source Link**: Direct link to the source table for further reading.
3. **Non-Commercial & Ad-Free**: Zero ads, zero tracking, zero monetization.
4. **Independent Disclaimer**: Explicit notice clarifying independent status and lack of affiliation with Tefal or Hip Pressure Cooking.

---

## 5. Hosting Architecture & Recommendation

| Hosting Option | Cost | Setup Complexity | Maintenance | iOS Compatibility | Recommendation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GitHub Pages** | **$0 / Free** | **5 minutes** | **Zero** | **100% (Instant Safari HTTPS)** | ⭐ **Recommended (Tier 1)** |
| **Cloudflare Pages** | $0 / Free | 5 minutes | Zero | 100% (Custom domain ready) | Excellent alternative |
| **Local Tunnel (Cloudflare)** | $0 / Free | 2 minutes | Requires Mac awake | 100% (Direct to local port) | Great for quick 1-hour test |

### Why GitHub Pages Is Recommended:
* 100% free with unlimited bandwidth for personal/family use.
* Automatic SSL/HTTPS (required for iOS Safari Screen Wake Lock and PWA installation).
* Fast worldwide CDN.
* Only requires committing `index.html` and pushing to GitHub.

---

## 6. Execution Roadmap

### Phase 1: Static Asset & Mobile Readiness (Completed)
- [x] Strip TV distance toggles and OLED terminology from HTML and CSS.
- [x] Integrate `⏱️ Timer` and `🧮 Calculator` top action buttons.
- [x] Implement Screen Wake Lock (`💡 Keep Awake`) button.
- [x] Add legal attribution footer and non-commercial disclaimer.
- [x] Compile production-ready `index.html` and `👁️_PRESSURE_COOKER.html`.

### Phase 2: Live Mobile Verification (Current Step)
- [ ] Test layout at iPhone (390px) and iPad (820px) viewport widths.
- [ ] Confirm prefix search ("oa", "oat", "oat groats") operates fluidly.
- [ ] Confirm cooker toggle switches between Stovetop and Electric times.

### Phase 3: Public Deployment (GitHub Pages)
- [ ] Initialize git repository and commit clean assets (`index.html`, `cooking_times.json`, `icon_master.png`).
- [ ] Push to GitHub and enable GitHub Pages on `main` branch.
- [ ] Obtain live production HTTPS URL.

### Phase 4: Family Handoff & Quick Guide
- [ ] Send link to sister for iPad/iPhone Safari.
- [ ] 2-step setup: Open link -> Tap Share -> Tap "Add to Home Screen".
