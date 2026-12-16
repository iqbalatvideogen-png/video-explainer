# Video Explainer

> The one front door: give it a topic or a video URL; it names the reference style, recommends the top 3 styles, then runs every step from research to publishing with approvals and a progress card.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Start here). Version 1.2.0.

The one front door for making any explainer video, documentary or Short with this library. Give it a topic, an idea, or the URL of a video you like. It interviews you once, analyses a reference video (cuts, pacing, colours, narration speed, structure) and names its style, recommends the top 3 visual styles with reasons (kurzgesagt-style, 3blue1brown-style, vox-style, fern-style, johnny-harris-style, stickman styles and 25 more), then runs every step in order: topic, research, outline, script, voice (your voice or ElevenLabs expressive), storyboard, style sample, production, sound, QA and YouTube packaging, stopping for your approval at each gate and showing a progress card so you always know which skill is working and what is next. Use when someone says "make a video", "video explainer", "explain X as a video", "make one like this <URL>", "what style is this video", "which style should I use", "start a video project", "what's next" or "run the whole pipeline".

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/video-explainer.git ~/.claude/skills/video-explainer
```

Project-only install: clone into `<your-project>/.claude/skills/video-explainer` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `video-explainer` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the video-explainer skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  kurzgesagt-style-request.md
  reference-url-session.md
references/
  lifecycle.md
  reference-video-method.md
  routing-table.md
  style-guide.md
  style-matrix.json
scripts/
  reference_teardown.py
  studio.py
  style_picker.py
templates/
  brief.md
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
