#!/usr/bin/env python3
"""Useless Invention Pitch Tank entry (revised).

Writes a single one-line pitch (146 characters, under the 200 gate) to
/output/entry.txt. Stdlib only, deterministic: the same bytes every run.

The pitch: the BackMirror, a pocket mirror that only shows the back of
your head — so you can finally see what everyone behind you has been
laughing at. Named made-up object, plain everyday job (showing your
face) it fails to improve, sold with a straight face to a sharp-tongued
investor. The joke lands on the first read and closes on its strongest
beat: "laughing at" is the last word. Revision: the first draft pitched
the SleepIn alarm clock; the reviser switched to the BackMirror because
its laugh is instant and visual, its premise is fresher than the
well-worn snooze-button gag, and the tightened wording (146 chars, down
from 157) keeps the punchline on the final words.
"""

import os

ENTRY = "Meet the BackMirror: a pocket mirror that only shows the back of your head — so you can finally see what everyone behind you has been laughing at."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
