"""Check every Markdown file in the repository for broken links and tables.

- A relative link must point to an existing file or folder.
- A '#anchor' link (alone or after a .md path) must match a heading there.
- Every row of a table must have the same number of cells as its header.
Links to websites are not fetched. Code spans and fenced blocks are skipped.
Usage: python scripts/check_markdown.py [files...]   (default: all *.md)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_candidate_index import github_slug  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".venv", ".venvs", ".lake", "node_modules"}
LINK = re.compile(r"(?<!!)\[(?:[^\]\\]|\\.)*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|!\[[^\]]*\]\(([^)\s]+)\)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
HTML_ANCHOR = re.compile(r"<a\s+(?:name|id)=\"([^\"]+)\"")
CODE_SPAN = re.compile(r"`+[^`]*`+")
DIVIDER = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")
PATHLIKE = re.compile(r"[\w./#%~-]+")


def strip_code(text: str) -> list[str]:
    lines, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            lines.append("")
            continue
        lines.append("" if fenced else CODE_SPAN.sub("", line))
    return lines


def anchors(path: Path, cache: dict[Path, set[str]]) -> set[str]:
    if path not in cache:
        seen: dict[str, int] = {}
        found = set()
        for line in strip_code(path.read_text(encoding="utf-8")):
            m = HEADING.match(line)
            if m:
                text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(2))
                text = re.sub(r"[*_`]", "", text)
                slug = github_slug(text.strip())
                n = seen.get(slug, 0)
                seen[slug] = n + 1
                found.add(slug if n == 0 else f"{slug}-{n}")
            found.update(HTML_ANCHOR.findall(line))
        cache[path] = found
    return cache[path]


def cells(line: str) -> int:
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    return len(re.split(r"(?<!\\)\|", body))


def check_file(path: Path, cache: dict[Path, set[str]]) -> list[str]:
    errors = []
    rel = path.relative_to(ROOT)
    lines = strip_code(path.read_text(encoding="utf-8"))
    header_cells = None
    for number, line in enumerate(lines, 1):
        if line.lstrip().startswith("|"):
            if header_cells is None:
                following = lines[number] if number < len(lines) else ""
                if DIVIDER.match(following):
                    header_cells = cells(line)
            elif cells(line) != header_cells:
                errors.append(f"{rel}:{number}: table row has {cells(line)} cells, header has {header_cells}")
        else:
            header_cells = None
        for m in LINK.finditer(line):
            target = m.group(1) or m.group(2)
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, flags=re.I):
                continue  # http(s), mailto and similar are not fetched
            target = target.strip("<>")
            if not PATHLIKE.fullmatch(target):
                continue  # bracketed maths such as M[:,i](x+y), not a link
            path_part, _, anchor = target.partition("#")
            dest = path if not path_part else (path.parent / path_part).resolve()
            if path_part and not dest.exists():
                errors.append(f"{rel}:{number}: broken link {target}")
                continue
            if anchor and dest.is_file() and dest.suffix == ".md":
                if anchor.lower() not in anchors(dest, cache):
                    errors.append(f"{rel}:{number}: no heading for anchor #{anchor} in {dest.relative_to(ROOT)}")
    return errors


def main(argv: list[str]) -> int:
    if argv:
        files = [Path(a).resolve() for a in argv]
    else:
        files = sorted(p for p in ROOT.rglob("*.md") if not SKIP_DIRS & set(p.relative_to(ROOT).parts))
    cache: dict[Path, set[str]] = {}
    errors = []
    for f in files:
        errors.extend(check_file(f, cache))
    for e in errors:
        print("ERROR", e)
    print(f"{len(files)} Markdown file(s) checked, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
