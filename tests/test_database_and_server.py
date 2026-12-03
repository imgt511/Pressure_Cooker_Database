"""Automated pytest suite for Pressure Cooker database, server, and generated assets."""

import io
import json
import os
import shutil
import sqlite3
import sys
from email.message import Message
from pathlib import Path

import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import build_database  # noqa: E402
import server  # noqa: E402


# ---------------------------------------------------------------------------
# 1. Database formatting helpers (scripts/build_database.py)
# ---------------------------------------------------------------------------

def test_clean_text_unescapes_fractions_and_strips_html():
    raw = "  <p>Cook &frac12; cup &amp; &frac14; tsp &nbsp; <b>water</b>\n\t½ ¾</p>  "
    cleaned = build_database.clean_text(raw)
    assert "<" not in cleaned and ">" not in cleaned
    assert "1/2 cup & 1/4 tsp" in cleaned
    assert "1/2 3/4" in cleaned
    assert "\n" not in cleaned and "\t" not in cleaned


def test_normalize_key_strips_punctuation_and_stopwords():
    tokens = build_database.normalize_key("Oatmeal, Steel Cut (see chart & times)")
    assert tokens == ["cut", "oatmeal", "steel"]


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("2", "2"),
        ("1 1/2", "1.5"),
        ("2 1/4", "2.25"),
        ("1 3/4", "1.75"),
        ("4 1/2", "4.5"),
        ("1 1/4", "1.25"),
    ],
)
def test_parse_mixed_number(raw, expected):
    assert build_database._parse_mixed_number(raw) == expected


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("", ""),
        ("see instructions", "see instructions"),
        ("2 cups (500 ml)", "2:1 (2 cups / 500 ml per 1 cup)"),
        ("1 1/2 cups (375 ml)", "1.5:1 (1 1/2 cups / 375 ml per 1 cup)"),
        ("4 cups (1l)", "4:1 (4 cups / 1 L per 1 cup)"),
        ("1 cup (250 ml)", "1:1 (1 cup / 250 ml per 1 cup)"),
        (
            "3-4 cups water per 1 cup dry beans",
            "3–4:1 (3–4 cups / 750–1000 ml per 1 cup dry beans)",
        ),
        (
            "1.5-2 cups water per 1 cup soaked beans",
            "1.5–2:1 (1.5–2 cups / 375–500 ml per 1 cup soaked beans)",
        ),
        (
            "3 cups (750 ml) for porridge, 2-2.5 cups for chewy (Single: 1/3 cup groats & 1 cup liquid)",
            "3:1 porridge / 2–2.5:1 chewy (750 ml or 500–625 ml per 1 cup; Single: 1/3 cup groats & 1 cup liquid)",
        ),
        (
            "3 cups (750ml) per 1 cup (Single: 1/4 cup oats & 3/4 cup liquid)",
            "3:1 (3 cups / 750 ml per 1 cup; Single: 1/4 cup oats & 3/4 cup liquid)",
        ),
    ],
)
def test_format_liquid_ratio(raw, expected):
    assert build_database.format_liquid_ratio(raw) == expected


# ---------------------------------------------------------------------------
# 2. Dataset integrity (cooking_times.json & cooking_times.db)
# ---------------------------------------------------------------------------

def test_json_and_sqlite_datasets_match_and_have_ratios():
    json_path = PROJECT_DIR / "cooking_times.json"
    db_path = PROJECT_DIR / "cooking_times.db"
    assert json_path.exists()
    assert db_path.exists()

    records = json.loads(json_path.read_text(encoding="utf-8"))
    assert len(records) >= 400

    conn = sqlite3.connect(db_path)
    try:
        db_count = conn.execute("SELECT COUNT(*) FROM cooking_times").fetchone()[0]
    finally:
        conn.close()
    assert db_count == len(records)

    buckwheat = next((r for r in records if r["item"] == "Buckwheat"), None)
    assert buckwheat is not None
    assert buckwheat["liquid_ratio"] == "2:1 (2 cups / 500 ml per 1 cup)"

    oat_groat = next((r for r in records if r["item"] == "Oat Groat"), None)
    assert oat_groat is not None
    assert "Stovetop 6L Safety" in oat_groat["notes"]

    legacy_bare = [r for r in records if r["liquid_ratio"] == "2 cups (500 ml)"]
    assert legacy_bare == []


# ---------------------------------------------------------------------------
# 3. Local HTTP server endpoints (scripts/server.py)
# ---------------------------------------------------------------------------

@pytest.fixture()
def isolated_handler(tmp_path, monkeypatch):
    temp_db = tmp_path / "cooking_times.db"
    shutil.copy2(PROJECT_DIR / "cooking_times.db", temp_db)
    monkeypatch.setattr(server, "DB_PATH", str(temp_db))
    monkeypatch.setattr(server, "PROJECT_DIR", str(PROJECT_DIR))

    prev_cwd = os.getcwd()

    def invoke(method, path, body=None, headers=None):
        handler = server.PressureCookerHandler.__new__(server.PressureCookerHandler)
        raw_body = body.encode("utf-8") if isinstance(body, str) else (body or b"")
        handler.path = path
        handler.command = method
        handler.request_version = "HTTP/1.1"
        handler.requestline = f"{method} {path} HTTP/1.1"
        handler.directory = str(PROJECT_DIR)
        handler.client_address = ("127.0.0.1", 0)
        handler.server = None
        msg = Message()
        if raw_body:
            msg["Content-Length"] = str(len(raw_body))
        for k, v in (headers or {}).items():
            msg[k] = v
        handler.headers = msg
        handler.rfile = io.BytesIO(raw_body)
        handler.wfile = io.BytesIO()
        handler._headers_buffer = []
        handler.close_connection = True

        if method == "GET":
            handler.do_GET()
        elif method == "POST":
            handler.do_POST()
        else:
            raise ValueError(f"Unsupported method: {method}")

        raw_resp = handler.wfile.getvalue()
        head, _, resp_body = raw_resp.partition(b"\r\n\r\n")
        status_line = head.splitlines()[0].decode("ascii")
        status_code = int(status_line.split()[1])
        return status_code, resp_body.decode("utf-8")

    try:
        yield invoke
    finally:
        os.chdir(prev_cwd)


def test_server_health_search_notes_and_mobile_web(isolated_handler):
    # /health
    status, body = isolated_handler("GET", "/health")
    assert status == 200
    assert json.loads(body) == {"status": "ok", "app": "Pressure Cooker", "port": 8997}

    # /api/search?q=buckwheat
    status, body = isolated_handler("GET", "/api/search?q=buckwheat")
    assert status == 200
    items = json.loads(body)
    assert any(i["item"] == "Buckwheat" and i["liquid_ratio"].startswith("2:1") for i in items)

    # POST /api/notes -> GET /api/notes -> delete
    payload = json.dumps({"item_id": "test_buckwheat", "note": "Rinse before cooking"})
    status, _ = isolated_handler(
        "POST", "/api/notes", body=payload, headers={"Content-Type": "application/json"}
    )
    assert status == 200

    status, body = isolated_handler("GET", "/api/notes")
    assert status == 200
    assert json.loads(body)["test_buckwheat"] == "Rinse before cooking"

    clear_payload = json.dumps({"item_id": "test_buckwheat", "note": ""})
    status, _ = isolated_handler(
        "POST", "/api/notes", body=clear_payload, headers={"Content-Type": "application/json"}
    )
    assert status == 200

    status, body = isolated_handler("GET", "/api/notes")
    assert status == 200
    assert "test_buckwheat" not in json.loads(body)

    # / and /mobile_web/index.html both serve the unified Autumn Garden app
    for route in ("/", "/mobile_web/index.html"):
        status, body = isolated_handler("GET", route)
        assert status == 200
        assert 'data-theme-mode="autumn"' in body
        assert "assets/autumn_bg_wide.webp" in body


# ---------------------------------------------------------------------------
# 4. Generated HTML & WebP asset invariants
# ---------------------------------------------------------------------------

def test_generated_html_and_webp_assets_are_in_sync():
    mobile_html = (PROJECT_DIR / "mobile_web" / "index.html").read_text(encoding="utf-8")
    root_html = (PROJECT_DIR / "index.html").read_text(encoding="utf-8")
    assert mobile_html == root_html
    for marker in (
        'id="cooker-modal"',
        'id="autumnOpacitySlider"',
        'id="btnScale155"',
        'id="catScrollRight"',
        'id="tierStovetopBtn"',
        'id="tierElectricBtn"',
        'id="tierMiniBtn"',
    ):
        assert marker in mobile_html

    tv_html = (PROJECT_DIR / "👁️_PRESSURE_COOKER.html").read_text(encoding="utf-8")
    assert "http://127.0.0.1:8997/api/notes" in tv_html
    assert "html.distance-oled" in tv_html
    assert '.innerHTML = ""' not in tv_html

    for rel in (
        "assets/autumn_bg_wide.webp",
        "assets/autumn_bg_portrait.webp",
        "mobile_web/assets/autumn_bg_wide.webp",
        "mobile_web/assets/autumn_bg_portrait.webp",
    ):
        asset = PROJECT_DIR / rel
        assert asset.exists(), f"Missing asset: {rel}"
        assert asset.stat().st_size > 50_000, f"Asset unexpectedly small: {rel}"
