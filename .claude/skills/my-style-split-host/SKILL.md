---
name: my-style-split-host
description: "Style riêng SPLIT HOST của kênh Trinh Hao IT: talking head chia đôi, host quay thật ở nửa dưới, bằng chứng thật ở nửa trên (ảnh web/GitHub, zoom số sao, quay cuộn và bấm, terminal chạy thật) do Claude tự lấy bằng tools/capture.mjs; caption 1 từ, CTA 'Comment [TỪ KHÓA]' full mặt. Use when the user says 'style split', 'style chia đôi', 'talking head chia đôi', 'style split host', 'video giới thiệu tool có mặt mình', 'làm như video 5 plugin', 'N công cụ / N repo / N plugin' with their face on camera, or asks for a tool/repo intro reel where Claude fetches real screenshots, recordings and numbers. Khác my-style-ui-grid (không lộ mặt, UI tự dựng) và my-style-paper-host (host tách nền đứng trên nền giấy)."
---

# Style SPLIT HOST: host thật ở dưới, bằng chứng thật ở trên

Talk to the user in Vietnamese, plainly. Saved on 2026-12-04 from 3 reference reels (two English/Vietnamese "5 plugins" reels and a Vietnamese single-tool reel).
Render with free, local HyperFrames only, no HeyGen or paid services. PATH must start with `<ROOT>\tools\runtime\bin`.

Files next to this one:
- `style-card.md`: core rules vs. per-video options, palette, type, layout in px, highlight formula, script shape. **Read it fully before building.**
- `template/`: a working 21.5 s project (topic: whisper.cpp, all illustrations real). Copy the whole folder, then rewrite it.
  - `index.html`: root 1080×1920, tokens and shared classes (`.title .trk .dots .win(.night) .bar .sel .hl .stat .pills .pill .term`),
    screen recordings as root `<video>`s placed over their window, the host (split + full copies) and **`MODES`** = when the host is split / full / off.
  - `compositions/hook.html` (title + real page in a selection frame), `step1.html` (tracker → zoom into the real Star button, highlight, counter → real click recording + pills),
    `step2.html` (terminal replaying a real run + result chip), `dark.html` (dark scene, real README scroll), `cta.html` (channel name corner), `captions.html` (generated).
  - `shots.json` + `tools/capture.mjs`: **Claude fetches the illustrations itself** (see below).
  - `lines.txt` + `tools/build_captions.py`: one-word captions; per-line mode `split|low|full|dark`; `[box]`, `*serif*`, `**blue**`.
- `sample.mp4`, `sheet.png`: the rendered template, the look to match.
- Research: `<ROOT>/styles/split-host/` (`ANALYSIS.md` per ref, `WORKFLOW.md` with the 3-ref comparison table, `refs/`, `analysis/`).

## Claude tự lấy minh họa thật

`node tools/capture.mjs shots.json assets` (inside the project) writes into `assets/` and merges `assets/facts.json`:
- `github` `{repo}` → stars, forks, license, description, latest release, date fetched (GitHub public API).
- `shot` `{url, marks:{key: "css" | {text:"Star"}}}` → `<name>.png` (1280×860 CSS px at DPR 1.5, light theme) + the marked elements' boxes, to draw the blue highlight exactly there.
- `scroll` `{url, dy, sec}` and `click` `{url, target, waitUrl, after}` → `<name>.mp4`, recorded **frame by frame** (smooth, repeatable) with a visible cursor that really moves and really clicks.
- A real command: run it here, save the output (`assets/run.txt`), and paste that exact output into the terminal scene.
Uses puppeteer-core from HyperFrames' npx cache and Playwright's Chromium (both already on this machine). Public pages only: no logging in, no Instagram/X/Facebook scraping.
Never claim a number you did not fetch; put the source on screen (`.src`) and keep `facts.json` with the date.

## Make a new video

1. If missing, ask once: topic (or tools/repos), list of N or one tool, host footage and voice ready or not, CTA keyword.
2. Research the tools (web, GitHub). Write the script in the card's shape, in the user's own words. Never copy a reference reel's script, even translated.
3. Copy `template/` to `<ROOT>\projects\<slug>\hf\`. Write `shots.json` (one shot + one action per item; the click/scroll that best proves the sentence), run `capture.mjs`, look at every PNG/MP4 (contact sheet) before using it.
4. Host footage: put it in `assets/host.mp4`, swap the two host `<img>` for the `<video>`s in the comment in `index.html` (split copy keeps the sound). Cut pauses first (`ffmpeg-skill`, silence removal; target 0 gaps > 0.3 s).
5. Timing: transcribe the cut voice with `whisper-cpp` (`-l vi -ml 1 -oj`, model small), fix names by hand (whisper hears "Claude" as "Cloud", "DeepSeek" as "Nipstick"), write `lines.txt` 1:1 with the tokens and run
   `python tools/build_captions.py lines.txt --words <json>`. No voice yet: `@seconds` per line + `@end`, then `python tools/build_captions.py lines.txt`.
6. Set `MODES` in `index.html` to match the caption modes; one composition per item (`stepN.html`, full-length, own ids); time each beat to the word that names it (comment word + time above the tween); film length on the root and every mount.
7. Highlights: compute from `facts.json` marks with the card's formula. Counters animate to the fetched number. Hold every pill/chip ≥ 0.5 s + 0.3 s a word.
8. Music bed: quiet (`data-volume` ≈ 0.12), whole mix −14 LUFS (`ffmpeg-skill` loudnorm).
9. `node "<ROOT>/.claude/skills/hyperframes/scripts/plugin-cli.mjs" check`, fix errors (allowed warnings: host frame bleeding off the bottom, the terminal's long text, silent film before music). `snapshot --at ...`, compare with `sheet.png`, then `render --fps 30 --output <name>.mp4`.
10. Send the MP4 and say in Vietnamese what each scene proves and where each number came from.

- **Funny gags (only when the user asks):** the 12 gags of `my-style-funny-face` can go over this style via `<ROOT>/.claude/skills/my-style-funny-face/tools/add_gags.py`, quiet by default. Never add them unasked.

## Never
A second accent colour, invented or stale numbers, illustrations from a reference reel, a reference creator's words (translated or not), handle or footage, logging into sites or scraping social media,
captions of more than one word at a time (a `[boxed phrase]` is the only exception), paid HyperFrames or HeyGen features, uploading the user's voice or footage anywhere.
