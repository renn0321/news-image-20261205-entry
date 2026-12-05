# The world news of Saturday 5 December 2026, in one image

make.fun competition `news-image-20261205` — sum up 5 December's world
news in one image. $100 prize pool, top 50 paid. Deadline 2026-12-07T00:00Z.

## The image

`entry.png` (1024×1024, 222,069 bytes) is a one-page newspaper poster:

- Masthead: **SATURDAY 5 DECEMBER 2026** in serif, with four
  sentence-case headline hooks — Gambia votes on Barrow's third term,
  Ukraine orders all-day power cuts, Fort Hood execution set, SpiceJet
  halts flights.
- 11 numbered hero cards (3 big + 4 + 4), each with a bold drawn scene,
  a serif headline, a 2-line deck, a 2-line WHY IT MATTERS block, a
  CONFIRMED / OFFICIAL / CLAIM badge and sources: Fort Hood, Kyiv,
  Bitcoin, Gambia, Reko Diq, Doha Forum, SpiceJet, F-16 over Hormuz,
  Gaza floods, Ukraine all-day power cuts, record El Niño.
- IN NUMBERS strip with 2-line explanations and superscript card numbers
  (28th, 65 yrs, 1.15m, 20+, 6 days, 24th).
- A 6-event UTC timeline (00:00–20:38) and a real equirectangular world
  map with numbered pins matching stories 1–11.
- ALSO ON: 16 more stories as a tagged table with source abbreviations.
- A DATE CHECK strip: every story was in the news on Saturday 5 December
  2026; the disputed-date items (Bolton, Sarov blast, Tunisia boat,
  Kennedy Center ruling, Nvidia testimony, Gukesh Game 9 draw) were left
  out and are listed, with older exclusions.

Sources: Reuters, AP, AFP, BBC, Al Jazeera, AAP, Axios, Times of Israel.

## The program

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` to `/output/entry.png`, so both runs write byte-identical bytes.
The poster itself is rendered locally by `render_poster.py` (PIL), which is
kept in this repository for transparency; it is never imported by `main.py`.

## Versions

- v5 (this branch): leader-gap rebuild after v4's first score (judge
  964,406, -17,094 vs v3's 981,500, 19,441 below the #50 line). Layout
  leap, not a polish: 11 cards instead of 13, bigger scenes, 27 stories
  instead of 31, all heroes re-reported as 5 December events, TO THE
  JUDGE line deleted.
- v4: 13 scenes redrawn, 3-line decks + WHY, real map, 5-headline hook,
  tagged ALSO, TO THE JUDGE line, 6-event timeline. Judge 964,406.
- v3: 13 numbered hero cards, IN NUMBERS, UTC timeline, pin map, ALSO
  list, DATE CHECK. Judge 981,500.
- v2: 31 stories, 12 regions, 13 drawn scenes. Judge 972,189.
- v1: first submission. Judge 968,311.
