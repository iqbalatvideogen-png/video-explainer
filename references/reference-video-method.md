# Reading a reference video

How to turn `teardown.json` + `contact.jpg` into a style verdict the creator can act on.

## 1. Read the numbers

| Measure | Fast | Medium | Slow | What it tells you |
|---|---|---|---|---|
| Hard cuts per minute (footage) | > 15 | 6–15 | < 6 | edit energy of live-action / stock edits |
| Scene changes per minute (animation) | > 12 | 5–12 | < 5 | how often the picture becomes a new idea |
| Median shot (s) | < 2.2 | 2.2–5 | > 5 | rhythm the script must support |
| First visual change (s) | < 2 | 2–5 | > 5 | how hard the hook works |
| Narration (words/min) | > 170 | 140–170 | < 140 | script length per minute of video |
| Loudness (LUFS) | | ≈ −14 | | below −16 means quiet mix; above −12 is loud |

`pace_basis` says which count the shot lengths come from: hard cuts for footage, scene changes for animation.
Animated explainers move between ideas with camera moves and redraws, so confirm the pace by eye.

## 2. Look at the contact sheet

Answer these, one line each:

1. Medium: flat vector, 3D render, paper/collage, line art, pixel, map graphics, live footage, mixed.
2. Background: dark void, paper texture, white board, starfield, maps.
3. Colour: the accent colour(s) and how often they appear; compare with `colour.palette`.
4. Type: serif/sans, size, how text enters (slam, type-on, highlighter).
5. Recurring devices: globe spin, evidence board, equations morphing, scale bar, character host.
6. Camera: zoom-ins, pans across maps, orbit, static stage.
7. Characters: none, stick figures, cute creatures, mannequins, real people (footage).

## 3. Read the transcript excerpt

- Hook: what question or promise is made in the first 15 s.
- Structure: chapters, acts, list format, chronological story, myth-buster.
- Voice: first person, deadpan, dramatic, conversational; how jokes or tension are placed.

## 4. Map to the library

Run `style_picker.py --teardown`, then overrule it when your eyes disagree. Typical signatures:

| You see | Library style |
|---|---|
| flat vector creatures, saturated gradients, cosmic zooms | `kurzgesagt-style` |
| black background, equations morphing, colour-coded variables | `3blue1brown-style` |
| newsprint, halftone photos, yellow highlighter | `vox-style` |
| relief maps, globe spin, measuring lines, documentary footage | `johnny-harris-style` |
| near-black, thin type, dossiers, slow pushes | `lemmino-noir-style` |
| clay 3D model of a real place, walking mannequin, clock | `fern-style` |
| bar races, big numbers, labelled sources | `visual-capitalist-data-style` |
| parchment maps, arrows, front lines | `kings-and-generals-war-map-style` |
| 3D machine cutaways and exploded views | `branch-education-cutaway-style` |
| isometric server blocks and moving packets | `bytebytego-system-design-style` |
| cartoon heads, deadpan history jokes | `oversimplified-style` |
| stick figures | the `stickman-*-style` family (see `style-guide.md`) |
| words only, slamming on the beat | `kinetic-typography-style` |

## 5. Write the verdict

Three short paragraphs for the creator:

1. **What this video is:** "A Johnny-Harris-style map documentary: …" plus the 4–5 numbers that define it.
2. **Closest library style(s)** with a one-line reason each (top 1–3).
3. **Keep vs make yours:** format rules to keep (pace, hook timing, structure, caption rhythm, narration speed)
   and identity to replace (palette, typefaces, characters, music, script, footage).

Then ask: "Use `<style>` for your video, or see the other two options?" That is the style gate.
