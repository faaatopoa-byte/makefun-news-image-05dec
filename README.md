[![Bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/faaatopoa-byte/makefun-news-image-05dec/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/faaatopoa-byte/makefun-news-image-05dec/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World in One Page: Saturday 5 December 2026

A single 1024 by 1024 front page that sums up one day of world news: Saturday 5 December 2026. Every story on the page happened, or was first reported, on that day (UTC). Nothing from earlier days sneaks in, and the page says so out loud in its DATE CHECK box.

## What is on the page

36 stories in total, laid out like a newspaper front page:

- **Three lead stories** across the top: Russia firing 123 drones and 25 cruise missiles at Ukraine overnight; a Chinese coast guard ship water-cannoning a Philippine vessel in the South China Sea; and a third wave of rain flooding 11,130 more tents in Gaza, taking the total to about 103,000.
- **15 numbered story cards** ordered by impact, each with a small flat illustration drawn in code, a headline, a short deck with at least two hard numbers, its named sources, and a certainty tag (CONFIRMED, OFFICIAL, REPORTED, CLAIM, ONGOING or FORECAST).
- **21 one-line stories** under "Also on Saturday", continuing the numbering from 16 to 36: football results, an F1 pole position, a swimming world record, a military execution in Texas, a Bitcoin slide to $40,833, a rocket launch, and more.
- **The day in numbers**: six headline statistics (123 drones, a death toll of 62 in Nigeria's Plateau State, 103k flooded tents, Bitcoin at $40k, 1.15M registered voters in Gambia, a 3:52.23 world record).
- **Coverage counts**: 7 regions (Americas 11, Europe 10, Asia 4, Middle East 3, Africa 3, World 3, Oceania 2) and more than 10 beats, including war, politics, disaster, markets, business, defence, justice, climate, technology, space, energy and 11 different sports.
- **A UTC timeline** with seven time stamps, and a **world map** whose numbered pins match the story cards.
- **A DATE CHECK box** listing six big stories from 1 to 4 December that were deliberately left out, with their real dates. Results that only settled on Sunday 6 December (the Abu Dhabi Grand Prix, a college football final, a 50 m freestyle final) are written as forecasts, never as results.

## How it was made

The research came first: each story was checked against named outlets (Reuters, AP, F1.com, USGS, Spaceflight Now and others), and every number on the page traces back to at least one of them. Stories with two independent sources are tagged CONFIRMED; single-source and contested items say so. SOURCES.md lists the sources, key numbers and UTC times story by story, plus the excluded items.

The picture itself was drawn entirely in code with Python and Pillow: no photographs, no stock art, no generated imagery. The layout is a fixed grid (masthead, statistics strip, region bar, timeline, cards, map, date check, footer) and the renderer measures every line of text before drawing it, refusing to output anything that overflows its box. Type is DejaVu Serif for headlines and DejaVu Sans for data. The finished PNG is 249,510 bytes and renders byte-identical every time.

## Running it

```
python3 main.py
```

`main.py` uses only the Python standard library. It validates the bundled `entry.png` (PNG signature, chunk CRCs, 1024 by 1024 dimensions, 1 MiB size limit) and writes it unchanged to `$MAKEFUN_OUTPUT_DIR/entry.png`, or to `/output/entry.png` when that variable is not set. The write is atomic (temporary file, then rename), and the program exits non-zero with a message on stderr if anything is wrong. It needs no network access and no arguments.

## Files

- `entry.png`, the finished front page, 1024 by 1024.
- `main.py`, the entry program described above.
- `SOURCES.md`, sources, numbers and times for all 36 stories, plus the excluded list.
- `ENTRY-NOTES.md`, design and editorial notes.
- `WORKLOG.md`, how the entry was built, including the defects found and fixed.
- `LICENSE`, MIT.
