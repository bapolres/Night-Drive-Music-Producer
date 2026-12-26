import subprocess
import sys
import tempfile
import unittest
from producer import build, read, ROOT, Path


class TestProducer(unittest.TestCase):
    def setUp(self):
        self.b = read(ROOT / "templates/brief.json")

    def test_snapshot(self):
        self.assertEqual(build(self.b, []), read(ROOT / "templates/preview.json"))

    def test_presets(self):
        for name in read(ROOT / "presets/styles.json"):
            self.assertFalse(build(dict(self.b, preset=name), [])["instrumental"])

    def test_invalid(self):
        for field, value in [("duration", 361), ("duration", 9), ("title","a"*81),
                             ("lyrics","a"*5001), ("voice","x"*1001), ("max_mode","false"),
                             ("hook","missing"), ("model","V5"), ("bpm",True)]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                build(dict(self.b, **{field:value}), [])

    def test_duplicates(self):
        for key in ["theme","title","hook"]:
            with self.assertRaisesRegex(ValueError, "Repeated " + key):
                build(self.b, [dict(title="x", theme="y", hook="z") |
                               {key:self.b[key].upper()+"!"}])

    def test_catalog(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "songs.json"
            path.write_text("[]")
            cmd = [sys.executable, ROOT/"scripts/producer.py", ROOT/"templates/brief.json", path]
            subprocess.run(cmd, check=True, capture_output=True)
            self.assertEqual(read(path), [])
            subprocess.run(cmd+["--accept","demo"], check=True)
            self.assertEqual(read(path)[0]["audio_id"], "demo")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
