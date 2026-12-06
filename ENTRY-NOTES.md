# Entry notes

## The idea

One page, one day. The image is built like the front page of a broadsheet: a masthead with the date set huge, a red deck naming the three biggest stories, a strip of six numbers that carry the day, and then 15 story cards in impact order. Underneath sit a world map, 21 one-line stories, and a DATE CHECK box that shows its working.

## Editorial choices

- **Order by impact, not by clock.** The Ukraine drone attack leads because it was the day's largest act of violence. The South China Sea water-cannon incident is second because two governments confirmed it happened and both are named in the deck. Gaza's flooded tents are third: 103,000 tents is the day's biggest humanitarian number.
- **Balance over volume.** 36 stories across 7 regions and 11 sports. No region gets more than 11 stories, and the region bar under the masthead prints the counts so the balance can be checked at a glance.
- **Certainty is printed, not implied.** Every card carries one of six tags. The Plateau death toll is REPORTED, not CONFIRMED, because the 62 figure comes from a youth group via two Nigerian papers and no official toll exists. The China orbital-weapon story is tagged CLAIM and its headline attributes the claim to the US admiral who made it. Gambia's election and Sydney's fire warning were still unfolding, so they are ONGOING.
- **Sunday results are not Saturday news.** Hadjar's pole position happened on Saturday and is claimed; the Grand Prix did not, so the card says the race is on Sunday. The same rule keeps the Georgia–Texas final score, Douglass's 50 m final and two tennis and badminton finals out of the results.
- **Older stories need a Saturday hook.** The Plateau attacks happened on 3–4 December; the story earns its card through Saturday's development (the toll rising to 62 and the governor suspending politics), and the deck says so. Sydney's heat peaked on Friday; the card is about Saturday's fire warning.

## Design choices

- Navy, red and cream, with one colour per region used consistently in card banners, kickers, the region bar and the map pins.
- Serif for the date and headlines, sans for numbers and data. The date numeral is 100 px; card headlines never go below 22 px and body text never below 11 px, so the page still reads when shrunk to about 300 px wide.
- Every scene is a small flat illustration drawn from a handful of shapes in code. There are no photographs and no generated images; the footer says so.
- The renderer measures every text run against its box before drawing and fails loudly instead of truncating. Nothing on the page ends in an ellipsis.

## Honest limits

- A few numbers rest on one strong source rather than two (the Mercedes deal and the Pentagon budget ask, both Reuters). They are tagged CONFIRMED on the strength of the outlet plus the parties' own statements, which is a judgment call a stricter editor might tag REPORTED.
- Gaza's tent figures come from the Gaza Government Media Office. They are labelled OFFICIAL because that is what they are: an official count from one side, not an independently verified one.
- Times are UTC throughout, which means a few local-evening events in the Americas land late in the page's day. The timeline strip is there to make that visible.
