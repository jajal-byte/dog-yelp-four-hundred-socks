import unittest
import subprocess
import sys
from pathlib import Path

from main import ENTRY, validate


EXPECTED = (
    "5 stars. Every morning he leaves one sock by the door and I eat it by noon. "
    "Six years, no complaint filed. Either he is generous or he owns four hundred socks."
)


class EntryTests(unittest.TestCase):
    def test_entry_exact_text(self):
        self.assertEqual(ENTRY, EXPECTED)

    def test_entry_length(self):
        self.assertEqual(len(ENTRY), 159)

    def test_entry_is_single_line_and_nonblank(self):
        self.assertNotIn("\n", ENTRY)
        self.assertNotIn("\r", ENTRY)
        self.assertTrue(ENTRY.strip())

    def test_validation_rejects_more_than_199_characters(self):
        with self.assertRaisesRegex(SystemExit, "1–199 characters"):
            validate("x" * 200)

    def test_validation_rejects_multiline_text(self):
        with self.assertRaisesRegex(SystemExit, "single line"):
            validate("first\nsecond")

    def test_running_main_writes_identical_bytes(self):
        import tempfile

        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "nested" / "entry.txt"
            result = subprocess.run(
                [sys.executable, str(Path(__file__).with_name("main.py")), str(output_path)],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertEqual(output_path.read_bytes(), EXPECTED.encode("utf-8"))
            self.assertEqual(result.stdout, "159\n")


if __name__ == "__main__":
    unittest.main()
