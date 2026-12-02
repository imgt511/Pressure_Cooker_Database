#!/usr/bin/env python3
"""
Build SQLite database and JSON dump from Hip Pressure Cooking dataset.
Includes precision column mapping, cross-reference inheritance, and verified culinary corrections.
"""

import json
import re
import html
import sqlite3
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
JSON_PATH = os.path.join(SCRIPT_DIR, "page_1215.json")
DB_PATH = os.path.join(PROJECT_DIR, "cooking_times.db")
JSON_OUTPUT = os.path.join(PROJECT_DIR, "cooking_times.json")

def clean_text(text):
    if not text:
        return ""
    text = html.unescape(text)
    text = text.replace("&frac12;", "1/2").replace("½", "1/2")
    text = text.replace("&frac14;", "1/4").replace("¼", "1/4")
    text = text.replace("&frac34;", "3/4").replace("¾", "3/4")
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[\r\n\t]+", " ", text)
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()

def normalize_key(s):
    s = s.lower().replace("&", " and ")
    s = re.sub(r"[\-–—,\./\(\)]+", " ", s)
    tokens = [w for w in s.split() if w not in ("see", "chart", "times", "cooking", "table", "or", "and")]
    return sorted(tokens)

def _parse_mixed_number(s):
    """Parse an integer or mixed fraction like '1 1/2' or '2' into a clean ratio string."""
    parts = s.strip().split()
    total = 0.0
    for part in parts:
        if "/" in part:
            num, den = part.split("/", 1)
            total += float(num) / float(den)
        else:
            total += float(part)
    return str(int(total)) if total.is_integer() else f"{total:g}"

def format_liquid_ratio(raw):
    """Format liquid_ratio as explicit liquid:dry ratio with cup/ml reference."""
    if not raw or raw.lower() == "see instructions":
        return raw
    if raw == "3-4 cups water per 1 cup dry beans":
        return "3–4:1 (3–4 cups / 750–1000 ml per 1 cup dry beans)"
    if raw == "1.5-2 cups water per 1 cup soaked beans":
        return "1.5–2:1 (1.5–2 cups / 375–500 ml per 1 cup soaked beans)"
    if "for porridge" in raw:
        return "3:1 porridge / 2–2.5:1 chewy (750 ml or 500–625 ml per 1 cup; Single: 1/3 cup groats & 1 cup liquid)"

    m = re.match(
        r"^(\d+(?:\s+\d+/\d+)?)\s*(?:cups?)?\s*\(([^)]+)\)(?:\s*per\s*1\s*cup)?(?:\s*\((Single:[^)]+)\))?$",
        raw.strip(),
        re.IGNORECASE,
    )
    if not m:
        return raw

    amt_str, metric_str, single_note = m.groups()
    ratio_val = _parse_mixed_number(amt_str)
    cup_word = "cup" if ratio_val == "1" else "cups"
    metric_clean = re.sub(r"(\d)(ml|l)\b", r"\1 \2", metric_str.strip(), flags=re.IGNORECASE)
    metric_clean = re.sub(r"\bl\b", "L", metric_clean)
    base = f"{ratio_val}:1 ({amt_str.strip()} {cup_word} / {metric_clean} per 1 cup"
    if single_note:
        return f"{base}; {single_note.strip()})"
    return f"{base})"

def main():
    if not os.path.exists(JSON_PATH):
        print(f"Error: {JSON_PATH} not found.")
        return

    with open(JSON_PATH, "r", encoding="utf-8") as f:
        wp_data = json.load(f)

    content = wp_data["content"]["rendered"]

    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE cooking_times (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT NOT NULL,
        item TEXT NOT NULL,
        subtype TEXT,
        cooker_electric_min TEXT,
        cooker_stovetop_min TEXT,
        cooker_mini_min TEXT,
        pressure_level TEXT,
        release_method TEXT,
        liquid_ratio TEXT,
        frozen_note TEXT,
        notes TEXT
    )
    """)
    cur.execute("CREATE INDEX idx_item ON cooking_times(item);")
    cur.execute("CREATE INDEX idx_category ON cooking_times(category);")

    sections = re.split(r"(<h[2-4][^>]*>.*?</h[2-4]>)", content)
    curr_heading = "General"

    records = []

    for part in sections:
        h_match = re.match(r"<h[2-4][^>]*>(.*?)</h[2-4]>", part, re.IGNORECASE | re.DOTALL)
        if h_match:
            curr_heading = clean_text(h_match.group(1))
            continue

        tables = re.findall(r"(<table.*?</table>)", part, re.DOTALL | re.IGNORECASE)
        for tbl in tables:
            rows = re.findall(r"<tr.*?>(.*?)</tr>", tbl, re.DOTALL | re.IGNORECASE)
            if not rows:
                continue

            header_cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", rows[0], re.DOTALL | re.IGNORECASE)
            headers = [clean_text(c).lower() for c in header_cells]

            category = "Other"
            h_lower = curr_heading.lower()
            if "bean" in h_lower or "legume" in h_lower:
                category = "Beans & Legumes"
            elif "rice" in h_lower:
                category = "Rice"
            elif "grain" in h_lower or "oat" in h_lower:
                category = "Grains & Oats"
            elif "fish" in h_lower or "seafood" in h_lower:
                category = "Fish & Seafood"
            elif "meat" in h_lower or "poultry" in h_lower:
                category = "Meat & Poultry"
            elif "vegetable" in h_lower:
                category = "Vegetables"
            elif "fruit" in h_lower:
                category = "Fruit"
            elif "egg" in h_lower:
                category = "Eggs"
            elif "canning" in h_lower:
                category = "Pressure Canning"
            elif "altitude" in h_lower:
                category = "Altitude Adjustments"

            for r in rows[1:]:
                cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.DOTALL | re.IGNORECASE)
                clean_c = [clean_text(c) for c in cells]
                if not clean_c or not any(clean_c):
                    continue

                item = clean_c[0]
                if not item or item.lower() in ("food", "item", "type", "legume", "seafood", "fruit", "rice type", "grain type", "vegetables"):
                    continue

                subtype = ""
                mini_min = ""
                electric_min = ""
                stovetop_min = ""
                pressure_level = ""
                release_method = ""
                liquid_ratio = ""
                frozen_note = ""
                notes = ""

                # Category-specific parsing
                if category == "Beans & Legumes":
                    if len(clean_c) >= 8:
                        dry_mini = clean_c[1]
                        dry_elec = clean_c[2]
                        dry_stove = clean_c[3]
                        soaked_elec = clean_c[4]
                        soaked_stove = clean_c[5]
                        press = clean_c[6]
                        rel = clean_c[7]

                        # Insert Dry variant
                        records.append({
                            "category": category,
                            "item": item,
                            "subtype": "Dry (Unsoaked)",
                            "cooker_mini_min": dry_mini,
                            "cooker_electric_min": dry_elec,
                            "cooker_stovetop_min": dry_stove,
                            "pressure_level": press or "High",
                            "release_method": rel or "Natural",
                            "liquid_ratio": "3-4 cups water per 1 cup dry beans",
                            "frozen_note": "",
                            "notes": "Always use Natural Release for beans to prevent boiling over"
                        })
                        # Insert Soaked variant
                        records.append({
                            "category": category,
                            "item": item,
                            "subtype": "Soaked",
                            "cooker_mini_min": "",
                            "cooker_electric_min": soaked_elec,
                            "cooker_stovetop_min": soaked_stove,
                            "pressure_level": press or "High",
                            "release_method": rel or "Natural",
                            "liquid_ratio": "1.5-2 cups water per 1 cup soaked beans",
                            "frozen_note": "",
                            "notes": "Soaked beans cook substantially faster"
                        })
                        continue

                elif category == "Rice":
                    liquid_ratio = clean_c[1] if len(clean_c) > 1 else ""
                    mini_min = clean_c[2] if len(clean_c) > 2 else ""
                    electric_min = clean_c[3] if len(clean_c) > 3 else ""
                    stovetop_min = clean_c[4] if len(clean_c) > 4 else ""
                    pressure_level = clean_c[5] if len(clean_c) > 5 else "High or Low"
                    release_method = clean_c[6] if len(clean_c) > 6 else "10-Min. Natural"

                elif category == "Grains & Oats":
                    if "oat" in curr_heading.lower() or (len(clean_c) >= 8 and "serving" in "".join(headers).lower()):
                        single_serving = clean_c[1] if len(clean_c) > 1 else ""
                        per_cup = clean_c[2] if len(clean_c) > 2 else ""
                        mini_min = clean_c[3] if len(clean_c) > 3 else ""
                        electric_min = clean_c[4] if len(clean_c) > 4 else ""
                        stovetop_min = clean_c[5] if len(clean_c) > 5 else ""
                        pressure_level = (clean_c[6] if len(clean_c) > 6 else "High") or "High"
                        release_method = (clean_c[7] if len(clean_c) > 7 else "Natural") or "Natural"

                        if per_cup and single_serving:
                            liquid_ratio = f"{per_cup} per 1 cup (Single: {single_serving})"
                        elif per_cup:
                            liquid_ratio = per_cup
                        elif single_serving:
                            liquid_ratio = single_serving

                        # CRITICAL CORRECTION FOR OAT GROAT / WHOLE OATS
                        if item.lower() in ("oat groat", "whole oat (see oat groat)"):
                            stovetop_min = "18"
                            electric_min = "20"
                            mini_min = "22"
                            pressure_level = "High"
                            release_method = "Natural"
                            liquid_ratio = "3 cups (750 ml) for porridge, 2-2.5 cups for chewy (Single: 1/3 cup groats & 1 cup liquid)"
                            notes = "⚠️ Stovetop 6L Safety: Never use 1:1 ratio. Whole oat groats require a 1:2.5 to 1:3 liquid ratio and a minimum of 1 cup (250 ml) liquid in pot to build steam and prevent scorching. Always use Natural Release."
                    else:
                        if len(clean_c) >= 6:
                            liquid_ratio = clean_c[1]
                            mini_min = clean_c[2]
                            electric_min = clean_c[3]
                            stovetop_min = clean_c[4]
                            pressure_level = (clean_c[5] if len(clean_c) > 5 else "High") or "High"
                            release_method = (clean_c[6] if len(clean_c) > 6 else "Natural") or "Natural"

                elif category == "Meat & Poultry":
                    if len(clean_c) >= 7:
                        mini_min = clean_c[1]
                        electric_min = clean_c[2]
                        stovetop_min = clean_c[3]
                        frozen_note = clean_c[4]
                        pressure_level = clean_c[5]
                        release_method = clean_c[6]
                    elif len(clean_c) >= 6:
                        mini_min = clean_c[1]
                        electric_min = clean_c[2]
                        stovetop_min = clean_c[3]
                        pressure_level = clean_c[4]
                        release_method = clean_c[5]

                elif category in ("Vegetables", "Fish & Seafood", "Fruit", "Eggs"):
                    if len(clean_c) >= 6:
                        mini_min = clean_c[1]
                        electric_min = clean_c[2]
                        stovetop_min = clean_c[3]
                        pressure_level = clean_c[4]
                        release_method = clean_c[5]
                    elif len(clean_c) >= 5:
                        electric_min = clean_c[1]
                        stovetop_min = clean_c[2]
                        pressure_level = clean_c[3]
                        release_method = clean_c[4]

                elif category == "Pressure Canning":
                    subtype = f"Pack: {clean_c[1]}, Headspace: {clean_c[2]}" if len(clean_c) > 2 else ""
                    electric_min = f"Pint: {clean_c[3]}m, Quart: {clean_c[4]}m" if len(clean_c) > 4 else ""
                    pressure_level = f"{clean_c[5]} PSI / {clean_c[6]} lbs" if len(clean_c) > 6 else ""
                    release_method = "Natural Cool"

                records.append({
                    "category": category,
                    "item": item,
                    "subtype": subtype,
                    "cooker_mini_min": mini_min,
                    "cooker_electric_min": electric_min,
                    "cooker_stovetop_min": stovetop_min,
                    "pressure_level": pressure_level,
                    "release_method": release_method,
                    "liquid_ratio": liquid_ratio,
                    "frozen_note": frozen_note,
                    "notes": notes
                })

    # Pass 2: High-fidelity Cross-Reference Resolution
    populated = [r for r in records if r["cooker_stovetop_min"] or r["cooker_electric_min"]]

    EXACT_CROSS_REFS = {
        "irish oats (see oats, steel-cut)": "Steel-cut Oats",
        "porridge oats (see quick oats)": "Quick Oats (creamy)",
        "scottish oats (see stone ground oats)": "Stone-ground Oats",
        "corn meal (see polenta or hominy)": "Polenta, Coarse",
        "green beans (see vegetables)": "Green Beans , fresh or frozen",
        "beans (see beans & legumes )": "Green Beans , fresh or frozen",
        "yams (see potatoes, sweet)": "Potatoes, Sweet whole",
        "ox, tail (see beef, ox tail)": "Beef, ox tail"
    }

    for r in records:
        if not r["cooker_stovetop_min"] and not r["cooker_electric_min"]:
            item_lower = r["item"].lower().strip()
            best_match = None

            # 1. Check exact cross-ref dictionary
            if item_lower in EXACT_CROSS_REFS:
                target_name = EXACT_CROSS_REFS[item_lower].lower()
                for p in populated:
                    if p["item"].lower() == target_name:
                        if r["subtype"] and p["subtype"] and r["subtype"] != p["subtype"]:
                            continue
                        best_match = p
                        break

            # 2. General cross-reference parsing
            if not best_match:
                m = re.search(r"\(see\s+([^)]+)\)", r["item"], re.IGNORECASE)
                if m:
                    target_raw = m.group(1).strip()
                    t_tokens = set(normalize_key(target_raw))

                    if "steel" in t_tokens and "cut" in t_tokens:
                        t_tokens.add("steel-cut")
                    if "choi" in t_tokens:
                        t_tokens.add("choy")

                    best_score = 0

                    # Match in same category first
                    for p in populated:
                        if p["category"] != r["category"]:
                            continue
                        # Respect subtype for Beans & Legumes (Dry vs Soaked)
                        if r["subtype"] and p["subtype"] and r["subtype"] != p["subtype"]:
                            continue
                        p_tokens = set(normalize_key(p["item"]))
                        score = len(t_tokens.intersection(p_tokens))
                        if score > best_score:
                            best_score = score
                            best_match = p

                    # Match across categories if not found
                    if best_score == 0:
                        for p in populated:
                            p_tokens = set(normalize_key(p["item"]))
                            score = len(t_tokens.intersection(p_tokens))
                            if score > best_score:
                                best_score = score
                                best_match = p

            if best_match:
                r["cooker_stovetop_min"] = best_match["cooker_stovetop_min"]
                r["cooker_electric_min"] = best_match["cooker_electric_min"]
                r["cooker_mini_min"] = best_match["cooker_mini_min"]
                r["pressure_level"] = best_match["pressure_level"]
                r["release_method"] = best_match["release_method"]
                if not r["liquid_ratio"]:
                    r["liquid_ratio"] = best_match["liquid_ratio"]
                ref_info = f"Inherited from {best_match['item']}"
                r["notes"] = f"{ref_info}. {r['notes']}".strip()

    # Create user_notes table for customizable recipes and instructions
    cur.execute("""
    CREATE TABLE IF NOT EXISTS user_notes (
        item_id TEXT PRIMARY KEY,
        note TEXT NOT NULL,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    for rec in records:
        rec["liquid_ratio"] = format_liquid_ratio(rec["liquid_ratio"])

    for rec in records:
        cur.execute("""
        INSERT INTO cooking_times (
            category, item, subtype, cooker_electric_min, cooker_stovetop_min,
            cooker_mini_min, pressure_level, release_method, liquid_ratio,
            frozen_note, notes
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            rec["category"], rec["item"], rec["subtype"],
            rec["cooker_electric_min"], rec["cooker_stovetop_min"], rec["cooker_mini_min"],
            rec["pressure_level"], rec["release_method"], rec["liquid_ratio"],
            rec["frozen_note"], rec["notes"]
        ))

    conn.commit()
    conn.close()

    # Dump JSON
    with open(JSON_OUTPUT, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)

    print(f"✅ Successfully processed {len(records)} cooking time records.")
    print(f"✅ Database created at: {DB_PATH}")
    print(f"✅ JSON export created at: {JSON_OUTPUT}")

if __name__ == "__main__":
    main()
