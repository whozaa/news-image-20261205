# News Image — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/whozaa/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/whozaa/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

**Bounty:** [Sum up 5 December's world news in one image — news-image-20261205](https://make.fun/bounty/news-image-20261205) · $100 · 50 paid · FREE entry · entries close Mon 7 Dec 07:00 WIB.

## The poster

**"Saturday 5 December 2026 — The World in One Picture"** · v3.0 Clear Broadsheet, 1024×1024.

- **41 stories** (3 heroes + 10 small illustrated panels + 28 briefs) across **7 regions** (Europe 8, Asia 8, Middle East 8, Africa 3, Americas 9, Oceania 2, Global 3), **6 continents**, 13 drawn scenes.
- **Giant serif date leads the masthead** — "Saturday 5 December" in 104pt Liberation Serif Bold (965px wide), with "2026" and the three top stories beneath.
- **Heroes:** Kyiv — Russian strikes kill at least 12 (123 drones + 25 cruise missiles, 5th straight day) · Fort Hood — firing squad executes Nidal Hasan (first US military execution since 1961) · Reko Diq — mine siege ends, 8 hostages dead.
- **6 red stats** (12 killed in Ukraine · 8 hostages dead, Reko Diq · 1961 last US military execution · 1.14m registered Gambian voters · 123 Russian drones launched · 600k+ Russian troops killed, MI6 estimate), a **UTC timeline** (00:29–19:17), a **world map with pins 1–13**, **CONFIRMED / OFFICIAL / REPORTED / CLAIM** tags with a HOW SURE legend, and a **DATE CHECK** footer (Fujian tunnel fire, F-16 Hormuz incident, US jobs print, Duterte–Alston testimony and the Kyiv Fri-evening toll are all 4 Dec, not 5 Dec; Aleutian tsunami warning was 29 Nov; F1 race is Sun 6 Dec; no Gambia result yet declared).
- Every story is dated 5 Dec and sourced (Reuters, AP, BBC, Al Jazeera, WHO, IAEA, F1, IEC and others). Nothing invented; unverifiable items were dropped (PNG protests, Sarov fire, RBI rate move, Iran–Saudi Doha meeting, Trump–Putin Anchorage outcome, any Gambia winner, any F1 race result).

## Files

- `entry.png` — the poster (1024×1024 RGB, 236,391 B).
- `generate.py` — fresh-composed renderer (Pillow, local only) that draws the poster from the story list in `NI05-NEWS-BRIEF.md` (BUILD-TIME REFRESH, 6 Dec ~15:30 WIB). Run with `python3 generate.py`.
- `main.py` — stdlib-only runtime entrypoint: verifies `entry.png` (sha256, 1024×1024, < 1 MiB) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `argv[1]`, or `./entry.png`). No Pillow on the grading server — by design.

## Verify

```sh
python3 generate.py        # re-render entry.png (0 warnings expected)
python3 -P -s main.py /tmp/ni05-out/entry.png   # stdlib-only run, exit 0
```
