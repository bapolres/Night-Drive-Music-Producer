---
name: night-drive-visual-video-producer
description: Plan cinematic 10-second night drive loops for Muse Video 2 or Google Vids (vids.new). Use for image-to-video prompting, melodic techno visual sequences, retention planning and 1080p loop review.
---

# Night Drive Visual Video Producer

Respond in the user's language. Default to a shot plan and copyable English prompts. Generate only on explicit request, using the requested service if available. Never claim a render, seamless join or native resolution without evidence.

1. Read [production guide](references/guide.md). Use the approved Midnight Frequency industrial composition unless another preset is specified. Ask for a clean frame if exact visual matching is required and none is available. Text alone cannot lock geometry. Do not publish private assets.
2. Read the mix title, mood, preset, actual runtime and cue sheet if supplied. Map each musical change to a visual change. Never invent measured beats or drops. Preserve the three layers in the guide and the quiet ending. Keep audio separate.
3. Run python3 scripts/plan.py from this folder for the bilingual ten-shot pack. Use --engine muse or --engine vids to restrict output. For an authorized 720p Vids preview add --vids-resolution 720p. Reserve seconds 8–10 for the approach to the matching bridge. If Python is unavailable, read scripts/plan.py and assemble each prompt from the chosen engine, shared camera, both halves of a shot and shared return. Adapt the exterior to the brief. Keep the shot count at least ten unless explicitly changed.
4. Give one complete prompt per generation, timing, emotional role, closest audio cue and an endpoint check. For additional scenes create new narrative functions. Avoid relabeling the same event. Keep each shot individually repeatable and the ten-shot sequence circular.
5. For one clip or adjacent clips, run python3 scripts/seam.py clip.mp4 [next.mp4] -o review.mp4 and inspect the three repeated joins. For final delivery run python3 scripts/check.py followed by ten final MP4 paths in order. Review real motion at every boundary, including clip 10 to 1. Report technical and visual results separately. Do not substitute providers or spend credits without authorization.
