#!/usr/bin/env python3
"""Write Santa's one-line late-delivery excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late, kid—I napped in your shed after the mince pies, "
    "and Dad's trail camera just sent him my 3:12 a.m. snoring photo."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
