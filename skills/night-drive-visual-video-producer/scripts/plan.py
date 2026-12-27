"""Build standalone text-to-video takes. No network calls or media uploads."""
import argparse
import json
from pathlib import Path
import re
from itertools import combinations

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "references" / "shots.json"
FIELDS = ("name","cue","view","opening","rig","first","action","join","check")
IMAGE = re.compile(r"image.to.video|i2v|ingredient|reference (?:frame|image|photo|still)|(?:attached|supplied|uploaded|provided) (?:image|photo|still|frame)|start from (?:the |a )?(?:image|still)", re.I)
CABIN = re.compile(r"driver.{0,8}(?:pov|eye|view|seat|perspective)|steering wheel|cockpit|dashboard|windshield|behind the wheel", re.I)

def words(s):
    return set(re.findall(r"[a-z]{3,}", s.lower()))

def validate(rows):
    if not isinstance(rows, list) or len(rows) < 10:
        raise ValueError("Need at least ten shots")
    bodies, views, drivers = [], set(), 0
    for n, r in enumerate(rows, 1):
        if not isinstance(r, dict) or any(not isinstance(r.get(k),str) or not r[k].strip() for k in FIELDS):
            raise ValueError(f"Incomplete shot {n}")
        body = " ".join(r[k] for k in ("opening","rig","first","action","join"))
        if IMAGE.search(body):
            raise ValueError(f"Image instruction in shot {n}")
        drivers += int(r["view"].lower()=="driver" or bool(CABIN.search(body)))
        views.add(r["view"].lower().strip())
        bodies.append(words(body))
        if not re.search(r"\d+\s*mm\b",r["rig"]):
            raise ValueError(f"Specify a lens in shot {n}")
    if drivers > 1 or len(views) < 8:
        raise ValueError("Use at least eight views and at most one driver POV")
    for k in ("opening","action","join","name"):
        if len({r[k].strip().lower() for r in rows}) != len(rows):
            raise ValueError("Repeated "+k)
    for (a,x),(b,y) in combinations(enumerate(bodies,1),2):
        if len(x & y) / max(1,len(x | y)) >= 0.60:
            raise ValueError(f"Compare near-duplicate shots {a} and {b}")
    return rows

def prompt(r, engine, resolution="1080p"):
    if engine not in ("vids","muse") or resolution not in ("1080p","720p"):
        raise ValueError("Invalid target")
    fmt = (f"Photoreal cinema, 16:9, {resolution}, one continuous 10-second take."
           if engine == "vids" else
           "10 seconds in one continuous live-action take, 16:9 landscape, target 1080p. Natural motion blur.")
    return "\n".join([r["opening"]+" "+fmt, r["rig"],
        "0–2s: "+r["first"],"2–8s: "+r["action"],"8–10s: "+r["join"],
        "Silent. Keep the frame free of lettering, logos and overlays."])

def pack(engine, resolution="1080p", path=DEFAULT, as_json=False):
    rows = validate(json.loads(Path(path).read_text(encoding="utf-8")))
    keys = ["vids","muse"] if engine=="both" else [engine]
    result = {k:[dict(id=i,name=r["name"],cue=r["cue"],view=r["view"],duration=10,
                      prompt=prompt(r,k,resolution),check=r["check"]) for i,r in enumerate(rows,1)] for k in keys}
    if as_json:
        print(json.dumps(dict(mode="text-to-video",tested=False,shots=result),ensure_ascii=False,indent=2))
        return
    print("# Night Drive · Text-to-video\n\nPilih satu generator. Salin satu blok per klip ke sesi kosong tanpa lampiran. Uji sambungan setelah render.")
    for k,shots in result.items():
        print("\n## "+("Google Vids" if k=="vids" else "Muse Video 2"))
        for s in shots:
            print(f'\n### {s["id"]:02} · {s["name"]}\n\n{s["cue"]} · {s["check"]}\n\n```text\n{s["prompt"]}\n```')

if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--engine",choices=["both","muse","vids"],default="both")
    ap.add_argument("--vids-resolution",choices=["720p","1080p"],default="1080p")
    ap.add_argument("--shots",type=Path,default=DEFAULT)
    ap.add_argument("--json",action="store_true")
    args=ap.parse_args()
    pack(args.engine,args.vids_resolution,args.shots,args.json)
