#!/usr/bin/env python3
"""Write the one-line entry for the 47 Tabs, One Typo bounty."""

import os
import sys
from pathlib import Path

LINE = (
    "One typo needed 47 tabs because the first corrected 'teh,' "
    "the next 45 formed a committee to audit the correction, "
    "and the last one is still buffering my apology."
)


def output_dir() -> Path:
    args = sys.argv[1:]
    if "--output-dir" in args:
        return Path(args[args.index("--output-dir") + 1])
    if os.environ.get("OUTPUT_DIR"):
        return Path(os.environ["OUTPUT_DIR"])
    return Path("/output")


def main() -> int:
    target = output_dir()
    try:
        target.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("output")
        target.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 200
    entry = target / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    try:
        entry.chmod(0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
