"""Run from the repository root: python -m unittest discover tests"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "plugins/growth-os/skills/search-content-writer/scripts/check_draft.py"
spec = importlib.util.spec_from_file_location("check_draft", SCRIPT)
cd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cd)


def run(text, suffix=".md", keyword=None):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / f"draft{suffix}"
        p.write_text(text, encoding="utf-8")
        kind, blocks = cd.load(p)
        stats, flags = cd.check(blocks, keyword)
    return kind, stats, {f["check"]: f for f in flags}


class CheckDraft(unittest.TestCase):
    def test_clean_draft_has_no_flags(self):
        _, _, f = run("# Goods lift inspection\n\nA goods lift inspection checks the ropes, brakes and doors.\n", keyword="goods lift inspection")
        self.assertEqual(f, {})

    def test_placeholder_is_a_fix(self):
        _, _, f = run("# A\n\nIt takes [need: range] days.\n")
        self.assertEqual(f["open gaps"]["level"], "fix")

    def test_one_listed_word_is_not_flagged(self):
        _, _, f = run("# A\n\nThe firm used financial leverage to buy the site.\n")
        self.assertNotIn("stock phrases", f)

    def test_cluster_is_flagged(self):
        _, _, f = run("# A\n\nOur robust, seamless platform helps teams unlock growth.\n")
        self.assertIn("stock phrases", f)

    def test_reframe_across_sentences(self):
        _, _, f = run("# A\n\nIt's not about the tool. It's about the process.\n")
        self.assertIn("reframes", f)

    def test_real_correction_is_not_flagged(self):
        _, _, f = run("# A\n\nThe meeting is on Tuesday, not Thursday.\n")
        self.assertNotIn("reframes", f)

    def test_figure_with_link_passes_without_link_flags(self):
        self.assertNotIn("figures without a link", run("# A\n\nCosts rose 12% ([ONS](https://example.org)).\n")[2])
        self.assertIn("figures without a link", run("# A\n\nCosts rose 12% last year.\n")[2])

    def test_repeated_answer(self):
        s = "The checklist covers financial, legal, commercial, operational, people, technology and environmental checks."
        _, _, f = run(f"# A\n\n{s}\n\n## B\n\nOther text here.\n\n- {s}\n")
        self.assertIn("repeated answers", f)

    def test_html_ignores_scripts(self):
        kind, _, f = run("<h1>Lift checks</h1><script>var a='TKTK'</script><p>Lift checks take a day.</p>", ".html", "lift checks")
        self.assertEqual((kind, f), ("html", {}))

    def test_two_h1s(self):
        self.assertIn("H1", run("# A\n\ntext\n\n# B\n\ntext\n")[2])


if __name__ == "__main__":
    unittest.main()
