# SaaS Editing Skills

Two AI-agent skills for cutting SaaS / tech launch clips that actually hold
attention — the motion grammar and the sound rules, learned from watching
real launch films frame by frame and measuring what works.

## Where they came from

- **13 SaaS launch films** (Supahub, Teamble, LangEase, Atlas, Lovio,
  Google Vids, Flike, Heygrow, Dropbox, Wellio, Clino, SaaSWAVE) watched in
  full, frame by frame, in Dec 2026 — every timing, ease, beat template and
  colour choice in these skills is measured from that watch.
- **A 100-video corpus** analysed the same way (Batch 1, n=100, plus a
  20-video pacing subsample at 0.5s frames and a partial second batch) —
  the aggregates in the evidence sections come from that corpus.
- **A 10-second demo animation** built and measured twice (v1 vs v2) to
  prove the smoothness fixes: exact-static frames 73% → 2%, headline
  velocity peak 2.18 → 0.40 scale/s.

## What's inside

| Skill | What it teaches |
| --- | --- |
| `saas-tech-animation/` | Animate a SaaS / tech launch clip: the two families (slow 3D hero vs fast benefit-per-beat), animation primitives with timing and ease (headline pop, UI slide-in, cursor move + click, button pop, push-in, orbit, camera track, floating pills, chat-bubble pop-in, morph, number animate, waveform pulse, hard cut, dip/blur swap), beat templates for 30s / 56s / 53s / 90s clips, holds and pacing, audio + motion sync, colour and type, and how to build it in HyperFrames. |
| `sfx-use/` | Use sound effects perfectly — few, exact, and on the beat: the SFX map (soft pop, soft whoosh, sparkle, click, riser), timing (peak one frame after the picture), mix hierarchy (voice loudest, music ducked, hits 3–6 dB over the bed, −16 to −14 LUFS, true peak ≤ −1 dBTP), where SFX come from (Openverse, Earshot, your own library), and a per-clip-type chooser. Includes `openverse_sfx.py`, a helper that searches and downloads CC0/CC BY sounds from Openverse. |

## Install

### Claude Code

Copy the two skill folders into your skills directory:

```bash
cp -r saas-tech-animation sfx-use ~/.claude/skills/
```

Claude Code picks skills up from their `SKILL.md` frontmatter
(`name` + `description`).

### Muse and other agents

Copy the two folders into your agent's custom-skills folder (for Muse,
`~/workspace/custom-skills/`). Any agent that reads `SKILL.md` files can
use them the same way.

### Any AI tool

If your tool can read a markdown file, point it at
`saas-tech-animation/SKILL.md` and `sfx-use/SKILL.md` and tell it to
follow them when you animate a SaaS clip or place sound effects.

## Copy the motion, never the source

These skills teach the *motion grammar* of great launch films — the pops,
the cuts, the beats, the mix. They are not a licence to reuse anyone's
footage, voice, brand or watermark. Always use your own product's screens
and assets, your own voiceover, and your own brand. Never copy another
creator's watermark or logo into your clips.

## License

MIT — see [LICENSE](LICENSE).
