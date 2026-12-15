---
name: my-style-pixel-mosaic
description: "Style riêng PIXEL MOSAIC của kênh Trinh Hao IT (the user's saved 'Pixel-mosaic UI explainer'). A vertical 9:16 faceless tech explainer: a heavy geometric headline built word by word at the top, a key word that slams in huge in a blue gradient, clean UI cards that tick, count and stamp themselves, on a pixel-mosaic floor that flips light/dark with a pixel-skyline wipe, and cards that assemble and shatter into square pixels. Use when the user says 'style pixel', 'style riêng của tôi', 'style mosaic', 'làm theo style đã lưu', 'dùng style hôm trước', or asks to make a reel/short/explainer in their saved style, on a new topic or over their own footage or script."
---

# Style PIXEL MOSAIC — sàn pixel sáng/tối, chữ xanh đập mạnh

Talk to the user in Vietnamese, plainly. This style was copied on 2026-12-03 from an Instagram reel and is now theirs.

Files next to this one:
- `style-card.md`: the measured style (palette, type, timings, layout, signature moves). Read it fully before building.
- `template/index.html`: a working 15 s HyperFrames composition in this style (topic "3 giây đầu"). Copy it into the new project and rewrite its content. It already contains the helpers: `words()` (word-by-word headline that re-centres), `punch()` (the slam word), `assemble()` / `shatter()` (pixel card in/out), `count()`, the mosaic canvases and the skyline wipes (`#sky1` light to dark, `#sky2` dark to light).
- `sample.mp4`: the rendered example, to compare against.
- Research: the reference reel and frame sheets are in `<ROOT>/styles/pixel-mosaic/` (`refs/`, `analysis/`); the first demo project is `<ROOT>/projects/pixel-mosaic-demo/`. Never put the reference's frames, logo or words in a new video.

## How to make a new video

1. Ask one short question if missing: topic or script, and length (default 15–30 s). Footage of the user, or faceless?
2. Make the project at `<ROOT>/projects/<topic-slug>/` and copy `template/index.html` there.
3. Plan beats: one idea per beat, 2–5 s each, alternating light and dark floors. Each beat = headline (max ~10 words, 2–3 lines, blue gradient `.b` on the payoff words) + one UI card that proves the line (stat with a counter, review with stars, checklist, draft with a red stamp, code/prompt window). At most one punch word per beat, on the key word.
4. Rewrite the HTML: new `.headline` words, new cards, new timeline times. Keep the rules: every timed element is a `.clip` with `data-start`/`data-duration`; animate children only; no transforms in CSS on tweened elements; no Math.random/Date.now (use the `H()` hash); root `data-duration` = length.
5. Font: Montserrat 700/800 for type (handles Vietnamese), JetBrains Mono for UI labels.
6. Render and check with HyperFrames: read the `hyperframes` skill for the snapshot and render commands (PATH must start with `<ROOT>/tools/runtime/bin`). Free local HyperFrames only, no HeyGen. Snapshot first, compare against `sample.mp4` and the style card, fix, then render the MP4.

## With the user's own footage

The original style has no person. If they bring talking-head footage, offer one of:
- **Graphics only:** render the beats as above, to cut between their shots.
- **Footage in a card:** their clip sits inside a rounded UI card (like the `.thumb`) on the mosaic, headline on top.
- **Overlay:** their footage full frame on the lower ~60 %, the mosaic band with headline and punch word across the top.
Get the transcript with the `whisper-cpp` skill so headline words land on the spoken words.


- **Funny gags (only when the user asks for them):** never add them on your own. When asked, the host's head can do any of 12 gags over this style's own page and colours: kick or spin as a chapter transition; bonk, punch, anvil; squeeze, hearts, love-eyes, kiss; shock, peek, dance. Use `<ROOT>/.claude/skills/my-style-funny-face/tools/add_gags.py` (gag menu and doses per video type: "Gags inside another style" in that skill). Set `--gag-1/2/3/love/ink` to this style's colours. Sounds are quiet by default (master volume 0.45).

## Never

More than one accent colour (blue; red only for "wrong"), camera moves or shake, emoji, the original reel's logo, mascot, words or footage.
