import json
from pathlib import Path
import unittest
from validate import validate

sample = json.loads((Path(__file__).resolve().parents[1]/"references/example.json").read_text())


class Tests(unittest.TestCase):
    def test_example(self):
        r = validate(sample)
        self.assertEqual((r["status"], r["tags"], r["youtube_tags"]), ("PASS", 426, 446))

    def test_title(self):
        for n in [79,80,95,96]:
            self.assertEqual(bool(validate(dict(sample,title="A"*n))["errors"]), n in [79,96])

    def test_desc(self):
        suffix = "\n#one #two #three #four #five"
        for n in [1499,1500,2000,2001]:
            d = "a"*(n-len(suffix))+suffix
            self.assertEqual(bool(validate(dict(sample,description=d))["errors"]), n in [1499,2001])

    def test_hashtags(self):
        for h in ["", "#FocusMusic", "#NightDrive text"]:
            self.assertTrue(validate(dict(sample,description=sample["description"].replace("#NightDrive", h)))["errors"])

    def test_chapters(self):
        for s in ["00:00 Intro","Tracklist","1. Opening"]:
            self.assertTrue(validate(dict(sample,description=s+"\n"+sample["description"]))["errors"])

    def test_tag_limits(self):
        for n, expected in [(399,"FAIL"),(400,"PASS"),(450,"PASS"),(451,"WARN"),(500,"WARN"),(501,"FAIL")]:
            width, extra = divmod(n-8, 5)
            items = [(str(i)+(" x" if i<2 else "xx")).ljust(width+(i<extra),"z") for i in range(5)]
            self.assertEqual(validate(dict(sample,tags=", ".join(items)))["status"],expected)

    def test_tag_overhead(self):
        tags=sample["tags"]+", "+"z"*54
        self.assertEqual(validate(dict(sample,tags=tags))["status"],"FAIL")

    def test_delimiters(self):
        for tags in [sample["tags"].replace(", ","; "),sample["tags"]+", Dark Techno Mix"]:
            self.assertTrue(validate(dict(sample,tags=tags))["errors"])


if __name__ == "__main__":
    unittest.main()
