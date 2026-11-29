"""Write the target index at the top of docs/candidates.md.

The index is generated from the '## N. Title' headings, so it never drifts
from the entries. scripts/check_catalogue.py fails if it is out of date.
Usage: python scripts/build_candidate_index.py
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / "docs" / "candidates.md"
TARGET = re.compile(r"^## ([0-9]+)\. (.+?)\s*$")
START = "<!-- target-index:start -->"
END = "<!-- target-index:end -->"
ANCHOR_BEFORE = "## Open mathematical conjectures"


def github_slug(heading: str) -> str:
    """GitHub's heading anchor: lowercase, drop punctuation, spaces to hyphens."""
    out = []
    for ch in heading.lower():
        cat = unicodedata.category(ch)
        if ch in " -":
            out.append("-" if ch == " " else ch)
        elif cat[0] in "LMN" or cat == "Pc":
            out.append(ch)
    return "".join(out)


def render_index(targets: list[tuple[int, str]]) -> str:
    lines = [
        "",
        "| # | Target |",
        "| --: | :-- |",
    ]
    for number, title in targets:
        anchor = github_slug(f"{number}. {title}")
        lines.append(f"| {number} | [{title.replace('|', chr(92) + '|')}](#{anchor}) |")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    text = PATH.read_text(encoding="utf-8")
    targets = [(int(m.group(1)), m.group(2)) for m in map(TARGET.match, text.splitlines()) if m]
    block = f"{START}\n{render_index(targets)}\n{END}"
    if START in text and END in text:
        head, rest = text.split(START, 1)
        _, tail = rest.split(END, 1)
        text = head + block + tail
    else:
        if ANCHOR_BEFORE not in text:
            print(f"Cannot find '{ANCHOR_BEFORE}' in {PATH}", file=sys.stderr)
            return 1
        head, tail = text.split(ANCHOR_BEFORE, 1)
        text = head + "## Index\n\n" + block + "\n\n" + ANCHOR_BEFORE + tail
    PATH.write_text(text, encoding="utf-8")
    print(f"Indexed {len(targets)} targets in {PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
