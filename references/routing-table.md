# Routing table: request keywords → skill

Match the creator's words (case-insensitive, partial) against the Keywords column. Explicit style names win
over topic inference. When two rows match, prefer the more specific one, then confirm with the creator.
All 56 skills in the library are listed.

## 00 Orchestration

| Keywords | Skill |
|---|---|
| make a video, new project, start, full pipeline, what's next, which style | `video-explainer` |

## 01 Strategy and research

| Keywords | Skill |
|---|---|
| channel idea, niche, content pillars, audience, posting schedule, branding, channel strategy | `channel-niche-strategy` |
| what should I make, video ideas, topic ideas, find a topic, trending, content gap | `topic-discovery` |
| research, sources, papers, find studies, analyse competitor videos, YouTube research, read the docs | `deep-topic-research` |
| fact-check, verify, is this true, check the numbers, check this quote, sources conflict | `source-verification` |
| outline, structure, story, narrative arc, central question, beats, how to frame it | `story-architecture` |

## 02 Writing, voice, audio

| Keywords | Skill |
|---|---|
| script, narration, hook, retention, rewrite my script, open loops | `retention-scriptwriting` |
| voiceover, narration audio, ElevenLabs, TTS, audio tags, record my voice, voice direction, emotion | `voiceover-direction` |
| sound effects, SFX, music bed, ducking, loudness, LUFS, mix, master | `sound-design-mix` |

## 03 Visual craft

| Keywords | Skill |
|---|---|
| storyboard, shot list, shots.json, what's on screen when | `storyboard-shot-planning` |
| camera move, dolly, push-in, framing, lens, transitions, lighting mood, cinematic camera | `camera-direction-cinematics` |
| walk cycle, run cycle, character walking, gait, sneaky walk, gestures, acting | `walk-cycle-character-motion` |
| character sheet, consistent character, mascot design, turnaround, expressions, identity lock | `character-design-consistency` |
| kinetic typography, text animation, type slam, quiz reel, countdown hook, Shorts hook | `kinetic-typography-style` |

## 04 Engines

| Keywords | Skill |
|---|---|
| canvas, Three.js, code animation, HTML scene, deterministic render, frame capture | `deterministic-canvas-engine` |
| FFmpeg, assemble, render final, burn captions, combine clips, export both aspects | `video-assembly-render` |
| Manim, ManimCE, LaTeX animation, math animation code | `manim-animation-engine` |
| Veo, Flow, Kling, Runway, Sora, AI video model, video prompts, image-to-video | `ai-video-model-prompting` |

## 05 Explainer styles

| Keywords | Skill |
|---|---|
| Vox, Vox-style, editorial, highlighter, paper texture, annotated photo, collage | `vox-style` |
| Johnny Harris, Wendover, RealLifeLore, geopolitics, globe, map zoom, chokepoint, trade routes | `johnny-harris-style` |
| LEMMiNO, ColdFusion, MagnatesMedia, noir, dossier, investigation, mystery documentary, evidence board | `lemmino-noir-style` |
| Fern, 3D reconstruction of an event, maquette, isometric room investigation | `fern-style` |
| Visual Capitalist, data viz, bar chart race, Sankey, How Money Works, finance explainer, statistics | `visual-capitalist-data-style` |
| Kings and Generals, Epic History, battle map, war map, empire growth, front line, campaign | `kings-and-generals-war-map-style` |
| Kurzgesagt, flat science, vector science, cute science, in a nutshell | `kurzgesagt-style` |
| 3Blue1Brown, 3b1b, Reducible, math visualization, linear algebra, calculus intuition, proof animation | `3blue1brown-style` + `manim-animation-engine` |
| Branch Education, Jared Owen, Animagraffs, Lesics, cutaway, exploded view, how it works (machines) | `branch-education-cutaway-style` |
| ByteByteGo, system design, architecture diagram, microservices, request flow, cloud diagram | `bytebytego-system-design-style` |
| neural network, transformer, attention, embeddings, CNN, LLM explained, model architecture | `neural-network-explainer-style` |
| medical animation, biology 3D, cell, anatomy, mechanism of action, Nucleus-style | `medical-3d-animation-style` |
| Astrum, space documentary, black hole, planet flyby, orbit, cosmic, NASA-style visualisation | `astrum-space-cinematic-style` |
| MetaBallStudios, size comparison, scale comparison, how big is, volume comparison | `scale-comparison-3d-style` |
| ancient city in 3D, Rome reconstruction, Athens 3D, daily life in history, period architecture | `history-3d-reconstruction-style` |
| product launch, Apple keynote, launch video, GitHub repo video, app teaser, SaaS promo | `apple-keynote-product-style` |
| TED-Ed, School of Life, paper cut-out, storybook, collage animation, multiplane | `ted-ed-paper-cutout-style` |
| OverSimplified, History Matters, comic history, funny history cartoon | `oversimplified-style` |

## 06 Stickman and character styles

| Keywords | Skill |
|---|---|
| stickman, stick figure (unspecified) | show the stickman picker in SKILL.md, then route |
| Casually Explained, CGP Grey-style stick figures, minimal stickman, deadpan doodle | `stickman-minimal-style` |
| whiteboard, VideoScribe, hand drawing, sketch animation, drawing on white | `whiteboard-sketch-style` |
| avatar host, cartoon host, talking character, mouth sync, presenter character | `stickman-talking-host-style` |
| meme, meme shorts, big head, funny Shorts, brainrot-style, reaction comedy | `stickman-meme-shorts-style` |
| survival, thriller, creepy, horror rules, urban legend, eerie stickman | `stickman-survival-thriller-style` |
| Alan Becker, stick fight, animator vs animation, desktop stickman, wordless action | `stickman-desktop-action-style` |
| retro CRT, scanlines, old TV, glowing silhouette, VHS | `retro-crt-tv-style` |
| pixel art, 8-bit, 16-bit, game style, sprite | `pixel-art-theater-style` |
| mythology, Greek myth, Norse, legend, fable, storybook 2D | `mythology-storybook-style` |
| silent short, no narration, slice of life, everyday story, life philosophy short | `silent-slice-of-life-style` |
| AI-generated stylised short, rubber hose, Ghibli-like, amber noir, voxel, cave comedy, paper stop-motion, cozy | `ai-video-model-styles` + `ai-video-model-prompting` |

## 07 Niche playbooks

| Keywords | Skill |
|---|---|
| maths channel, math cinematics, proofs, number theory, geometry series | `math-channel-playbook` |
| cinematic documentary, history documentary, culture, film essay, cinematics | `cinematic-documentary-playbook` |
| news, current events, breaking, world news, weekly news explainer | `global-news-playbook` |
| space channel, astronomy, NASA, rockets, exoplanets | `space-astronomy-playbook` |
| computer vision, OpenCV, CNN course, YOLO, segmentation, ViT, VLM, paper breakdown | `computer-vision-education-playbook` |
| Claude Code, Claude Code tutorial, MCP, hooks, subagents, skills, agentic coding | `claude-code-mastery-playbook` |
| ultimate explainer, explain anything, science, tech docs, CS education, general education | `ultimate-explainer-playbook` |

## 08 Delivery

| Keywords | Skill |
|---|---|
| title, thumbnail, description, chapters, tags, upload, publish, A/B test packaging | `youtube-publishing-kit` |
| QA, review my video, check sync, check readability, final check, loudness check | `video-quality-review` |

## Engine for each style

| Style skill family | Default engine | Alternative |
|---|---|---|
| Canvas/Three.js looks (Vox, maps, noir, data, Kurzgesagt, cutaway, isometric, NN, space, scale, history 3D, product, paper, comic history, stickman B-type styles, CRT, pixel) | `deterministic-canvas-engine` | `ai-video-model-prompting` for b-roll inserts |
| 3Blue1Brown style | `manim-animation-engine` | `deterministic-canvas-engine` for non-math inserts |
| `ai-video-model-styles` | `ai-video-model-prompting` | — |
| All | `video-assembly-render` for the final encode | — |

## Topic → default style (when no style is named)

| Topic signal | Primary | Insert / Short |
|---|---|---|
| maths concept | `3blue1brown-style` | `kinetic-typography-style` |
| AI / ML / CV model | `neural-network-explainer-style` | `bytebytego-system-design-style` |
| software / cloud | `bytebytego-system-design-style` | `apple-keynote-product-style` |
| geopolitics / news | `johnny-harris-style` or `vox-style` | `visual-capitalist-data-style` |
| economy / money | `visual-capitalist-data-style` | `vox-style` |
| war / empire history | `kings-and-generals-war-map-style` | `oversimplified-style` |
| ancient daily life | `history-3d-reconstruction-style` | `ted-ed-paper-cutout-style` |
| space | `astrum-space-cinematic-style` | `scale-comparison-3d-style` |
| biology / medicine | `medical-3d-animation-style` or `kurzgesagt-style` | — |
| machine / device | `branch-education-cutaway-style` | — |
| mystery / scandal | `lemmino-noir-style` | `fern-style` |
| life advice / satire | `stickman-minimal-style` | `stickman-meme-shorts-style` |
| myth / fable | `mythology-storybook-style` | `ted-ed-paper-cutout-style` |
