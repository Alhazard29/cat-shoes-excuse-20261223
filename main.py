#!/usr/bin/env python3
"""Write the one-line cat-shoes excuse entry."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late: my cat sat on my shoes at 7:12, so I wore my "
    "daughter's light-up sneakers to the 8 a.m. meeting. "
    "They flashed twice when I blamed traffic."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Unique temp name so concurrent runs cannot clobber each other;
    # fsync before the atomic replace so the entry is durable.
    tmp = output_dir / f".entry.txt.tmp.{os.getpid()}"
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    finally:
        tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
