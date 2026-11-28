import json
import re
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
from check_quizzes import BLOCK  # noqa: E402

DOCS = REPO / "docs" / "ecse326"
PAGES = ["s01-fundamentals.md", "s02-inception.md", "s03-elicitation.md", "s04-elicitation-techniques.md", "s05-use-cases.md", "s06-existing-systems-prototyping.md", "s07-specification.md", "s08-urn-feature-models.md", "s09-grl-ucm.md", "s10-uml.md", "s11-nfr-measures.md", "s12-traceability.md", "s13-vv.md", "s14-negotiation.md", "s15-guest-talks.md"]
LIGHT_PAGES = {"s15-guest-talks.md"}
CITE = re.compile(r"p\.\s?\d+")


def text(page):
    return (DOCS / page).read_text(encoding="utf-8")


def questions(page):
    blocks = BLOCK.findall(text(page))
    assert len(blocks) == 1, f"expected 1 quiz block, found {len(blocks)}"
    return json.loads(blocks[0])


class TestPages(unittest.TestCase):
    def each(self, fn, skip=()):
        for page in PAGES:
            if page in skip:
                continue
            with self.subTest(page=page):
                fn(page)

    def test_pages_exist(self):
        self.each(lambda p: self.assertTrue((DOCS / p).is_file()))

    def test_exactly_one_quiz_block(self):
        self.each(lambda p: self.assertEqual(len(BLOCK.findall(text(p))), 1))

    def test_question_counts(self):
        def check(p):
            qs = questions(p)
            closed = [q for q in qs if q["type"] in ("mcq", "tf")]
            opn = [q for q in qs if q["type"] == "open"]
            self.assertTrue(5 <= len(closed) <= 8, f"mcq/tf count {len(closed)}")
            self.assertTrue(1 <= len(opn) <= 2, f"open count {len(opn)}")
        self.each(check)

    def test_every_question_cites_a_page(self):
        def check(p):
            for q in questions(p):
                key = "model" if q["type"] == "open" else "why"
                self.assertRegex(q.get(key, ""), CITE, q["q"])
        self.each(check)

    def test_has_mermaid_and_exam_admonition(self):
        def check(p):
            lines = text(p).splitlines()
            self.assertTrue(any(l.startswith("```mermaid") for l in lines), "no mermaid")
            self.assertTrue(any(l.startswith("!!! exam") for l in lines), "no !!! exam")
        self.each(check, skip=LIGHT_PAGES)

    def test_first_line_is_h1(self):
        self.each(lambda p: self.assertTrue(text(p).split("\n", 1)[0].startswith("# ")))


class TestNav(unittest.TestCase):
    def test_all_section_pages_in_nav(self):
        nav = (REPO / "mkdocs.yml").read_text(encoding="utf-8")
        for f in sorted(DOCS.glob("s*.md")):
            with self.subTest(page=f.name):
                self.assertIn(f.name, nav)

    def test_quiz_demo_removed(self):
        nav = (REPO / "mkdocs.yml").read_text(encoding="utf-8")
        self.assertNotIn("quiz-demo.md", nav)
        self.assertFalse((DOCS / "quiz-demo.md").exists())


if __name__ == "__main__":
    unittest.main()
