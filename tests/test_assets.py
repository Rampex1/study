import re
import unittest
import xml.etree.ElementTree as ET

from test_content import DOCS, REPO, questions

IMG = DOCS / "img"
SVGS = sorted(IMG.glob("*.svg")) if IMG.is_dir() else []
REF = re.compile(r"!\[[^\]]*\]\(img/([^)\s]+\.svg)\)")
SVG_NS = "{http://www.w3.org/2000/svg}"
MKDOCS = (REPO / "mkdocs.yml").read_text(encoding="utf-8")


def referenced():
    return {m for md in DOCS.glob("*.md") for m in REF.findall(md.read_text(encoding="utf-8"))}


class TestSvg(unittest.TestCase):
    def test_references_resolve(self):
        for name in sorted(referenced()):
            with self.subTest(svg=name):
                self.assertTrue((IMG / name).is_file())

    def test_no_orphans(self):
        refs = referenced()
        for f in SVGS:
            with self.subTest(svg=f.name):
                self.assertIn(f.name, refs)

    def test_svg_wellformed(self):
        for f in SVGS:
            with self.subTest(svg=f.name):
                root = ET.parse(f).getroot()
                self.assertIn("viewBox", root.attrib)
                self.assertIsNotNone(root.find(f".//{SVG_NS}title"), "no <title>")
                for el in root.iter():
                    for k, v in el.attrib.items():
                        self.assertFalse(v.startswith(("http://", "https://")), f"{k}={v}")
                        if k.endswith("href"):
                            self.assertTrue(v.startswith("#"), f"external ref {k}={v}")

    # Added in M4 review: enforce the plan's SVG rules (white background, readable text).
    def test_svgs_present(self):
        self.assertTrue(SVGS, "docs/img has no SVGs")

    def test_svg_white_background(self):
        for f in SVGS:
            with self.subTest(svg=f.name):
                rect = ET.parse(f).getroot().find(f"{SVG_NS}rect")
                self.assertIsNotNone(rect, "no top-level background rect")
                self.assertIn(rect.get("fill", "").lower(), {"#fff", "#ffffff", "white"})

    def test_svg_text_at_least_14px(self):
        size = re.compile(r"font-size\s*[:=]\s*\"?(\d+(?:\.\d+)?)")
        for f in SVGS:
            with self.subTest(svg=f.name):
                for m in size.finditer(f.read_text(encoding="utf-8")):
                    self.assertGreaterEqual(float(m.group(1)), 14, m.group(0))


class TestFinalExam(unittest.TestCase):
    def test_final_exam(self):
        if not (DOCS / "final-exam.md").exists():
            self.skipTest("no final-exam.md")
        qs = questions("final-exam.md")  # asserts exactly one quiz block
        by = {t: [q for q in qs if q["type"] == t] for t in ("mcq", "tf", "open")}
        self.assertEqual({t: len(v) for t, v in by.items()}, {"mcq": 20, "tf": 10, "open": 5})
        self.assertEqual(sum(len(v) for v in by.values()), len(qs))
        for q in qs:
            self.assertIn("marks", q, q["q"])
        for t, m in (("mcq", 1), ("tf", 0.5), ("open", 15)):
            for q in by[t]:
                self.assertEqual(q["marks"], m, q["q"])
        self.assertEqual(sum(q["marks"] for q in by["mcq"] + by["tf"]), 25)
        self.assertEqual(sum(q["marks"] for q in by["open"]), 75)
        self.assertIn("final-exam.md", MKDOCS)


class TestNavOrder(unittest.TestCase):
    def test_sections_increasing_and_exam_last(self):
        # Only the nav: section counts; the redirects plugin also names ecse326/ pages (approved 2026-11-28).
        MKDOCS = re.search(r"^nav:\n(?:[ \t].*\n|\n)*", globals()["MKDOCS"], re.M).group(0)
        nums = [int(m) for m in re.findall(r"ecse326/s(\d\d)-[\w-]+\.md", MKDOCS)]
        self.assertEqual(nums, sorted(set(nums)), "nav not strictly increasing")
        if "ecse326/final-exam.md" in MKDOCS:
            last = max(m.end() for m in re.finditer(r"ecse326/s\d\d-[\w-]+\.md", MKDOCS))
            self.assertGreater(MKDOCS.index("ecse326/final-exam.md"), last)


class TestCribSheet(unittest.TestCase):
    def test_four_pages_and_linked(self):
        pdf = (DOCS / "crib-sheet.pdf").read_bytes()
        self.assertEqual(len(re.findall(rb"/Type\s*/Page\b", pdf)), 4)
        self.assertIn("(crib-sheet.pdf)", (DOCS / "index.md").read_text(encoding="utf-8"))


class TestConceptMaps(unittest.TestCase):
    def test_each_section_embeds_its_map(self):
        from test_content import PAGES
        for page in PAGES:
            sid = page[:3]
            with self.subTest(page=page):
                self.assertTrue((REPO / "scripts" / "maps" / f"{sid}.json").is_file())
                self.assertTrue((DOCS / "maps" / f"{sid}-concepts.html").is_file())
                self.assertIn(f'src="../maps/{sid}-concepts.html"', (DOCS / page).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
