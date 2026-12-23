#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You — one-line entry.

The whole entry is the single sentence below; running main.py writes
it to /output/entry.txt for the grader.
"""
import os

LINE = 'I rang at seven; you snoozed me nine times, so technically we overslept together.'

assert 0 < len(LINE) <= 150, "keep it to one short line"
assert len(LINE.split()) <= 20, "the alarm's excuse must stay within 20 words"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
