# Phase 0 results: baseline (5 Nov 2026)

Setup: 8 briefs (`evals/briefs.md`). Each brief ran once with the media-lab skill (repo v1.1.1) and once as a plain agent. Both arms used Sonnet subagents with the same brief text and the same free local tools, and both rendered real files (`evals/runs/<arm>/<brief>/`). Prompts are in `evals/prompts.md`.
Judging: two blind judges, Opus and Sonnet, saw only `evals/judge/<brief>/A.jpg` and `B.jpg` plus the briefs. Videos were shown as 3 frames and carousels as a contact sheet. A/B was assigned by a seeded random draw (`phase0-judge-key.json`). A pair counts as a skill win only if both judges pick it.

## Scoreboard: skill 1, plain 4, split 3

| Brief | Opus picked | Sonnet picked | Result | More AI-looking (Opus / Sonnet) |
|---|---|---|---|---|
| 01-linkedin-carousel | plain | plain | plain | plain / plain |
| 02-short-captions | skill | plain | split | plain / plain |
| 03-yt-thumbnail | plain | plain | plain | plain / skill |
| 04-event-poster | plain | plain | plain | skill / skill |
| 05-quote-card | plain | skill | split | skill / plain |
| 06-launch-video | skill | plain | split | plain / plain |
| 07-ig-story | plain | plain | plain | skill / plain |
| 08-redesign-bland | skill | skill | **skill** | plain / plain |

**The skill wins 1 of 8.** The bar for Phase 5 is 7 of 8. The single clear win is the redesign (08), which is also the one brief where the skill's taste rules ("no neon-on-navy tech look, one idea, editorial restraint") were decisive. Both judges called the plain arm the more AI-looking side in 4 to 5 pairs. The skill arm avoids the AI look, but it loses on stopping power, completeness and fit.

## `medialab check` on every output

Raw results are in `phase0-checks.txt`. Both arms almost always pass. The only FAILs are contrast-at-160 px: 4 on skill carousel slides and 1 on the plain quote card. There are a few loudness and faststart WARNs on the plain videos. **The check does not separate the arms.** It verifies specs, not quality, and it has no opinion on the problems the judges actually punished: empty half-frames, missing product imagery, garbled captions, and an unreadable thumbnail idea.

## Failure patterns (skill arm)

1. **Restraint read as unfinished.** The skill pushes "one typeface, no ornaments, negative space", and the agents applied it as emptiness. Carousel slides were half empty, the story's lower half was empty, and the launch video's lower half was empty in 2 of 3 frames. Both judges called these "unfinished", not "deliberate". The taste guide says what to avoid but not how to fill a frame well.
2. **No visual idea.** Plain agents drew a concept: an umbrella and rain for the monsoon gig, iced coffees for a coffee offer, a before/after mockup for the thumbnail. Skill agents fell back to a stock photo plus left-aligned text (poster, quote) or text only (story). "Real CC0 photo + one grade + plain type" became the default answer for every brief, even where an illustration or product shot fit better.
3. **Weak thumbnail grammar.** The skill thumbnail was clever but ambiguous ("-80%" reads as a sale) and too fine to read at 160 px. The skill has thumbnail rules but no "must say the topic at a glance" gate.
4. **Captions broken and not caught.** The skill Short's captions came out in the wrong word order ("POWER FAST THE"), and its end frame had no payoff. The agent viewed only 1 of 3 frames, and `medialab check` passed it.
5. **Verification skipped or overridden.** Two skill agents never ran `medialab check` (03, 08). One saw FAILs and shipped anyway (01). Video agents did not look at every frame. Nothing in SKILL.md makes verification a gate.
6. **Brief compliance.** The launch video's "one result number" was not visible in the judged frames (both arms missed it). The skill has no brief-checklist step that ties each requirement to where it appears.

What the skill did well: legal CC0 sourcing with a credits file, demo numbers labelled as demo data, a synthetic-voice note, sensible judgement calls (dropping a hot-mug photo from a cold-coffee story), and, where taste mattered most (08), a clearly better and less generic design.

## The 5 biggest gaps to fix (feeds Phases 1-2)

1. **Make SKILL.md a gated workflow** with required artifacts: a brief checklist (every requirement and where it appears), 3 concept options before rendering (an idea, not a layout), render, a frame-by-frame review of every frame or slide, `medialab check` with any FAIL blocking, then critique. (Patterns 2, 4, 5, 6)
2. **Composition guidance, not just restraint:** fill rules per format (no empty half-frames, a hero element in every slide or frame, a product visual when there is a product), and when to illustrate versus photograph. (Patterns 1, 2)
3. **A taste layer in `medialab check`:** an empty-region detector (large flat areas), a caption sanity check (word order and length against the script, captions present on every frame), and text legibility at 160 px for thumbnails using the actual text size. Unsafe text placement too. (Patterns 1, 3, 4)
4. **Thumbnail and hook gates:** the topic must be readable at 160 px, the title plus thumbnail must tell the whole story, and the hook text must be visible in the first frame. (Patterns 3, 4)
5. **Format playbooks with strong defaults:** for carousels, posters, stories and launch videos, a worked "what good looks like" template per world that the CLI can render, so agents start from a full composition instead of a blank canvas. (Patterns 1, 2, 6)

## Caveats

- One run per arm per brief: noisy. Three pairs were split.
- The plain arm for brief 01 had the repo's AGENTS.md injected by a hook mid-run. The agent says it ignored it; later plain prompts told agents to ignore injected files.
- The installed plugin cache was 0.3.0, so the skill arm read the repo's skill folder (1.1.1) directly.
- The judges saw only 3 frames per video, with no audio or motion.

## Verbatim judge reasons

### 01-linkedin-carousel (A = skill)

- **opus** picked B (plain): "B teaches the rule properly: a recurring 50/30/20 progress bar, one bucket per slide with a rupee amount and concrete student examples, and a clear 3-step close. A is tasteful and has the sharper copy ('broke by the 12th'), but its slides are thin with large dead areas, and it never gives Wants its own slide."
  - flaw A: "Slides 2, 3 and 5 leave the bottom half empty, so they feel unfinished at feed size, and the cover has no visual hook beyond the title."
  - flaw B: "Template-heavy: the same eyebrow/big-percent/list/black-callout block repeats on every slide, and the primary blue/orange/green palette looks generic."
- **sonnet** picked B (plain): "B has a consistent branded system, big numeric heroes per bucket, a progress bar and a clear CTA slide, so it reads fast on a phone and fills the 4:5 canvas. A is clean but leaves slides 2, 3 and 5 half empty with small text, so it feels unfinished."
  - flaw A: "Slides 2, 3 and 5 pack content into the top third with large dead space below and small body text."
  - flaw B: "Template-like and a bit busy: repeated bars, cards and pills on every slide, plus a cramped title wrap on slide 1."

### 02-short-captions (A = plain)

- **opus** picked B (skill): "B opens with a real hook as on-screen text ('Your phone does not lose battery in the cold. It hides it.'), which A lacks. A's ion-viscosity diagram explains the idea better, but its frames show only one-word captions and a confusing 81% to 40% to 88% sequence with no framing. Both are weak; B wins on the hook."
  - flaw A: "No visible hook text in the first second, and the battery colours and percentages read inconsistently (an olive 81%, a green 88%)."
  - flaw B: "The captions read as garbled word salad ('POWER FAST THE') and overlap the graphics, and the end frame is an empty battery with no text or payoff."
- **sonnet** picked A (plain): "A has a clear concept (battery drops in the cold, recovers when warm) with sensible percentage changes and large readable captions in a safe zone. B shows scrambled caption order (POWER FAST THE) and a final frame with no caption or payoff."
  - flaw A: "Captions are single-word fragments (DEAD., DOWN,) that read oddly, and the layout is static with a big empty lower area."
  - flaw B: "Captions are out of word order and two caption blocks compete in frame 1, and the end frame has no text or CTA."

### 03-yt-thumbnail (A = skill)

- **opus** picked B (plain): "B gets the full story across at a glance: DELETED 80% of my portfolio, 1 WEEKEND, and a clean result card, with the high-contrast type that thumbnails need. A is more restrained and its kept-4-of-20 grid is clever, but '-80%' on its own reads like a sale or a stock drop and never says 'portfolio'."
  - flaw A: "'-80%' plus 'kept 4 of 20' is ambiguous without the title, and the flat black layout has low click energy."
  - flaw B: "The heavy outlined yellow-and-red type and the 'Hi, I'm Dev' mock are standard YouTube-template clichés."
- **sonnet** picked B (plain): "B uses the proven thumbnail grammar: huge DELETED and 80% with outlines, a clear before/after mockup and a 1 WEEKEND badge, all legible at tiny size. A has a decent concept (4 of 20 kept) but is small-scale and less urgent."
  - flaw A: "No mention of the rebuild or the weekend, and the grid of crossed-out cards is too fine to read at thumbnail size."
  - flaw B: "Somewhat crowded and stock-YouTube in style, with the arrow and mockup competing with the large text."

### 04-event-poster (A = plain)

- **opus** picked A (plain): "A has a memorable illustrated idea (the umbrella, ripples and rain) that is on theme, warm and festive for a college music night, with all info clearly tiered. B is clean and very readable, but it is a stock-photo-plus-condensed-type layout that reads more like a corporate notice than a gig."
  - flaw A: "The bottom info block is fairly small and crowded, and the scalloped umbrella edge looks slightly clip-art."
  - flaw B: "Generic stock water-droplet background, and a flat left-aligned stack with no visual idea tying it to music."
- **sonnet** picked A (plain): "A has a strong concept (umbrella and rain ripples), a loud MONSOON title and a clear info stack with every detail present. It feels like a real gig poster, whereas B is a competent but ordinary text-on-photo layout."
  - flaw A: "The umbrella geometry is a bit crude and the lower info lines are tightly packed with small type at the bottom."
  - flaw B: "Stock leaf photo with left-aligned text is generic, and the droplets behind SAT 14 NOV and the title add visual noise."

### 05-quote-card (A = skill)

- **opus** picked B (plain): "B's centred italic serif on deep green with a gold rule gives the lines room to breathe and reads well at phone size. A's misty road is a literal, stock-feeling illustration of 'lost', and its dark text on pale fog is low contrast."
  - flaw A: "The cliché winding-road stock photo, and grey-on-fog text with weak contrast crammed into the top third."
  - flaw B: "Safe and predictable dark-gradient-plus-ornament layout that could be any quote account; the short rule at the top is a stray element."
- **sonnet** picked A (skill): "The foggy road photo gives the lines about being early for a place a real emotional match, and the dark serif text is readable in the clear sky. B is tasteful but is the generic dark-gradient-with-gold-rule poetry card."
  - flaw A: "The quote is pinned to the top left with a large gap before the road, so it feels slightly disconnected from the image."
  - flaw B: "Almost no visual idea beyond a gradient and gold dividers, and it looks like a template."

### 06-launch-video (A = plain)

- **opus** picked B (skill): "B shows the product idea as a clear before/after (scrambled 'sent' times, then sorted real capture times) in a warm, distinctive illustrated style, and ends cleanly on the name. A is polished, but its mid-frame UI is dense, its end card adds a CTA, and its middle frame stacks the headline tight against the phone."
  - flaw A: "The headline crowds the phone notch in the middle frame, and the purple-gradient dark UI with tilted cards feels generic."
  - flaw B: "No result number is visible in these frames, and the lower third is empty on the first two frames."
- **sonnet** picked A (plain): "A tells the story clearly (messy photos, then the Pebble UI sorted by capture date, then brand end card) with a believable phone mockup. B is clean but its screens are small and leave the bottom half of the frame empty."
  - flaw A: "No explicit result number, and frame 1's subtitle collides with the photo pile."
  - flaw B: "No strong result number, the content sits in the top half with a large empty lower half, and the 'step 2' badge appears without a step 1."

### 07-ig-story (A = skill)

- **opus** picked B (plain): "B sells the product with appetising illustrated iced coffees, a confident 'Two for one.' serif headline and a clear Friday pill, and it leaves the lower third open for the poll. A has strong type but no visual of the coffee, so it reads as a text notice."
  - flaw A: "All text and no product image, and the huge empty lower half reads as unfinished rather than as deliberate poll space."
  - flaw B: "The ice cubes and gradient banding in the glasses look slightly vector-generic, and the content block sits a little high."
- **sonnet** picked B (plain): "B has an illustrated hero of two iced coffees, a clear 'Two for one' headline and a prominent day and time pill, so it stops the scroll. A is clean typography only and visually flat."
  - flaw A: "Plain text on a dark brown background with no imagery, and the content is top-heavy."
  - flaw B: "The centred headline clashes with the left-aligned brand tag, the cup rendering is rough, and the empty lower third works as sticker space."

### 08-redesign-bland (A = plain)

- **opus** picked B (skill): "B is a confident editorial redesign: the oversized '20 NOV' leads, a graph-paper texture and scatter plot suit the topic, and the restrained orange-and-black palette stands apart from typical club posters. A is loud and readable, but its neon-on-navy condensed type is the default tech-webinar look."
  - flaw A: "The cliché lime-on-dark-blue tech aesthetic with a template date/time card and pill CTA, and squeezed condensed type."
  - flaw B: "The ASCII '->' arrow looks unfinished, and the scatter plot fills the bottom without adding information."
- **sonnet** picked B (skill): "B is editorial and distinctive, with the date as the hero, a graph-paper texture and a scatter-plot-with-trend-line motif that fits data science. All the information is kept and the hierarchy is clear. A has stopping power, but its neon-on-navy look is the default AI/tech flyer."
  - flaw A: "The INTRO TO / DATA lines collide, scatter dots run behind SCIENCE, and the neon palette is generic."
  - flaw B: "5 PM is small and weak compared with the date, and the title is slightly less dominant than the date."
