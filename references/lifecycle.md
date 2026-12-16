# Lifecycle contract: stages 0–12

Each stage lists: owner skill, entry criteria, output artefact, the gate question, and the fallback to use
when the owner skill is not installed. Paths are relative to the project folder.

Gate record format (append to `brief.md` under `## Decisions`):
`- 2026-12-14 | stage 4 script | approved | "cut B07, keep the rest"`

---

## Stage 0 — Niche (once per channel)

- Owner: `channel-niche-strategy`, then the niche playbook from the routing table.
- Entry: new channel, or the creator asks "what should my channel be".
- Skip when: `channel/strategy.md` exists or the project is a one-off.
- Output: `channel/strategy.md` (audience, 3–5 pillars, format mix, cadence, visual + voice identity).
- Gate: "Is this the channel you want to build? Change anything in pillars or cadence?"
- Fallback: write one paragraph each on audience, pillars, format, cadence, look, voice; pick one niche
  playbook from the routing table.

## Stage 1 — Topic

- Owner: `topic-discovery`.
- Entry: no topic, or a vague one ("something about AI").
- Output: `research/topic-scorecard.md` with 5–10 scored candidates.
- **Gate (topic):** "Which one? Reply with the number, or ask me to dig into two finalists."
- Fallback: list 6 candidates; score each 1–5 on demand, saturation (inverted), originality, research
  availability, visual potential, feasibility; recommend top 2 with a one-line angle each.

## Stage 2 — Research

- Owner: `deep-topic-research`.
- Entry: approved topic.
- Step A output: research plan (5–8 key questions, source types to hunt, competitor videos to analyse).
- **Gate (research direction):** "These are the questions the video must answer. Add or drop any?"
- Step B output: `research/ledger.md` (every claim with source URL, date, quote, confidence, status) and
  `research/sources.md` (annotated bibliography, including analysed YouTube videos).
- Fallback: use web search and fetch; one row per claim; primary sources first; never write a claim
  without a URL you actually opened.

## Stage 3 — Synthesis (verification + outline)

- Owners: `source-verification`, then `story-architecture`.
- Entry: ledger has at least 15 claims for a 10-minute video (8 for a Short).
- Outputs: `review/verification.md` (verdict per load-bearing claim), `story/outline.md` (central question,
  core message, arc, beats `[B01]...`, misconceptions, visual opportunity per beat).
- **Gate (outline):** "Here is the story in 10 beats. Does this order and angle work?"
- Fallback: mark each claim verified only with 2 independent sources or 1 primary source; build the outline
  as hook → question → 3–5 rising beats → turn → answer → implication.

## Stage 4 — Script

- Owner: `retention-scriptwriting`.
- Entry: approved outline.
- Output: `script/script.md`, one paragraph per beat, beat ids preserved, word count = minutes × 150.
- **Gate (script):** "Read it aloud once. Anything that does not sound like you?"
- Fallback: hook in the first 2 sentences (≤ 8 s), one open loop per 60–90 s, sentences ≤ 20 words,
  each beat ends by raising the next question.

## Stage 5 — Voice

- Owner: `voiceover-direction`.
- Entry: approved script; voice route chosen (own voice or ElevenLabs v3/v4).
- Outputs: `voice/performance.md`, `voice/narration.tagged.txt`, a 20–30 s sample, later `voice/voice.wav`
  and `voice/words.json`.
- **Gate (voice sample):** "Listen to this 25 s sample. Pace, warmth and energy right?"
- Fallback: mark each line with intent (curious / serious / playful / awe) and pause lengths; for own voice
  give a recording sheet (48 kHz, 20–30 cm from mic, quiet room, 3 takes of the hook).

## Stage 6 — Storyboard

- Owners: `storyboard-shot-planning`, `camera-direction-cinematics`.
- Entry: final voice with `words.json` (or a scratch track for timing).
- Output: `storyboard/shots.json` (`id, beat, start, end, visual, camera, text_on_screen, sfx, style_skill`).
- Gate: "Here is what's on screen for every line. Any shot that doesn't explain its sentence?"
- Fallback: one shot per 3.5–5 s; every shot names the object on screen, the action, and the idea it shows.

## Stage 7 — Style select

- Owner: the style skill(s) from the route card.
- Entry: storyboard draft exists (style choice is easier once shots are known).
- Output: style card in `brief.md`: skill name, variation/theme, palette hex, type, aspect(s).
- **Gate (style):** "Primary look: X, theme Y. Confirm?"
- Fallback: show 3 options from the pickers in SKILL.md with one sentence each.

## Stage 8 — Sample

- Owners: style skill + engine.
- Entry: approved style.
- Output: `review/sample-16x9.mp4` and/or `review/sample-9x16.mp4`, 10–20 s, using the real voice for the
  hook beat, real captions and SFX.
- **Gate (representative sample):** "This is the quality bar for the whole video. Approve, or what to change?"
- Fallback (no engine skill): render a still storyboard frame per shot; for AI-model styles deliver the
  prompts and a test plan at the model's lowest resolution, with cost stated before generating.

## Stage 9 — Production

- Owners: engines (`deterministic-canvas-engine`, `manim-animation-engine`, `ai-video-model-prompting`).
- Entry: approved sample.
- Output: `scenes/` sources; first full scene render.
- **Gate (first full scene):** "Scene 1 complete at final quality. Proceed with all scenes?"
- Then full production without per-shot gates, unless scope or cost changes.
- Fallback: produce scenes as HTML Canvas files following the scene contract (frame = f(t), seeded PRNG).

## Stage 10 — Sound and edit

- Owners: `sound-design-mix`, `video-assembly-render`.
- Output: `audio/mix.wav` (−14 LUFS, −1.5 dBTP, music ducked ≈ −9 dB under speech), `out/<name>-<aspect>.mp4`.
- Gate: rough cut viewed by the creator (soft gate; notes only).
- Fallback: FFmpeg `loudnorm` two-pass; SFX on visual hits only; music off under dense explanation.

## Stage 11 — QA

- Owner: `video-quality-review`.
- Output: `review/qa-report.md` (facts, sync, readability, safe areas, continuity, loudness, encode defects).
- Gate: QA pass (all blockers fixed).
- Fallback: watch at 1×, grab frames at every shot change, check text inside safe areas
  (16:9 x 96–1824, y 72–988; 9:16 x 72–1008, y 140–1700), measure loudness.

## Stage 12 — Delivery

- Owner: `youtube-publishing-kit`.
- Output: `out/` final MP4s, `.srt`, thumbnail, 3 titles, description with sources, chapters.
- **Gate (ship):** "Ready to upload. Which title and thumbnail?"
- Fallback: 3 title options (curiosity, benefit, contrarian), chapters from beat starts, description lists
  every source from `research/sources.md`.
- Never upload or publish on the creator's behalf without an explicit yes.

---

## Resuming a project

1. Read `brief.md` → `## Decisions`. The last approved gate tells you the stage.
2. Check the next stage's artefact exists and is newer than its input (e.g. `script.md` newer than
   `outline.md`). If an upstream file changed after approval, re-open only the affected gate.
3. Tell the creator: "Last approved: <gate>. Next: <stage>. Continue?"

## Change requests after approval

| Change | Re-open |
|---|---|
| Fact correction | ledger row → script line → voice line → shot (only affected beats) |
| New angle | outline gate and everything after it |
| New look | style gate, sample gate, production |
| New voice | voice sample gate, re-time storyboard from new `words.json` |
