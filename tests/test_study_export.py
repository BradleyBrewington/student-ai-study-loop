import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import study_export  # noqa: E402


class StudyExportTest(unittest.TestCase):
    def test_export_generates_obsidian_and_anki(self) -> None:
        sample = Path(__file__).resolve().parents[1] / "examples" / "calculus-session.json"
        with tempfile.TemporaryDirectory() as tmp:
            md_path, tsv_path = study_export.export_session(sample, Path(tmp))
            md = md_path.read_text(encoding="utf-8")
            tsv = tsv_path.read_text(encoding="utf-8")

            self.assertIn('title: "Calculus Chain Rule and Quotient Rule Review"', md)
            self.assertIn("> [!warning] Line 2", md)
            self.assertIn("#separator:tab", tsv)
            self.assertIn("2x\\cos(x^2)", tsv)
            self.assertEqual(len(tsv.strip().splitlines()), 5)


if __name__ == "__main__":
    unittest.main()
