import tempfile
import unittest
from pathlib import Path
from build import build


class BuildTests(unittest.TestCase):
    def test_build_creates_page_with_calculated_results(self):
        with tempfile.TemporaryDirectory() as directory:
            target = build(Path(directory))
            self.assertTrue(target.is_file())
            page = target.read_text(encoding="utf-8")
            for result in (15, 9, 36, 4):
                self.assertIn(f"<td>{result}</td>", page)
            self.assertIn("<!doctype html>", page)
