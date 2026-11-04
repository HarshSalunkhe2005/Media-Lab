# Phase 1 results: gated workflow (5 Nov 2026)

What changed (1.2.0, commit a13ebb3):
- SKILL.md is a gated workflow (Make / Redesign / Critique; brief card → 3 concepts → render → review every frame →
  checks with any FAIL blocking → critique → handoff), 132 lines.
- `playbook/composition.md` adds fill rules, a hero element, product visuals, an illustrate / photo / type choice,
  density targets, and hook, thumbnail and caption gates.
- `templates/`: the step artifacts.
- `medialab review` writes a contact sheet, 160 px previews and review.md.
- `medialab captions` compares the captions with the script.
- An empty-band check in `medialab check`.
- `make` fills flat-background stills that were rendering half empty (11 of 24 templates did before).
- Caption chunks now break at sentence ends.

Method: the same as Phase 0. The skill arm re-ran briefs 01 and 03 (the two weakest) into `evals/runs/skill-p1/`.
The opponent is the same Phase 0 plain output. Two blind judges (Opus and Sonnet) compared new A/B sheets
(`evals/judge-p1/`, key in `phase1-judge-key.json`). A skill win needs both judges.

## Scoreboard: 1 of 2 (bar was 2 of 2: not met)

| Brief | Phase 0 | Phase 1: Opus | Phase 1: Sonnet | Result | More AI-looking (both judges) |
|---|---|---|---|---|---|
| 01 LinkedIn carousel | plain (both) | **skill** | **skill** | **skill win** (flipped) | plain |
| 03 YouTube thumbnail | plain (both) | plain | plain | plain win | skill |

`medialab check`: all 6 carousel slides and the thumbnail pass with 0 fail / 0 warn, empty band included. In Phase 0
the skill carousel had 4 FAILs and shipped anyway. Both agents produced every gate artifact (brief card, concepts,
review, critique, handoff in `work/`).

## Verbatim reasons

**01 carousel**
- Opus picked the skill: "B opens with a relatable pain hook ('Your allowance is gone by the 18th') instead of restating the topic, and its itemised rupee breakdowns, compounding savings chart and in-app mockups make the content concrete and tie Ledgerly into the story naturally. A is clean and readable but formulaic: three near-identical slides with the same bullet-card layout and a generic saturated blue/orange/green palette."
  - Flaw (skill): "Slide 6 is crowded, the phone mockup crops the progress bar and footer at the bottom edge, and the slide-3 progress bar coloring (dark/beige/mint) is less legible than the coded segments elsewhere."
- Sonnet picked the skill: "B opens with a relatable pain-point hook (allowance gone by the 18th) instead of a label, and uses a mocked app screen, itemised rupee breakdowns and a compounding savings chart to make the rule concrete for first-years. A is tidy and legible but reads as a generic colour-bar explainer with a weaker, topic-announcing cover."
  - Flaw (skill): "On slide 6 the phone mockup collides with the progress bar and footer and is cramped, and the slide 2 phone has a large empty lower half."

**03 thumbnail**
- Opus picked plain: "B tells the title's story (DELETED 80% -> a clean, minimal portfolio) with a before/after arrow, so the payoff is visible, and its outlined heavy type reads at phone size. A has a strong '80% GONE' punch and a clear grid of crossed-out cards, but it shows only the destruction and its red '48 HOURS' tag plus flat Arial-style type feel stock."
  - Flaw (skill): "The tilted browser full of red X's is a cliche, there is no sense of the rebuilt result, and the generic sans type looks templated."
- Sonnet picked plain: "B tells the before/after story in one glance: a huge outlined 80% with DELETED beside a stripped-down portfolio page, with a weekend badge tying back to the title. A is clean and readable, but a grid of crossed-out tiles is a more generic idea and its 48 HOURS label drifts from the title's weekend framing."
  - Flaw (skill): "The red-X grid is visually busy and generic, and the small 48 HOURS pill adds a claim not in the title while 80% GONE alone lacks context."

## What this tells us

- **The gates fixed the carousel failure modes.** It now has a hook cover, concrete content, a product visual and no
  empty halves, which are exactly the Phase 0 complaints. The remaining flaws are craft (a crowded slide 6, a cropped mockup).
- **The thumbnail gap is about the story, not the process.** The skill's thumbnail is readable and passes every gate, but
  it shows only the problem (destruction) and not the payoff (the rebuilt result). It also invented a claim ("48 HOURS"
  is not in the title), and its idea (a red-X grid) reads as a cliché. Concepts are now generated (three options), but
  nothing makes the agent pick the one that tells the title's story.

## Proposed fixes (for a Phase 1 round 2, or Phase 2)

1. **Thumbnail story rule** in `formats/thumbnail.md` and the concept gate: show the transformation or payoff (before →
   after, problem → result), not only the problem. Every word on the thumbnail must come from the title or the video:
   no invented claims.
2. **Concept selection criterion:** score the three concepts on "tells the title's story at 160 px" and "would a
   designer call this a cliché" before picking.
3. **Collision check:** detect elements overlapping or cropped at the frame edge (the slide-6 mockup). This could be a
   WARN in `medialab check`.
4. A larger re-run (all 8 briefs) belongs to Phase 5. Two briefs with one run each is still noisy.
