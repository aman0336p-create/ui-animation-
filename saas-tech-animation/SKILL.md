---
name: saas-tech-animation
description: Animate a SaaS / tech launch clip in the style of 13 SaaS launch films — slow 3D hero push-ins, headline pop/scale-ins, UI slide-ins, cursor moves, morphs, floating pills, orbit arcs and dashboard camera tracks. Use when you want to learn or use the animation from those 13 videos, to animate a tech / SaaS / Truffle clip, or to make a clip move like Supahub, Teamble, LangEase, Atlas, Lovio, Google Vids, Flike, Heygrow, Dropbox, Wellio or Clino.
---

# SaaS / tech animation — learned from 13 videos

Source: 13 YouTube SaaS launch films watched in full, frame by frame, in the browser, Dec 2026.
All 13 are landscape 16:9 SaaS launch films. No YouTube subtitles.
No word-by-word captions — except Atlas, which uses large phrase
kinetic type. Copy the motion, never the source footage, product,
brand or voice. For a Truffle clip, use only Truffle's approved
footage and its own brand; for any other product, use that product's
own screens and assets.

## The two families — pick one per clip, do not mix them

### Family A — Slow single-shot 3D hero (portfolio, weak retention)
One continuous composition, one slow camera move, no cuts.
Heygrow (41s, slow orbit around a blue 3D room), SaaSWAVE (26s,
slow zoom-out of a desk scene), Dropbox 3D (16s, slow push-in on a
floating phone), Wellio (43s, slow push-in/tilt on a phone + wordmark),
Lovio silent (54s, extremely slow Ken Burns push-in toward a Deploy
button), Clino hero (50s, slow track/pan right across a dashboard
collage, then a white outro).

Use this only for a portfolio reel, a thumbnail moment, or a 3–5s
hero beat inside a faster clip. Never as a whole clip that has to
hold attention: nothing new happens after 0:01, and the browser
watch found the same composition at every sampled timestamp.
If you use it, keep it under 5 seconds and cut to a new beat after it.

### Family B — Fast benefit-per-beat (the default for SaaS clips)
One idea per beat, hard cut every 3–6 seconds, one headline or one
UI screen per beat. Atlas (33s), Google Vids (1:26), Flike (1:14),
Teamble (1:37), Supahub (56s), LangEase (31s), Lovio voiceover (53s).
This is the default for Truffle / tech Reels and Shorts.

## Animation primitives — timing, ease, source

All timings are from the frame watch, reconciled with the
HyperFrames motion defaults. A fast move is 0.3–0.6s. Entrances
land on a long tail; exits are 40–50% shorter than entrances.
The next element starts when the previous is 30–50% done.
A landed headline is dead still — motion moves to the next element,
the camera, or the world behind it. Never keep a title sliding or
scaling after it lands, and never use a slow creeping scale on a title.

| Move | How it looks in the 13 | Timing / ease | Use for |
| --- | --- | --- | --- |
| Headline pop / scale-in | Whole phrase pops in at once, centred, extra-bold rounded geometric sans. Supahub, Teamble, LangEase, Atlas. No word-by-word karaoke, no fade + slide-up for every beat. | 0.2–0.35s, scale ~0.9 → 1.0, `expo.out` / `power4.out`. Vary the entrance per beat: blur 6px → 0 + opacity in 0.13s, or grey → ink, or whole line blur-in 8px → 0 in 0.13–0.2s. Words 60–120ms apart if staggered, never letter-by-letter on a full sentence. | Every beat in Family B. |
| Gradient highlight word | The benefit word in the headline is gradient-filled — purple→pink (Supahub, Teamble), orange→gold (Atlas), blue gradient (LangEase). Rest of the line is white or black. No outline, no drop shadow. | Same pop as the headline; the gradient is the colour, it does not animate separately. | The one word that carries the benefit. Only one highlighted word per line. |
| UI panel slide / scale-in | Gmail/LinkedIn/Salesforce mock-ups slide/scale in, then settle. Flike, Google Vids, Teamble dashboard. | 0.4–0.6s, `power3.out` / `expo.out`, slide 12–20px + scale 0.96 → 1.0 together. Land, then hold still while the UI acts. | Showing a product screen, inbox, dashboard, landing page. |
| Cursor move + click | A blue cursor arrow or a white hand cursor moves to a button, pauses, clicks; the new screen comes in slightly large and settles. Flike, Google Vids, Lovio (both versions). | Move 0.4–0.7s, `power2.inOut`; click is a 0.1s scale dip on the button (0.97) + a soft pop. Cut at the fastest frame of the move, matching direction/speed on both sides. | The one-click demo moment. This is the proof beat — do not fake it with a static screenshot. |
| Button pop | Deploy / Insert / Sign up pill pops in, or scales on click. Lovio silent, Flike, Clino outro. | 0.15–0.25s, `back.out(1.4)`, scale 0.9 → 1.0. | CTA and the action button in a demo. |
| Slow push-in / Ken Burns | Whole scene scales slowly toward the hero object. Dropbox, Wellio, Lovio silent, Heygrow orbit. | 16–54s for a full shot — far too slow for a retention clip. In Family B, use a 3–5s push-in only: scale 1.0 → 1.08–1.15, `power2.inOut`, linear only if constant speed is the point. | Hero beat only, max 5s. |
| Slow orbit / tilt | Camera orbits 3–5°/s around a 3D room, or tilts with parallax between phone, hand and wordmark. Heygrow, Wellio. | Continuous, `power2.inOut`, no shake. Foreground moves slightly faster than background (parallax). | 3D hero beat only. |
| Camera track across a collage | Camera pans right + pushes in across a wide dashboard; new cards keep entering frame. Clino, 0:00–0:50. | ~50s in the source — compress to 6–10s for a clip: one continuous track, `power2.inOut`, cards at different depths for parallax. | Showing breadth — many features at once while the voiceover lists them in order. |
| Floating / bobbing pills | App pills (Slack/Discord/Gmail) float and bob gently; sparkles twinkle; a pink orbit arc draws around an avatar. Supahub. | Bob: ±4–8px, slow, sine-like, staggered per pill. Sparkle: opacity/scale twinkle, 0.3–0.5s each, never all at once. Orbit arc: stroke draws in 0.5–0.8s. | Music-only headline beats. Keep it subtle — floating is decoration, not the motion. |
| Chat bubble pop-in | Pink/purple chat bubbles pop in one at a time over a static desk scene. SaaSWAVE — the only pop-in in that video. | 0.2–0.3s, `back.out(1.4)`, scale 0.85 → 1.0, staggered 0.3–0.5s apart. | Social-proof beat: other people asking for the product. |
| Morph | A flower/star shape morphs on black, then hard-cuts to a generated landing page. Lovio voiceover opening. A container can also widen into the next screen (icon card → prompt box). | Morph: 0.6–1.0s, smooth scale + shape change, `power2.inOut`. Container widen: ~0.2s, `power3.out`, with a horizontal blur 12px → 0. | Opening reveal, or a transition caused by an object on screen. Use 1 morph per clip, max. |
| Number / bar animate | A score counts to its value (10/100 in red), a progress bar fills, revenue numbers sit in dashboard cards. Teamble, Clino. | Count 0.6–1.0s, ease-out; bar fill 0.6–0.9s, `power2.out`. Red for a bad/low number, blue for progress. | The diagnosis / proof beat. The number is the curiosity gap — let it land and hold. |
| Waveform pulse | Pale audio-waveform bars pulse behind a huge headline word. LangEase, "voiceover?" beat. | Bars pulse on the beat, 0.2–0.3s per pulse, subtle scale/opacity only. | Audio-feature beat. Background only — never pulse the headline itself. |
| Hard cut | The default seam in Family B. No fades, no dissolves, no crossfades between worlds. | Instant. Cut on the beat, or at the fastest frame of a move. At most a third of seams are hard cuts in a long HyperFrames film — in these 30–90s SaaS ads, hard cuts are nearly all of them, and that is the style. | Every beat change. |
| Dip / blur swap | Outgoing frame darkens ~40% for 3 frames before a hard cut, or blurs out 8px in 0.13–0.2s while the next blurs in. | 0.13–0.25s. | Use sparingly when a straight hard cut feels accidental — e.g. into the white CTA outro (Clino). |

## Beat structure — templates

### 30s voiceover clip (LangEase model — tightest)
0:00–0:03 hook: one huge headline word + time-boxed promise in the
voiceover ("shown in under 30 seconds"). 0:03–0:24 one feature per
beat, 4–6s each, one huge word + one small UI visual per beat, hard
cut between beats. 0:24–0:31 CTA card: product name + one action,
held at least 2s, dead still. Voiceover loudest, music bed low,
soft pop on each headline.

### 56s music-only clip (Supahub model — best for sound-off)
No voiceover. One huge gradient headline per beat, 5–8s each, one
hero visual per beat (avatar, dashboard, app pills). Sung pop track
loudest, cuts on the beat. Floating pills / sparkles as decoration
only. End on a forward-looking headline + product visual, then a
CTA card. Must be fully readable with the sound off.

### 53s proof-first clip (Lovio voiceover model)
0:00–0:05 question hook + morph/reveal on a dark ground.
0:05–0:40 two concrete built examples, one per beat, cursor clicking
through each — proof, not a claim. 0:40–0:53 direct question CTA
("what will you create today?"), held 2s+. Voiceover calm and
confident, music swelling under the middle beats.

### 90s story clip (Teamble model)
Mini-drama: named person fails → low score in red (hold it, let the
curiosity gap land) → action plan / progress bar animates →
resolution headline ("AI") held as a deliberate pause. Music-only
or voiceover, never both fighting. One held pause per clip, max.

## Holds, pacing, rhythm

- A line the viewer must read holds ~0.5s + 0.3s per word; the
  film's last line holds at least 2s; a 1–2 word chapter line may
  hold 0.4s. Then exit with a blur-out + fade of 0.13–0.25s, word
  by word, or with the scene's move.
- Shots average 1.8–3s with motion inside them in Family B; a demo
  holds one framing for 7–10s only while the UI itself acts
  (cursor, typing, a bar filling). Hold 0.3–0.75s before a payoff,
  which plays at normal speed.
- Contrast speeds: fast headline pops against a slow camera move
  behind them, or a held "AI" / score beat against fast cuts
  around it. Everything at one speed reads generated.
- Cut on the beat. Beat grid: frames per beat = fps × 60 / BPM;
  compute each beat from its index and round it, never add a
  rounded beat repeatedly.

## Audio + motion sync

- Two modes, pick one: (1) voiceover loudest, music bed low,
  soft pop/whoosh on transitions and clicks (Flike, LangEase,
  Lovio, Google Vids, Wellio, Clino); (2) music-only, sung pop
  loudest, no voiceover, soft pop/sparkle SFX under icon moves
  (Teamble, Supahub, Lovio silent, Dropbox). Never let music
  fight the voice.
- A pop lands exactly on the headline pop / button click / card
  arrival. No added cartoon SFX (no whooshes, boings, air horns)
  — the 13 use only soft UI pops and sparkles.

## Colour + type (from the same watch — animation only works on this base)

- Headline: extra-bold rounded geometric sans, extra-large,
  centred, 4–9% of frame height for a title, hero words filling
  60–90% of the width. One highlighted word per line, gradient
  fill (purple→pink, orange→gold, blue). No outline, no shadow.
- Palettes seen: pale lavender/white + purple-pink gradient
  (Zelios); deep corporate blue + white (LangEase); near-black
  navy + vivid green (Lovio); warm cream/peach + orange-gold
  (Atlas); Google pastel blue/white + primary accents; mint/teal
  (Wellio); rich purple/indigo-to-blue (Clino). High-key and clean,
  saturation only in the gradient text and app icons.
- Content inside the 90% action-safe box, key text inside 80%
  title-safe. For vertical 9:16 (Truffle / Reels / Shorts), these
  16:9 layouts must be re-stacked — headline on top, hero visual
  below — not just centre-cropped, or the headline and the phone
  will collide.

## How to build it in HyperFrames

Read the `hyperframes` skill first — it holds the render contract.
This skill only adds the motion choices from the 13.

- One scene per sub-composition, one beat per scene in Family B.
  Timed elements are written in the HTML with `class="clip"`,
  `data-start` and `data-duration`; land the end state just before
  the end. Animate a child of the clip, never the clip's own
  `display` / `visibility` / `autoAlpha`.
- GSAP timelines, registered as
  `window.__timelines["<data-composition-id>"] = tl`. No
  `Date.now()`, unseeded `Math.random()`, timers or `repeat: -1` —
  everything visible is a function of timeline time.
- Never tween `transform` with CSS on an element GSAP transforms;
  animate transforms, not `left` / `top` / `width` / `height`.
  Punch-in / zoom / pan / Ken Burns: tween `scale` and `x` / `y`
  on a wrapper inside the clip, never on the timed media element.
- Eases by role: arrival `expo.out` / `power4.out`; camera move
  or colour flood `power2.inOut`; zoom-through or exit `power3.in`.
  Springs by damping ratio: 1.0 never bounces, 0.7–0.85 premium,
  0.4–0.6 playful, under 0.3 cartoon. Position/size may bounce;
  opacity and colour never do. `back.out(1.4)` is the nearest
  built-in for a button/bubble pop.
- Before hand-writing a named effect, transition or camera move,
  search the HyperFrames registry (`hyperframes catalog --tag
  transition`, `--tag camera`, `--tag motion-primitive`).
- Check with `hyperframes check --json` after the last edit, and
  snapshot the changed beats before replying. For one move,
  `hyperframes keyframes --json [--selector '#id']` lists its
  keyframes and motion path.

## What NOT to animate

- Do not use breathing, floating or pulsing loops as a substitute
  for motion on titles and UI; do not let titles keep sliding or
  scaling after they land; no slow creeping scale on a title late
  in a scene; no bounce on UI; no click rings; do not enter every
  scene the same way; do not fade + slide up every element.
- Do not copy the slow single-shot hero as a whole clip (see
  Family A). Do not copy the abrupt no-CTA endings — always end
  on a readable CTA card, held at least 2s.
- Do not add a watermark or a logo that is not the product's own.
  The 13 carry small studio watermarks ("zelios", "WHAT A STORY",
  Pixelblue "P", Blender logo) — those are the makers' marks, not
  part of the style. Never copy them into your clips.
- Do not animate a headline word-by-word like karaoke. The 13
  never do it — phrases pop in whole. The only kinetic-type
  exception is Atlas, phrase-by-phrase with a gradient highlight.

## When to use this skill

- You want to animate a tech / SaaS clip like the 13, or learn the
  animation style.
- A clip needs motion design, not just captions: headline pops,
  UI slide-ins, cursor demos, morphs, camera tracks, floating pills.
- For GTA streamer-reaction clips, use `skyftbl-style`,
  `lauren-hamden-style` or `gattouz_hook_clips` instead — different
  grammar (50/50 split, punch-zooms, hard jump cuts, voice-first).
- For a frame-by-frame rebuild of one specific video, use
  `reverse-any-video`. For music / SFX / voiceover / avatar,
  use `media-use`.

## Available connectors

- Use `muse.connector_search` to find other connectors and
  `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP
  server and set it up with Custom Connectors and MCPs, or build a
  custom connector.

## Batch 1 evidence (n=100 selected, n=63 analysed, 2026-12-03)

Source: analysis of 100 selected SaaS videos (63 analysed in the first pass), Dec 2026. Analysed 63
via frames every 2s + Whisper transcripts + first/mid/last-frame contact
sheets. 37/100 not analysed — YouTube bot-check stopped downloads at
video 72/100. Do not treat n=63 as n=100.

- **Benefit-per-beat dominates: 48/63 (76%).** Slow-3D-hero is 4/63 (6%),
  all four are seed videos — no new slow-3D-hero found in the 50 non-seed
  videos. 2D explainer 6/63. Live-action + screen demo 1, live-action
  cinematic 1, app promo 1, brand animation 1, showreel 1.
- **Headline on screen in the first frame: 47/63 (75%)** — headline alone
  13, headline + UI 16, other headline variants 18. Word-by-word kinetic
  type in only 3/63 (Numtera, iBanFirst typing, Elyxir search bar); no
  TikTok-style word-by-word burned captions in any of the 63.
- **Hook types:** problem 19/63, giant-brand+benefit 13, benefit 8,
  curiosity 5, question 3, shocking-number 3, scene-first (no words) 4,
  statement 2, time-box 1, social-proof 1, failure 1.
- **Story arc:** problem → product → proof → CTA/tagline 29/63;
  problem → product → logo (no proof) 12; brand/benefit → proof → logo 9;
  teaser/question → product → CTA 6; single hero, no arc 3.
- **Ending:** logo end card 19/63, logo + CTA 12, logo + tagline 7,
  abrupt black 4. Only 10/63 have an explicit demo/trial/sign-up CTA;
  8/63 have no CTA at all.
- **Audio:** voiceover 40/63 (64%, median 148 words), music-only 22/63
  (35%), voiceover-sparse 1. No silent videos (audio RMS 0.05–0.28).
- **Duration:** median 59s (range 19–98s). Views median 54,095.
- **Top 7 by views** (Monday 34.1M, Google Vids 1.6M, Infinity 528k,
  LangEase launch ad 460k, Supahub 450k, NeuraFlow 430k, UpSend 383k):
  median 33s (shorter than the 59s median), music-led 5/7, brand-first
  3/7. Confounded by brand size (Google, Monday) and one agency
  (Zelios, 4/7) — do not conclude "music beats voiceover" from n=7.
- **Colour:** light/white backgrounds most common (55/63 palettes mention
  white); blue 37, purple 22, black 24, green 18, gradient 14. High
  contrast always (white on dark, black on white) except one failure:
  BIASafe puts tiny faint gradient text on black — unreadable.
- **Primitives confirmed in the samples:** hard cuts (universal in
  benefit-per-beat), headline pop/scale, UI slide-in (16/63 headline+UI),
  cursor move+click on real UI elements (6/63), floating icons/cards
  (8/63), orbit/rotate (5/63), number/bar animate (4/63), typing effect
  (4/63), chat-bubble pop-in (3/63), blur/dip transition 1/63, morph 1/63.
- **Limits of this batch:** pacing is a frame-diff proxy only (median
  2.0 cuts/min, undercounts true cuts ~3–5× vs the seed-13 browser watch
  of 4–12/min). Timing/ease not measurable from 2s-spaced frames.
  Text claims rest on a 3-frame sample per video, no OCR.

## Batch 1 complete + pacing subsample (n=100, 2026-12-03)

Source: the completed Batch 1 analysis (100/100 videos analysed) plus a pacing subsample. Batch 1 is 100/100 analysed: the 37
retried videos all downloaded (34/34, 0 failures, bot-check cleared)
and the 3 seeds kept their browser-watch analysis.

- **Family (normalised, n=100):** benefit-per-beat 69, 2D explainer
  10, slow-3D-hero 8, live-action 4, brand animation 4, how-to/demo
  2, showreel/demo-reel 2, app promo 1.
- **Slow-3D-hero correction:** Batch 1 said "no new slow-hero in 50
  non-seed videos" — that no longer holds. 2 of the retried 34 are
  slow-hero: Echo (`wyqMn-wNgqQ`, a genuine 3D desk scene) and the
  Arsacre SaaSWAVE course ad (`aNBMPmgGzSA`). Still rare (8/100) and
  6 of the 8 are seeds or seed-channel ads.
- **Audio:** voiceover 62, music-only 38. Voiceover median 138.5
  words. No silent videos.
- **Hook (n=100):** problem 29, giant-brand 19, benefit 16,
  curiosity 9, question 8, shocking-number 6, statement 5,
  scene/other 5, failure 1, time-box 1, social-proof 1.
- **Text:** headline-led text style 76/100, UI-only 25/100 (one
  video, Didero, is both: "UI-only → headline"). Kinetic headline
  style 5/100. No TikTok-style word-by-word burned captions.
- **Colour:** white 88, blue 55, black 46, green 35, dark 32,
  purple 28, gradient 22. Brightness: light 39, mid 38, dark 23.
- **CTA — the retried 34 are much weaker:** 16/34 have no CTA at
  all, pushing the full-100 no-CTA rate to 26/100 (was 8/63).
  Explicit action CTA 30/100, URL only 14, logo only 13, tagline
  only 7. Endings: logo end card 31, logo + CTA 28, logo + tagline
  10, abrupt black 9, logo + URL 6.
- **Legibility failures now 4/100:** BIASafe (tiny faint gradient
  text), Moonlake logo reveal (near-black), Visually (ends on
  near-black, logo barely visible), Arcadia (ends on black).
- **New styles in the 34:** talking head + giant kinetic type
  (Visually), serif headlines (Revaly, healthcare demo), terminal
  type (Coldtea ">_ Agents made"), letter-spaced type reveal
  (Arcadia "KEY IS…"), type specimen as the film (Moonlake "FK
  Grotesk SemiMono"), multi-cursor chaos → calm sky (Didero).
- **Non-product films in the 100 (flagged, exclude from
  product-film claims):** Burnwe showreel, Motion Swell demo reel,
  LangEase how-to, Praxis how-to, Arcadia prestige pitch, Moonlake
  type specimen — 6/100.
- **Top 10 by views (n=100):** music-only 7/10, median duration
  48s, explicit CTA only 2/10. Still confounded by brand size
  (Monday 34.1M, Google, Microsoft) and Zelios (4/10) — do not
  conclude "music beats voiceover".
- **Whisper hallucination warning:** Praxis (`wNnwZqOtMo0`)
  transcribed as a repeated loop ("I'm going to show you how to do
  it" ×N) — its VO word count is unreliable; flagged in the corpus.

### Pacing — true cuts/min (n=20 subsample, 0.5s frames)

- Hard cuts/min: **median 3.7, mean 4.1, range 1.2–7.1**.
  Benefit-per-beat subset (n=13): median 3.8, range 1.8–6.8.
- The Batch 1 2s proxy (median 2.0, same-20 median 1.5)
  undercounts hard cuts by **~2.5×** — Batch 1's "3–5×" guess was
  an overestimate.
- Browser-watch BEAT rates (Flike ~12, LangEase ~12, Supahub ~8,
  Teamble ~8/min) are ~2× the hard-cut rates (3.2, 5.9, 5.3, 4.9).
  Beats (headline/UI swaps on a static background) are not hard
  cuts. Real pacing: ~4 hard cuts/min and ~8 beats/min in fast
  benefit-per-beat films.
- Slow-hero false positives: the frame-diff detector fires on
  continuous camera orbit/zoom (Heygrow 7.1, Lovio silent 3.3) —
  true hard cuts in slow-hero are ~0. Do not cite those as cut
  rates.
- Headline-pop timing could NOT be measured: most headlines are
  ALREADY on screen at frame 0 (3/20 show no frame change at all in
  the first 5s; 7/20 first change at 0.0–0.5s). The seed-13 pop
  timings (0.2–0.35s expo.out) stand as the only pop-timing
  evidence, for the minority of videos where a headline pops in.

## Batch 2 partial (videos 101–114 of 200, n=14, 2026-12-03)

Source: analysis of videos 101–114 of a 200-video corpus. The pipeline stopped at video 15 on an HTTP 403 —
only 14 of the next 100 were analysed. Read this as a partial, not
as Batch 2.

- **Selection failure — do not repeat it:** 7/14 were off-topic
  launch films for other things (Mercedes car, OnePlus phone,
  FujiXerox printer, NASA Artemis space trailer, Sony FX5 camera,
  Apple Christmas spec ad, After Effects template ad). The
  search queries "software launch film" / "app promo motion design"
  matched "launch film / trailer" literally, and views-desc sorting
  put the biggest off-topic films first. Fix applied for the
  remaining 86 (a tightened selection script): expanded bad list (automotive,
  phone, camera, space, printer, hardware, christmas, template,
  trailer, "launch film") + title must contain a SaaS/app/software
  keyword. Only 5/14 were in scope.
- **The 5 in scope:** Base44 Super Bowl ad (1.02B views — a real
  SaaS launch ad but a 30× outlier; use medians, never means),
  Hevofood app promo ("Are you hungry?" question hook → store
  badges), Descript Underlord (talking head + screen demo, problem
  hook, tagline end, no CTA), GoBuddy app promo (purple phones,
  download CTA), Renderforest promo maker (question hook, 3D
  phones, "Start Creating" CTA).
- **The 14 in numbers:** audio voiceover 7 / music-only 7; hook
  scene 6 (driven by the off-topic cinematic films — do not compare
  with Batch 1's problem-led hooks); no CTA 6/14; store-badge end
  cards 3/14 (new ending type). No benefit-per-beat, no slow-3D-
  hero in the 14 — an artefact of the off-topic set, not a trend.
- **Non-SaaS, kept but flagged:** Whyte Creations agency
  portfolio/showreel; Fresco food-brand kinetic-text promo.
- **Block:** HTTP 403 on video 15 (`vQNHxlYEkXI`, Seeklab AI)
  after 14 clean downloads. Unknown whether video-specific or
  account-wide — Batch 3 retries it first after a pause.

## Smoothness fixes (v2 Flowdesk demo, 2026-12-04)

Source: a 10-second demo animation (v1 vs v2, same 10s / 1920x1080 / 30fps /
3 beats / same copy), measured with motion-activity time graphs.

- **The v1 problem, measured:** motion above threshold only ~7%
  of the 10s; 219/300 frames deduped (73% exactly static);
  headline pop velocity peaked at 2.18 scale/s and crashed to
  zero in ~0.1s (0.3s expo.out, scale 0.9 → 1.0). Causes: moves
  too short and separate, no secondary motion, straight-line
  cursor, no motion blur / easing tails.
- **What v2 changed (all fixable-by-me items):**
  - Headline pop 0.3s expo.out → **0.6s power3.out, scale
    0.92 → 1.0, blur 6px → 0**, gradient word staggered 0.15s
    after the rest; slow upward drift (−8px over 2.4s) after it
    lands. Velocity peak **2.18 → 0.40 scale/s**, gentle decay,
    no crash.
  - Card slide 0.5s → **0.7s power3.out**, rows stagger in
    0.15s apart while the card is still sliding.
  - **Camera drift per beat:** each scene's wrapper scales
    1.0 → 1.02–1.03 over its beat (power1.inOut) — the frame is
    never fully still.
  - **Floating pills** (Slack / Gmail / Zoom) bob on a slow
    manual cycle, staggered, outside the camera wrapper
    (parallax). No `repeat: -1` — chained tweens only.
  - **Curved cursor:** two legs (x leads, y lags — dips low,
    then rises to the button), 4.6 → 5.35s, 0.15s pause,
    click still at 5.5s.
  - **Varied entrances:** headline = blur-in + pop; card =
    slide + scale; CTA = pill pop back.out(1.4) with blur
    clearing; CTA headline slides in and the sub fades in.
  - **Fuller SFX:** whoosh = Woosh (Strong) 2.33s trimmed to
    0.42s around its peak (RMS 0.419 vs v1's 0.31s file);
    riser = Riser Faster 1.101s, peak amp 0.990 (v1 riser:
    0.867s, peak amp 0.504). Same 4 slots/timings; peaks still
    land one frame after their picture.
- **Measured before/after:**
  - Exact-duplicate frames: **219/300 (73%) → 7/300 (2%)**.
  - Time above motion threshold: **7% → 14%** (drift is slow,
    so most of it sits below the 1.0 threshold — the dedup
    count is the truer measure that the frame is no longer
    static; mean frame-diff 2.50 → 2.84).
  - Headline velocity peak: **2.18 → 0.40 scale/s**.
  - Audio (v2, measured in the rendered mix): onsets 0.045
    (pop), 5.535 (click), 7.025 (whoosh, peak 7.034 — one
    frame after the 7.0s cut), riser body 8.32–9.11.
    Integrated loudness **−14.5 LUFS — inside the −16 to −14
    target** (v1 was −20.6); true peak **−1.3 dBTP**, no
    clipping. The fuller whoosh + riser fixed v1's loudness
    miss as a side effect.
- **Rule going forward:** run the time-graph check
after every render — if exact-static
  frames are above ~10% or headline velocity peaks above
  ~1.0 scale/s, the motion is still stiff; fix the timeline
  and re-render instead of delivering it.
