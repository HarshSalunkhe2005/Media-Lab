# Phase 1 round 2: thumbnail re-run (30 Nov 2026)

Round 2 rules: thumbnail story rule, concept scoring (160 px story + cliché test), no invented claims, `edge crop` WARN.
Skill arm re-ran brief 03 into `evals/runs/skill-p2/`; opponent is the Phase 0 plain thumbnail. Blind A/B (A = plain,
key in `phase2r-judge-key.json`). Two judges: Opus and Sonnet.

## Verdict: plain wins both judges. Bar (win both weakest briefs) NOT met.

- Opus picked plain: huge high-contrast "DELETED 80%" reads at phone size, shows the clean result, and the "1 WEEKEND"
  badge carries the title's time hook. Skill flaw: the tile grid has no weekend/portfolio cue, the headline is small, and
  it is busy, with wasted margins. More AI-looking: skill.
- Sonnet picked plain: the plain headline gets the hook across faster; the skill's X'd tiles are muted, low contrast and turn
  to mush at phone size; the right panel is four flat rectangles; nothing says "portfolio" or "weekend". More AI-looking: skill.

## What this tells us
- The story rule worked on structure (before → after, no invented claim, passes `check` with 0 fail / 0 warn), but the
  agent again drew a tile grid (the red-X cliché in a new coat). The cliché test did not change the concept.
- The loss is now about **punch and legibility**: headline size, contrast and a portfolio/weekend cue. The skill has no
  rule that the headline be ≥ 40% of the canvas width or that tiny tile detail is not a hero at 160 px.
- Round 3 options: a type-weight rule for thumbnails (one huge outlined headline, ≥ 90 px, high-contrast colours), a
  rule that abstract tile diagrams are not a hero, and a mock-UI requirement (draw a recognisable portfolio page). Or
  accept 1 of 2 and move to Phase 2.
