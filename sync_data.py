#!/usr/bin/env python3
"""Embed data.json into index.html between the FALLBACK markers.

Run after editing data.json so the file:// fallback (used when the
dashboard is opened without a server) matches the served data.json.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).parent
DATA_PATH = ROOT / "data.json"
HTML_PATH = ROOT / "index.html"

START_MARKER = "/*==FALLBACK_START==*/"
END_MARKER = "/*==FALLBACK_END==*/"


def main():
    data = json.loads(DATA_PATH.read_text())
    payload = json.dumps(data, ensure_ascii=False, separators=(", ", ": "))

    html = HTML_PATH.read_text()
    start = html.index(START_MARKER) + len(START_MARKER)
    end = html.index(END_MARKER)
    if start >= end:
        raise SystemExit("FALLBACK markers not found in index.html")

    new_html = html[:start] + payload + html[end:]
    HTML_PATH.write_text(new_html)
    print(f"Synced {DATA_PATH.name} -> {HTML_PATH.name} ({len(payload)} bytes)")


if __name__ == "__main__":
    main()
