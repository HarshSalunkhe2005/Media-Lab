# Media Lab upgrade plan: toward 15/15

Owner: Harsh. Started 5 Nov 2026 (v1.1.1, bfdb29a). Same method as UI Lab: a planner session reviews, the builder works one phase at a time and stops for review after each.

## 1. Where we are (honest audit)

Strong:
- A real procedure (brief → package → script → critique → edit → verify), 12 worlds, 59 patterns with real rendered previews, a taste guide with an AI-look smell test, and sourced research.
- The `medialab` CLI renders JSON specs to PNG/PDF/MP4 and checks files against platform specs. Brand kits. CI is green. Public repo and live site.

Weak (to be confirmed by Phase 0):
1. **No proof.** Nothing shows the skill beats a plain agent.
2. **A directory, not a gated workflow.** SKILL.md (78 lines) routes to files, but has no required artifacts per step and no definition of done.
3. **Quality depends on the CLI's templates.** It is unclear whether an agent with the skill makes better *creative* choices (hook, layout, copy) or just tidier files.
4. **The check is spec-only.** `medialab check` verifies sizes, duration and loudness, not taste (generated-look gradients, centred everything, text in unsafe zones, unreadable thumbnails).

## 2. The 15/15 rubric (1 point each)

**Packaging**
1. Works from a clean machine with only the plugin installed (no repo checkout, no network except optional edge-tts/Openverse).
2. One build script produces the plugin/skill zip from sources and validates it.
3. Passes a local replica of the Agensi scan (no secrets, no network at load, no binaries, valid SKILL.md).

**Agent behaviour**
4. SKILL.md is a gated workflow: brief card → hook/package options → render → check → critique → handoff, each with a required artifact.
5. Progressive disclosure: SKILL.md ≤ 250 lines, every reference loaded on a named trigger, a typical task loads ≤ 25k tokens.
6. Output contracts: a brief card, a critique report and a handoff note each have a template.
7. Three modes: **Make** (new piece), **Redesign** (improve an existing post or video), **Critique** (score any piece with concrete fixes).

**Taste and content**
8. Every world has exact tokens (palette roles, type pair with a free source, scale, safe zones, motion) and three refusals.
9. An anti-slop catalogue for media: 30+ named AI-default looks, each with "why it reads as AI" and "do instead", and the machine-checkable ones checked by script.
10. The patterns are reusable by agents: each has a spec or renderer, when-to-use notes, and a preview.

**Verification**
11. `medialab check` grows a taste layer: text in unsafe zones, contrast of text over image, thumbnail legibility at 160 px, caption length per line, centred-everything and gradient-only backgrounds flagged.
12. A verify playbook usable with or without a viewer (frame grabs + checklist).

**Proof**
13. Eval suite: 8 briefs, skill vs plain agent, blind-judged by two models. The skill wins at least 7 of 8.
14. Three worked examples: brief → brief card → render → check report → critique.

**Presentation**
15. README, live site "Get the skill" page and a listing kit are ready to submit, with nothing placeholder.

## 3. Phases (the builder stops after each)

**Phase 0: baseline evals.** 8 briefs (`evals/briefs.md`), one skill run and one plain run each (Sonnet, same prompt, real rendered files), two blind judges (Opus + Sonnet, randomized A/B, a skill win needs both), `medialab check` on every output, results in `evals/results/phase0.md`.
*Bar:* every run has real files, every pair is judged twice with verbatim reasons, gaps ranked.

**Phase 1: gated SKILL.md + output contracts.** Rewrite SKILL.md as a workflow with modes (Make / Redesign / Critique), templates for brief card, critique and handoff.
*Bar:* ≤ 250 lines, every step names its artifact, re-run 2 weakest briefs and win both.

**Phase 2: anti-slop catalogue + taste check.** 30+ media AI-looks; `medialab check --taste` for the machine-checkable ones.
*Bar:* the check flags each catalogued problem on a seeded bad example and passes the good patterns.

**Phase 3: world tokens.** Exact tokens, font pair (free source) and refusals for all 12 worlds; the CLI themes read them.
*Bar:* every world renders a sample in its tokens; validation fails on a missing field.

**Phase 4: portability + packaging.** Build script, clean-machine install test, scan replica.
*Bar:* a fresh skills folder with only the zip renders three briefs offline (TTS excepted).

**Phase 5: full re-eval.** All 8 briefs again, plus 3 negative prompts (requests it should refuse or redirect).
*Bar:* skill wins ≥ 7/8, both judges agreeing.

**Phase 6: worked examples + docs.** Three end-to-end examples, README and site page.

**Phase 7: listing kit.** Title, pitch, tags, example session, before/after images. Pricing is Harsh's decision.

## 4. Checkpoints

- 5 Nov 03:30: plan and briefs written; fixture `evals/fixtures/bland-post.png` made. Next: run pairs 01-08.
