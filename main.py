#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to /output/entry.txt.

Stdlib only. The formula locks 20 photographic decisions (product,
surface, background hex, light quality/source/direction/time, lens,
aperture, angle, style, props cap, proof detail, headline space,
sharpness, true color, contact shadow, bans, ratio, frame fill)
behind 14 swap-only slots, then resolves every slot in one filled
example on a specific small product. 773 characters, 91 words:
inside the 780-character gate and the 120-word limit. Swap only
the bracketed slots; every other decision stays locked.
"""

import os

ENTRY = (
    "PASTE-READY FORMULA \u2014 swap [] only: 'Studio e-commerce photo, "
    "[product+color/material] centered, 70% frame, on [surface], "
    "seamless [bg hex], [soft/hard] [window/softbox] light from "
    "[direction] ([time]), [50/85mm] f/8 at [eye-level/45\u00b0/top-down], "
    "[minimal/luxury/UGC] style, props:[\u22642/none], "
    "proof:[texture/scale/motion], top [20%] blank for headline, "
    "sharp label, true color, contact shadow, "
    "no text/hands/watermark/clutter, 4:5.' "
    "EXAMPLE: 'Studio e-commerce photo, matte sage ceramic mug "
    "centered, 70% frame, on wet travertine, seamless #E8E2D5, "
    "soft window light from left (09:00), 85mm f/8 eye-level, "
    "minimal style, props:2 eucalyptus leaves, "
    "proof:steam curl+glaze speckles, top 20% blank, sharp label, "
    "true color, contact shadow, no text/hands/watermark/clutter, 4:5.'"
)


def main() -> None:
    assert len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
