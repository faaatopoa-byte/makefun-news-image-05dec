# Worklog

Built on Sunday 6 December 2026 (WIB), for the make.fun bounty "Sum up 5 December's world news in one image" (news-image-20261205).

## Research

Three research passes ran in parallel (Americas plus global sport; Asia, Oceania and world; Europe, Middle East and Africa), followed by direct verification searches against Reuters, AP, Formula1.com, USGS, Spaceflight Now and national outlets. The result was a candidate pool with per-story UTC times, hard numbers and named sources, split into an IN list (happened or first reported on 5 December) and an OUT list (big stories from 1–4 December). The final 36: 15 cards in impact order, 21 one-liners, 7 regions, 11 sports.

Date traps caught during research and kept out of the results: the Papua toll of 62 and the Abby Choi life sentences (both Friday 4 December), the Nyala aid-compound strike (3 December), and every final that settled on Sunday 6 December (Abu Dhabi Grand Prix, Georgia–Texas, Douglass's 50 m final, the Angers and Guwahati finals). Two older stories were admitted only through a genuine Saturday development, named in their decks: the Plateau toll rising to 62 with politics suspended, and Sydney's high fire-danger warning.

## Rendering

The page was drawn with a fresh Python/Pillow renderer written for this entry (no template code in the repo). The renderer measures every string with the real font metrics and raises an error on any overflow, overlap or out-of-canvas text instead of clipping. Getting to a clean render took about twenty iterations, mostly shortening card headlines and decks to fit 163 px-wide cards at readable sizes, widening the one-liner columns, and compressing the vertical grid so the DATE CHECK box and footer fit the 1024 px canvas.

Defects found by the checks and fixed before delivery:

- Masthead date numeral spilled below its navy block into the red deck line. Fixed by anchoring the glyph to its ink bounding box.
- Region bar labels overflowed the small segments. Fixed by moving full region names and counts to a legend row under the bar.
- Headline and deck lines touched inside small cards (ink boxes overlapped). Fixed with taller line steps and shorter scenes.
- Map pins for the European cluster overlapped. Fixed with a wider nudge search and a 17 px minimum pin spacing.
- The third row of DATE CHECK items crossed the red frame. Fixed by tightening the row spacing.
- The footer note fell off the bottom edge. Fixed by moving it onto the legend line.
- Small-card scenes were generic shapes. Replaced with distinct flat icons per story kind (ballot box, rocket, car, flame, chart, protest crowd, and so on).

## Verification

- Rendered twice from the same data: both outputs 254,308 bytes, sha256 `0e9866c20701d8a890c4ebfc1742c5247c664840f610e336b278fe08ab65874b`. Byte-identical.
- Output is 1024 by 1024 PNG, under the 1 MiB limit.
- Programmatic audit: zero ellipses, zero text overflows, zero overlaps, zero out-of-canvas runs (the renderer enforces all four and exited clean).
- Visual checks on the final file: full page, enlarged crops of card 5 (Plateau) and card 15 (Falcon 9), and a 300 by 300 thumbnail. Date, top strip, card banners, statistics and lead headlines all read at thumbnail size.
- Press time printed on the page (01:30 UTC) is the actual UTC time of the final render.

One correction round after the first push: the full Europe/Middle East/Africa and Asia/Oceania/World research reports arrived after the initial render, and three changes were folded in before submission. The Ukraine death toll was updated from 9 to at least 12 (Reuters' updated Saturday toll, with 59 injured per The Guardian). Two stronger same-day stories replaced the two weakest one-liners: the tanker strike off Fujairah (UKMTO via Reuters, OFFICIAL) and the Reko Diq mine attack in Pakistan (AP/CNN, toll 5 rising to 8 during Saturday, ONGOING). The Papua OUT line was corrected to the announced total of 64. Region counts moved to Europe 8, Asia 5, Middle East 4. The page was re-rendered, re-verified (exit 0, byte-identical twice, full-page visual recheck), and re-pushed.

A second correction round fixed a source-honesty defect found in review: several cards tagged CONFIRMED (defined on the page as at least two agreeing outlets) showed only one outlet name in their source line, and SOURCES.md omitted second sources that the research already held. The image source lines now name two outlets on every CONFIRMED card (Ukraine: Reuters and Ukrinform for the 92-drones-downed figure; Hasan: USA TODAY and AP; Bitcoin: Reuters and TradingView; Mercedes: Reuters and IG Metall; Pentagon: Reuters and Breaking Defense; Hezbollah: Reuters and Al Jazeera; Hadjar: F1.com and The Race; Marchand: Reuters and European Aquatics; London march: Guardian and PA), and the REPORTED Plateau card now shows BusinessDay and ThisDay, which both carried the same Berom count. SOURCES.md gained the matching second sources (Ukrinform/Defence-UA, AP, CryptoNews/TradingView and Coinglass, the IG Metall/Mercedes statement, Breaking Defense, Al Jazeera, European Aquatics, PA/AOL). No story, number or tag changed. The page was re-rendered (exit 0, 254,308 bytes, byte-identical twice, audit clean, visual recheck of the full page, cards 5 and 15, every changed source line and a 300 by 300 thumbnail) and re-pushed.

## Entry program

`main.py` was written, tested grader-style, then improved and retested. First version validated the PNG signature, chunk CRCs and IEND/IDAT presence and wrote atomically to `MAKEFUN_OUTPUT_DIR` (or `/output`). The improvement added the 1 MiB size cap and an IHDR check that the image is exactly 1024 by 1024. Both versions were run from the repo folder and from a foreign working directory; in every run the output was byte-identical to the bundled `entry.png`, including across repeated runs.
