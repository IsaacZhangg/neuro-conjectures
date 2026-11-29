"""Check that the README table, CONTENTS.md, docs and result folders agree.

- Every results/<slug>/ has README.md with one valid Status line and the
  required files.
- Every result folder is listed exactly once in README.md (ranked Results
  table, or an unranked Replications or Earlier resolutions table) and is
  linked from CONTENTS.md and docs/lean-status.md, and every link there points to an existing folder.
- Ranks in the Results table use competition ranking (1, 2, 2, 4).
- Every result README has one 'Verification:' line whose mark (✅, 🟢, 🟡 or ⬜,
  optionally followed by ★) matches its README row. ✅, 🟢 and 🟡 need Lean
  files: a FORMALIZATION.md in the result folder that links at least one
  existing .lean file under lean/, or (older layout) .lean files in the
  result's own lean/ folder. ★ needs an 'Outside review:' line in REVIEW.md.
- docs/candidates.md numbers its targets 6, 7, ... with no gaps or repeats,
  and its index lists every target in order.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUSES = {"Proved", "Disproved", "Supported", "Refuted", "Partial", "Contested", "Open"}
REQUIRED = ["README.md", "CLAIM.md", "SOURCES.md", "METHODS.md", "REVIEW.md", "check.py"]
LINK = re.compile(r"\]\((?:\.\./)?results/([^/)#]+)/?[^)]*\)")
MARKS = {"✅", "🟢", "🟡", "⬜"}
MARK = re.compile(r"^(✅|🟢|🟡|⬜)( ?★)?")
RANKED = re.compile(r"^\| \*\*([1-9][0-9]*)\.\*\* \[[^\]]+\]\(results/([^/)]+)/\) \|[^|]*\| *([^|]*?) *\|\s*$")
UNRANKED = re.compile(r"^\| \[[^\]]+\]\(results/([^/)]+)/\) \|[^|]*\| *([^|]*?) *\|\s*$")
LEAN_LINK = re.compile(r"\]\(((?:\.\./)+lean/[^)#\s]+\.lean)(?:#[^)]*)?\)")
TARGET = re.compile(r"^## ([0-9]+)\. (.+?)\s*$")
UNRANKED_SECTIONS = ["Replications", "Earlier resolutions"]
FIRST_TARGET = 6
INDEX_START = "<!-- target-index:start -->"
INDEX_END = "<!-- target-index:end -->"


def table_section(readme: str, heading: str) -> list[str]:
    """Return the lines of the first table after '## <heading>'."""
    _, found, rest = readme.partition(f"\n## {heading}\n")
    if not found:
        return []
    out: list[str] = []
    for line in rest.splitlines():
        if line.startswith("## "):
            break  # the section ended before any table
        if line.startswith("|"):
            out.append(line)
        elif out:
            break
    return out


def parse_readme(readme: str, errors: list[str]) -> dict[str, tuple[int | None, str]]:
    """Map slug -> (rank or None, mark cell) from the Results and Replications tables."""
    rows: dict[str, tuple[int | None, str]] = {}
    ranked = table_section(readme, "Results")
    if len(ranked) < 3:
        errors.append("README.md: needs a '## Results' table with at least one ranked row")
    previous: list[int] = []
    for line in ranked[2:]:
        m = RANKED.match(line)
        if not m:
            errors.append(f"README.md: Results row needs '| **N.** [name](results/<slug>/) | kind | mark |': {line}")
            continue
        rank, slug, mark = int(m.group(1)), m.group(2), m.group(3).replace(" ", "")
        position = len(previous) + 1
        if rank != position and (not previous or rank != previous[-1]):
            errors.append(f"README.md: rank {rank} for results/{slug}/ at position {position} breaks competition ranking")
        previous.append(rank)
        if slug in rows:
            errors.append(f"README.md: results/{slug}/ listed twice")
        rows[slug] = (rank, mark)
    for section in UNRANKED_SECTIONS:
        for line in table_section(readme, section)[2:]:
            m = UNRANKED.match(line)
            if not m:
                errors.append(f"README.md: {section} row needs '| [name](results/<slug>/) | kind | mark |': {line}")
                continue
            slug, mark = m.group(1), m.group(2).replace(" ", "")
            if slug in rows:
                errors.append(f"README.md: results/{slug}/ listed twice")
            rows[slug] = (None, mark)
    return rows


def has_lean(d: Path) -> bool:
    if list((d / "lean").rglob("*.lean")):
        return True
    formal = d / "FORMALIZATION.md"
    if not formal.exists():
        return False
    for target in LEAN_LINK.findall(formal.read_text(encoding="utf-8")):
        if (d / target).resolve().is_file():
            return True
    return False


def check_candidates(errors: list[str]) -> int:
    path = ROOT / "docs" / "candidates.md"
    text = path.read_text(encoding="utf-8")
    targets = [(int(m.group(1)), m.group(2)) for m in map(TARGET.match, text.splitlines()) if m]
    numbers = [n for n, _ in targets]
    expected = list(range(FIRST_TARGET, FIRST_TARGET + len(numbers)))
    if numbers != expected:
        errors.append(f"docs/candidates.md: targets must run {FIRST_TARGET}, {FIRST_TARGET + 1}, ... with no gaps or repeats")
    if INDEX_START not in text or INDEX_END not in text:
        errors.append("docs/candidates.md: missing target index (run scripts/build_candidate_index.py)")
    else:
        from build_candidate_index import render_index  # noqa: PLC0415
        current = text.split(INDEX_START, 1)[1].split(INDEX_END, 1)[0].strip("\n")
        if current != render_index(targets).strip("\n"):
            errors.append("docs/candidates.md: target index is out of date (run scripts/build_candidate_index.py)")
    return len(numbers)


def main() -> int:
    errors: list[str] = []
    folders = {p.name for p in (ROOT / "results").iterdir() if p.is_dir()}
    marks = {}
    for slug in sorted(folders):
        d = ROOT / "results" / slug
        for f in REQUIRED:
            if not (d / f).exists():
                errors.append(f"{slug}: missing {f}")
        readme = (d / "README.md").read_text(encoding="utf-8") if (d / "README.md").exists() else ""
        found = re.findall(r"^Status: (\S+)", readme, flags=re.M)
        if len(found) != 1 or found[0] not in STATUSES:
            errors.append(f"{slug}: needs exactly one 'Status: <word>' line with a word from {sorted(STATUSES)}")
        elif found[0] != "Open" and not (d / "check-output.json").exists():
            errors.append(f"{slug}: status {found[0]} needs a recorded check-output.json")
        ver = re.findall(r"^Verification: (.*)$", readme, flags=re.M)
        m = MARK.match(ver[0]) if len(ver) == 1 else None
        if not m:
            errors.append(f"{slug}: needs exactly one 'Verification: <mark>' line, mark one of {sorted(MARKS)}, optionally with ★")
        else:
            marks[slug] = m.group(1) + ("★" if m.group(2) else "")
            if m.group(1) != "⬜" and not has_lean(d):
                errors.append(f"{slug}: mark {m.group(1)} needs a FORMALIZATION.md linking existing files under lean/")
            review = (d / "REVIEW.md").read_text(encoding="utf-8") if (d / "REVIEW.md").exists() else ""
            if m.group(2) and not re.search(r"^Outside review:", review, flags=re.M):
                errors.append(f"{slug}: ★ needs an 'Outside review:' line in REVIEW.md")

    rows = parse_readme((ROOT / "README.md").read_text(encoding="utf-8"), errors)
    for slug in sorted(folders - set(rows)):
        errors.append(f"README.md: does not list results/{slug}/ in the Results, Replications or Earlier resolutions table")
    for slug, (_, cell) in sorted(rows.items()):
        if slug not in folders:
            errors.append(f"README.md: links missing folder results/{slug}/")
        elif slug in marks and cell != marks[slug]:
            errors.append(f"README.md: mark for results/{slug}/ is {cell!r}, its README says {marks[slug]!r}")

    for index in ["CONTENTS.md", "docs/lean-status.md"]:
        linked = set(LINK.findall((ROOT / index).read_text(encoding="utf-8")))
        for slug in sorted(folders - linked):
            errors.append(f"{index}: does not list results/{slug}/")
        for slug in sorted(linked - folders):
            errors.append(f"{index}: links missing folder results/{slug}/")

    targets = check_candidates(errors)
    for e in errors:
        print("ERROR", e)
    print(f"{len(folders)} result(s) and {targets} candidate target(s) checked, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    sys.exit(main())
