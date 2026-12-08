#!/usr/bin/env python3
"""Check local links in Markdown and docs HTML.

External URLs, anchors, mail links and data URIs are skipped. A leading "/" in
docs HTML is resolved against docs/ (the GitHub Pages root). Run from anywhere.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = [
    ROOT / "README.md",
    ROOT / "AGENTS.md",
    ROOT / "CONTEXT.md",
    ROOT / "SECURITY.md",
    ROOT / "NOTICE",
    ROOT / "PROVENANCE.md",
    ROOT / "VERIFICATION.md",
    ROOT / "contracts" / "token.md",
    ROOT / "contracts" / "session.md",
    ROOT / "map" / "SYSTEM.md",
]
HTML = [ROOT / "docs" / "index.html"]
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)")
HTML_LINK = re.compile(r'(?:href|src)="([^"]+)"')
SKIP = ("http://", "https://", "mailto:", "tel:", "#", "data:", "javascript:")


def targets(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    pattern = MD_LINK if path.suffix == ".md" else HTML_LINK
    for match in pattern.finditer(text):
        line = text[: match.start()].count("\n") + 1
        yield line, match.group(1)


def resolve(path, target):
    target = target.split("#", 1)[0].split("?", 1)[0].strip()
    if not target or target.startswith(SKIP):
        return None
    if target.startswith("/"):
        base = ROOT / "docs" if path.suffix == ".html" else ROOT
        return (base / target.lstrip("/")).resolve()
    return (path.parent / target).resolve()


def main():
    missing = []
    checked = 0
    for path in MARKDOWN + HTML:
        if not path.exists():
            missing.append((path, 0, "file does not exist"))
            continue
        for line, target in targets(path):
            candidate = resolve(path, target)
            if candidate is None:
                continue
            checked += 1
            if not candidate.exists():
                missing.append((path, line, target))
    if missing:
        for path, line, target in missing:
            print("MISSING %s:%s -> %s" % (path.relative_to(ROOT), line, target))
        return 1
    print("OK: %d local links checked" % checked)
    return 0


if __name__ == "__main__":
    sys.exit(main())
