---
name: sfx-use
description: Use sound effects perfectly — few, exact, and on the beat — in SaaS/tech clips and in GTA streamer clips. Learned from 13 SaaS launch films, from Skyftbl / Lauren / Gattouz (no added SFX), and from the HyperFrames sound and mixing rules. Use when you want to learn how to use SFX perfectly, what SFX to add, or to sound-design a clip.
---

# SFX — use them perfectly

## Honest starting point

Perfect SFX is not "more SFX". In the 13 SaaS launch films studied,
the perfect use was almost no SFX at all — and that is the lesson.

- 5 of the 13 have no discernible SFX at all: Dropbox 3D, Wellio,
  Lovio silent, Clino, SaaSWAVE (music-led). Voiceover + music bed
  carries them.
- The other 8 use only soft UI sounds: a soft pop on a headline /
  badge / number landing, a soft whoosh on a transition or a large
  card moving, a soft sparkle under floating icons. Flike, Teamble,
  Supahub, LangEase, Google Vids, Atlas, Lovio voiceover, Heygrow.
- No cartoon SFX anywhere in the 13. No whooshes, boings, air horns,
  dings, chimes, or synth tones. No SFX stings.
- In GTA clips the rule is stricter: Skyftbl, Lauren Hamden and
  Gattouz hook clips use NO added SFX at all — only original voice
  + game audio. Adding SFX there would break the style and, for
  the Vice City Clip Challenge, is unnecessary (the brief mentions
  no music or SFX at all).

So "perfect" means: every effect has a cause on screen, it lands
exactly on the visual beat, it is quieter than the voice, and the
viewer never notices the SFX — only the action feeling real.
If a viewer can name the SFX, there are too many of them.

## The SFX map — what sound, on what picture, in which videos

| Sound | Only on | Heard in | How it sounds |
| --- | --- | --- | --- |
| Soft pop | A headline, badge, chip, pill or number landing | Flike (buttons), Teamble (cards), Supahub (pills), LangEase (headline), Atlas (kinetic type) | Short, soft, high, 0.05–0.15s. Not a click, not a ding. |
| Soft whoosh | A scene cut, or a large card moving fast | Flike (transitions), Teamble (card changes), Google Vids | Airy, low, 0.2–0.4s, fades out. Never on every cut. |
| Soft sparkle / twinkle | Floating icons, sparkles, an orbit arc drawing | Supahub only | Very quiet, high shimmer, under the music. |
| Click | A real cursor click on screen | Flike, Google Vids, Lovio (cursor clicking a button / product card) | Short mechanical click, exactly on the click frame. |
| Soft key tick | Text arriving letter by letter or line by line | None of the 13 do letter-by-letter text, so no tick is heard in them. Use only if you actually do that text style. | Quiet tick per letter, never louder than the voice. |
| Riser into impact | The payoff or the mark, once in the film | Lovio voiceover (music swelling under the middle beats) — music, not a separate SFX riser. | One per clip, max. Build 0.8–1.5s, impact on the payoff frame. |
| Room tone / ambience | The room's breath under dialogue | Seedance pattern: low room tone under a product ad. Not heard as a separate effect in the 13 — it is the silence between sounds. | Barely audible, constant, no loop clicks. |
| Silence | A dramatic beat, or to avoid confusing lip-sync | Seedance rule: silence is valid when it sharpens drama. | No music, no SFX, for 0.5–1s before a payoff. |

Do NOT use: cartoon boings, air horns, laser zaps, record scratches
as a joke, cash-register dings, synth chimes, or a whoosh on every
cut. The same whoosh on every cut is the most common tell that a
clip was templated.

## Timing — the perfect part

- Place a clip so its peak lands one frame after its picture.
  Light arrives before sound; a sound early feels wrong sooner
  than one late. Check with `hyperframes audio <file> --json` —
  it reports where the file actually peaks, and most files peak
  after their start. Shift the clip so the peak, not the file
  start, lands on the visual hit.
- A pop lands exactly on the headline pop / button click / card
  arrival. A click lands exactly on the cursor click. A whoosh
  starts just before the cut and peaks on the cut.
- Cut on the beat for music-only clips. Land the payoff and the
  mark on a strong beat (`hyperframes beats`), but cuts follow
  the motion, not the drums.
- Narrated clips: the voice is the clock. Time each beat's start
  to its anchor word; text lands on the word that says it.
- Rotate 2–3 takes of a repeated sound. Never use the identical
  pop file 10 times in one clip — the ear catches the repetition
  before the eye does.
- One riser per clip. One impact per clip. Everything else is
  pops and clicks.

## Levels — the mix hierarchy (loudest first)

1. Voice / dialogue — loudest, always. Nothing competes with it.
2. Game / original audio — under the voice in GTA clips, the
   only other layer. No added SFX on top of it.
3. SFX hits — each hit sits 3–6 dB over the music bed, never over
   the voice. A hit that is louder than the voice reads as a mistake.
4. Music bed — under a voice, around 0.14 volume in HyperFrames
   (duck to about 0.3–0.4 while anyone speaks, back up after).
   A bed with most of its energy under 150 Hz plays as nothing
   on a phone speaker — check on a phone, not just headphones.
5. Room tone / ambience — barely audible, constant.

Master: keep each file's true peak at −1 dBTP or lower, and the
mix around −16 to −14 LUFS for social. Use
`hyperframes normalize-audio` to match levels. Check the rendered
file with `hyperframes audio <video> --json`: sound present, hits
where the picture hits, loudness in range. Say in the delivery
note that it was measured, not heard.

In HyperFrames, put every effect on one lane / one audio group:
`data-audio-group="sfx"`, one group per role — `voiceover`,
`music`, `sfx`. Duck the music with a `volume` lane (full level
before the voice, down while anyone speaks, back up after), and
carve the bed with `audio/scripts/carve.mjs` — it dips only the
bands the voice uses. Never put a carve on a voice track.
Fades: `data-fade-in` / `data-fade-out` in seconds on the
`<audio>` element; a crossfade is two clips on different tracks
that overlap, each with a fade. Never tween `volume` with GSAP
on a track that has a volume lane or a `data-volume`.

## Sound layers — write them before you place them

Use the Seedance compact layer pattern for every beat, and include
only the layers that matter. Silence is a valid layer.

`Dialogue: ... Sound: ... SFX: ... Music: ... Silence: ...`

Example, Flike-style Gmail beat:
`Dialogue: voiceover says the one-click line. Sound: low room tone.
SFX: soft click on the cursor click, soft pop as the reply card lands.
Music: optimistic bed, ducked under the voice. Silence: none.`

Example, Supahub-style music-only beat:
`Dialogue: none. Sound: none. SFX: soft pop as the headline lands,
soft sparkle as the app pills float in. Music: sung pop, loudest.
Silence: none.`

Example, Gattouz GTA clip:
`Dialogue: Gattouz voice + game audio only. Sound: game audio.
SFX: none. Music: none. Silence: none.`
Do not add SFX here — the style is voice-first, and the challenge
brief does not ask for it.

If dialogue desyncs or the wrong speaker talks, remove competing
SFX first, shorten the line, lock the camera, and split speakers
into separate turns. If audio is ignored by a generator, remove
extra music/SFX instructions and make the reference role explicit.

## Where SFX come from

- **Openverse** — a public SFX search API:
  `https://api.openverse.org/v1/` — no key needed for
  anonymous use (lower rate limit). Helper:
  `sfx-use/openverse_sfx.py` (in this repo) — `search`,
  `download`, `fetch-slot` for pop / whoosh / click / sparkle /
  riser, CC0/CC BY only, saves attribution + license as
  `<file>.json` next to every download. Tested 2026-12-03: pop 240
  results, whoosh 14 CC0, click CC0 19ms. Note: Openverse whooshes
  are often 5–7s long — trim to 0.2–0.4s before use. Always credit
  CC BY files; CC0 needs no credit. Never use NC/ND files for
  client work without the client's explicit approval.
- **Earshot** — https://github.com/Leonxlnx/earshot
  (`earshot` 1.0.0, Python 3.12, CPU-only).
  It renders SFX in code from plain words — no audio model, no
  network when making sounds, 922 designs / 384 families, MIT.
  It also *listens*: `describe` / `match` / `rank` / `timeline`
  describe a sound file in words and numbers — that is the
  "identify the sound" part, and it is how Batch 2's SFX listening
  pass can be done. Listening needs the `listen` extra (torch +
  transformers + librosa, ~1.1 GB models) — check `earshot doctor`
  before relying on it.
  Commands: `earshot make "a soft pop"
  -o pop.wav`, `... make "a soft whoosh"`, `... make "a mouse
  click"`, `... make "a soft sparkle"`, `... make "a soft riser"`.
  Tested, all clean, saved in a local
  `sfx-library/earshot/` folder: pop 0.27s peak 0.03s −16 LUFS,
  whoosh 0.39s peak 0.24s −14 LUFS, click 0.19s peak 0.01s −20 LUFS
  (quiet — raise ~4 dB), sparkle 0.45s peak 0.34s −14 LUFS,
  riser 2.47s peak 2.45s −14 LUFS. Every sound it makes is yours
  to use. Rotate takes: `make` offers `also:` alternatives — take
  2–3 different designs for a repeated sound, never the same file.
- **Rule for choosing between them:** Openverse first for a real
  recorded sound; Earshot second when Openverse has no short exact
  match, or when 2–3 different takes of the same pop/click are
  needed. Earshot `describe` first when an unknown file needs
  identifying — describe it before placing it, never guess.
- **Your own SFX library — put your own files first if you have one.**
  The slot candidates below are examples from one such library, checked
  by name + measured duration only — check by ear before placing.
  Best measured candidates: pop — Botanica Button "Granular, Button,
  Select (20)" 0.067s / (21) 0.100s; whoosh — Wooshes "Sound Effect 1"
  0.312s (Botanica whooshes are mostly 0.5–9s, trim them); click —
  `UI Sounds/ui sfx/click_digital_1.wav` 0.136s, Epta "Wood UI -
  Short Click" 0.208s; sparkle — Botanica sparkles are all 2.3–8s
  beds, trim or use Earshot sparkle 0.45s; riser — Transform
  "Risers" 0.867s, "Riser (4)" 0.968s, "Riser Faster" 1.101s.
  No file is literally named pop/blip/bubble. Use your own library
  first, then Openverse, then Earshot.
- HyperFrames / HeyGen catalog: `hyperframes media-use resolve
  --type sfx --intent "<what you need>" --project <dir>`.
  SFX also come from Openverse with no account (credit CC BY),
  and from the bundled set. Run `hyperframes auth status` first
  when a HeyGen model or catalog is needed; sign-in is free.
- The media-use audio engine: `audio/scripts/audio.mjs` with an
  `audio_request.json` — lines can carry `sfx: [names]`, and it
  writes `audio_meta.json` plus assets under
  `.media/audio/{voice,bgm,sfx}`. Use `--only tts,bgm,sfx` for a
  subset. See `media-use` skill, `references/audio.md`.
- Local mix with ffmpeg (8.1.2 on this VM): place an SFX with
  `adelay`, set its level with `volume`, duck music under voice
  with `sidechaincompress` or volume automation, fade with
  `afade`, and check loudness with `loudnorm`. Keep the original
  voice/game audio untouched — mix the SFX in as a separate
  track, never bake it into the only copy of the voice.

## SFX per clip type — quick chooser

- SaaS/tech launch, voiceover-led (Flike, LangEase, Lovio, Google
  Vids): soft pop on each headline, soft click on each real cursor
  click, one soft whoosh on a big scene change, music bed ducked
  under the voice. No sparkles unless icons float.
- SaaS/tech, music-only (Teamble, Supahub): soft pop on each
  headline/card, soft sparkle under floating icons, sung pop
  loudest, cuts on the beat. No voiceover, no clicks unless a
  cursor actually clicks.
- Slow 3D hero (Heygrow, Dropbox, Wellio, Lovio silent): music
  only, no SFX — or one soft pop at the very first frame if a
  card lands. Anything more breaks the calm.
- GTA streamer-reaction (Skyftbl, Lauren, Gattouz hook): NO added
  SFX, NO added music. Original voice + game audio only.
  Profanity is censored in captions and muted in audio at the
  exact times in Gattouz clips — that mute is an edit, not an SFX.
- Truffle clip: keep original film audio only, per the campaign
  brief. Add on-screen text, not SFX. If a future Truffle clip is
  a HyperFrames build (not a cut from the film), use the SaaS
  voiceover-led map above.

## Checklist before delivery

- [ ] Every SFX has a visible cause on screen. Delete any that does not.
- [ ] Every hit peaks one frame after its picture, not before.
- [ ] No sound is louder than the voice. Music is ducked under it.
- [ ] No repeated identical file — 2–3 takes rotated.
- [ ] No cartoon sounds, no synth dings/chimes, no whoosh on every cut.
- [ ] One riser / one impact max, on the payoff only.
- [ ] Mix measured: true peak ≤ −1 dBTP, loudness −16 to −14 LUFS.
- [ ] GTA clip: zero added SFX, zero added music — checked.
- [ ] The clip still works with the sound off (headlines carry it),
      and still works with the sound on (SFX never distracts).

## When to use this skill

- You want to learn how to use SFX perfectly, what SFX to add,
  or to sound-design a clip.
- Before adding any SFX to a SaaS/tech clip: check the map above
  first, then place only the sounds the beat actually causes.
- For dialogue / lip-sync / music / ambience / beat-sync generation,
  use `seedance-audio` alongside this skill — this skill is the
  placement and mixing rule, seedance is the generation prompt rule.
- For getting or making the actual SFX/music/voice files, use
  `media-use`. For animating the picture the SFX lands on, use
  `saas-tech-animation`.

## Available connectors

- Use `muse.connector_search` to find other connectors and
  `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP
  server and set it up with Custom Connectors and MCPs, or build a
  custom connector.

## Batch 1 evidence (n=100 selected, n=63 analysed, 2026-12-03)

Source: analysis of 100 selected SaaS videos (63 analysed in the first pass), Dec 2026.

- **SFX was NOT classified in Batch 1.** The agent cannot listen to
  audio and transient detection from waveforms is unreliable, so all
  non-seed rows mark SFX as unknown rather than inventing counts. Do not
  cite Batch 1 for SFX frequencies.
- What Batch 1 did establish about sound:
  - **Audio mode:** voiceover 40/63 (64%), music-only 22/63 (35%),
    voiceover-sparse 1/63 (Google Vids — one spoken line, music-led).
    Music-only splits into pure instrumental 14, sung vocals 3, sung
    jingle + sparse VO 1, spoken outro line only 2, one spoken line 2.
  - **No silent videos:** audio RMS 0.05–0.28 for all 63 (median 0.14).
  - **Top 7 by views are music-led 5/7** (Monday jingle, Google Vids
    music-led, LangEase sung, Supahub sung, NeuraFlow music + spoken
    outro) vs 35% music-only overall — confounded by brand size and one
    agency (Zelios), so this is a hint, not a rule.
  - Whisper small/no-VAD on the 21 zero-word videos: sung lyrics
    partially transcribe (Teamble 41 words of song), spoken outro lines
    surface (NeuraFlow "If you liked the video, don't forget to
    subscribe", BIASafe subscribe line) — a transcript word count alone
    cannot separate music-only from voiceover-sparse.
- **Batch 2 requirement:** a listening pass (human or audio-event model)
  on a stratified sample (top 20 by views + 20 random + 10 outliers),
  logging pop/whoosh/click/sparkle/riser/none with timestamps, before any
  SFX counts are claimed.
- A personal SFX library can be added the same way — put your own
  files first; the slot candidates in "Where SFX come from" are
  examples from one such library.

## Batch 2 partial evidence (videos 101–114, n=14, 2026-12-03)

Source: analysis of videos 101–114 of a 200-video corpus, Dec 2026.

- **SFX still NOT classified.** Same limit as Batch 1: every new
  row marks SFX unknown. Earshot's listening extra was not installed
  at the time of that analysis, so no listening pass was possible.
  Do not cite Batch 2 for SFX frequencies.
- **Block:** the pipeline stopped at video 15 on an HTTP 403
  (`vQNHxlYEkXI`) after 14 clean downloads; 86 videos unattempted.
- **Selection failure (for the animation side, not SFX):** 7/14
  were off-topic launch films (car/phone/printer/space/camera/
  Christmas spec ad/template ad). Fixed for the remaining 86 with
  tightened filters.
