#!/usr/bin/env python3
"""Emit the One Formula, Same Face recipe for the make.fun harness.

A reusable image-prompt formula: a verbatim face lock, a style and
light lock, fill-in slots, three worked scenes, and a pass/fail
checklist. Checked against the 1000-character gate before writing.
"""

import os
import sys

LINES = [
    "LOCK (verbatim every render): Mara Vale, 34, long oval face, wide-set hazel eyes, straight dark brows, narrow nose, upturned tip, full lower lip, mole left of chin, warm olive skin, pores, centre-parted black bob at jaw.",
    "STYLE+LIGHT LOCK: matte gouache storybook art; teal/rust/cream palette; grainy paper; window key light camera-left; faint amber rim; low contrast; warm shadows.",
    "TEMPLATE: [LOCK]+[STYLE+LIGHT], [SCENE=rainy bookshop], [POSE=standing, hands visible], [WARDROBE=rust coat], [CAMERA=eye-level medium]. Change only slots; new character = replace LOCK only.",
    "SCENES: 1) LOCK+STYLE, rainy bookshop, umbrella, rust coat, eye-level medium. 2) LOCK+STYLE, night train, reading map, seated, teal scarf, eye-level medium. 3) LOCK+STYLE, rooftop garden, watering tomatoes, standing, cream shirt, eye-level medium.",
    "CHECK (fail=regenerate): mole left of chin? wide-set hazel eyes? bob at jaw? key light left+amber rim? palette teal/rust/cream only? hands normal? no extra people/text?",
]
ENTRY = "\n".join(LINES)
LIMIT = 1000


def validate(text):
    """Gate checks plus the pieces the brief demands."""
    problems = []
    if not text.strip():
        problems.append("blank entry")
    if len(text) > LIMIT:
        problems.append(f"{len(text)} characters exceeds {LIMIT}")
    if text.strip() != text:
        problems.append("leading or trailing whitespace")
    for marker in ("LOCK", "STYLE+LIGHT", "TEMPLATE", "SCENES", "CHECK"):
        if marker not in text:
            problems.append(f"missing {marker} section")
    return problems


def destination():
    """Harness output when mounted, otherwise a folder beside the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    issues = validate(ENTRY)
    if issues:
        for issue in issues:
            print(f"invalid entry: {issue}", file=sys.stderr)
        return 1
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
