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
from plan import pack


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
                for marker in ("0–4s:", "4–8s:", "8–10s:", "bridge must still be AHEAD"):
                    self.assertEqual(shot.count(marker), 1)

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
