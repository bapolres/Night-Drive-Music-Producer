"""Produce a standalone Markdown prompt pack without requesting generation."""
from pathlib import Path
import argparse

shots = [
("Cold Start","Rasa penasaran • intro pad","Pass beneath the opening bridge onto an empty refinery road. One slim blue chimney appears beyond the right fence.","A second chimney lines up with the first, then separates into two reflections across a shallow puddle."),
("Steel Pulse","Ritme mulai terbentuk • kick masuk","Pass a row of steel uprights beside the refinery. Soft pools of cold light travel along the right rail.","The rail opens onto a loading yard. A receding line of small amber dock lights reveals depth beyond it."),
("Freight Line","Antisipasi • bass bergulir","A freight train glides parallel behind a low wall on the right. Its unmarked dark wagons move slower than the car.","Overtake the final visible wagon. A gap reveals a distant strip of harbor lights, never crossing the road."),
("Harbor Glass","Ruang terbuka • arpeggio pertama","The wall drops to a guardrail. Still harbor water opens to the right with tall blue crane silhouettes.","A narrow white searchlight slowly traces the water far offshore. Its muted reflection stretches toward the quay."),
("Rain Chamber","Ketegangan • perkusi bertambah","Slip under a ribbed translucent rain canopy. Beads on the glass catch faint cyan highlights.","The canopy ends. Fine mist at road level catches a low amber glow ahead. Keep the view through the glass clear."),
("Sodium Crossing","Kehangatan • hook vokal","A small row of amber sodium lamps replaces the blue road lights on the right. Warm highlights graze the black sleeves.","The amber pools drift behind in the mirror while a thin blue line along the median draws the eye forward."),
("Suspension","Ekspektasi • build","Enter a short cable-stayed span. Diagonal cables sweep past the right edge, with steady blue marker lights.","Beyond the final cables, luminous high-rise windows emerge gradually behind low river fog."),
("Midnight Reveal","Puncak emosional • pelepasan melodi","A sound barrier falls away on the right. Reveal a broad glass skyline across the river, deep blue with a few warm windows.","At second six, the tallest tower and its long gold reflection align in the open view. A low wall gradually conceals the river."),
("Last Windows","Pelepasan • breakdown","The last lit windows recede in the mirror. The road runs beside a dark embankment in soft rain.","A single soft white maintenance light grazes the textured wall, then slips behind, leaving a long blue shadow."),
("Blue Return","Tenang kembali • ekor pad","Return to the quiet industrial fringe. Distant twin chimneys appear through thin mist on the right.","The chimneys slip behind a concrete wall. Only two blue edge lamps remain ahead, recalling the opening.")
]
engines = {
"vids":"Google Vids. Use the supplied image ingredient as the exact cockpit and lighting reference. One 10-second 16:9 landscape shot, {resolution}, 24 fps.",
"muse":"Muse Video 2. Use the attached still as visual anchor. Generate exactly 10 seconds, 16:9 landscape, one unbroken image-to-video take. No montage."
}
camera = """Photoreal night photography. Fixed driver eye level, natural 28 mm perspective. Same dark dashboard, unlit digits, black sleeves, two hands steady on the lower sides of the wheel, upper-right mirror. Vanishing point at 54% across and 48% down. Drive straight at a constant 72 km/h. Fine windshield beads, wet asphalt, restrained blue highlights. Real parallax and consistent reflections. Keep line markings at a 10 m repeat."""
join = """8–10s: Re-enter the opening stretch of the repeating 200 m highway. Approach the next identical bridge at constant speed. At t=10 the bridge must still be AHEAD at its opening distance. Match the opening silhouette, nearest lamp positions, lane stripe phase, mirror brightness and wet reflections. Maintain forward motion through the seam. No frozen frame, dissolve, reverse, camera shift, cuts, text, branding or audio."""

def pack(engine, resolution="1080p"):
    print((Path(__file__).resolve().parents[1]/"references/guide.md").read_text(encoding="utf-8"))
    print("\n## Urutan putar\n")
    for i,(name,mood,_,__) in enumerate(shots):
        print(f"- {i*10:02}–{(i+1)*10:02} detik • **{name}** — {mood}")
    for key,head in engines.items():
        if engine not in (key,"both"):
            continue
        head = head.format(resolution=resolution)
        print("\n## "+("Google Vids" if key=="vids" else "Muse Video 2"))
        for i,(name,mood,a,b) in enumerate(shots,1):
            print(f"\n### {i:02} • {name}\n\n{mood}\n\n```text\n{head}\n{camera}\n0–4s: Begin with the reference bridge ahead. {a}\n4–8s: {b}\n{join}\n```")

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--engine",choices=["both","muse","vids"],default="both")
    parser.add_argument("--vids-resolution", choices=["720p","1080p"], default="1080p")
    args=parser.parse_args()
    pack(args.engine, args.vids_resolution)
