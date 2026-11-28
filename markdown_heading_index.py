"""Extract Markdown ATX and Setext headings with line numbers."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

_ATX = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*)|[ \t]*)$")
_SETEXT = re.compile(r"^ {0,3}(=+|-+)[ \t]*$")
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def extract_headings(text: str) -> list[dict[str, object]]:
    """Return ATX/Setext headings, excluding fenced code blocks."""
    headings: list[dict[str, object]] = []
    lines = text.splitlines()
    fence_char: str | None = None
    fence_size = 0
    previous: tuple[str, int] | None = None
    for number, line in enumerate(lines, start=1):
        marker = _FENCE.match(line)
        if fence_char is not None:
            if marker and marker.group(1)[0] == fence_char and len(marker.group(1)) >= fence_size:
                fence_char = None
            previous = None
            continue
        if marker:
            fence_char = marker.group(1)[0]
            fence_size = len(marker.group(1))
            previous = None
            continue
        atx = _ATX.match(line)
        if atx:
            title = (atx.group(2) or "").strip()
            title = re.sub(r"[ \t]+#+[ \t]*$", "", title).strip()
            headings.append({"level": len(atx.group(1)), "text": title, "line": number})
            previous = None
            continue
        setext = _SETEXT.match(line)
        if setext and previous is not None:
            title, title_line = previous
            headings.append({"level": 1 if setext.group(1).startswith("=") else 2, "text": title.strip(), "line": title_line})
            previous = None
            continue
        previous = (line, number) if line.strip() else None
    return headings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="List Markdown headings with levels and line numbers.")
    parser.add_argument("file", help="UTF-8 Markdown file, or - for standard input")
    args = parser.parse_args(argv)
    try:
        text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(f"markdown-heading-index: {exc}", file=sys.stderr)
        return 2
    json.dump(extract_headings(text), sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
