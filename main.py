"""Write the competition entry: the LOCKED-3 AI animation formula,
to /output/entry.txt.

The entry itself is a compact, repeatable formula (1000 chars) for
generating AI animation video: a prompt template, a 5-step workflow,
the tool chain with exact settings, and three locks — character
(4-ref sheet, fixed seed 42, reference image on every generation),
sound (one ElevenLabs voice per character, stated SFX/music plan),
and quality (720x1280 9:16, 24fps, Pixar-style 3D, motion 4/10) —
applied scene by scene to the Milo and the Rain Lantern story, with
a frame carry-over rule between scenes. This program only writes
that text out, with no trailing newline.
"""

import argparse
import os

ENTRY = """LOCKED-3 ANIMATION FORMULA
TEMPLATE: [STYLE][CHAR][ACTION][CAMERA][LIGHT][MOTION], fixed order. CHAR never reworded: 'Milo, small orange tabby, big green eyes, blue knitted scarf'.
1 CHAR: 4-ref sheet (front, 3/4, side, close-up); seed 42 fixed; ref image on every generation, IP-Adapter 0.65; reject eye/scarf drift.
2 FLOW: sheet+seed, still per scene, image-to-video 5s, voice+SFX+music, edit+QC.
3 TOOLS: Midjourney v6.1, Runway Gen-4, ElevenLabs, Resolve.
4 QUALITY: 720x1280 9:16, 24fps, Pixar-style 3D only, warm soft light, CFG 7, 30 steps, motion 4/10, slow dolly.
5 SOUND: Milo=ElevenLabs 'Finn-warm' only; rain -18dB; piano 72BPM C major; meow on beat 1; master -14 LUFS.
SCENES (Milo and the Rain Lantern): S1 'Milo walks alone in gentle rain, lantern unlit, dolly-in'; S2 'lantern glows warm gold, rain turns to sparkles, static'; S3 'Milo shares light with friends under one big umbrella, push-in'.
CARRY-OVER: last frame of N = first frame of N+1; re-check CHAR, seed, ref each render."""


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the formula entry.")
    parser.add_argument("--output", default=None,
                        help="Output directory (or entry.txt file path).")
    args = parser.parse_args()

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if out_dir.endswith(".txt"):
        path = out_dir
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
