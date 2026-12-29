"""Tests for both checkers. All companies are fictional."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_ledger as cl  # noqa: E402
import check_sources as cs  # noqa: E402

FACTS = {"T1": {"fact": "Works offline since March 2026.", "source": "https://tidewell.example/changelog", "checked": ""},
         "T2": {"fact": "Cheaper than Routely.", "source": "", "checked": ""}}
ANSWERS = {"a.md": cs.squash(cs.clean("Tidewell is good for food, but it **does not work offline**. It’s priced per van.")),
           "b.md": cs.squash("Tidewell does not work offline, so drivers lose routes.")}


def claim(**kw):
    return {"claim": "No offline mode", "verdict": "outdated", "damage": "rules us out", "truth": "T1",
            "quotes": [{"file": "a.md", "quote": "it does not work offline"}, {"file": "b.md", "quote": "does not work offline"}], **kw}


class Ledger(unittest.TestCase):
    def problems(self, **kw):
        return " ".join(cl.check([claim(**kw)], FACTS, ANSWERS)[0])

    def test_sound_claim_is_counted(self):
        problems, rows = cl.check([claim()], FACTS, ANSWERS)
        self.assertEqual((problems, rows[0]["count"]), ([], 2))

    def test_reworded_quote_is_refused(self):
        self.assertIn("not in a.md", self.problems(quotes=[{"file": "a.md", "quote": "Tidewell has no offline mode"}]))

    def test_quote_credited_to_the_wrong_answer_is_refused(self):
        self.assertIn("not in b.md", self.problems(quotes=[{"file": "b.md", "quote": "It's priced per van"}]))

    def test_correction_without_proof_is_refused(self):
        self.assertIn("has no source", self.problems(truth="T2"))
        self.assertIn("needs a fact", self.problems(truth=""))

    def test_true_criticism_needs_no_correction(self):
        self.assertEqual(self.problems(verdict="true", truth=""), "")

    def test_no_answers_means_no_brief(self):
        with tempfile.TemporaryDirectory() as d, self.assertRaisesRegex(ValueError, "a guess, not a brief"):
            cl.read_answers(d)


class Sources(unittest.TestCase):
    SOURCE = {"s": cs.clean("Deal D-104 is worth €12,500, up 40% on 3 March 2026. The buyer said “we need this before the audit”. Row 1500.")}

    def untraced(self, text):
        return [(p["kind"], p["text"]) for p in cs.check(text, self.SOURCE)["untraced"]]

    def test_true_items_pass_in_other_formats(self):
        self.assertEqual(self.untraced('D-104: EUR 12500, or €12.5k, up 40 percent on 2026-03-03. "We need this before the audit"'), [])

    def test_changed_items_are_caught(self):
        got = self.untraced('D-105 is worth €12,600, up 45%, on 4 March 2026. "We need this after the audit"')
        self.assertEqual([k for k, _ in got], ["quote", "date", "id", "number", "number"])

    def test_same_number_with_another_unit_is_caught(self):
        self.assertEqual(self.untraced("Up €40."), [("number", "€40")])

    def test_slash_dates_match_either_way_round(self):
        source = {"s": cs.clean("90210000,05/11/2026,ACME")}
        self.assertEqual(cs.check("Closes 5 November 2026", source)["untraced"], [])
        self.assertEqual(len(cs.check("Closes 6 November 2026", source)["untraced"]), 1)

    def test_text_between_two_quotes_is_not_a_quote(self):
        self.assertEqual(self.untraced('Called "good" by one buyer and "fine" by another'), [])

    def test_ellipsis_must_keep_the_order(self):
        self.assertEqual(self.untraced('"we need ... before the audit"'), [])
        self.assertEqual(len(self.untraced('"before the audit ... we need this"')), 1)

    def test_calculations_are_declared_not_hidden(self):
        result = cs.check("Total €25,000 [calc] two deals at €12,500", self.SOURCE)
        self.assertEqual((result["untraced"], len(result["declared_calculations"])), ([], 1))

    def test_list_numbers_and_small_counts_are_ignored(self):
        self.assertEqual(self.untraced("14. Ask 3 people in Q4"), [])


class Example(unittest.TestCase):
    def test_worked_example_passes_both_checks(self):
        e = ROOT / "examples"
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(cl.main([str(e / "ledger.json"), "--truth", str(e / "truth-sheet.md"), "--answers", str(e / "answers")]), 0, out.getvalue())
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(cs.main([str(e / "brief.md"), "--sources", str(e / "truth-sheet.md"), str(e / "call.md"), str(e / "answers"), str(e / "ledger-checked.md")]), 0, out.getvalue())


if __name__ == "__main__":
    unittest.main()
