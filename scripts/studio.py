#!/usr/bin/env python3
"""Video Explainer helper.

Commands:
  init <slug> [--root DIR] [--title T] [--style S] [--aspects A] [--voice V]
        Create the shared project folder and a pre-filled brief.md.
  check [--skills-dir DIR ...] [--json]
        List which sibling skills of the library are installed.
  status <project-dir>
        Show approved gates from brief.md and the next stage to run.

Standard library only. Python 3.8+.
"""
import argparse
import datetime as _dt
import json
import os
import re
import sys
from pathlib import Path

SKILLS = {
    "00-orchestration": ["video-explainer"],
    "01-strategy-research": ["channel-niche-strategy", "topic-discovery", "deep-topic-research",
                             "source-verification", "story-architecture"],
    "02-writing-voice-audio": ["retention-scriptwriting", "voiceover-direction", "sound-design-mix"],
    "03-visual-craft": ["storyboard-shot-planning", "camera-direction-cinematics",
                        "walk-cycle-character-motion", "character-design-consistency",
                        "kinetic-typography-style"],
    "04-engines": ["deterministic-canvas-engine", "video-assembly-render", "manim-animation-engine",
                   "ai-video-model-prompting"],
    "05-explainer-styles": ["vox-style", "johnny-harris-style",
                            "lemmino-noir-style", "fern-style",
                            "visual-capitalist-data-style", "kings-and-generals-war-map-style", "kurzgesagt-style",
                            "3blue1brown-style", "branch-education-cutaway-style", "bytebytego-system-design-style",
                            "neural-network-explainer-style", "medical-3d-animation-style", "astrum-space-cinematic-style",
                            "scale-comparison-3d-style", "history-3d-reconstruction-style", "apple-keynote-product-style",
                            "ted-ed-paper-cutout-style", "oversimplified-style"],
    "06-stickman-character": ["stickman-minimal-style", "whiteboard-sketch-style", "stickman-talking-host-style",
                              "stickman-meme-shorts-style", "stickman-survival-thriller-style", "stickman-desktop-action-style",
                              "retro-crt-tv-style", "pixel-art-theater-style", "mythology-storybook-style",
                              "silent-slice-of-life-style", "ai-video-model-styles"],
    "07-niche-playbooks": ["math-channel-playbook", "cinematic-documentary-playbook", "global-news-playbook",
                           "space-astronomy-playbook", "computer-vision-education-playbook",
                           "claude-code-mastery-playbook", "ultimate-explainer-playbook"],
    "08-delivery": ["youtube-publishing-kit", "video-quality-review"],
}

PROJECT_DIRS = ["research", "story", "script", "voice", "storyboard", "scenes", "audio", "review", "out"]

STAGES = [
    (0, "niche", "channel-niche-strategy"),
    (1, "topic", "topic-discovery"),
    (2, "research", "deep-topic-research"),
    (3, "outline", "story-architecture"),
    (4, "script", "retention-scriptwriting"),
    (5, "voice", "voiceover-direction"),
    (6, "storyboard", "storyboard-shot-planning"),
    (7, "style", "(style skill)"),
    (8, "sample", "(style skill + engine)"),
    (9, "production", "(engines)"),
    (10, "sound", "sound-design-mix"),
    (11, "qa", "video-quality-review"),
    (12, "ship", "youtube-publishing-kit"),
]

FALLBACK_BRIEF = """# Brief: {{TITLE}}

Project slug: `{{SLUG}}`
Created: {{DATE}}

## Audience and goal
- Audience: {{AUDIENCE}}
- Goal: {{GOAL}}

## Format
- Aspect(s): {{ASPECTS}}
- Target length: {{LENGTH}}

## Look
- Primary style skill: {{STYLE}}

## Voice
- Route: {{VOICE}}

## Toolbox

## Decisions
"""


def all_skill_names():
    return [s for group in SKILLS.values() for s in group]


def default_skill_dirs():
    dirs = [Path.home() / ".claude" / "skills", Path.cwd() / ".claude" / "skills"]
    extra = os.environ.get("VIDEO_SKILLS_DIR")
    if extra:
        dirs.append(Path(extra))
    return dirs


def find_skill(name, dirs):
    for d in dirs:
        p = d / name / "SKILL.md"
        if p.is_file():
            return str(p.parent)
    return None


def cmd_check(args):
    dirs = [Path(d).expanduser() for d in (args.skills_dir or [])] or default_skill_dirs()
    report = {}
    for cat, names in SKILLS.items():
        for n in names:
            report[n] = {"category": cat, "path": find_skill(n, dirs)}
    installed = [n for n, v in report.items() if v["path"]]
    missing = [n for n, v in report.items() if not v["path"]]
    if args.json:
        print(json.dumps({"searched": [str(d) for d in dirs], "installed": installed,
                          "missing": missing}, indent=2))
        return 0
    print("Searched: " + ", ".join(str(d) for d in dirs))
    for cat, names in SKILLS.items():
        print(f"\n[{cat}]")
        for n in names:
            mark = "installed" if report[n]["path"] else "MISSING  "
            print(f"  {mark}  {n}")
    print(f"\n{len(installed)} installed, {len(missing)} missing of {len(report)}.")
    if missing:
        print("Missing skills: the director uses built-in fallback guidance (references/lifecycle.md).")
    return 0


def fill(template, values):
    out = template
    for k, v in values.items():
        out = out.replace("{{" + k + "}}", v)
    return re.sub(r"\{\{[A-Z_]+\}\}", "", out)


def cmd_init(args):
    slug = re.sub(r"[^a-z0-9-]+", "-", args.slug.lower()).strip("-")
    if not slug:
        print("error: slug is empty after normalising", file=sys.stderr)
        return 2
    root = Path(args.root).expanduser().resolve() / slug
    if (root / "brief.md").exists() and not args.force:
        print(f"Project already exists: {root} (brief.md kept). Use --force to rewrite brief.md.")
        return 0
    root.mkdir(parents=True, exist_ok=True)
    for d in PROJECT_DIRS:
        (root / d).mkdir(exist_ok=True)
    tpl_path = Path(__file__).resolve().parent.parent / "templates" / "brief.md"
    template = tpl_path.read_text(encoding="utf-8") if tpl_path.is_file() else FALLBACK_BRIEF
    values = {
        "TITLE": args.title or slug.replace("-", " ").title(),
        "SLUG": slug,
        "DATE": _dt.date.today().isoformat(),
        "STYLE": args.style or "",
        "ASPECTS": args.aspects or "",
        "VOICE": args.voice or "",
        "TOPIC": args.title or "",
    }
    (root / "brief.md").write_text(fill(template, values), encoding="utf-8")
    credits = root / "review" / "credits.md"
    if not credits.exists():
        credits.write_text("# Credits and licences\n\n| Asset | Source URL | Licence | Used in |\n|---|---|---|---|\n",
                           encoding="utf-8")
    print(f"Created project: {root}")
    for d in PROJECT_DIRS:
        print(f"  {d}/")
    print("  brief.md, review/credits.md")
    return 0


def cmd_status(args):
    brief = Path(args.project).expanduser() / "brief.md"
    if not brief.is_file():
        print(f"error: {brief} not found", file=sys.stderr)
        return 2
    text = brief.read_text(encoding="utf-8")
    dec = text.split("## Decisions", 1)[1] if "## Decisions" in text else ""
    approved = set()
    for line in dec.splitlines():
        m = re.search(r"stage\s+(\d+)[^|]*\|\s*approved", line, re.I)
        if m:
            approved.add(int(m.group(1)))
    print("Stage  Gate         Owner                         Status")
    nxt = None
    for n, gate, owner in STAGES:
        st = "approved" if n in approved else "open"
        if st == "open" and nxt is None and n > 0:
            nxt = (n, gate, owner)
        print(f"{n:>5}  {gate:<11}  {owner:<28}  {st}")
    if nxt:
        done = len([n for n, _, _ in STAGES if n in approved and n > 0])
        print(f"\nProgress card: step {nxt[0]} of 12 ({nxt[1]}) | done {done}/12 | "
              f"skill now: {nxt[2]} | then: " + next((f"{g} via {o}" for n, g, o in STAGES if n > nxt[0]), "ship"))
    else:
        print("\nAll gates approved.")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description="Video Explainer helper: init projects, check installed skills, show status.")
    sub = p.add_subparsers(dest="cmd")
    pi = sub.add_parser("init", help="create a project folder following the shared project contract")
    pi.add_argument("slug")
    pi.add_argument("--root", default=".", help="parent directory (default: current directory)")
    pi.add_argument("--title")
    pi.add_argument("--style")
    pi.add_argument("--aspects")
    pi.add_argument("--voice")
    pi.add_argument("--force", action="store_true", help="rewrite brief.md if it exists")
    pc = sub.add_parser("check", help="list installed and missing sibling skills")
    pc.add_argument("--skills-dir", action="append", help="directory containing skills (repeatable)")
    pc.add_argument("--json", action="store_true")
    ps = sub.add_parser("status", aliases=["next"], help="show gate status and the progress card of a project")
    ps.add_argument("project")
    args = p.parse_args(argv)
    if args.cmd == "init":
        return cmd_init(args)
    if args.cmd == "check":
        return cmd_check(args)
    if args.cmd in ("status", "next"):
        return cmd_status(args)
    p.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
