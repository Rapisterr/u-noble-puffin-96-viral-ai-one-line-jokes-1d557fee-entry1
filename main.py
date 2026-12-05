#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry 1.

One original one-line joke, printed and written to /output/entry.txt.
Print-only runner: no file I/O besides the single required output write.
Gate: entry.txt is UTF-8, 106 chars, a single line (well under 280).
"""

JOKE = "My fitness tracker logged my panic attack as cardio and asked if I wanted to share the route with friends."

print(JOKE)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE + "\n")
