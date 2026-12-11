#!/usr/bin/env python3
"""Write the chosen one-line excuse to /output/entry.txt."""
import os

LINE = "Mom double-clicked and it worked. Dad clicked once and killed the demo."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
