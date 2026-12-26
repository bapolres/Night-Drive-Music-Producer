"""Validate ten or more final clips using ffprobe. Visual review is separate."""
from fractions import Fraction
from pathlib import Path
import json
import subprocess
import sys

def check(path, preview=False):
    command=["ffprobe","-v","error","-count_frames","-select_streams","v:0",
             "-show_entries","stream=width,height,nb_read_frames,avg_frame_rate,r_frame_rate,duration","-of","json",str(Path(path).resolve())]
    data=json.loads(subprocess.check_output(command))["streams"][0]
    sizes = {(1920, 1080), (1280, 720)} if preview else {(1920, 1080)}
    return ((data["width"], data["height"]) in sizes and
            int(data["nb_read_frames"])==240 and abs(float(data["duration"])-10)<0.001 and
            all(Fraction(data[k])==24 for k in ("avg_frame_rate","r_frame_rate")))

if __name__=="__main__":
    paths=sys.argv[1:]
    if len(set(map(lambda p:Path(p).resolve(),paths)))<10:
        sys.exit("Supply at least ten distinct clip paths in order")
    passed=True
    for p in paths:
        try:
            ok=check(p)
        except (OSError,subprocess.CalledProcessError,ValueError,IndexError,KeyError,ZeroDivisionError) as exc:
            print(exc)
            ok=False
        print("PASS" if ok else "FAIL",p)
        passed &= ok
    print("Visual loop review required.")
    sys.exit(0 if passed else 1)
