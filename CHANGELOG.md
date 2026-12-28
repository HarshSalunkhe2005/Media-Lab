# Changelog

Format: [Keep a Changelog](https://keepachangelog.com). Versions follow the plugin (`plugins/media-lab/.claude-plugin/plugin.json`).

## 1.3.0

### Added
- `medialab check`: a "blinking" check for video. WARN when a large part of the frame swings between light and dark again and
  again within 6 s, FAIL above three flashes a second. It catches a fast day/night timelapse that reads as a glitch.
- Two solved problems in `playbook/05-verify.md`, both from a finished poem reel: blinking backgrounds, and props whose own
  text competes with the poem.
- The site footer and `llms.txt` now show the version, so you can see which release is live.

### Fixed
- Updated build dependencies, including a moderate advisory in `semver` (build tooling only, not shipped with the skill).

## 1.2.0

### Changed
- Round 2: thumbnail story rule (before → after or person + stakes, never only the aftermath), concept scoring (story at
  160 px, cliché test), no invented claims, and an `edge crop` WARN in `medialab check` for content cut by the frame edge.
- SKILL.md is now a gated workflow with three modes (Make, Redesign, Critique). The steps are brief card → three
  concepts → render → frame-by-frame review → automated checks (any FAIL blocks) → critique → handoff, and each step
  writes an artifact. This came from the Phase 0 blind evals, where the skill lost 4 of 8 briefs to half-empty frames,
  missing visual ideas, unreadable thumbnails and skipped checks.
- `medialab make`: flat-background stills whose layout left an empty block of 30% or more are now enlarged and
  centred. Without this, 11 of the 24 still templates rendered half empty. Opt out with `"fill": false`.
- `scripts/captions.py --script` (and `make_short.py`): caption chunks break at sentence ends, so you no longer get
  chunks like "POWER FAST THE".

### Added
- `playbook/composition.md`: five fill rules (no empty half, a hero on every slide or frame, show the product, one
  visual idea, density targets), when to illustrate, photograph, use type only or mock UI, and the hook, thumbnail
  and caption gates.
- `templates/`: brief card, concepts, critique report and handoff.
- `medialab check`: an "empty band" composition check (WARN at 30%, FAIL at 40% of the height in one empty block,
  calibrated on the Phase 0 outputs). Video checks sample the start, middle and end.
- `medialab review <file|folder>`: a contact sheet of every slide or frame, 160 px previews, and a review.md table to
  fill in.
- `medialab captions script.txt captions.ass`: checks captions against the script for missing, extra or reordered
  words and for chunks that cross a sentence end.
- `evals/`: Phase 0 baseline (8 briefs, skill vs plain agent, two blind judges) and Phase 1 re-runs.

## 1.1.1

### Fixed
- `medialab example <kind>` now prints a spec that renders as-is: media paths point at bundled samples in
  `examples/media/` (CC0 photos, short clips, generated audio; credits in `examples/media/credits.txt`).
  Before, 15 of 32 starter specs failed with "photo not found".
- `medialab example` no longer crashes or garbles non-ASCII text (₹, é, ·) on Windows consoles.

## 1.1.0

### Added
- Brand kits: one `brand.json` (base theme, colours, fonts, handle, logo, logo corner and size) applied to any
  spec with `"brand"` or `medialab make --brand`. Spec values still win. Logos are stamped on stills and burned into
  video, kept inside the 9:16 safe area.
- `medialab brand init` (starter file, never overwrites) and `medialab brand check` (text, muted and accent contrast,
  fonts, logo transparency and size, position; exit 1 on fail).
- Three fictional example kits in `examples/brand/`, the `brand-kit-three-ways` pattern (59 total), `recipes/brand-kit.md`.

### Changed
- The slide counter moves to the bottom-right when a logo takes the top-right corner.

## 1.0.0

### Added
- `scripts/medialab`: a CLI and Python package. `make` renders a JSON/YAML spec to PNG, PDF or MP4
  (24 still kinds, 7 video kinds, carousels with LinkedIn PDF export); `check` tests a file against a platform
  spec (canvas, duration, codec, pixel format, faststart, black opening, loudness, true peak, silent start,
  UI zones, contrast at feed size); `kinds`, `themes` and `example <kind>` for discovery.
- 36 patterns (58 total) and two categories, Posts and Stories: checklist, myth/fact, steps, bar chart,
  timeline, code card, LinkedIn document, editorial quote, pastel quote, testimonial, text post card, retro
  poster, halftone and brutalist statements, magazine cover, before/after, menu board, link preview image, four
  story frames, face + words and versus thumbnails, YouTube end screen, speaker card, recap grid, lineup poster,
  kinetic hook, progress bar, split screen, picture-in-picture, beat-cut slideshow, countdown list, audiogram.
- 4 worlds (12 total): Editorial, Retro Print, Brutalist Mono, Soft Pastel. Router rows for stories, podcast
  clips, LinkedIn PDFs, posters, testimonials.
- Bundled OFL fonts (EB Garamond, Inter, Oswald, JetBrains Mono, Archivo Black, DM Serif Display), so renders
  match on Windows, macOS, Linux and CI.
- `formats/stories.md`, `recipes/medialab-cli.md`, three solved bugs in `playbook/05-verify.md`.
- `tools/test_medialab.py` (fonts, theme contrast, every kind, carousel PDF, video encode, check, CLI),
  `tools/build_skill.py` (validated release zip), CI for site build, tests, offline renders and packaging.
- MIT licence, CONTRIBUTING, this changelog.

### Changed
- `patterns/lib.py` is a thin layer over `medialab.core`; older renderers keep working unchanged.
- All offline previews re-rendered with the bundled fonts.
- Build fails if a renderer has no `meta.ts` entry or a skill page is missing from `SKILL.md` or `llms.txt`.

## 0.4.0
- Browsable site: gallery, worlds, brief router, playbook pages, generated `llms.txt`, `patterns.json`, docs.
- 22 rendered patterns: carousels, event cards, thumbnails, hooks, captions, Shorts, reframes.
- Claude Code plugin with the brief-to-publish playbook, format specs, hook library and recipes.
