"""Preview three joins from 10-second, 24 fps clips. Input files stay unchanged."""
import argparse
from pathlib import Path
import subprocess
from check import check


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip", type=Path)
    parser.add_argument("following", nargs="?", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args()
    a, b = args.clip.resolve(), (args.following or args.clip).resolve()
    if args.output.exists() or args.output.suffix.lower() != ".mp4":
        parser.error("Choose an unused .mp4 output path")
    for path in {a, b}:
        if not path.is_file() or not check(path, preview=True):
            parser.error(f"Expected a 10-second 720p or 1080p clip at 24 fps: {path}")
    parts = []
    for index, start in enumerate((216, 0)):
        parts.append(f"[{index}:v:0]trim=start_frame={start}:end_frame={start+24},"
                     f"setpts=PTS-STARTPTS,scale=1280:720,setsar=1[v{index}]")
    parts.append("[v0][v1]concat=n=2:v=1:a=0,loop=loop=2:size=48:start=0,setpts=N/(24*TB)[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-n", "-i", str(a), "-i", str(b),
                    "-filter_complex", ";".join(parts), "-map", "[out]", "-an",
                    "-r", "24", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "16", str(args.output.resolve())], check=True)


if __name__ == "__main__":
    main()
