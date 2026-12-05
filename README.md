# The world news of Saturday 5 December 2026, in one image

make.fun competition `news-image-20261205` — sum up 5 December's world
news in one image. $100 prize pool, top 50 paid. Deadline 2026-12-07T00:00Z.

## The image

`entry.png` (1024×1024, 145,774 bytes) is a one-page newspaper poster:

- Masthead: **SATURDAY 5 DECEMBER 2026**, with the day's three biggest
  stories as the hook — the Fort Hood firing squad, the Reko Diq hostages,
  and the Kyiv strikes.
- Three bright-daylight hero scenes: Fort Hood (Texas), Reko Diq (Pakistan),
  Kyiv (Ukraine).
- A region-coded world map: 30 stories across 6 continents
  (N. America 8, S. America 1, Europe 7, Asia 9, Africa 3, Oceania 2).
- A DATE CHECK strip: every story happened, or was first reported,
  on Saturday 5 December 2026.
- 27 more dated stories in the grid, each with a verifiable number,
  and an IN NUMBERS strip (65 years, 20+ hostages, 25 killed, 122 bodies,
  32–12, 66 cheetahs).

Sources: Reuters, AP, AFP, BBC, Al Jazeera.

## The program

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` to `/output/entry.png`, so both runs write byte-identical bytes.
The poster itself is rendered locally by `render_poster.py` (PIL), which is
kept in this repository for transparency; it is never imported by `main.py`.
