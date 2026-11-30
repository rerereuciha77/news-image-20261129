#!/usr/bin/env python3
"""make.fun entry: Sum up 29 November's world news in one image.

Writes the entry image to /output/entry.png by copying the finished image
this repository holds (image.png). No network access, no randomness: every
run writes the same bytes.

Run:
    python3 main.py

(ENTRY_OUTPUT env var overrides the output path; it exists only so the
program can be tested on a machine without a writable /output.)
"""
import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "image.png"
OUTPUT = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    data = OUTPUT.read_bytes()
    print(f"wrote {OUTPUT} ({len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()})")


if __name__ == "__main__":
    main()
