#!/usr/bin/env python3
"""Write one funny line: the excuse this Wi-Fi router gave for dropping."""

import os
from pathlib import Path

LINE = (
    "Sorry I vanished: the neighbour's microwave hummed at 2.4GHz, "
    "and I genuinely thought it was my mother calling me home."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name, "")
        if value.strip():
            return Path(value.strip())
    return Path("/output")


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
