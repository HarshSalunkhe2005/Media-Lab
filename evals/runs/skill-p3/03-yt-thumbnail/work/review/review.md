# Review: thumb.png (viewed thumb.png at full size, sheet.jpg and small-01.png)

| # | Hero | Empty half? | Text at 160 px? | Brief items shown | Defects |
|---|---|---|---|---|---|
| 1 thumb.png | "DELETED 80%" headline (white 80%, 208 px cap) + clean phone page on right | No; lowest empty block 0% by check, left strip under badge is filled by badge | Yes: DELETED, 80%, OF MY PORTFOLIO, ONE WEEKEND all legible in small-01.png | all 6 rows ticked | before-site is dim and partly hidden by the phone, intended to read as "old and crowded"; phone bleeds off bottom on purpose |

Hook on screen in frame 1 (quote): "DELETED 80% OF MY PORTFOLIO", "ONE WEEKEND"
Topic readable at 160 px: DELETED 80% OF MY PORTFOLIO / ONE WEEKEND survive; crowded old site -> arrow -> clean phone page with heading + button is recognisable.
Word sources: DELETED, 80% = "deleted 80%" in title; OF MY PORTFOLIO = "my portfolio" / "of it"; ONE WEEKEND = "in one weekend". "Alex Rivera", "I build fast, simple web apps.", "See my work" are fictional mock-up filler, not claims.
Shows payoff: yes, the rebuilt clean page; plus before (cluttered grid) -> after via arrow.
Punch rule measured (1280x720, excluding the 7 px outline):
- DELETED: width 690 px (53.9% of canvas), cap height 93 px
- 80%: width 693 px (54.1%), cap height 208 px (biggest element, >= 140)
- label OF MY PORTFOLIO: 516 px wide; badge ONE WEEKEND 454 px wide
- outline 7 px; no margin band > 8% of canvas: left margin 48 px (3.8%), top 36 px
Captions: n/a (still image)

## medialab check -p yt-thumb
PASS canvas 1280x720; PASS file size 0.18 MB; PASS ui zone: duration badge; PASS contrast at 160 px (spread 251); PASS empty band 0%
WARN edge crop: content runs off the bottom edge (26% of that edge). Acceptable: the phone is deliberately cropped by the frame bottom (bleed, per punch rule "may bleed off the edges"); it holds screen content only, no text is cut.
Result: 0 fail, 1 warn.

Verdict: ship
