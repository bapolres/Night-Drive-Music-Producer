"""Offline compiler for vocal briefs. No network or credentials."""
import argparse
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(test, reason):
    if not test:
        raise ValueError(reason)


def norm(s):
    return " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", s).casefold()))


def build(b, catalog):
    required = set("title preset theme hook voice arrangement lyrics negative_tags".split())
    require(isinstance(b, dict) and required <= b.keys(), "Missing required brief fields")
    require(not set(b) - required - {"bpm", "key", "duration", "max_mode"}, "Unknown field")
    for k in required | ({"key"} & b.keys()):
        require(isinstance(b[k], str) and norm(b[k]), "Invalid " + k)
    p = read(ROOT / "presets/styles.json")[b["preset"]]
    bpm, key = b.get("bpm", p["bpm"]), b.get("key", p["key"])
    duration, maximum = b.get("duration", 300), b.get("max_mode", False)
    require(type(bpm) is int and 40 <= bpm <= 220, "Invalid project BPM")
    require(type(duration) is int and 10 <= duration <= 360, "Duration outside 10..360")
    require(type(maximum) is bool, "max_mode must be boolean")
    require(len(b["title"]) <= 80 and len(b["lyrics"]) <= 5000, "Title or lyrics too long")
    lines = [norm(s) for s in b["lyrics"].splitlines() if not s.strip().startswith("[")]
    require(norm(b["hook"]) in lines, "Hook missing as a sung line")
    require(isinstance(catalog, list), "Expected catalog array")
    for row in catalog:
        require(isinstance(row, dict), "Invalid catalog entry")
        for k in ("title", "hook", "theme"):
            require(isinstance(row.get(k), str), "Invalid catalog " + k)
            require(norm(row[k]) != norm(b[k]), "Repeated " + k)
    style = " ".join([p["sound"], f"{bpm} BPM, {key}.", b["voice"], b["arrangement"],
                      "Centered low end, clear vocal space, smooth highs, controlled dynamics."])
    require(len(style) <= 1000, "Style too long")
    return dict(model="V6_1", custom_mode=True, instrumental=False, title=b["title"],
                style=style, lyrics=b["lyrics"], negative_tags=b["negative_tags"],
                duration=duration, style_weight=0.85, weirdness_constraint=0.30,
                variety=1, max_mode=maximum)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("catalog", type=Path)
    parser.add_argument("--accept", metavar="AUDIO_ID")
    args = parser.parse_args()
    try:
        b, rows = read(args.brief), read(args.catalog)
        payload = build(b, rows)
        if args.accept is None:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
            return
        require(args.accept.strip() and all(r.get("audio_id") != args.accept for r in rows),
                "Empty or duplicate audio ID")
        path = args.catalog.resolve()
        require(ROOT not in path.parents, "Use a project catalog outside the skill")
        rows.append(dict(audio_id=args.accept, **{k:b[k] for k in ("title","theme","hook","preset")}))
        temp = path.with_suffix(".pending")
        with temp.open("x", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False, indent=2)
        temp.replace(path)
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
