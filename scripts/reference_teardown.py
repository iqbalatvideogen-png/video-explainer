#!/usr/bin/env python3
"""Measure a reference video so its style can be named and matched to a library style skill.

Usage:
  reference_teardown.py <youtube/instagram/tiktok URL | local video file> --out <project>/reference [--max-minutes 10]

Writes into --out:
  ref.mp4 (URL input, downloaded at <=480p), info.json, subs .vtt if any
  frames/fNN.jpg     evenly spaced stills
  contact.jpg        contact sheet of those stills (look at it before naming the style)
  teardown.json      measured numbers + the "look" block style_picker.py reads
  teardown.md        report skeleton: measured facts filled in, judgement sections left for Claude

Needs: ffmpeg/ffprobe; yt-dlp for URLs; Pillow for the colour metrics (skipped with a note if missing).
The video is only analysed locally. Never re-upload or reuse its footage, characters or script.
"""
import argparse
import json
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def download(url, out, max_minutes):
    if not shutil.which("yt-dlp"):
        sys.exit("yt-dlp not found: pip install yt-dlp (or pass a local file)")
    cmd = ["yt-dlp", "-q", "--no-playlist", "-f", "bv*[height<=480]+ba/b[height<=480]/b",
           "--merge-output-format", "mp4", "-o", str(out / "ref.%(ext)s"),
           "--write-info-json", "--no-write-playlist-metafiles", "--no-warnings"]
    if max_minutes:
        cmd += ["--download-sections", f"*0-{int(max_minutes * 60)}", "--force-keyframes-at-cuts"]
    r = run(cmd + [url])
    vids = [p for p in out.glob("ref.*") if p.suffix in (".mp4", ".mkv", ".webm")]
    if not vids:
        sys.exit("download failed:\n" + r.stderr[-2000:])
    # subtitles in a separate, non-fatal call: English only (auto-translated tracks trigger HTTP 429)
    run(["yt-dlp", "-q", "--no-playlist", "--skip-download", "--write-auto-subs", "--write-subs",
         "--sub-langs", "en,en-US,en-GB,en-orig", "--sub-format", "vtt", "--no-warnings",
         "-o", str(out / "ref.%(ext)s"), url])
    info = {}
    for p in out.glob("ref*.info.json"):
        info = json.loads(p.read_text())
    return vids[0], info


def probe(path):
    r = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)])
    j = json.loads(r.stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    num, den = (v.get("avg_frame_rate") or "0/1").split("/")
    return {"duration": float(j["format"]["duration"]), "width": int(v["width"]), "height": int(v["height"]),
            "fps": round(float(num) / float(den or 1), 2) if float(den or 1) else 0,
            "has_audio": any(s["codec_type"] == "audio" for s in j["streams"])}


def cuts(path, duration, threshold):
    r = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vf",
             f"scale=320:-2,select='gt(scene,{threshold})',showinfo", "-an", "-f", "null", "-"])
    times = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    bounds = [0.0] + times + [duration]
    shots = [round(b - a, 2) for a, b in zip(bounds, bounds[1:]) if b - a > 0.05]
    return times, shots


def sample_frames(path, out, duration, n):
    fdir = out / "frames"
    fdir.mkdir(exist_ok=True)
    for old in fdir.glob("f*.jpg"):
        old.unlink()
    files = []
    for i in range(n):
        t = duration * (i + 0.5) / n
        f = fdir / f"f{i:02d}.jpg"
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(path),
             "-frames:v", "1", "-vf", "scale=480:-2", "-q:v", "3", "-y", str(f)])
        if f.exists():
            files.append((round(t, 1), f))
    return files


def colour_metrics(files):
    try:
        from PIL import Image, ImageStat
    except ImportError:
        return None
    lum, sat, counts = [], [], {}
    for _, f in files:
        im = Image.open(f).convert("RGB")
        lum.append(ImageStat.Stat(im.convert("L")).mean[0] / 255)
        sat.append(ImageStat.Stat(im.convert("HSV")).mean[1] / 255)
        q = im.resize((96, 54)).quantize(colors=5, method=Image.Quantize.MEDIANCUT)
        pal = q.getpalette()
        for cnt, idx in q.getcolors():
            rgb = tuple(pal[idx * 3: idx * 3 + 3])
            key = tuple(min(255, (c // 32) * 32 + 16) for c in rgb)
            counts[key] = counts.get(key, 0) + cnt
    top = sorted(counts.items(), key=lambda kv: -kv[1])[:8]
    return {"mean_luma": round(statistics.mean(lum), 3), "mean_saturation": round(statistics.mean(sat), 3),
            "luma_spread": round(statistics.pstdev(lum), 3),
            "palette": ["#%02x%02x%02x" % k for k, _ in top]}


def contact_sheet(files, out):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return None
    if not files:
        return None
    ims = [(t, Image.open(f).convert("RGB")) for t, f in files]
    w = 320
    h = max(1, int(ims[0][1].height * w / ims[0][1].width))
    cols = 6 if h < w else 8
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * h), "black")
    d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(ims):
        x, y = (i % cols) * w, (i // cols) * h
        sheet.paste(im.resize((w, h)), (x, y))
        d.rectangle([x, y, x + 58, y + 16], fill="black")
        d.text((x + 3, y + 2), f"{int(t // 60)}:{int(t % 60):02d}", fill="white")
    p = out / "contact.jpg"
    sheet.save(p, quality=85)
    return p


def transcript(out):
    vtts = sorted(out.glob("*.vtt"))
    if not vtts:
        return "", 0.0, 0.0
    lines, seen, first, last = [], set(), None, 0.0
    for block in vtts[0].read_text(errors="ignore").split("\n\n"):
        m = re.search(r"(\d+):(\d+):([\d.]+) --> (\d+):(\d+):([\d.]+)", block)
        if not m:
            continue
        a = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
        b = int(m[4]) * 3600 + int(m[5]) * 60 + float(m[6])
        first = a if first is None else first
        last = max(last, b)
        for ln in block.splitlines()[1:]:
            ln = re.sub(r"<[^>]+>", "", ln).strip()
            if ln and "-->" not in ln and ln not in seen:
                seen.add(ln)
                lines.append(ln)
    text = " ".join(lines)
    span = max(1.0, last - (first or 0.0))
    return text, span, len(text.split()) / (span / 60)


def loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128", "-f", "null", "-"])
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else None


def labels(meta, col, shots):
    look = {}
    if col:
        L, S = col["mean_luma"], col["mean_saturation"]
        look["brightness"] = "dark" if L < 0.33 else "light" if L > 0.58 else "mid"
        look["saturation"] = "low" if S < 0.22 else "high" if S > 0.45 else "mid"
    if shots:
        med = statistics.median(shots)
        look["pace"] = "fast" if med < 2.2 else "slow" if med > 5.0 else "medium"
    look["aspect"] = "9:16" if meta["height"] > meta["width"] else "16:9"
    return look


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-minutes", type=float, default=0, help="only analyse the first N minutes (0 = all)")
    ap.add_argument("--frames", type=int, default=24)
    ap.add_argument("--scene-threshold", type=float, default=0.3, help="hard-cut threshold")
    ap.add_argument("--change-threshold", type=float, default=0.12,
                    help="softer threshold that also catches animated transitions and big redraws")
    ap.add_argument("--no-loudness", action="store_true")
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    src = a.source
    info = {}
    if re.match(r"https?://|ytsearch", src):
        video, info = download(src, out, a.max_minutes)
    else:
        video = Path(src)
        if not video.exists():
            sys.exit(f"no such file: {video}")
    meta = probe(video)
    cut_times, hard_shots = cuts(video, meta["duration"], a.scene_threshold)
    change_times, soft_shots = cuts(video, meta["duration"], a.change_threshold)
    # live footage: hard cuts are the edit; animation: soft changes catch transitions that hard cuts miss
    hard_rate = len(cut_times) / max(meta["duration"] / 60, 1e-6)
    shots = hard_shots if hard_rate >= 6 else soft_shots
    pace_basis = "hard cuts" if shots is hard_shots else "scene changes (animation)"
    files = sample_frames(video, out, meta["duration"], a.frames)
    col = colour_metrics(files)
    sheet = contact_sheet(files, out)
    text, span, wpm = transcript(out)
    lufs = None if a.no_loudness or not meta["has_audio"] else loudness(video)
    look = labels(meta, col, shots)
    mins = meta["duration"] / 60
    td = {
        "source": src, "title": info.get("title", Path(src).stem), "channel": info.get("channel") or info.get("uploader", ""),
        "description": (info.get("description") or "")[:1500], "upload_date": info.get("upload_date", ""),
        "full_duration_s": info.get("duration"), "analysed_duration_s": round(meta["duration"], 1),
        "video": meta,
        "editing": {"hard_cuts": len(cut_times), "hard_cuts_per_min": round(len(cut_times) / mins, 1) if mins else 0,
                    "cuts": len(change_times), "cuts_per_min": round(len(change_times) / mins, 1) if mins else 0,
                    "shot_median_s": round(statistics.median(shots), 2) if shots else None,
                    "shot_mean_s": round(statistics.mean(shots), 2) if shots else None,
                    "longest_shot_s": max(shots) if shots else None,
                    "first_cut_s": round(change_times[0], 2) if change_times else None,
                    "pace_basis": pace_basis},
        "colour": col, "audio": {"integrated_lufs": lufs},
        "narration": {"words_per_minute": round(wpm) if wpm else None, "transcript_words": len(text.split())},
        "transcript_excerpt": text[:4000], "look": look,
        "files": {"video": str(video), "contact_sheet": str(sheet) if sheet else None, "frames": [str(f) for _, f in files]},
    }
    (out / "teardown.json").write_text(json.dumps(td, indent=2))
    e = td["editing"]
    md = f"""# Reference teardown: {td['title']}

Source: {src}  |  Channel: {td['channel'] or 'n/a'}  |  Analysed {td['analysed_duration_s']} s of {td['full_duration_s'] or '?'} s

## Measured (from reference_teardown.py)

| Metric | Value |
|---|---|
| Aspect / size / fps | {look['aspect']} / {meta['width']}x{meta['height']} / {meta['fps']} |
| Scene changes per minute | {e['cuts_per_min']} ({e['cuts']} changes, of which {e['hard_cuts']} hard cuts) |
| Median / mean shot | {e['shot_median_s']} s / {e['shot_mean_s']} s (longest {e['longest_shot_s']} s; measured on {e['pace_basis']}) |
| First cut | {e['first_cut_s']} s |
| Narration speed | {td['narration']['words_per_minute'] or 'no subtitles'} words/min |
| Loudness | {lufs if lufs is not None else 'n/a'} LUFS |
| Brightness / saturation | {look.get('brightness','?')} / {look.get('saturation','?')} (luma {col and col['mean_luma']}, sat {col and col['mean_saturation']}) |
| Pace label | {look.get('pace','?')} |
| Dominant colours | {', '.join(col['palette']) if col else 'n/a'} |

Contact sheet: `contact.jpg` (look at it before filling the sections below).
Animated explainers often move between ideas with camera moves and redraws instead of cuts, so a low change
rate does not always mean a slow video: judge the pace from the frames as well.

## Style read (Claude fills this from the contact sheet, frames and transcript)

- Closest library style(s): (run style_picker.py --teardown teardown.json, then confirm by eye)
- 2D or 3D, illustration or footage:
- Hook (first 15 s): what is promised, how fast the first visual change happens
- Structure: chapters / acts as seen in the transcript
- Visual signature: textures, type, colour accents, recurring devices
- Camera: moves, zooms, transitions
- Captions and on-screen text:
- Sound: music mood, SFX density, voice character

## Keep vs make yours

| Keep (format rules) | Make yours (identity) |
|---|---|
| pacing, story shape, caption rhythm | characters, palette, fonts, music, script, footage |
"""
    (out / "teardown.md").write_text(md)
    print(json.dumps({"title": td["title"], "look": look, "editing": e, "wpm": td["narration"]["words_per_minute"],
                      "contact_sheet": td["files"]["contact_sheet"]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
