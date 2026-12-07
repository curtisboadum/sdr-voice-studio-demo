#!/usr/bin/env python3
"""Check that every tracked file appears in CONTEXT.md.

The file index is intentionally plain text. This keeps the check dependency-free
and makes the context readable to a human reviewer.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    tracked = subprocess.check_output(
        ["git", "ls-files"], cwd=str(ROOT), text=True
    ).splitlines()
    context = (ROOT / "CONTEXT.md").read_text(encoding="utf-8")
    missing = [path for path in tracked if path not in context]
    if missing:
        print("NOT INDEXED in CONTEXT.md:")
        for path in missing:
            print("  " + path)
        return 1
    print("OK: %d tracked files indexed" % len(tracked))
    return 0


if __name__ == "__main__":
    sys.exit(main())
