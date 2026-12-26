"""Check channel metadata locally with Python 3.9+."""
import json
import re
import sys
import unicodedata
from pathlib import Path


def validate(data):
    if not isinstance(data, dict) or set(data) != {"title", "description", "tags"} or not all(
            isinstance(v, str) for v in data.values()):
        raise ValueError("Expected three strings: title, description, tags")
    title, desc, tags = [unicodedata.normalize("NFC", data[k].replace("\r\n", "\n"))
                         for k in ("title", "description", "tags")]
    items = [s.strip() for s in tags.split(",")]
    cost = sum(len(s) + 2 * (" " in s) for s in items) + len(items) - 1
    body, sep, last = desc.rpartition("\n")
    hashes = last.split()
    errors = []
    for name, value, lo, hi in [("title", len(title), 80, 95), ("description", len(desc), 1500, 2000),
                                 ("tags", len(tags), 400, 500), ("youtube_tags", cost, 400, 500)]:
        if not lo <= value <= hi:
            errors.append(f"{name} outside {lo}-{hi}")
    if any(s != s.strip() or re.search(r"[\r\t<>]", s) for s in (title, desc, tags)) or "\n" in title:
        errors.append("Invalid whitespace or angle brackets")
    if re.search(r"(?im)\b(?:track\s*list(?:ing)?|chapters?|timestamps?|daftar lagu)\b|^\s*(?:[-*•]\s*)?(?:\d{1,2}:)?\d{1,2}:\d{2}\b|^\s*(?:track\s*\d+|\d+[.)]\s)", body):
        errors.append("Possible tracklist or chapters")
    if (not sep or not body.strip() or "#" in body or not 5 <= len(hashes) <= 60 or
            len(set(h.casefold() for h in hashes)) != len(hashes) or last != " ".join(hashes) or
            any(not re.fullmatch(r"#\w+", h) for h in hashes)):
        errors.append("End with 5–60 distinct hashtags on one line")
    if (tags != ", ".join(items) or len(set(s.casefold() for s in items)) != len(items) or
            any(not 2 <= len(s) <= 100 or re.search(r'[#;"，\n]|\s{2}', s) for s in items)):
        errors.append("Invalid comma-separated tags or duplicate")
    status = "FAIL" if errors else ("WARN" if max(cost, len(tags)) > 450 else "PASS")
    return dict(status=status, title=len(title), description=len(desc), hashtags=len(hashes),
                tags=len(tags), youtube_tags=cost, errors=errors)


if __name__ == "__main__":
    try:
        result = validate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))
    except (ValueError, OSError, IndexError) as exc:
        sys.exit(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(int(bool(result["errors"])))
