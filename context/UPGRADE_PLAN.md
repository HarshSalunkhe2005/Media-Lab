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
- 03:30: pair 01 done (plain: 6 PNG + PDF via own Pillow script; a hook injected AGENTS.md into the plain agent, it says it ignored it. skill: 6 PNG + PDF via medialab spec; its own check FAILed contrast-at-160px on 5 slides). Running: 02 plain + skill.
- 03:31: pair 02 done (plain 21.5 s, skill 28.2 s; both TTS + word captions; skill agent viewed only 1 of 3 frames). Running: 03 skill + plain.
- 03:32: pair 03 done (skill agent did not run medialab check). Running: 04 skill + plain.
- 03:34: pair 04 done (skill: CC0 photo + Oswald, check passed). plain 05 done. Running: skill 05, plain 06.
- 03:38: pair 05 done (skill: CC0 photo, check passed); plain 06 done. Running: skill 06, plain 07.
- 03:40: plain 07 done. Running: skill 06, plain 08. Remaining: skill 07, skill 08, judging, checks.
- 03:50: Phase 0 DONE. Skill 1 / plain 4 / split 3 (evals/results/phase0.md). Stopped for review; not pushed.
- 04:20: Phase 1 build done and committed (a13ebb3, 1.2.0): gated SKILL.md (132 lines), composition.md, templates/, review + captions + empty-band checks, fill pass (11 of 24 templates rendered half-empty). Tests 28 OK, build OK. Running: skill-p1 re-runs of 01 and 03.
- 04:12: Phase 1 eval: carousel flipped to a skill win (both judges), thumbnail still plain (both). Bar 2/2 NOT met (1/2). evals/results/phase1.md. Stopped for review; not pushed.
- 5 Nov 04:18: **PAUSED after Phase 1 at 1 of 2** (Harsh: "shelve the proj"). No round 2 and no Phase 2. The 4 local commits are unpushed.
  Round-2 suggestions for whenever it resumes: (1) a thumbnail story rule: show before → after / the payoff, and use only
  words from the title or video, no invented claims; (2) score concepts on "tells the title's story at 160 px" and
  "is it a cliché" before picking; (3) a collision / edge-crop WARN in `medialab check`; then re-run 03 (and later all 8 in Phase 5).
- 30 Nov 21:20: **PAUSED mid Phase 1 round 2** (wrong project; Harsh meant UI Lab). Built and committed locally, NOT pushed: thumbnail story rule, concept scoring, no-invented-claims gate, `edge crop` WARN in `medialab check` (+test; 1.2.0 changelog).
  Skill thumbnail re-run is in `evals/runs/skill-p2/`; blind sheets in `evals/judge-p2/` (key `evals/results/phase2r-judge-key.json`).
  Judged after all: plain won thumbnail 2-0 again (bar not met, still 1 of 2). Verdict in `evals/results/phase1-round2.md`; round 3 ideas there.
- 1 Dec 05:50: **Released 1.2.0** (Harsh: finish and push). Upgrade stops here: Phase 1 bar not met (carousel won, thumbnail lost twice). Round 3 ideas stay in evals/results/phase1-round2.md.
