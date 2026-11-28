import re
import subprocess
import tempfile
import unittest
from pathlib import Path

from test_content import REPO

# Text, not yaml.safe_load: mkdocs.yml contains a !!python/name: tag.
MKDOCS = (REPO / "mkdocs.yml").read_text(encoding="utf-8")
OLD = ["s01-fundamentals.md", "s02-inception.md", "s03-elicitation.md", "s04-elicitation-techniques.md", "s05-use-cases.md", "s06-existing-systems-prototyping.md", "s07-specification.md", "s08-urn-feature-models.md", "s09-grl-ucm.md", "s10-uml.md", "s11-nfr-measures.md", "s12-traceability.md", "s13-vv.md", "s14-negotiation.md", "s15-guest-talks.md", "final-exam.md"]


def plugins():
    m = re.search(r"^plugins:[ \t]*\n((?:[ \t]+.*\n?|[ \t]*\n)*)", MKDOCS, re.M)
    return m.group(1) if m else None


class TestRedirects(unittest.TestCase):
    def section(self):
        sec = plugins()
        self.assertIsNotNone(sec, "no plugins: section in mkdocs.yml")
        return sec

    def test_plugins_keep_search_and_add_redirects(self):
        sec = self.section()
        self.assertRegex(sec, re.compile(r"^\s*-\s*search\s*:?\s*$", re.M))
        self.assertRegex(sec, re.compile(r"^\s*-\s*redirects\s*:?\s*$", re.M))
        self.assertIn("redirect_maps", sec)

    def test_old_paths_map_to_ecse326(self):
        sec = self.section()
        for old in OLD:
            with self.subTest(old=old):
                o = re.escape(old)
                self.assertRegex(sec, re.compile(rf"^\s*['\"]?{o}['\"]?\s*:\s*['\"]?ecse326/{o}['\"]?\s*$", re.M))

    def test_targets_exist(self):
        for old in OLD:
            with self.subTest(target=old):
                self.assertTrue((REPO / "docs" / "ecse326" / old).is_file())

    def test_build_writes_redirect_page(self):
        mkdocs = REPO / ".venv" / "bin" / "mkdocs"
        if not mkdocs.is_file():
            self.skipTest("mkdocs not installed in .venv")
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run([str(mkdocs), "build", "-q", "--site-dir", tmp], cwd=REPO,
                               capture_output=True, text=True, timeout=120)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            page = Path(tmp) / "s01-fundamentals" / "index.html"
            self.assertTrue(page.is_file(), "no redirect page for s01-fundamentals")
            self.assertIn("ecse326/s01-fundamentals/", page.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
