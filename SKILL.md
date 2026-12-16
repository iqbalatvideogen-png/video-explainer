---
name: video-explainer
description: >-
  The one front door for making any explainer video, documentary or Short with this library. Give it a topic,
  an idea, or the URL of a video you like. It interviews you once, analyses a reference video (cuts, pacing,
  colours, narration speed, structure) and names its style, recommends the top 3 visual styles with reasons
  (kurzgesagt-style, 3blue1brown-style, vox-style, fern-style, johnny-harris-style, stickman styles and 25
  more), then runs every step in order: topic, research, outline, script, voice (your voice or ElevenLabs
  expressive), storyboard, style sample, production, sound, QA and YouTube packaging, stopping for your
  approval at each gate and showing a progress card so you always know which skill is working and what is
  next. Use when someone says "make a video", "video explainer", "explain X as a video", "make one like this
  <URL>", "what style is this video", "which style should I use", "start a video project", "what's next" or
  "run the whole pipeline".
---

# Video Explainer

The single entry point of the AI Video Skills library. The creator only needs to remember this name. It does
not draw or write by itself when a specialist skill exists: it understands the request, recommends a style,
then calls the right skill at each step, in order, and stops for approval between steps.

## When to use

- The creator wants a video, Short or series and has not picked a process ("make a video about X").
- The creator pastes a video URL: "make one like this", "what style is this?", "copy this format".
- The creator asks which style fits a topic, or wants options before deciding.
- The creator is mid-project and asks "what's next?" or "where are we?".

## When not to use

- A single craft task with no video project around it: load that skill directly (for example
  `retention-scriptwriting` to fix a hook, `voiceover-direction` for narration only).
- Only research with no video: `deep-topic-research`. Only a channel plan: `channel-niche-strategy`.
- Only final checks on an existing render: `video-quality-review`.

## Inputs

Detect the entry mode from the first message:

| Mode | Trigger | First action |
|---|---|---|
| A. Topic | a subject or idea | batched interview, then style recommendation |
| B. Reference URL | a YouTube / Shorts / Instagram / TikTok / X link or a local video file | reference teardown, then style verdict |
| C. Resume | an existing project folder or "what's next" | `scripts/studio.py next <project>` |
| D. Style named | "kurzgesagt style video about…" | confirm the style, skip the recommendation |

Batched interview (one message, only what is missing; "you decide" is fine and the default is recorded):

| # | Question | Default |
|---|---|---|
| 1 | Topic or idea (or "help me find one") | run `topic-discovery` |
| 2 | Channel / niche, or one-off | inferred from topic |
| 3 | Audience and level | curious beginner, 16+ |
| 4 | Goal: teach, persuade, entertain, launch, news | teach |
| 5 | Format: long 16:9 (minutes), Short 9:16 (seconds), or both | 8–12 min + one 45 s Short |
| 6 | Tone: curious, calm, epic, dark, tense, playful, comedic, cinematic | from topic |
| 7 | Voice: your own recording, or ElevenLabs expressive TTS with detailed emotion tags | ask; never plain robotic TTS |
| 8 | Budget for paid tools (TTS credits, AI video credits) and deadline | TTS only, 7 days |
| 9 | Look: a style name, a reference video URL, or "recommend" | recommend |

## Workflow

### Step 1: Understand

1. Pick the mode (table above). For mode C, run `python3 scripts/studio.py next <project>`, show the progress
   card, read `## Decisions` in `brief.md` and resume at the first open gate. Never re-ask approved items.
2. Send the batched interview for anything missing.
3. Create the project: `python3 scripts/studio.py init <slug> --root <dir>`. Check installed skills with
   `python3 scripts/studio.py check` and record missing ones under `## Toolbox` in `brief.md`.

### Step 2 (mode B): Tear down the reference video

1. Run `python3 scripts/reference_teardown.py "<url or file>" --out <project>/reference [--max-minutes 10]`.
   It downloads at 480p (yt-dlp), measures hard cuts and scene changes per minute, shot lengths, narration
   speed (words per minute from subtitles), loudness, brightness, saturation and palette, and writes
   `teardown.json`, `teardown.md` and `contact.jpg`.
2. **Look at `contact.jpg`** (and a few `frames/*.jpg`) before naming anything. Numbers cannot tell flat
   vector from 3D or footage from animation; your eyes can.
3. Fill the "Style read" section of `teardown.md` using `references/reference-video-method.md`: hook,
   structure, visual signature, camera, captions, sound, and a keep-vs-make-yours table.
4. Run `python3 scripts/style_picker.py --teardown <project>/reference/teardown.json --topic "<topic>"`
   and combine it with what you saw.
5. Give the **style verdict** in plain words, for example:
   "This video uses a Johnny-Harris-style map documentary: dark relief maps, 18 hard cuts a minute, 159
   words a minute, first visual change at 3 s. Closest library style: `johnny-harris-style`. Keep: pacing,
   map-dive structure, on-screen measurements. Make yours: palette, typefaces, music, script, footage."
   If the reference is a live-action talking head or stock-footage edit with no library equivalent, say so
   and recommend the nearest animated style plus `video-assembly-render` for footage.
6. If the separate `reverse-video` skill is installed, it can add a deeper frame-accurate teardown; use its
   output as extra evidence, not as a replacement for this step.

Never reuse the reference's footage, characters, artwork or script. Only its format rules carry over.

### Step 3: Recommend a style

1. Run `python3 scripts/style_picker.py --topic "<topic>" --tone <tones> --format <long|short>
   [--budget low] [--voice silent] [--teardown …]`. It returns ranked styles with reasons and labels
   (recommended, cheapest to make, bolder look).
2. Present **3 options** in this shape, recommendation first:

   | # | Style skill | What it looks like | Why it fits this video | Cost |
   |---|---|---|---|---|
   | 1 (recommended) | `kurzgesagt-style` | flat vector worlds, bold gradients | cosmic scale jumps suit black holes | 2/3 |

   Add one line on what each would feel like for this exact topic. Full descriptions of all styles:
   `references/style-guide.md`.
3. When the choice is close or the creator is unsure, offer a 10–20 s sample of the top 2 before deciding.
4. **Gate: style chosen.** Record it in `brief.md` (`## Look`). It stays locked for the whole video unless
   the creator changes it. At most 2 styles per video (a main look plus one insert look).

### Step 4: Run the lifecycle, one step at a time

Before each step show the **progress card**, one line:
`Step 4 of 12 · Script · using retention-scriptwriting · next: voice sample (voiceover-direction)`
(`scripts/studio.py next <project>` prints it). Then load the owning skill and follow it.

| Step | What happens | Skill used | Artefact | Gate (wait for the creator) |
|---|---|---|---|---|
| 0 | Channel strategy (new channels only) | `channel-niche-strategy` + niche playbook | `channel/strategy.md` | strategy |
| 1 | Topic | `topic-discovery` | `research/topic-scorecard.md` | **topic** |
| 2 | Research (papers, docs, YouTube videos, transcripts) | `deep-topic-research` | `research/ledger.md` | **research direction** |
| 3 | Verify and shape the story | `source-verification` → `story-architecture` | `story/outline.md` | **outline** |
| 4 | Script | `retention-scriptwriting` | `script/script.md` | **script** |
| 5 | Voice sample, 20–30 s | `voiceover-direction` | `voice/sample.wav` | **voice sample** |
| 6 | Storyboard | `storyboard-shot-planning` + `camera-direction-cinematics` | `storyboard/shots.json` | storyboard |
| 7 | Style lock | chosen `*-style` skill | style card in `brief.md` | **style** |
| 8 | Animated sample, 10–20 s | style skill + engine | `review/sample-16x9.mp4` | **sample** |
| 9 | Production (first full scene, then the rest) | `deterministic-canvas-engine` / `manim-animation-engine` / `ai-video-model-prompting` | `scenes/` | **first scene** |
| 10 | Sound and edit | `sound-design-mix` + `video-assembly-render` | `out/*.mp4` | rough cut |
| 11 | Quality check | `video-quality-review` | `review/qa-report.md` | QA pass |
| 12 | Titles, thumbnail, chapters, captions | `youtube-publishing-kit` | `out/publish/` | **ship** |

Gate discipline: show one concrete artefact (a file or a rendered clip), ask one question, then write
`- <date> | stage N <gate> | approved | <note>` under `## Decisions`. Nothing downstream starts before its
gate. Full entry criteria and fallbacks per step: `references/lifecycle.md`.

### Step 5: Close

Write `review/retro.md` (what worked, what to change), then suggest the next 3 topics from the same niche.

## Method

### Routing rules

1. An explicit style from the creator wins, even if the picker prefers another. Mention the alternative once.
2. Every style needs an engine: 2D code styles → `deterministic-canvas-engine`; 3D styles → the same engine's
   Three.js path; `3blue1brown-style` → `manim-animation-engine` (Canvas2D path if Manim is not installed);
   `ai-video-model-styles` → `ai-video-model-prompting`; all finish in `video-assembly-render`.
3. Characters add `character-design-consistency`; anything that walks adds `walk-cycle-character-motion`.
4. Shorts and type-heavy hooks add `kinetic-typography-style` for the first 3 seconds.
5. Niche playbooks set research sources and story norms: maths → `math-channel-playbook`, documentaries →
   `cinematic-documentary-playbook`, news → `global-news-playbook`, space → `space-astronomy-playbook`,
   AI and vision → `computer-vision-education-playbook`, Claude Code → `claude-code-mastery-playbook`,
   anything else → `ultimate-explainer-playbook`. Full keyword map: `references/routing-table.md`.
6. Voice is always the creator's recording or ElevenLabs expressive TTS (v3 or newer) with line-level emotion
   tags. The API key comes only from the `ELEVENLABS_API_KEY` environment variable; never ask for it in chat.

### Missing skills

If a skill is not installed, do the step with the fallback in `references/lifecycle.md`, keep the same
artefact path, and tell the creator once which skill to install for the full method.

## Variations

- **Short-only (9:16, under 60 s):** steps 6–9 collapse into one storyboard, one sample and one render;
  every gate still applies. The picker runs with `--format short`.
- **Series:** run step 0 once, lock style and voice in `channel/strategy.md`, then each episode starts at step 1.
- **Remake a format:** mode B with the creator's own topic: keep the reference's pacing and structure, change
  everything that carries identity.
- **Quick mode** ("just make it"): accept all defaults, but still stop at topic, script, voice sample and
  style sample.

## Quality checklist

- [ ] Entry mode identified; nothing already answered was asked again.
- [ ] For a URL: `teardown.md` has measured numbers and a style read written after viewing `contact.jpg`.
- [ ] Style options came from `style_picker.py` plus judgement, 3 options with reasons, recommendation first.
- [ ] Chosen style and voice route recorded in `brief.md`; at most 2 styles in the video.
- [ ] A progress card was shown before every step, naming the skill in use and the next step.
- [ ] Every gate has a dated decision line before downstream work started.
- [ ] Every script claim maps to a verified ledger row or is labelled as analysis.
- [ ] Final renders exist for each requested aspect; QA passes; captions and publish kit delivered.

## Common mistakes

- Naming a reference video's style from numbers alone. Look at the contact sheet first.
- Copying a reference's artwork, characters or lines. Only format rules carry over.
- Offering ten styles. Three, ranked, with one-line reasons.
- Jumping to visuals before the outline and script are approved. Style follows story.
- Running several steps in one go without stopping at their gates.
- Forgetting the progress card, so the creator loses track of where the project is.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Download fails (private, region-locked, login wall) | Ask for a local file, or analyse the creator's description plus screenshots. |
| `HTTP 429` on subtitles | Re-run later or with `--max-minutes`; subtitles are optional, the teardown still completes. |
| Picker scores are all low | The topic matched few keywords: ask for tone and format, or show 3 quick samples. |
| Reference is live footage | Say there is no animated equivalent; recommend the nearest style and footage assembly. |
| Creator rejects a gate twice | Ask what exactly to change and offer two concrete alternatives. |
| Lost after a context reset | `scripts/studio.py next <project>` and `## Decisions` in `brief.md`. |

## Works with

Calls every skill in the library. Main chain: `topic-discovery` → `deep-topic-research` →
`source-verification` → `story-architecture` → `retention-scriptwriting` → `voiceover-direction` →
`storyboard-shot-planning` → (chosen `*-style` skill) → `deterministic-canvas-engine` /
`manim-animation-engine` / `ai-video-model-prompting` → `sound-design-mix` → `video-assembly-render` →
`video-quality-review` → `youtube-publishing-kit`. Styles: `references/style-guide.md`.
