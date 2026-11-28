import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "check_quizzes.py"

MCQ = {"q": "Pick", "type": "mcq", "options": ["a", "b"], "answer": 1, "why": "because"}
TF = {"q": "True?", "type": "tf", "answer": True, "why": "because"}
OPEN = {"q": "Explain", "type": "open", "model": "an answer", "marks": 2}


def block(data):
    raw = data if isinstance(data, str) else json.dumps(data)
    return '<script type="application/json" class="quiz">' + raw + "</script>\n"


def run(files, name="a.md"):
    """files: {relative name: content}; returns (code, stdout+stderr)."""
    with tempfile.TemporaryDirectory() as d:
        for n, c in files.items():
            p = Path(d) / n
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(c)
        r = subprocess.run([sys.executable, str(SCRIPT), d], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr


def run_one(content, name="a.md"):
    return run({name: content})


def q(**over):
    d = dict(MCQ)
    d.update(over)
    return d


class CheckQuizzesTest(unittest.TestCase):
    def ok(self, content, name="a.md"):
        code, out = run_one(content, name)
        self.assertEqual(code, 0, out)
        return out

    def bad(self, content, name="a.md"):
        code, out = run_one(content, name)
        self.assertEqual(code, 1, out)
        return out

    def test_valid_md_all_types(self):
        out = self.ok(block([MCQ, TF, OPEN]))
        self.assertIn("1 quizzes, 3 questions OK", out)

    def test_md_without_quiz(self):
        self.ok("# Just notes\n\nNo quiz here.\n")

    def test_invalid_json_reports_file_and_line(self):
        out = self.bad("# t\n\ntext\n" + block("{not json"))
        self.assertIn("a.md:4:", out)

    def test_unknown_type(self):
        self.bad(block([q(type="essay")]))

    def test_mcq_answer_out_of_range(self):
        self.bad(block([q(answer=2)]))

    def test_mcq_answer_string(self):
        self.bad(block([q(answer="1")]))

    def test_tf_answer_string(self):
        self.bad(block([dict(TF, answer="true")]))

    def test_mcq_missing_why(self):
        m = dict(MCQ)
        del m["why"]
        self.bad(block([m]))

    def test_tf_missing_why(self):
        t = dict(TF)
        del t["why"]
        self.bad(block([t]))

    def test_open_missing_model(self):
        self.bad(block([{"q": "Explain", "type": "open"}]))

    def test_md_blank_line_inside_block(self):
        self.bad('<script type="application/json" class="quiz">[\n\n'
                 + json.dumps(MCQ) + "]</script>\n")

    def test_md_raw_lt_inside_block(self):
        self.bad(block([q(q="a < b")]))

    def test_md_escaped_lt_ok(self):
        # JSON escape < is fine
        self.ok(block('[{"q": "a \\u003c b", "type": "tf", "answer": true, "why": "w"}]'))

    def test_md_raw_ampersand_inside_block(self):
        self.bad(block([q(q="a & b")]))

    def test_marks_zero(self):
        self.bad(block([q(marks=0)]))

    def test_marks_negative(self):
        self.bad(block([q(marks=-2)]))

    def test_empty_list(self):
        self.bad(block([]))

    def test_valid_html(self):
        self.ok("<html><body>\n" + block([MCQ]) + "</body></html>\n", "a.html")

    def test_html_escaped_json_rejected(self):
        self.bad(block('[{&quot;type&quot;:&quot;tf&quot;}]'), "a.html")

    def test_dir_reports_only_bad_file(self):
        code, out = run({"good.md": block([MCQ]), "sub/bad.md": block([])})
        self.assertEqual(code, 1, out)
        self.assertIn("bad.md", out)
        self.assertNotIn("good.md", out)

    # Added after review: malformed tags must not be skipped silently.
    def test_reordered_quiz_tag_rejected(self):
        code, out = run_one('<script class="quiz" type="application/json">[]</script>\n')
        self.assertEqual(code, 1, out)
        self.assertIn("quiz tag must be exactly", out)

    def test_missing_path_clean_error(self):
        r = subprocess.run([sys.executable, str(SCRIPT), "/nonexistent/quiz-path"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertNotIn("Traceback", r.stdout + r.stderr)


NUM = {"q": "How many?", "type": "num", "answer": 4, "why": "because"}


def num(**over):
    d = dict(NUM)
    d.update(over)
    return d


class NumAndPartTest(unittest.TestCase):
    """ECSE 316 M1: num type, optional part, no control characters in strings."""
    ok = CheckQuizzesTest.ok
    bad = CheckQuizzesTest.bad

    def bad_says(self, content, *subs):
        out = self.bad(content)
        for s in subs:
            self.assertIn(s, out)

    def test_num_with_unit(self):
        self.ok(block([num(unit="ms")]))

    def test_num_large_integer_with_explicit_rtol(self):
        self.ok(block([num(answer=12001, rtol=0, atol=0.5)]))

    def test_num_zero_with_atol(self):
        self.ok(block([num(answer=0, atol=0.01)]))

    def test_num_zero_tolerance(self):
        # Review M1: rtol 0 with no atol would demand an exact float match.
        self.bad_says(block([num(answer=0.3333, rtol=0)]), "tolerance")

    def test_num_with_options(self):
        self.bad_says(block([num(options=["a", "b"])]), "options")

    def test_num_huge_integer_reports_cleanly(self):
        code, out = run_one(block('[{"q": "x", "type": "num", "answer": ' + "9" * 400 + ', "rtol": 0, "atol": 0.5, "why": "w"}]'))
        self.assertNotIn("Traceback", out)

    def test_part_s_on_mcq(self):
        self.ok(block([q(part="S")]))

    def test_escaped_backslash_tex_ok(self):
        # JSON text \\frac decodes to a real backslash: no control character.
        self.ok(block(r'[{"q": "Is \\frac{1}{2} half?", "type": "tf", "answer": true, "why": "w"}]'))

    def test_num_answer_string(self):
        self.bad_says(block([num(answer="4")]), "answer")

    def test_num_answer_bool(self):
        self.bad_says(block([num(answer=True)]), "answer")

    def test_num_answer_nan(self):
        self.bad_says(block('[{"q": "x", "type": "num", "answer": NaN, "why": "w"}]'), "answer")

    def test_num_answer_infinity(self):
        self.bad_says(block('[{"q": "x", "type": "num", "answer": Infinity, "why": "w"}]'), "answer")

    def test_num_negative_rtol(self):
        self.bad_says(block([num(rtol=-0.1)]), "rtol")

    def test_num_negative_atol(self):
        self.bad_says(block([num(atol=-1)]), "atol")

    def test_num_missing_why(self):
        n = dict(NUM)
        del n["why"]
        self.bad_says(block([n]), "why")

    def test_num_unit_not_string(self):
        self.bad_says(block([num(unit=5)]), "unit")

    def test_num_large_integer_needs_rtol(self):
        self.bad_says(block([num(answer=12001)]), "rtol")

    def test_num_zero_needs_atol(self):
        self.bad_says(block([num(answer=0)]), "atol")

    def test_part_invalid(self):
        self.bad_says(block([q(part="X")]), "part")

    def test_single_backslash_tex_is_control_char(self):
        # JSON text \frac decodes to form feed + "rac".
        self.bad_says(block(r'[{"q": "Is \frac{1}{2} half?", "type": "tf", "answer": true, "why": "w"}]'),
                      "control")

    def test_tab_in_why_is_control_char(self):
        self.bad_says(block(r'[{"q": "x", "type": "tf", "answer": true, "why": "a\tb"}]'), "control")


if __name__ == "__main__":
    unittest.main()
