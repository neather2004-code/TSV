import tempfile
import unittest
from pathlib import Path

from tsv_inspector import inspect_tsv


class InspectTsvTests(unittest.TestCase):
    def inspect_text(self, content: str) -> tuple[int, int, int]:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.tsv"
            path.write_text(content, encoding="utf-8")
            return inspect_tsv(path)

    def test_counts_rows_and_columns(self) -> None:
        self.assertEqual(self.inspect_text("name\tage\nAda\t36\nLinus\t55\n"), (2, 2, 0))

    def test_detects_inconsistent_rows(self) -> None:
        self.assertEqual(self.inspect_text("a\tb\n1\t2\n3\n"), (2, 2, 1))

    def test_empty_file(self) -> None:
        self.assertEqual(self.inspect_text(""), (0, 0, 0))


if __name__ == "__main__":
    unittest.main()
