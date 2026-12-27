"""Run with python3 -B scripts/test_video.py -v."""
import contextlib
import io
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from check import check
from plan import pack, validate, DEFAULT
import json


class VideoTests(unittest.TestCase):
    def render(self, engine, resolution="1080p"):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            pack(engine, resolution)
        return buf.getvalue().split("```text\n")[1:]

    def test_count(self):
        self.assertEqual(len(self.render("both")), 20)

    def test_timing(self):
        for engine in ("muse", "vids"):
            shots = self.render(engine)
            self.assertEqual(len(shots), 10)
            for shot in shots:
                for marker in ("0–2s:", "2–8s:", "8–10s:"):
                    self.assertEqual(shot.count(marker), 1)

    def test_direction(self):
        rows=validate(json.loads(DEFAULT.read_text()))
        self.assertEqual(len(set(r["view"] for r in rows)),10)
        for k,v in [("join", rows[0]["join"]), ("view","driver"),
                    ("opening","Use supplied image"), ("rig","missing lens")]:
            with self.subTest(k=k), self.assertRaises(ValueError):
                validate([rows[0], dict(rows[1], **{k:v}), *rows[2:]])
        with self.assertRaises(ValueError):
            validate(rows[:9])
        with self.assertRaises(ValueError):
            validate(rows+[dict(rows[0],view="wide",name="copy",opening="new opening")])
        with self.assertRaisesRegex(ValueError,"near-duplicate"):
            validate(rows+[dict(rows[1],name="new",**{k:rows[1][k]+" Again." for k in ("opening","join","action")})])

    def test_resolution(self):
        for size in ("720p", "1080p"):
            for shot in self.render("vids", size):
                self.assertIn(size, shot.splitlines()[0])

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_media(self):
        with tempfile.TemporaryDirectory() as folder:
            a, b, out = [Path(folder)/s for s in ("a.mp4", "b.mp4", "join.mp4")]
            for path, size, color in [(a, "1280x720", "red"), (b, "1920x1080", "blue")]:
                subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                                f"color={color}:s={size}:r=24:d=10", "-preset", "ultrafast",
                                "-threads", "2", str(path)], check=True)
            self.assertTrue(check(a, preview=True))
            self.assertFalse(check(a))
            self.assertTrue(check(b))
            for clips, pattern in [([a], b"RRRRRR"), ([a, b], b"RBRBRB")]:
                subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("seam.py")),
                                *map(str, clips), "-o", str(out)], check=True)
                data = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(out),
                    "-vf", "scale=2:2", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"])
                self.assertEqual(len(data), 144*12)
                self.assertEqual(b"".join(b"R" if data[i]>data[i+2] else b"B"
                    for i in range(0, len(data), 12)), b"".join(bytes([c])*24 for c in pattern))
                self.assertFalse(check(out, preview=True))
                out.unlink()


if __name__ == "__main__":
    unittest.main()
