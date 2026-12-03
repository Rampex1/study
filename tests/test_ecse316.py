import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from test_content import BLOCK, CITE, REPO

DOCS316 = REPO / "docs" / "ecse316"
IMG316 = DOCS316 / "img"
MKDOCS = (REPO / "mkdocs.yml").read_text(encoding="utf-8")
SIGNALS = ["s01-signals.md", "s02-operations-impulse.md", "s03-convolution.md", "s04-fourier-series.md", "s05-fourier-transform.md", "s06-dt-dtft.md", "s07-sampling.md", "s08-systems.md", "s09-laplace.md"]
NETWORKS = ["n01-internet-overview.md", "n02-delay-throughput.md", "n03-http.md", "n04-email-dns.md", "n05-p2p-video-sockets.md", "n06-transport-udp.md", "n07-rdt-gbn-sr.md", "n08-tcp.md", "n09-congestion.md", "n10-router.md", "n11-ip.md"]
SVGS = sorted(IMG316.glob("*.svg")) if IMG316.is_dir() else []
REF = re.compile(r"!\[[^\]]*\]\(img/([^)\s]+\.svg)\)")
SVG_NS = "{http://www.w3.org/2000/svg}"
FONT = re.compile(r"font(-size)?\s*:\s*(\d+(?:\.\d+)?)")
SOLUTION = '??? success "Solution"'


def text(page):
    return (DOCS316 / page).read_text(encoding="utf-8")


def existing():
    return [p for p in SIGNALS + NETWORKS if (DOCS316 / p).is_file()]


def referenced():
    return {m for md in DOCS316.glob("*.md") for m in REF.findall(md.read_text(encoding="utf-8"))}


class TestPages(unittest.TestCase):
    def each(self, fn):
        for page in existing():
            with self.subTest(page=page):
                fn(page)

    def test_overview(self):
        self.assertTrue((DOCS316 / "index.md").is_file())
        self.assertTrue(text("index.md").startswith("# "))

    def test_first_line_is_h1(self):
        self.each(lambda p: self.assertTrue(text(p).startswith("# ")))

    def test_listed_pages_in_nav(self):
        self.each(lambda p: self.assertIn(f"ecse316/{p}", MKDOCS))

    def test_all_section_files_in_nav(self):
        for f in sorted([*DOCS316.glob("s*.md"), *DOCS316.glob("n*.md")]):
            with self.subTest(page=f.name):
                self.assertIn(f"ecse316/{f.name}", MKDOCS)

    def test_exactly_one_quiz_block(self):
        self.each(lambda p: self.assertEqual(len(BLOCK.findall(text(p))), 1))

    def test_question_counts(self):
        def check(p):
            qs = json.loads(BLOCK.findall(text(p))[0])
            closed = [q for q in qs if q["type"] in ("mcq", "tf", "num")]
            opn = [q for q in qs if q["type"] == "open"]
            self.assertTrue(4 <= len(closed) <= 8, f"tf/mcq/num count {len(closed)}")
            self.assertTrue(1 <= len(opn) <= 3, f"open count {len(opn)}")
        self.each(check)

    def test_every_question_cites_a_page(self):
        def check(p):
            for q in json.loads(BLOCK.findall(text(p))[0]):
                key = "model" if q["type"] == "open" else "why"
                self.assertRegex(q.get(key, ""), CITE, q["q"])
        self.each(check)

    def test_worked_solutions(self):
        def check(p):
            n = sum(l.startswith(SOLUTION) for l in text(p).splitlines())
            self.assertGreaterEqual(n, 2, "fewer than two worked solutions")
        self.each(check)


class TestSvg(unittest.TestCase):
    def test_references_resolve(self):
        for name in sorted(referenced()):
            with self.subTest(svg=name):
                self.assertTrue((IMG316 / name).is_file())

    def test_no_orphans(self):
        refs = referenced()
        for f in SVGS:
            with self.subTest(svg=f.name):
                self.assertIn(f.name, refs)

    def test_svg_rules(self):
        for f in SVGS:
            with self.subTest(svg=f.name):
                root = ET.parse(f).getroot()
                self.assertIn("viewBox", root.attrib)
                self.assertIsNotNone(root.find(f".//{SVG_NS}title"), "no <title>")
                first = next(iter(root), None)
                self.assertIsNotNone(first, "empty svg")
                self.assertEqual(first.tag, f"{SVG_NS}rect", "first child is not a background rect")
                self.assertIn(first.get("fill", "").lower(), {"#fff", "#ffffff", "white"})
                for el in root.iter():
                    for k, v in el.attrib.items():
                        self.assertFalse(v.startswith(("http://", "https://")), f"{k}={v}")
                sizes = [float(m.group(2)) for m in FONT.finditer(f.read_text(encoding="utf-8"))]
                for s in sizes:
                    self.assertGreaterEqual(s, 14)
                if root.find(f".//{SVG_NS}text") is not None:
                    self.assertTrue(sizes, "text without a font size")


class TestGenerated(unittest.TestCase):
    def test_plots_deterministic_and_committed(self):
        try:
            import matplotlib  # noqa: F401
        except ImportError:
            self.skipTest("matplotlib not installed")
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            outs = []
            for d in (a, b):
                r = subprocess.run([sys.executable, "scripts/plots_ecse316.py", "--out", d],
                                   cwd=REPO, capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                outs.append({p.name: p.read_bytes() for p in Path(d).glob("*.svg")})
            self.assertTrue(outs[0], "generator wrote no SVGs")
            self.assertEqual(sorted(outs[0]), sorted(outs[1]))
            for name in outs[0]:
                with self.subTest(svg=name):
                    self.assertEqual(outs[0][name], outs[1][name], "not deterministic")
            for f in SVGS:
                if f.name in outs[0]:
                    with self.subTest(committed=f.name):
                        self.assertEqual(f.read_bytes(), outs[0][f.name], "stale: rerun the generator")

    def test_parse_num(self):
        node = shutil.which("node")
        if node is None:
            self.skipTest("node not installed")
        inputs = ["pi/3", "2^12", "1e-3", "2 * pi", "π",
                  "abc", "1/0", "1//2", "2pi", "(2)(3)", "", "8,000", "-2^2"]
        js = ("const {parseNum} = require(%s);"
              "const xs = %s.map(s => { const v = parseNum(s); return Number.isNaN(v) ? 'NaN' : v; });"
              "console.log(JSON.stringify(xs));") % (json.dumps(str(REPO / "docs" / "js" / "quiz.js")),
                                                    json.dumps(inputs))
        r = subprocess.run([node, "-e", js], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        got = dict(zip(inputs, json.loads(r.stdout)))
        for s, want in (("pi/3", 1.0472), ("2 * pi", 6.2832), ("π", 3.1416)):
            with self.subTest(input=s):
                self.assertAlmostEqual(got[s], want, delta=1e-4)
        for s, want in (("2^12", 4096), ("1e-3", 0.001)):
            with self.subTest(input=s):
                self.assertEqual(got[s], want)
        for s in inputs[5:]:
            with self.subTest(input=s):
                self.assertEqual(got[s], "NaN")


    def test_parse_num_review_cases(self):
        # Review M1: leading zeros, unicode minus/times, parenthesised powers.
        got = self.node("const {parseNum} = require(Q); console.log(JSON.stringify("
                        "['05', '2^08', '\u22123', '2\u00d73', '(-2)^2', '2^-1'].map(parseNum)))")
        self.assertEqual(got, [5, 256, -3, 6, 4, 0.5])

    def test_grading_and_answer_text(self):
        got = self.node(
            "const {isCorrect, fmt} = require(Q); console.log(JSON.stringify(["
            "isCorrect({answer: 4}, 4.04), isCorrect({answer: 4}, 4.05),"
            "isCorrect({answer: 0, atol: 0.01}, 0.005), isCorrect({answer: 12001, rtol: 0, atol: 0.5}, 12002),"
            "fmt({answer: 1.0471975}), fmt({answer: 65536}), fmt({answer: 1.0472, rtol: 1e-4})]))")
        self.assertEqual(got, [True, False, True, False, "1.047", "65536", "1.0472"])

    def node(self, js):
        node = shutil.which("node")
        if node is None:
            self.skipTest("node not installed")
        js = js.replace("Q", json.dumps(str(REPO / "docs" / "js" / "quiz.js")), 1)
        r = subprocess.run([node, "-e", js], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout)

def shingles(s, n=10):
    w = re.sub(r"[^a-z0-9]+", " ", s.lower()).split()
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


class TestMidterms(unittest.TestCase):
    def test_midterm_overlap(self):
        pdfs = [REPO / "ECSE316" / "midterms" / f"midterm-{i}.pdf" for i in (1, 2)]
        if shutil.which("pdftotext") is None or not all(p.is_file() for p in pdfs):
            self.skipTest("pdftotext or midterm PDFs missing")
        exam = set()
        for pdf in pdfs:
            page = 2  # page 1 is the cover
            while True:
                r = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), str(pdf), "-"],
                                   capture_output=True, text=True)
                if r.returncode != 0:
                    break
                if "Formula sheet" not in r.stdout:
                    exam |= shingles(r.stdout)
                page += 1
        self.assertTrue(exam, "no text extracted from midterms")
        ours = set()
        for md in DOCS316.glob("*.md"):
            ours |= shingles(md.read_text(encoding="utf-8"))
        common = sorted(exam & ours)
        self.assertFalse(common, f"{len(common)} 10-word phrases copied from midterms, e.g. {common[:5]}")


class TestComplete(unittest.TestCase):
    def test_all_pages_exist(self):
        for page in SIGNALS + NETWORKS + ["final-exam.md"]:
            with self.subTest(page=page):
                self.assertTrue((DOCS316 / page).is_file())


class TestFinalExam(unittest.TestCase):
    PAGE = DOCS316 / "final-exam.md"

    def page(self):
        self.assertTrue(self.PAGE.is_file(), "docs/ecse316/final-exam.md missing")
        return self.PAGE.read_text(encoding="utf-8")

    def blocks(self):
        return [json.loads(b) for b in BLOCK.findall(self.page())]

    def items(self):
        return [q for b in self.blocks() for q in b]

    def test_first_line_is_h1(self):
        self.assertTrue(self.page().startswith("# "))

    def test_in_nav(self):
        self.assertTrue("ecse316/final-exam.md" in MKDOCS, "ecse316/final-exam.md not in mkdocs.yml")

    def test_eight_quiz_blocks(self):
        self.assertEqual(len(BLOCK.findall(self.page())), 8)

    def test_every_item_has_marks_and_part(self):
        for q in self.items():
            with self.subTest(q=q.get("q", "")[:60]):
                self.assertIsInstance(q.get("marks"), (int, float))
                self.assertNotIsInstance(q.get("marks"), bool)
                self.assertIn(q.get("part"), {"S", "N"})

    def test_block_mark_totals(self):
        self.assertEqual([sum(q["marks"] for q in b) for b in self.blocks()], [24, 14, 14, 12, 14, 14, 14, 14])

    def test_overall_and_part_totals(self):
        qs = self.items()
        self.assertEqual(sum(q["marks"] for q in qs), 120)
        self.assertEqual(sum(q["marks"] for q in qs if q["part"] == "S"), 66)
        self.assertEqual(sum(q["marks"] for q in qs if q["part"] == "N"), 54)

    def test_block_one_short_answers(self):
        b = self.blocks()[0]
        self.assertEqual(len(b), 12)
        self.assertTrue(all(q["marks"] == 2 for q in b), "every block-1 item is worth 2")
        for t in ("open", "num"):
            with self.subTest(type=t):
                parts = sorted(q["part"] for q in b if q["type"] == t)
                self.assertEqual(parts, ["N"] * 3 + ["S"] * 3)

    def test_long_questions_split_by_part(self):
        bs = self.blocks()
        for i, part in [(i, "S") for i in range(1, 5)] + [(i, "N") for i in range(5, 8)]:
            with self.subTest(block=i + 1):
                self.assertEqual({q["part"] for q in bs[i]}, {part})

    def test_every_question_cites_a_page(self):
        for q in self.items():
            with self.subTest(q=q["q"][:60]):
                key = "model" if q["type"] == "open" else "why"
                self.assertRegex(q.get(key, ""), CITE)


class TestConceptMaps(unittest.TestCase):
    def test_each_section_embeds_its_map(self):
        for page in existing():
            sid = page[:3]
            with self.subTest(page=page):
                self.assertTrue((REPO / "scripts" / "maps" / "ecse316" / f"{sid}.json").is_file())
                self.assertTrue((DOCS316 / "maps" / f"{sid}-concepts.html").is_file())
                self.assertIn(f'src="../maps/{sid}-concepts.html"', text(page))


if __name__ == "__main__":
    unittest.main()
