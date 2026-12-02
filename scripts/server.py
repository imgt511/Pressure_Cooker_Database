#!/usr/bin/env python3
"""
Pressure Cooker Local Telemetry & Search Server
Serves the 9-Foot OLED Pressure Cooking Database Interface.
"""

import http.server
import socketserver
import os
import sys
import json
import sqlite3
import urllib.parse

PORT = 8997
DEFAULT_PROJECT_DIR = "/Users/weightless/MUSTA_DEVELOPMENT/Pressure_Cooker_Database"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(SCRIPT_DIR)
if os.path.exists(os.path.join(parent_dir, "cooking_times.db")):
    PROJECT_DIR = parent_dir
elif os.path.exists(DEFAULT_PROJECT_DIR):
    PROJECT_DIR = DEFAULT_PROJECT_DIR
else:
    PROJECT_DIR = parent_dir

HTML_PATH = os.path.join(PROJECT_DIR, "👁️_PRESSURE_COOKER.html")
DB_PATH = os.path.join(PROJECT_DIR, "cooking_times.db")

class PressureCookerHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)

        # Health endpoint for Daemon Radar
        if parsed.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(b'{"status": "ok", "app": "Pressure Cooker", "port": 8997}')
            return

        # User notes endpoint
        if parsed.path == "/api/notes":
            notes_map = {}
            if os.path.exists(DB_PATH):
                conn = sqlite3.connect(DB_PATH)
                cur = conn.cursor()
                cur.execute("CREATE TABLE IF NOT EXISTS user_notes (item_id TEXT PRIMARY KEY, note TEXT, updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
                cur.execute("SELECT item_id, note FROM user_notes")
                for row in cur.fetchall():
                    notes_map[row[0]] = row[1]
                conn.close()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps(notes_map, ensure_ascii=False).encode("utf-8"))
            return

        # API query endpoint
        if parsed.path == "/api/search":
            qs = urllib.parse.parse_qs(parsed.query)
            q = qs.get("q", [""])[0].strip()
            cat = qs.get("category", [""])[0].strip()

            results = []
            if os.path.exists(DB_PATH):
                conn = sqlite3.connect(DB_PATH)
                conn.row_factory = sqlite3.Row
                cur = conn.cursor()

                query = "SELECT * FROM cooking_times WHERE 1=1"
                params = []
                if cat:
                    query += " AND category = ?"
                    params.append(cat)
                if q:
                    tokens = q.split()
                    for t in tokens:
                        stemmed_t = t[:-1] if t.endswith("s") and len(t) > 2 else t
                        query += " AND (item LIKE ? OR subtype LIKE ? OR notes LIKE ? OR item LIKE ?)"
                        like1 = f"%{t}%"
                        like2 = f"%{stemmed_t}%"
                        params.extend([like1, like1, like1, like2])

                query += " ORDER BY category ASC, item ASC LIMIT 200"
                cur.execute(query, params)
                for r in cur.fetchall():
                    results.append(dict(r))
                conn.close()

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps(results, ensure_ascii=False).encode("utf-8"))
            return

        # Serve the primary OLED standing view UI
        if parsed.path in ("/", "/index.html", "/pressure_cooker"):
            if os.path.exists(HTML_PATH):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                with open(HTML_PATH, "rb") as f:
                    self.wfile.write(f.read())
                return

        # Fallback to standard static file serving inside project dir
        os.chdir(PROJECT_DIR)
        super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/notes":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode("utf-8")
            try:
                data = json.loads(body)
                item_id = data.get("item_id", "").strip()
                note = data.get("note", "").strip()

                if item_id and os.path.exists(DB_PATH):
                    conn = sqlite3.connect(DB_PATH)
                    cur = conn.cursor()
                    cur.execute("CREATE TABLE IF NOT EXISTS user_notes (item_id TEXT PRIMARY KEY, note TEXT, updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
                    if note:
                        cur.execute("INSERT OR REPLACE INTO user_notes (item_id, note, updated_at) VALUES (?, ?, CURRENT_TIMESTAMP)", (item_id, note))
                    else:
                        cur.execute("DELETE FROM user_notes WHERE item_id = ?", (item_id,))
                    conn.commit()
                    conn.close()

                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(b'{"status": "ok"}')
                return
            except Exception as e:
                self.send_response(400)
                self.end_headers()
                return

        self.send_response(404)
        self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def log_message(self, format, *args):
        # Silent logger to prevent terminal noise
        return

def main():
    os.chdir(PROJECT_DIR)
    socketserver.TCPServer.allow_reuse_address = True
    try:
        with socketserver.TCPServer(("127.0.0.1", PORT), PressureCookerHandler) as httpd:
            print(f"🔥 Pressure Cooker Server running at http://127.0.0.1:{PORT}")
            httpd.serve_forever()
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"Server already running on port {PORT}.")
            sys.exit(0)
        else:
            raise

if __name__ == "__main__":
    main()
