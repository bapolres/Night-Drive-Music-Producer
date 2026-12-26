import unittest
from pathlib import Path
from prompt import prompt


class PromptTests(unittest.TestCase):
    def test_example(self):
        expected = Path(__file__).resolve().parents[1] / "examples/midnight-frequency.txt"
        self.assertEqual(prompt("industrial", "MIDNIGHT", "FREQUENCY", "DARK MELODIC TECHNO") + "\n",
                         expected.read_text(encoding="utf-8"))

    def test_layouts(self):
        for key, ref, cap in [("industrial","1sb.webp",75), ("amber","1s.webp",124),
                              ("skyline","1sa.webp",128)]:
            with self.subTest(key=key):
                s = prompt(key, "AFTER", "HOURS", "MELODIC TECHNO")
                self.assertIn(ref, s)
                self.assertIn(f"{cap}px", s)

    def test_long_headline(self):
        self.assertIn("75px", prompt("amber", "3AM UNDERGROUND", "PROTOCOL", "DARK TECHNO"))

    def test_background(self):
        s = prompt("industrial", "MIDNIGHT", "FREQUENCY", "TECHNO", background=True)
        self.assertNotIn("FREQUENCY", s)
        self.assertIn("Remove all overlay", s)

    def test_scene(self):
        self.assertIn("Rainy pier", prompt("skyline", "AFTER", "DARK", "TECHNO", "Rainy pier"))

    def test_invalid_line(self):
        for value in (" ", "A\nB", 'A"B'):
            with self.assertRaises(ValueError):
                prompt("industrial", value, "B", "C")


if __name__ == "__main__":
    unittest.main()
