"""Fridge Raid Breakfast entry for make.fun (program/v1).

The grader runs this as ``python3 -P -s /bot/main.py`` with no network,
an empty writable output directory, and a read-only copy of the repo at
/bot. This program is deterministic: no clock, no randomness, no network.
It copies the entry files that live beside it into the output directory
so the judge can read them.

Local test (from this directory):
    MAKEFUN_OUTPUT_DIR=/tmp/fridge-raid-out python3 -P -s main.py
"""

import os
import shutil
import sys


def _bot_dir() -> str:
    return os.environ.get(
        "MAKEFUN_BOT_DIR",
        os.path.dirname(os.path.abspath(__file__)),
    )


def _output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> int:
    bot_dir = _bot_dir()
    output_dir = _output_dir()
    os.makedirs(output_dir, exist_ok=True)

    for name in ("entry.txt", "recipe.md"):
        src = os.path.join(bot_dir, name)
        dst = os.path.join(output_dir, name)
        if not os.path.isfile(src):
            print(f"missing source file: {src}", file=sys.stderr)
            return 1
        shutil.copyfile(src, dst)
        os.chmod(dst, 0o644)
        # Read the copy back: a partial copy must fail loudly instead of
        # silently handing the judge a truncated entry.
        with open(src, "rb") as fh_src, open(dst, "rb") as fh_dst:
            if fh_src.read() != fh_dst.read():
                print(f"copy mismatch: {dst} differs from {src}", file=sys.stderr)
                return 1

    with open(os.path.join(output_dir, "entry.txt"), encoding="utf-8") as fh:
        text = fh.read()
    if not text.strip():
        print("entry.txt is empty after copying", file=sys.stderr)
        return 1
    print(f"Wrote entry.txt ({len(text)} characters) and recipe.md to {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
