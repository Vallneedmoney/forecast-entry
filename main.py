#!/usr/bin/env python3
"""Funniest forecast for a city that isn't: Drizzleford.

Writes one line (max 120 chars) to /output/entry.txt.
Standard library only.
"""

import os

LINE = "Drizzleford: light rain all week, except Tuesday, when the rain falls up. Umbrellas will be issued at the town hall."

def main():
    if not 1 <= len(LINE) <= 120:
        raise SystemExit("line must be 1-120 chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
