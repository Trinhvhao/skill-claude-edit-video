"""Turn a portrait photo into the bobble-head sticker used by this style (assets/head.png).

1. Background removed locally with `hyperframes remove-background` (free, runs on this machine).
2. Cropped around the head (you give the box, or it guesses from the cut-out's opaque area).
3. An ellipse mask trims the collar/shoulders so only head + a bit of neck remain.
The white sticker outline and drop shadow are CSS (see #hs img in index.html), not baked in.

Usage (PATH must start with <ROOT>/tools/runtime/bin):
    python tools/make_head.py <photo> [--crop W:H:X:Y] [-o assets/head.png]
Default host photo: library/brand/host-photo.png  ->  --crop 420:570:192:40 (already done: library/brand/host-head.png).
Look at the result on a coloured background before using it:
    ffmpeg -f lavfi -i color=c=0x22cc66:s=420x570 -i assets/head.png -filter_complex overlay -frames:v 1 check.png
"""
import argparse, struct, subprocess, sys, tempfile
from pathlib import Path

def _find_cli():
    """Find hyperframes plugin-cli.mjs by walking up from this file and from the cwd (works after template/ is copied into projects/<slug>/)."""
    rel = Path(".claude/skills/hyperframes/scripts/plugin-cli.mjs")
    for start in (Path(__file__).resolve().parent, Path.cwd().resolve()):
        for d in (start, *start.parents):
            if (d / rel).exists():
                return str(d / rel)
    raise SystemExit("plugin-cli.mjs not found: run from inside the workspace that has .claude/skills/hyperframes")
CLI = _find_cli()
ap = argparse.ArgumentParser()
ap.add_argument("photo")
ap.add_argument("--crop", help="W:H:X:Y box around the head in the photo; default = guessed")
ap.add_argument("-o", "--out", default="assets/head.png")
a = ap.parse_args()

tmp = Path(tempfile.mkdtemp()) / "cut.png"
subprocess.run(["node", CLI, "remove-background", a.photo, "-o", str(tmp)], check=True)

if a.crop:
    w, h, x, y = map(int, a.crop.split(":"))
else:
    # guess: opaque bounding box; the head is the top ~70 % of its height, ~55 % of its width, centred
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", str(tmp)], capture_output=True, text=True, check=True).stdout.strip()
    W, H = map(int, probe.split(","))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(tmp), "-vf", "alphaextract", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                         capture_output=True, check=True).stdout
    ys = [r for r in range(H) if max(raw[r * W:(r + 1) * W]) > 128]
    top, bot = ys[0], ys[-1]
    h = int((bot - top) * 0.72); w = int(h * 0.74)
    x = max(0, W // 2 - w // 2); y = max(0, top - 10)
    print(f"guessed crop {w}:{h}:{x}:{y} (pass --crop to adjust)")

cx, cy, rx, ry = w / 2, h * 0.48, w * 0.49, h * 0.51
mask = f"alpha(X,Y)*clip((1-(pow((X-{cx})/{rx},2)+pow((Y-{cy})/{ry},2)))*25,0,1)"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-vf",
                f"crop={w}:{h}:{x}:{y},format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='{mask}'",
                "-update", "1", a.out], check=True)
print("head ->", a.out, f"({w}x{h}); set #h width/height in index.html to keep this ratio")
