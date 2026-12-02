import urllib.request
import re
import os
import sys

URL = "https://www.hippressurecooking.com/pressure-cooking-times/"
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
}

req = urllib.request.Request(URL, headers=headers)
try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        content = resp.read().decode('utf-8', errors='ignore')
        print(f"Fetched {len(content)} bytes successfully.")
        with open("raw_index.html", "w", encoding="utf-8") as f:
            f.write(content)
        # Find any tables or links to category charts
        links = re.findall(r'href=[\'"]([^\'"]*cooking[^\'"]*)[\'"]', content, re.IGNORECASE)
        print("Related links found:", set(links[:15]))
except Exception as e:
    print(f"Fetch failed: {e}")
