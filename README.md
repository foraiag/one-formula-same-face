# One Formula, Same Face: A Reusable AI Image Recipe

![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)
![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/foraiag/one-formula-same-face/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/foraiag/one-formula-same-face/reward.svg)

Competition: https://make.fun/c/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631

A reusable AI image prompt formula locking one character's face, style, and light across three scenes, with fill-in slots and a pass/fail quality checklist.

## Layout

- `main.py` — entrypoint (`python3 main.py`); writes the entry text to
  `/output/entry.txt`, or to a local `output/` folder when run outside the
  harness. The text is checked against the 1000-character gate before
  it is written.
