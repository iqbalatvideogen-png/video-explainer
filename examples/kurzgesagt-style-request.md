# Worked example: a vague request with a named look

## User request

> I want to start a science channel. First video: something about how the immune system remembers things.
> Kurzgesagt-style would be cool. Can you run the whole thing?

## Director reply 1 (batched interview)

Got it: science channel, immune memory, Kurzgesagt-style flat science look. Before I set up the project,
a few quick answers (reply "you decide" to any):

1. Audience: curious beginners (16+), or students revising biology?
2. Format: one long 16:9 video (how many minutes?), a 9:16 Short, or both?
3. Voice: (a) you record it yourself, or (b) ElevenLabs v3/v4 expressive narration with line-by-line direction?
4. Deadline, and any budget for paid tools?
5. Do you already have a channel name, colours or a script?

## User answer

> Beginners. 8 min long video plus a Short. ElevenLabs. Two weeks, ~$20. Nothing yet.

## Director actions

```
python3 scripts/studio.py init immune-memory --root ~/videos --title "How your body remembers a germ" \
  --style kurzgesagt-style --aspects both --voice "ElevenLabs v3 expressive"
python3 scripts/studio.py check
```

Toolbox result (hypothetical): 9 installed, `medical-3d-animation-style` and `sound-design-mix` missing.

## Route card shown to the user (Gate 0)

```
Niche playbook → ultimate-explainer-playbook (science)      [channel-niche-strategy first: new channel]
Style skill(s) → kurzgesagt-style (primary), kinetic-typography-style (Short hook)
Engine(s)      → deterministic-canvas-engine → video-assembly-render
Voice route    → voiceover-direction, ElevenLabs v3, sample-first
Missing        → sound-design-mix (I'll mix with FFmpeg loudnorm fallback; install it for full SFX spotting)
```

> Approve this route? (Stage 0 channel strategy comes first because this is a new channel.)

## Lifecycle plan the director writes into brief.md

| Stage | What happens for this project | Gate artefact |
|---|---|---|
| 0 | 3 pillars proposed (body systems, scale of life, everyday science myths), 2 long + 2 Shorts/month | `channel/strategy.md` |
| 1 | Topic is given; scorecard still compares 3 angles (memory cells, vaccines as rehearsal, why some immunity fades) | `research/topic-scorecard.md` |
| 2 | Research questions: what is a memory B/T cell, how long does memory last, what is known vs debated | plan, then `research/ledger.md` |
| 3 | Arc: ladder of abstraction (one cut finger → cells → molecules → back to you) | `story/outline.md` |
| 4 | 8 min ≈ 1,200 words, 10 beats | `script/script.md` |
| 5 | 25 s sample of the hook in ElevenLabs v3 | `voice/sample.mp3` |
| 6–8 | Shot list, flat-science theme "Night lab", 15 s sample of beat B02 | `review/sample-16x9.mp4` |
| 9–12 | Production, mix, QA, titles/thumbnail | `out/immune-memory-16x9.mp4`, `-9x16.mp4` |

No facts are written in the plan itself; every biology claim waits for the ledger.
