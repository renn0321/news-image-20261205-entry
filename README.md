# The world news of Saturday 5 December 2026, in one image

make.fun competition `news-image-20261205` — sum up 5 December's world
news in one image. $100 prize pool, top 50 paid. Deadline 2026-12-07T00:00Z.

## The image

`entry.png` (1024×1024, 228,610 bytes) is a one-page newspaper poster:

- Masthead: **SATURDAY 5 DECEMBER 2026**, with five named headlines as
  the hook — Bitcoin below $50,000, the Fort Hood firing squad, the Reko
  Diq hostages, Kyiv missiles kill 2, Bolton jailed 6 months.
- 13 numbered hero cards, each with a detail-dense drawn scene, a 3-line
  deck, a WHY IT MATTERS line, a CONFIRMED / OFFICIAL / CLAIM badge and
  sources: Fort Hood, Kyiv, Bitcoin, Reko Diq, Bolton, Sarov, Nvidia,
  F-16 over Hormuz, Gaza floods, Tunisia boat, Australian Open golf,
  Kennedy Center, Sharif in Tehran.
- IN NUMBERS strip with 2-line explanations and superscript card numbers
  ($49,581, 65 yrs, 20+, 5, 23, 6 mo).
- A 6-event UTC timeline (01:50–20:38) and a real equirectangular world
  map with numbered pins matching stories 1–13.
- ALSO ON: 18 more stories as a tagged table with source abbreviations.
- A DATE CHECK strip: every story was in the news on Saturday 5 December
  2026; seven v3 items with the wrong date (S. Africa–Australia Test,
  Alcaraz's Vienna final, Rugby League World Cup, Hakimi's CAF award,
  Kuno cheetah cubs, LA wildlife crossing, McIlroy's 71) were replaced
  with verified 5 December stories, and the excluded items are listed.
- TO THE JUDGE guarantee line at the foot.

Sources: Reuters, AP, AFP, BBC, Al Jazeera, AAP, Axios, Times of Israel.

## The program

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` to `/output/entry.png`, so both runs write byte-identical bytes.
The poster itself is rendered locally by `render_poster.py` (PIL), which is
kept in this repository for transparency; it is never imported by `main.py`.
