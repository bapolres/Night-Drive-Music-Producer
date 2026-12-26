"""Print a ChatGPT Images prompt locally. No network, API or image editing."""
import argparse

profiles = {
    "industrial": ("1sb.webp", (41, 75, 136, 246), "Cold industrial freeway, overhead bridge, sparse blue-white lamps, empty lanes."),
    "skyline": ("1sa.webp", (41, 128, 189, 352), "Blue riverfront skyline to the right, distant red tail lights and cloud breaks."),
    "amber": ("1s.webp", (40, 124, 184, 343), "Blue glass towers and amber streetlights, two distant cars and gold reflections.")
}


def prompt(profile, first, second, subtitle, scene="", background=False):
    ref, layout, view = profiles[profile]
    lines = (first, second, subtitle)
    if any(not s.strip() or not s.isprintable() or '"' in s for s in lines):
        raise ValueError("Use three nonempty single lines without double quotes")
    if max(len(first), len(second)) > 11:
        layout = profiles["industrial"][1]
    top, height, lower, sub = layout
    cyan = "#07C6ED" if profile == "industrial" else "#02C8F0"
    copy = f"""Replace all original overlay copy. Render exactly these three left-aligned lines at x=55.
Use the master's upright ultra-bold condensed uppercase lettering. Keep both headline rows at approximately {height}px visible cap height. Fit the wider row within 635px, scaling both equally if required.
Line 1 at y={top}, warm white #EBE8E0: "{first}"
Line 2 at y={lower}, cyan {cyan}: "{second}"
Subtitle at y={sub}, 24px tall, widely tracked white #F2F5F9: "{subtitle}"
Do not render quotation marks, labels, extra text or outlines."""
    if background:
        copy = "Remove all overlay lettering. Reconstruct the sky naturally and leave the upper left dark for later typesetting. Keep the dashboard reading."
    return f"""Edit the attached channel master {ref} as a single photorealistic YouTube thumbnail. Match its full 16:9 crop. Use a 1280 × 720 coordinate grid.
Keep the exact driver's eye view, car interior, centered steering wheel, black sleeves, two natural hands gripping the wheel, digital 0 km/h, upper-right rearview mirror and left pillar. Preserve lens perspective and dashboard scale.
Change the exterior only as follows. {scene.strip() or view}
Preserve the master's night exposure, fine raindrops on glass, wet asphalt and lane reflections, cool shadows and dark upper left. Keep the road converging near (690,345). Match mirror reflections to the new exterior.
{copy}
No added badges, watermark, timestamp, collage or YouTube interface. Leave the lower-right corner clear."""


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("profile", choices=profiles)
    for field in ("first", "second", "subtitle"):
        p.add_argument(field)
    p.add_argument("--scene", default="")
    p.add_argument("--background", action="store_true")
    try:
        print(prompt(**vars(p.parse_args())))
    except ValueError as e:
        p.error(str(e))
