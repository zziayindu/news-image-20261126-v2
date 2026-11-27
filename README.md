# The World in One Picture — 26 November 2026 (v2)

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/zziayindu/news-image-20261126-v2/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/zziayindu/news-image-20261126-v2/reward.svg)](https://make.fun/bounty/news-image-20261126)

Sum up the world's news of Thursday 26 November 2026 in one image — v2 of our
entry for the [news-image-20261126 bounty](https://make.fun/bounty/news-image-20261126).

## What is in the picture

- **37 stories, all from Thursday 26 November 2026** — 8 regions, 21 fields,
  every story labelled CONFIRMED (2+ outlets), OFFICIAL (on the record),
  REPORTED (outlets' reports, not yet official) or CLAIM (one side's account),
  each with its source (AFP / Reuters / AP / Xinhua / ONS / Ofgem / WHO /
  Copernicus / US Army / IRGC).
- **13 hand-drawn scenes** — the 3 top stories get large flat-vector scenes
  (Macy's 100th Thanksgiving parade postponed, US tariffs up to 20% on
  14 economies, Cairo tanker explosion) and 10 more stories get smaller scenes.
  All drawings are original; no photos.
- **A dotted world map** with numbered dots for all 13 illustrated stories,
  plus region counts.
- **A UTC timeline** of the day (00:30 Kyiv drones → 22:00 Thanksgiving storm)
  and a **day-in-numbers** strip (31 killed in Cairo, 100 years of Macy's,
  20% top tariff, −6.2% Kospi, 77,000 UK net migration, 12,021 Ebola cases).
- **A DATE CHECK footer** — stories left out on purpose because they were
  first reported earlier (23 Nov) or had not yet happened on 26 Nov (first
  reported 27 Nov).

## How to run

```sh
python3 main.py
```

This copies `entry.png` (1024×1024) into the output directory. Two
environment variables control the destination:

- `MAKEFUN_OUTPUT_DIR` — output directory (default: `/output`)
- `OUTPUT_PATH` — output file name (default: `entry.png`)

`main.py` uses only the Python standard library. It validates the PNG magic
bytes and verifies the copy is byte-identical to `entry.png` before exiting 0.

## Files

- `entry.png` — the finished 1024×1024 image (deterministic render).
- `draw_entry.py` — the PIL script that renders `entry.png` from scratch.
  Re-render with `python3 draw_entry.py`; the output bytes are deterministic
  (same input → same PNG, same SHA-256).
- `main.py` — the make.fun entry point (stdlib only).
- `LICENSE` — MIT.

## v2 changes vs v1

v1 (submission 01a21642) already passed all checks. v2 keeps the same
structure — 37 stories, 13 drawn scenes, map, UTC timeline, date check —
with tighter spacing so the "Also on Thursday" briefs and the DATE CHECK
footer no longer collide, clipped scene art so no drawing can overflow its
card, and a byte-verified `main.py`.

Bounty: https://make.fun/bounty/news-image-20261126
