#!/usr/bin/env python3
"""Rank the library's visual style skills for a video idea and/or a reference video.

Examples:
  style_picker.py --topic "why the strait of hormuz matters" --format long
  style_picker.py --topic "how GPUs work" --tone curious --budget low
  style_picker.py --teardown ref/teardown.json            # match a reference video's look
  style_picker.py --topic "black holes" --teardown ref/teardown.json --top 5 --json

Scoring (transparent, printed as reasons):
  topic keywords   3 pts per hit, max 6 (phrase hits in topic / reference title+transcript)
  tone             2 pts per matching tone
  format           2 pts if the style suits long/short as asked, -3 if not
  look match       up to 6 pts from a teardown.json (brightness, saturation, pace, 2D/3D)
  budget           -1 per cost step above 1 when --budget low; ai-model styles -4
  voice            -5 when --voice silent and the style needs narration (and vice versa)
Standard library only.
"""
import argparse
import json
import re
import sys
from pathlib import Path

MATRIX = Path(__file__).resolve().parent.parent / "references" / "style-matrix.json"
TONES = ["optimistic", "curious", "playful", "epic", "calm", "serious", "dark", "tense", "cinematic", "comedic"]


def load_styles():
    return json.loads(MATRIX.read_text())["styles"]


def norm(text):
    return " " + re.sub(r"[^a-z0-9]+", " ", (text or "").lower()) + " "


def keyword_score(style, text):
    if not text.strip():
        return 0.0, []
    hits = [k for k in style["keywords"] if norm(k) in text or norm(k + "s") in text]
    return min(6.0, 3.0 * len(hits)), hits


def look_score(style, look):
    pts, why = 0.0, []
    for key, w in (("brightness", 1.5), ("saturation", 1.5), ("pace", 1.5), ("dims", 1.5)):
        v = look.get(key)
        if not v:
            continue
        if v == style[key]:
            pts += w
            why.append(f"{key}={v}")
        elif key != "dims" and "mid" in (v, style[key]):
            pts += w / 3
    return pts, why


def rank(args):
    styles = load_styles()
    look, ref_text = {}, ""
    if args.teardown:
        td = json.loads(Path(args.teardown).read_text())
        look = td.get("look", {})
        ref_text = " ".join([td.get("title", ""), td.get("description", "")[:600], td.get("transcript_excerpt", "")[:3000]])
    text = norm((args.topic or "") + " " + ref_text)
    tones = [t.strip() for t in (args.tone or "").split(",") if t.strip()]
    out = []
    for s in styles:
        score, reasons = 0.0, []
        k, hits = keyword_score(s, text)
        if hits:
            score += k
            reasons.append("topic: " + ", ".join(hits[:4]))
        t = [x for x in tones if x in s["tones"]]
        if t:
            score += 2 * len(t)
            reasons.append("tone: " + ", ".join(t))
        if args.format:
            if args.format in s["formats"]:
                score += 2
            else:
                score -= 3
                reasons.append(f"weak for {args.format}")
        if look:
            l, why = look_score(s, look)
            score += l
            if why:
                reasons.append("looks like reference: " + ", ".join(why))
        if args.budget == "low":
            score -= 1.0 * (s["cost"] - 1)
            if s["engine"] == "ai-model":
                score -= 4
        if args.no_3d and s["dims"] == "3d":
            score -= 4
        if args.voice == "silent" and s["voice"] == "narrated":
            score -= 5
        if args.voice == "narrated" and s["voice"] == "silent":
            score -= 5
        out.append({"name": s["name"], "score": round(score, 2), "look": s["look"], "best_for": s["best_for"],
                    "engine": s["engine"], "cost": s["cost"], "reasons": reasons})
    out.sort(key=lambda r: (-r["score"], r["cost"], r["name"]))
    top = [r for r in out if r["score"] > 0][: args.top] or out[:1]
    # label options so the creator gets a real choice
    if top:
        top[0]["label"] = "recommended"
        cheap = min(top[1:] or top, key=lambda r: (r["cost"], -r["score"]))
        for r in top[1:]:
            r.setdefault("label", "alternative")
        if cheap is not top[0]:
            cheap["label"] = "cheapest to make"
        bold = next((r for r in top[1:] if r is not cheap), None)
        if bold:
            bold["label"] = "bolder look"
    return top


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--topic", default="")
    ap.add_argument("--tone", default="", help="comma list: " + ", ".join(TONES))
    ap.add_argument("--format", choices=["long", "short"])
    ap.add_argument("--budget", choices=["low", "any"], default="any")
    ap.add_argument("--voice", choices=["narrated", "silent", "any"], default="any")
    ap.add_argument("--no-3d", action="store_true")
    ap.add_argument("--teardown", help="teardown.json from reference_teardown.py")
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if not (args.topic or args.teardown):
        ap.error("give --topic and/or --teardown")
    top = rank(args)
    if args.json:
        print(json.dumps(top, indent=2))
        return 0
    for i, r in enumerate(top, 1):
        print(f"{i}. {r['name']}  [{r.get('label','')}]  score {r['score']}  engine {r['engine']}  cost {r['cost']}/3")
        print(f"   look: {r['look']}")
        print(f"   best for: {r['best_for']}")
        if r["reasons"]:
            print(f"   why: {'; '.join(r['reasons'])}")
    if top and top[0]["score"] <= 2:
        print("\nLow confidence: the topic matched few keywords. Ask the creator for tone and format, or show 3 samples.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
