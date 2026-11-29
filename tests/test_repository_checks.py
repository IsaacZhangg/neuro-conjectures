"""Tests for scripts/check_catalogue.py, check_markdown.py and build_candidate_index.py."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import build_candidate_index  # noqa: E402
import check_catalogue  # noqa: E402
import check_markdown  # noqa: E402

HEADER = "| Problem | Kind | Lean verification status |\n| :-- | :-- | :-: |\n"


def readme(rows: str, replications: str = "") -> str:
    text = "# T\n\n## Results\n\n" + HEADER + rows + "\n"
    if replications:
        text += "## Replications\n\nUnranked.\n\n" + HEADER + replications + "\n"
    return text


class ReadmeTable(unittest.TestCase):
    def parse(self, text: str) -> tuple[dict, list[str]]:
        errors: list[str] = []
        return check_catalogue.parse_readme(text, errors), errors

    def test_competition_ranks_pass(self):
        rows = "".join(
            f"| **{r}.** [x](results/{s}/) | Theorem | ⬜ |\n"
            for r, s in [(1, "a"), (2, "b"), (2, "c"), (4, "d")]
        )
        parsed, errors = self.parse(readme(rows, "| [r](results/e/) | Model claim | ⬜ |\n"))
        self.assertEqual(errors, [])
        self.assertEqual(parsed["c"], (2, "⬜"))
        self.assertEqual(parsed["e"], (None, "⬜"))

    def test_skipped_rank_fails(self):
        rows = "| **1.** [x](results/a/) | Theorem | ⬜ |\n| **3.** [y](results/b/) | Theorem | ⬜ |\n"
        _, errors = self.parse(readme(rows))
        self.assertTrue(any("competition ranking" in e for e in errors))

    def test_tie_then_wrong_rank_fails(self):
        rows = "".join(
            f"| **{r}.** [x](results/{s}/) | Theorem | ⬜ |\n" for r, s in [(1, "a"), (1, "b"), (2, "c")]
        )
        _, errors = self.parse(readme(rows))
        self.assertTrue(any("competition ranking" in e for e in errors))

    def test_duplicate_fails(self):
        rows = "| **1.** [x](results/a/) | Theorem | ⬜ |\n"
        _, errors = self.parse(readme(rows, "| [x](results/a/) | Theorem | ⬜ |\n"))
        self.assertTrue(any("listed twice" in e for e in errors))

    def test_star_mark_is_kept(self):
        parsed, errors = self.parse(readme("| **1.** [x](results/a/) | Theorem | 🟡 ★ |\n"))
        self.assertEqual(errors, [])
        self.assertEqual(parsed["a"], (1, "🟡★"))


class LeanFiles(unittest.TestCase):
    def test_formalization_must_link_existing_lean_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            result = root / "results" / "x"
            result.mkdir(parents=True)
            self.assertFalse(check_catalogue.has_lean(result))
            (result / "FORMALIZATION.md").write_text("[m](../../lean/NeuroConjectures/X.lean)\n")
            self.assertFalse(check_catalogue.has_lean(result))
            lean = root / "lean" / "NeuroConjectures"
            lean.mkdir(parents=True)
            (lean / "X.lean").write_text("theorem t : True := trivial\n")
            self.assertTrue(check_catalogue.has_lean(result))


class CandidateIndex(unittest.TestCase):
    def test_slugs_match_github(self):
        slug = build_candidate_index.github_slug
        self.assertEqual(slug("6. Ising perceptron capacity with a margin"), "6-ising-perceptron-capacity-with-a-margin")
        self.assertEqual(slug("7. Pinwheel density equals π"), "7-pinwheel-density-equals-π")
        self.assertEqual(slug('19. Analytic capacity of Hebbian unlearning ("dreaming")'),
                         "19-analytic-capacity-of-hebbian-unlearning-dreaming")

    def test_index_lists_targets_in_order(self):
        index = build_candidate_index.render_index([(6, "A"), (7, "B|C")])
        self.assertIn("| 6 | [A](#6-a) |", index)
        self.assertIn("| 7 | [B\\|C](#7-bc) |", index)


class Markdown(unittest.TestCase):
    def check(self, text: str, extra: dict[str, str] | None = None) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, body in (extra or {}).items():
                (root / name).write_text(body)
            page = root / "page.md"
            page.write_text(text)
            old = check_markdown.ROOT
            check_markdown.ROOT = root
            try:
                return check_markdown.check_file(page, {})
            finally:
                check_markdown.ROOT = old

    def test_broken_link(self):
        self.assertEqual(len(self.check("[x](missing.md)\n")), 1)

    def test_good_link_and_anchor(self):
        self.assertEqual(self.check("[x](other.md#a-b)\n", {"other.md": "## A b\n"}), [])

    def test_bad_anchor(self):
        self.assertEqual(len(self.check("[x](other.md#nope)\n", {"other.md": "## A b\n"})), 1)

    def test_web_links_and_code_are_skipped(self):
        self.assertEqual(self.check("[x](https://example.org)\n`[y](missing.md)`\n```\n[z](gone.md)\n```\n"), [])

    def test_maths_in_brackets_is_not_a_link(self):
        self.assertEqual(self.check("set v = M[:,i](R+γv(j))\n"), [])

    def test_ragged_table(self):
        self.assertEqual(len(self.check("| a | b |\n| - | - |\n| 1 |\n")), 1)

    def test_bars_in_maths_are_not_a_table(self):
        self.assertEqual(self.check("|x| ≤ 1 for all x\n|y| and |z| too\n"), [])


if __name__ == "__main__":
    unittest.main()
