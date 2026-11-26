#!/usr/bin/env python3
"""Cut a screen recording into its distinct screens and suggest reference matches.

Usage:
  python3 -I extract_states.py VIDEO OUT_DIR [--refs DIR] [--fps 4] [--min-hold 0.5]

Writes into OUT_DIR:
  frames/NN_tMMmSS.s.png   one full-resolution frame per stable screen
  contact-sheet-N.png      labeled grids of those frames (for quick viewing)
  timeline.json / .md      screens in order, hold time, revisits, top reference matches

A "screen" is a run of frames that stays visually still for at least --min-hold
seconds; animation frames in between are dropped. Matching to --refs is a pixel
similarity hint only: confirm every match by looking at the frames.
"""
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

FEAT_W, FEAT_H = 48, 96
TOP_CROP = 0.065      # status bar (clock changes between frames)
BOTTOM_CROP = 0.025   # home indicator
STILL = 0.02          # block diff below this = frame unchanged (0..1 scale)
SAME_SCREEN = 0.035   # below this = same screen (revisit / flicker merge)
                      # distinct CamCard reference screens are all >= 0.059 apart


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stderr[-2000:]}")
    return r.stdout


def feature(img):
    g = img.convert("L")
    w, h = g.size
    g = g.crop((0, int(h * TOP_CROP), w, int(h * (1 - BOTTOM_CROP))))
    a = np.asarray(g.resize((FEAT_W, FEAT_H), Image.BILINEAR), dtype=np.float32) / 255.0
    return a


def dist(a, b):
    """Largest mean difference over a 8x16 grid of blocks, so a small local change
    (a title, a selected tab, a checkmark) separates screens that look alike overall."""
    d = np.abs(a - b).reshape(16, FEAT_H // 16, 8, FEAT_W // 8).mean(axis=(1, 3))
    return float(d.max())


def fmt_t(t):
    return f"{int(t // 60):02d}:{t % 60:04.1f}"


def contact_sheets(screens, frames_dir, out, cols=6, per_sheet=24, cell_w=260):
    font = ImageFont.load_default(size=18)
    paths = []
    for s in range(0, len(screens), per_sheet):
        chunk = screens[s:s + per_sheet]
        thumbs = []
        for sc in chunk:
            im = Image.open(frames_dir / sc["file"]).convert("RGB")
            im = im.resize((cell_w, int(im.height * cell_w / im.width)))
            thumbs.append(im)
        cell_h = max(t.height for t in thumbs) + 50
        rows = (len(chunk) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * (cell_w + 10) + 10, rows * cell_h + 10), "white")
        d = ImageDraw.Draw(sheet)
        for i, (sc, t) in enumerate(zip(chunk, thumbs)):
            x, y = 10 + (i % cols) * (cell_w + 10), 10 + (i // cols) * cell_h
            label = f"#{sc['n']:02d} {sc['t_label']}"
            if sc.get("same_as") is not None:
                label += f" =#{sc['same_as']:02d}"
            d.text((x, y), label, fill="black", font=font)
            if sc["matches"]:
                d.text((x, y + 22), sc["matches"][0]["ref"][:28], fill="#555", font=font)
            sheet.paste(t, (x, y + 46))
        p = out / f"contact-sheet-{s // per_sheet + 1}.png"
        sheet.save(p)
        paths.append(p.name)
    return paths


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("out")
    ap.add_argument("--refs", help="folder of reference screenshots (P##-S##_name.png)")
    ap.add_argument("--fps", type=float, default=4.0)
    ap.add_argument("--min-hold", type=float, default=0.5, help="seconds a screen must stay still")
    args = ap.parse_args()

    video, out = Path(args.video).resolve(), Path(args.out).resolve()
    if not video.exists():
        sys.exit(f"no such video: {video}")
    frames_dir = out / "frames"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)

    probe = json.loads(run(["ffprobe", "-v", "error", "-print_format", "json",
                            "-show_format", "-show_streams", str(video)]))
    duration = float(probe["format"].get("duration", 0))
    has_audio = any(s.get("codec_type") == "audio" for s in probe["streams"])

    # 1. sample small frames for analysis
    with tempfile.TemporaryDirectory() as tmp:
        run(["ffmpeg", "-v", "error", "-i", str(video), "-vf",
             f"fps={args.fps},scale=360:-2", str(Path(tmp) / "f%05d.png")])
        files = sorted(Path(tmp).glob("f*.png"))
        feats = [feature(Image.open(f)) for f in files]
    if not feats:
        sys.exit("no frames decoded")

    # 2. group consecutive still frames into segments
    segs, start = [], 0
    for i in range(1, len(feats) + 1):
        if i == len(feats) or dist(feats[i], feats[i - 1]) > STILL:
            segs.append((start, i - 1))
            start = i
    min_frames = max(1, round(args.min_hold * args.fps))
    segs = [s for s in segs if s[1] - s[0] + 1 >= min_frames]

    # 3. merge neighbours that are the same screen (e.g. a blinking cursor split it)
    merged = []
    for s in segs:
        if merged and dist(feats[(s[0] + s[1]) // 2], feats[(merged[-1][0] + merged[-1][1]) // 2]) < SAME_SCREEN:
            merged[-1] = (merged[-1][0], s[1])
        else:
            merged.append(s)

    # 4. reference features
    refs = []
    if args.refs:
        for p in sorted(Path(args.refs).glob("*.png")):
            refs.append((p.name, feature(Image.open(p))))

    # 5. build screen list, extract full-res frames
    screens, kept_feats = [], []
    for n, (a, b) in enumerate(merged, 1):
        mid = (a + b) // 2
        t = mid / args.fps
        f = feats[mid]
        same_as = None
        for j, kf in enumerate(kept_feats):
            if dist(f, kf) < SAME_SCREEN:
                same_as = j + 1
                break
        matches = sorted(({"ref": r, "dist": round(dist(f, rf), 4)} for r, rf in refs),
                         key=lambda m: m["dist"])[:3]
        name = f"{n:02d}_t{int(t // 60):02d}m{t % 60:04.1f}s.png"
        run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video),
             "-frames:v", "1", str(frames_dir / name)])
        screens.append({
            "n": n, "file": name, "t": round(t, 2), "t_label": fmt_t(t),
            "start": round(a / args.fps, 2), "end": round((b + 1) / args.fps, 2),
            "hold_s": round((b - a + 1) / args.fps, 2),
            "same_as": same_as, "matches": matches,
        })
        kept_feats.append(f)

    sheets = contact_sheets(screens, frames_dir, out)
    meta = {"video": str(video), "duration_s": round(duration, 2), "has_audio": has_audio,
            "fps_sampled": args.fps, "min_hold_s": args.min_hold,
            "refs": args.refs, "contact_sheets": sheets, "screens": screens}
    (out / "timeline.json").write_text(json.dumps(meta, indent=2))

    lines = [f"# Timeline: {video.name}", "",
             f"Duration {fmt_t(duration)}, {len(screens)} stable screens, audio: {'yes' if has_audio else 'no'}.",
             "Ref match = pixel similarity hint (lower dist = closer; same app and resolution: < 0.05 is usually the same screen; distinct reference screens are >= 0.06 apart).", "",
             "| # | Time | Hold | Revisit of | Best ref match (dist) | Frame |", "|---|---|---|---|---|---|"]
    for s in screens:
        best = ", ".join(f"{m['ref']} ({m['dist']})" for m in s["matches"][:2]) or "—"
        lines.append(f"| {s['n']} | {s['t_label']} | {s['hold_s']}s | "
                     f"{'#%d' % s['same_as'] if s['same_as'] else ''} | {best} | frames/{s['file']} |")
    (out / "timeline.md").write_text("\n".join(lines) + "\n")
    print(f"{len(screens)} screens -> {out}")
    print("contact sheets:", ", ".join(sheets))


if __name__ == "__main__":
    main()
