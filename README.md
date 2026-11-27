# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b153-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b153-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**:
50 stories across 10+ regions in a broadsheet-ledger layout (V149) — a
vertical date spine on the left, a big world map with 12 numbered pins
top-left, 10 stories as horizontal ledger rows, the 3 heroes stacked in a
right-hand column, 37 more stories in a 4-column ALSO band, a timeline
strip and a footer with sources. V149 is a new composition for this loop:
no earlier entry uses a vertical date spine plus ledger-row cards plus a
right-hand hero column together.

## The day's three biggest stories

1. **Macy's 100th Thanksgiving Parade postponed** — first weather delay
   ever; the storm grounds the balloons, gusts to 60 mph, parade moves to
   Saturday 28 Nov, 08:30 ET.
2. **IRGC claims mines hit 2 tankers in the Strait of Hormuz** — a
   supertanker carrying 2M barrels said ablaze near Khasab; the claim is
   unverified, Brent rose to $93.8.
3. **Trump tariffs: markets rebound** — STOXX +1.6%, MSCI +0.4% as the
   salvo looks milder than feared; 14 partners, China 20%, EU 15%.

Plus Gaza, Kyiv, the Bogor mine flood (13 dead, 13 missing), Netanyahu's
Case 4000, Kim Jong Un's nuclear-plant tour, SpaceX's 1M-satellite
approval, UK migration at 77,000, Russia's record military budget, the
Bangkok depot blast and the German synagogue plot — and a DATE CHECK band
naming the seven stories that are NOT 26 November news (COP31, Shenzhou-24,
the Cairo tanker, the Cartagena hostages, the Australia–Solomon pact, the
UK energy cap, Huawei) so they are never mistaken for today's news.

## How it is built

- `gen.py` (Pillow, build time only) renders `entry.png` (1024x1024,
  under 1 MiB) with measured text: every label fits its box, art and text
  never overlap, every map pin sits on a drawn land pixel, and the banned
  phrases appear only in the DATE CHECK band. Run `python3 gen.py`.
- `main.py` (standard library only) copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` — the grader runs stdlib-only, so no
  Pillow import here.

## Verification

- `python3 gen.py` exits 0 with all asserts passing (text in bounds,
  no text/text or art/text overlap, pin-on-land pixel checks, DATE CHECK
  contains all seven excluded stories, 50 stories counted).
- Stdlib-venv simulation (venv without Pillow, different cwd, empty out
  dir, read-only repo copy): exit 0, output sha256 matches `entry.png`.
  Re-run it any time with: `python3 -m venv /tmp/sim-venv` (no Pillow),
  copy the repo read-only, `cd` elsewhere, run `main.py` with
  `MAKEFUN_OUTPUT_DIR` pointed at an empty dir, compare sha256.
