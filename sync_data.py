#!/usr/bin/env python3
"""Sync data.json into index.html's inline FALLBACK_DATA block.

Run after editing data.json so the dashboard shows identical data whether
served (fetches data.json directly) or opened via file:// (fetch is
blocked, so the embedded fallback is used instead).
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
    minified = json.dumps(data, separators=(", ", ": "))

    html = HTML_PATH.read_text()
    start = html.index(START_MARKER) + len(START_MARKER)
    end = html.index(END_MARKER)
    new_html = html[:start] + minified + html[end:]

    HTML_PATH.write_text(new_html)
    print(f"Synced {DATA_PATH.name} ({len(minified)} bytes) into {HTML_PATH.name}")


if __name__ == "__main__":
    main()
