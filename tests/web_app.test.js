import { describe, it, expect } from "vitest";
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";

const PROJECT_DIR = path.resolve(import.meta.dirname, "..");
const MOBILE_HTML_PATH = path.join(PROJECT_DIR, "mobile_web", "index.html");
const TV_HTML_PATH = path.join(PROJECT_DIR, "👁️_PRESSURE_COOKER.html");

function createMockElement(id = "") {
  const classes = new Set();
  const children = [];
  return {
    id,
    value: "",
    innerHTML: "",
    textContent: "",
    width: 0,
    height: 0,
    scrollLeft: 0,
    scrollWidth: 900,
    clientWidth: 300,
    disabled: false,
    scrollBy: function ({ left = 0 } = {}) {
      this.scrollLeft += left;
    },
    dataset: {},
    style: {
      fontSize: "",
      _props: {},
      setProperty(k, v) {
        this._props[k] = v;
      },
      getPropertyValue(k) {
        return this._props[k] || "";
      },
    },
    attributes: {},
    setAttribute(k, v) {
      this.attributes[k] = String(v);
    },
    getAttribute(k) {
      return this.attributes[k] ?? null;
    },
    classList: {
      add: (c) => classes.add(c),
      remove: (c) => classes.delete(c),
      toggle: (c, force) => {
        if (force === undefined) {
          if (classes.has(c)) classes.delete(c);
          else classes.add(c);
        } else if (force) {
          classes.add(c);
        } else {
          classes.delete(c);
        }
      },
      contains: (c) => classes.has(c),
    },
    appendChild: (child) => {
      children.push(child);
      return child;
    },
    addEventListener: () => {},
    focus: () => {},
    getContext: () => ({
      clearRect: () => {},
      setTransform: () => {},
      save: () => {},
      restore: () => {},
      translate: () => {},
      rotate: () => {},
      beginPath: () => {},
      ellipse: () => {},
      fill: () => {},
    }),
  };
}

function loadMobileAppContext({ stored = {}, reducedMotion = false } = {}) {
  const html = fs.readFileSync(MOBILE_HTML_PATH, "utf-8");
  const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
  if (scripts.length === 0) {
    throw new Error("No inline <script> found in mobile_web/index.html");
  }
  const code = scripts[scripts.length - 1][1];

  const store = new Map(Object.entries(stored));
  const elements = new Map();
  const getEl = (id) => {
    if (!elements.has(id)) elements.set(id, createMockElement(id));
    return elements.get(id);
  };

  const docElement = createMockElement("html");
  docElement.dataset.themeMode = "autumn";

  const modeBtnIds = ["btnModeAutumn", "btnModeDark", "btnModeOled", "btnModeLight"];
  const modeButtons = modeBtnIds.map((id) => getEl(id));
  const scaleBtnIds = ["btnScale100", "btnScale125", "btnScale155"];
  const scaleButtons = scaleBtnIds.map((id) => getEl(id));

  const mockDocument = {
    hidden: false,
    visibilityState: "visible",
    documentElement: docElement,
    getElementById: (id) => getEl(id),
    createElement: (tag) => createMockElement(tag),
    querySelectorAll: (selector) => {
      if (selector.includes("themeModeGroup") || selector.includes("mode-toggle-group")) return modeButtons;
      if (selector.includes("textScaleGroup")) return scaleButtons;
      return [];
    },
    addEventListener: () => {},
  };

  const mockWindow = {
    innerWidth: 1280,
    innerHeight: 800,
    devicePixelRatio: 1,
    addEventListener: () => {},
    matchMedia: (q) => ({
      matches: q.includes("prefers-reduced-motion") ? reducedMotion : false,
      addEventListener: () => {},
    }),
  };

  const context = {
    window: mockWindow,
    document: mockDocument,
    localStorage: {
      getItem: (k) => (store.has(k) ? store.get(k) : null),
      setItem: (k, v) => store.set(k, String(v)),
      removeItem: (k) => store.delete(k),
    },
    navigator: {},
    requestAnimationFrame: () => 1,
    cancelAnimationFrame: () => {},
    Set,
    Math,
    JSON,
    Array,
    parseInt,
    parseFloat,
    isNaN,
    console,
    alert: () => {},
  };

  vm.createContext(context);
  vm.runInContext(code, context);
  return { context, docElement, elements, store };
}

describe("Pressure Cooker Mobile/Web App", () => {
  it("formats cooking times accurately at sea level and high altitude", () => {
    const { context } = loadMobileAppContext();
    expect(context.formatTime("10", 0)).toBe("10 min");
    expect(context.formatTime("10 min", 0)).toBe("10 min");
    expect(context.formatTime("10", 20)).toBe("12 min (+20%)");
    expect(context.formatTime("-", 15)).toBe("-");
    expect(context.formatTime("", 15)).toBe("-");
    expect(context.formatTime("1 Pint", 20)).toBe("1 Pint");
  });

  it("stems common English plurals cleanly", () => {
    const { context } = loadMobileAppContext();
    expect(context.stemWord("berries")).toBe("berry");
    expect(context.stemWord("potatoes")).toBe("potato");
    expect(context.stemWord("beans")).toBe("bean");
    expect(context.stemWord("grass")).toBe("grass");
    expect(context.stemWord("ox")).toBe("ox");
  });

  it("scores exact matches higher than prefix matches and finds ratios like 2:1", () => {
    const { context } = loadMobileAppContext();
    const buckwheat = {
      category: "Grains & Oats",
      item: "Buckwheat",
      subtype: "",
      liquid_ratio: "2:1 (2 cups / 500 ml per 1 cup)",
      notes: "",
    };
    const buckwheatGroats = {
      category: "Grains & Oats",
      item: "Buckwheat Groats",
      subtype: "Toasted",
      liquid_ratio: "2:1 (2 cups / 500 ml per 1 cup)",
      notes: "",
    };

    const exact = context.calculateSearchScore(buckwheat, "buckwheat", false, "");
    const prefix = context.calculateSearchScore(buckwheatGroats, "buckwheat", false, "");
    const favBonus = context.calculateSearchScore(buckwheatGroats, "buckwheat", true, "");
    const ratioMatch = context.calculateSearchScore(buckwheat, "2:1", false, "");
    const miss = context.calculateSearchScore(buckwheat, "zzzzzz", false, "");

    expect(exact).toBeGreaterThan(prefix);
    expect(favBonus).toBe(prefix + 500);
    expect(ratioMatch).toBeGreaterThan(0);
    expect(miss).toBe(-1);
  });

  it("generates deterministic item IDs", () => {
    const { context } = loadMobileAppContext();
    expect(
      context.getItemId({ category: "Beans", item: "Pinto", subtype: "Dry" })
    ).toBe("Beans|||Pinto|||Dry");
    expect(
      context.getItemId({ category: "Grains & Oats", item: "Buckwheat" })
    ).toBe("Grains & Oats|||Buckwheat|||");
  });

  it("defaults to Autumn Garden theme and persists mode switches", () => {
    const { context, docElement, elements, store } = loadMobileAppContext();
    expect(docElement.dataset.themeMode).toBe("autumn");
    expect(docElement.style.getPropertyValue("--accent-theme")).toBe("#c84b31");
    expect(elements.get("metaThemeColor").getAttribute("content")).toBe("#d9cdb8");
    expect(elements.get("btnAutumnMotion").textContent).toBe("🍃 Motion: ON");

    context.setThemeMode("dark");
    expect(docElement.dataset.themeMode).toBe("dark");
    expect(store.get("pc_theme_mode_v2")).toBe("dark");
    expect(elements.get("metaThemeColor").getAttribute("content")).toBe("#101726");
    expect(elements.get("btnAutumnMotion").style.display).toBe("none");

    context.setThemeMode("oled");
    expect(docElement.dataset.themeMode).toBe("oled");
    expect(elements.get("metaThemeColor").getAttribute("content")).toBe("#000000");

    context.setThemeMode("light");
    expect(docElement.dataset.themeMode).toBe("light");
    expect(elements.get("metaThemeColor").getAttribute("content")).toBe("#f1f5f9");
  });

  it("toggles Autumn motion and respects prefers-reduced-motion", () => {
    const { context, elements, store } = loadMobileAppContext();
    context.toggleAutumnMotion();
    expect(store.get("pc_autumn_motion")).toBe("off");
    expect(elements.get("btnAutumnMotion").textContent).toBe("🍃 Motion: OFF");

    context.toggleAutumnMotion();
    expect(store.get("pc_autumn_motion")).toBe("on");
    expect(elements.get("btnAutumnMotion").textContent).toBe("🍃 Motion: ON");

    const reduced = loadMobileAppContext({ reducedMotion: true });
    expect(reduced.elements.get("btnAutumnMotion").textContent).toBe("🍃 Motion: OFF");
  });

  it("calibrates PSI and kPa values to the matching cooker tier", () => {
    const { context } = loadMobileAppContext();
    expect(context.calibratePressureToTier("15", "psi")).toEqual({ tier: "stovetop", psi: 15 });
    expect(context.calibratePressureToTier("11.6", "psi")).toEqual({ tier: "electric", psi: 11.6 });
    expect(context.calibratePressureToTier("9.5", "psi")).toEqual({ tier: "mini", psi: 9.5 });
    expect(context.calibratePressureToTier("100", "kpa")).toEqual({ tier: "stovetop", psi: 14.5 });
    expect(context.calibratePressureToTier("80", "kpa")).toEqual({ tier: "electric", psi: 11.6 });
    expect(context.calibratePressureToTier("70", "kpa")).toEqual({ tier: "mini", psi: 10.2 });
    expect(context.calibratePressureToTier("0", "psi")).toBeNull();
    expect(context.calibratePressureToTier("50", "psi")).toBeNull();
  });

  it("switches cooker tiers, presets, and Dial vs Pressure labels", () => {
    const { context, elements, store } = loadMobileAppContext();
    expect(elements.get("thTime").textContent).toBe("Stovetop");
    expect(elements.get("thDial").textContent).toBe("Pressure");

    context.setCookerTier("electric");
    expect(elements.get("thTime").textContent).toBe("Electric / IP");
    expect(elements.get("cookerBadgeBtn").textContent).toContain("Instant Pot");
    expect(JSON.parse(store.get("pc_cooker_config")).tier).toBe("electric");

    context.setCookerTier("mini");
    expect(elements.get("thTime").textContent).toBe("Mini (9–10 PSI)");
    expect(JSON.parse(store.get("pc_cooker_config")).tier).toBe("mini");

    context.selectCookerPreset("tefal_trendy");
    expect(elements.get("thDial").textContent).toBe("Dial");

    context.selectCookerPreset("instant_pot");
    expect(elements.get("thDial").textContent).toBe("Pressure");
  });

  it("scrolls category pills and renders Eggs & Pressure Canning after Fruit", () => {
    const { context, elements } = loadMobileAppContext();
    const pills = elements.get("categoryPills");
    expect(pills.innerHTML).toContain("Fruit");
    expect(pills.innerHTML).toContain("Eggs");
    expect(pills.innerHTML).toContain("Pressure Canning");
    expect(elements.get("catScrollLeft").disabled).toBe(true);
    expect(elements.get("catScrollRight").disabled).toBe(false);

    context.scrollCategories(1);
    expect(pills.scrollLeft).toBeGreaterThan(0);
    expect(elements.get("catScrollLeft").disabled).toBe(false);
  });

  it("controls list opacity (45-98%) and root text scaling cleanly", () => {
    const { context, docElement, elements, store } = loadMobileAppContext();
    expect(docElement.style.getPropertyValue("--autumn-card-alpha")).toBe("0.84");
    expect(docElement.style.fontSize).toBe("16px");
    expect(elements.get("autumnOpacityWrap").style.display).toBe("flex");

    context.setAutumnOpacity(60);
    expect(docElement.style.getPropertyValue("--autumn-card-alpha")).toBe("0.60");
    expect(elements.get("autumnOpacityVal").textContent).toBe("60%");
    expect(store.get("pc_autumn_opacity")).toBe("60");

    context.setAutumnOpacity(10);
    expect(docElement.style.getPropertyValue("--autumn-card-alpha")).toBe("0.45");
    context.setAutumnOpacity(120);
    expect(docElement.style.getPropertyValue("--autumn-card-alpha")).toBe("0.98");

    context.setTextScale(1.25);
    expect(docElement.style.fontSize).toBe("20px");
    expect(store.get("pc_text_scale")).toBe("1.25");
    expect(elements.get("btnScale125").classList.contains("active")).toBe(true);

    context.setTextScale(1.55);
    expect(docElement.style.fontSize).toBe("24.8px");
    expect(elements.get("btnScale155").classList.contains("active")).toBe(true);

    context.setThemeMode("dark");
    expect(elements.get("autumnOpacityWrap").style.display).toBe("none");
  });

  it("adjusts built-in kitchen timer (-1m, +1m, +5m) and evaluates calculator math safely", () => {
    const { context, elements } = loadMobileAppContext();
    expect(context.formatTimerMMSS(300)).toBe("05:00");
    context.adjustTimer(-60);
    expect(elements.get("timerDisplay").textContent).toBe("04:00");
    context.adjustTimer(60);
    expect(elements.get("timerDisplay").textContent).toBe("05:00");
    context.adjustTimer(300);
    expect(elements.get("timerDisplay").textContent).toBe("10:00");
    context.adjustTimer(-9999);
    expect(elements.get("timerDisplay").textContent).toBe("00:00");

    expect(context.evaluateArithmetic("12+3*4")).toBe(24);
    expect(context.evaluateArithmetic("10/4")).toBe(2.5);
    expect(context.evaluateArithmetic("5/0")).toBeNull();

    context.calcPress("2");
    context.calcPress("5");
    context.calcPress("*");
    context.calcPress("2");
    context.calcEquals();
    expect(elements.get("calcDisplay").textContent).toBe("50");

    expect(context.parseTimerInput("12")).toBe(720);
    expect(context.parseTimerInput("12:30")).toBe(750);
    expect(context.parseTimerInput("1.5")).toBe(90);
    expect(context.parseTimerInput("bad")).toBeNull();

    expect(context.getAlarmGainForRing(0)).toBe(0.25);
    expect(context.getAlarmGainForRing(7)).toBe(0.85);
    expect(context.getAlarmGainForRing(11)).toBe(0.85);

    context.document.getElementById("ratioAmountInput").value = "250";
    context.document.getElementById("ratioCustomInput").value = "1.9";
    context.onCustomRatioInput();
    expect(context.document.getElementById("ratioSelect").value).toBe("custom");
    expect(context.computeRatioValues()).toEqual({ liquid: 475, total: 725 });
    expect(elements.get("ratioResult").textContent).toBe("💧 Liquid: 475 • 🥣 Total: 725");

    context.setCalcTab("ratio");
    context.minimizeCalcModal();
    expect(elements.get("miniCalcPill").style.display).toBe("inline-flex");
    expect(elements.get("miniCalcBtn").textContent).toBe("💧 475 • Total: 725");
    context.dismissMiniCalc();
    expect(elements.get("miniCalcPill").style.display).toBe("none");
  });

  it("contains responsive background, cooker modal, scroll arrows, root TV scaling, and no legacy innerHTML clears", () => {
    const mobileHtml = fs.readFileSync(MOBILE_HTML_PATH, "utf-8");
    const tvHtml = fs.readFileSync(TV_HTML_PATH, "utf-8");

    expect(mobileHtml).toContain('<picture>');
    expect(mobileHtml).toContain('assets/autumn_bg_portrait.webp');
    expect(mobileHtml).toContain('assets/autumn_bg_wide.webp');
    expect(mobileHtml).toContain('fetchpriority="high"');
    expect(mobileHtml).toContain('id="cooker-modal"');
    expect(mobileHtml).toContain('id="autumnOpacitySlider"');
    expect(mobileHtml).toContain('id="btnScale155"');
    expect(mobileHtml).toContain('id="catScrollLeft"');
    expect(mobileHtml).toContain('id="catScrollRight"');
    expect(mobileHtml).not.toMatch(/id="btnAutumnMotion"[^>]*aria-pressed/);
    expect(mobileHtml).not.toContain('.innerHTML = ""');
    expect(tvHtml).toContain('html.distance-oled');
    expect(tvHtml).toContain('document.documentElement.classList.add');
    expect(tvHtml).not.toContain('.innerHTML = ""');
  });
});
