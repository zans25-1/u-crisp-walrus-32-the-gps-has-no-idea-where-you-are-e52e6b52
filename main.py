#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - make.fun entry.

Writes exactly one joke: a single line of dialogue in the voice of a GPS
unit speaking to a driver who is completely lost, to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "In 300 metres, turn right into the river. "
    "Don't worry \u2014 I've already told your passengers this was your idea."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
