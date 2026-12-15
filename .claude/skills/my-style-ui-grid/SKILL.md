---
name: my-style-ui-grid
description: "Style riêng UI GRID của kênh Trinh Hao IT: explainer công cụ không lộ mặt trên trang lưới sáng, UI tự dựng theo lời (cửa sổ app, terminal gõ, chip, bộ đếm, sơ đồ), caption từng chữ trên một dòng, số chương xanh lớn, ảnh tròn host + tên 'Trinh Hao IT' ở góc dưới. Use when the user says 'style UI', 'style ui grid', 'style plugin', 'style giống video plugin', 'style lưới giấy', 'làm theo style UI đã lưu', or asks for a list / 'N tools' / workflow / tutorial reel in this saved style, on their topic, script or voice-over. Không lộ mặt (host chỉ là ảnh tròn ở góc); nếu host quay thật trên camera thì dùng my-style-split-host."
---

# Style UI GRID — trang lưới, UI tự dựng, mặt + tên kênh ở góc

Talk to the user in Vietnamese, plainly. Saved on 2026-12-03 after a frame-by-frame rebuild of a reference reel (ref-2) that the user approved.
Render with free, local HyperFrames only — no HeyGen or paid services.

Files next to this one:
- `style-card.md` — palette, type, layout, motion and script rules with exact numbers. **Read it fully before building.**
- `template/` — a working 25 s HyperFrames project in this style (topic "3 lệnh Git"): copy the whole folder, then rewrite it.
  - `index.html`: root (720×1280, 30 fps), design tokens, shared classes (`.num .pill .ico .official .win .dark .tb .ml .chip(.blue/.green/.red/.ink/.mono) .cursor`), grid floor, mounts.
  - `compositions/hook.html` (terminal types, slots fill), `ch1.html` (file list → stash chip → back), `ch2.html` (commit rail + probe + step counter),
    `ch3.html` (dark log, highlight, typed fix command, counter up/down), `outro.html` (CTA button + cursor + DM card),
    `tracker.html` (edit the `CH` array), `avatar.html` (the host's photo `assets/host.png`, side switches), `captions.html` (generated).
  - `lines.txt` + `tools/build_captions.py` — captions with `**bold**`, `*serif*`, `[boxed]`; manual `@seconds` timing or `--words` whisper JSON.
  - `tools/make_grid.py` — regenerates `assets/grid.svg`.
- `sample.mp4`, `sheet.png` — the rendered template, the look to match.
- Research behind it: `<ROOT>/styles/ui-grid/` (`STYLE.md` measured across 3 reels, `refs/`, `analysis/` with transcripts and stills).
- More recipes (node hub with dashed links, chat bubbles, checklist with status flip, scan + SQL-flag + strike/fix, shield, recommend cards, read-only frame,
  icon row with FREE tags, token bars): `<ROOT>\projects\ref2-rebuild\hf\compositions\*.html`. Copy the **mechanics** only — that project holds the
  reference creator's words and icon crops, which never go into the user's videos.

## Channel brand — Trinh Hao IT (@itlamcontent)

Every video carries the channel's identity (kit: `<ROOT>/library/brand/BRAND.md`):
- **Hook title, 3 tiers** (`.bt` classes, already in index.html, used in `hook.html`): ink lead-in line with the subject underlined in the brand gradient
  → big Be Vietnam Pro 900 payoff filled with the orange→magenta→electric-blue gradient → blue-to-indigo pill with `<em>` emphasis. Same look for thumbnails.
  Keep the colours, never add outlines, caps-condensed fonts or letter shadows (the user rejected that look).
- **Avatar:** `library/brand/host-avatar.png` (already `template/assets/host.png`) in the round blue ring. Never a cartoon.
- **Name corner:** "Trinh Hao IT" (Be Vietnam Pro 800) + "@itlamcontent" (mono, blue) + a short brand-gradient bar sit in the **opposite** bottom corner and swap sides with the avatar (`MOVE()` in `avatar.html` does both).
- **Outro DM card** header: host photo + "Trinh Hao IT" + "@itlamcontent".
- The page/UI palette stays the style's (blue `#3b6fd8` accent); the brand gradient lives only in the title.
- `check` may report `font_family_without_font_face` for Be Vietnam Pro: a false alarm here, the renderer resolves it (verify in a frame).

## Make a new video

1. If missing, ask once: topic or script, how many items, voice-over file or not, Length follows the script (≈ 5–10 s per item + 3 s hook + 3–4 s outro).
2. Copy `template/` to `<ROOT>\projects\<slug>\`. Write the script in the shape of the style card (hook → `Một/Hai/Ba…` → CTA).
3. **Timing source:**
   - With a voice-over: put it in `assets/`, uncomment the `<audio>` in index.html, transcribe with the `whisper-cpp` skill (word timestamps, `-oj -ml 1`), then write `lines.txt` so its words match the tokens 1:1 and run `python tools/build_captions.py lines.txt --words <json>`. A boxed phrase with a space counts as several tokens — box single words in that mode.
   - No voice yet: `@seconds` per line and `@end`, `python tools/build_captions.py lines.txt`.
   Then every visual beat is timed to the word that names it (comment the word and time above each tween, as the template does).
4. One composition per chapter (`chN.html`, wrapped in its own uniquely-named `.layer`, full-length `data-start=0`); set the film length on the root, every mount, `avatar.html` `DUR`, and the `tracker.html` `CH` spans.
5. Each chapter: numeral → pill (icon tile: an inline white SVG on blue, or the real tool logo via `media-use`) → one stage that proves each sentence (window/diagram/chips) → `OUT()` the whole layer before the next numeral.
6. Rules that bit us: `E()` must reset `x:0`; use `fromTo` so seeking works; no `tl.call` for text; no random/Date; ids unique across all compositions; hold every chip/line ≥ 0.5 s + 0.3 s/word, the closing card ≥ 2 s.
7. Check and render (PATH must start with `<ROOT>\tools\runtime\bin`):
   `node "<ROOT>/.claude/skills/hyperframes/scripts/plugin-cli.mjs" check` then `... render --fps 30 --output <name>.mp4`.
   Fix errors; tiny mono labels flagged as "below floor" are texture and may stay. Make a contact sheet with ffmpeg and look at it beside `sheet.png` before sending.
8. Send the MP4 to the user and summarise in Vietnamese what each chapter shows.


- **Funny gags (only when the user asks for them):** never add them on your own. When asked, the host's head can do any of 12 gags over this style's own page and colours: kick or spin as a chapter transition; bonk, punch, anvil; squeeze, hearts, love-eyes, kiss; shock, peek, dance. Use `<ROOT>/.claude/skills/my-style-funny-face/tools/add_gags.py` (gag menu and doses per video type: "Gags inside another style" in that skill). Set `--gag-1/2/3/love/ink` to this style's colours. Sounds are quiet by default (master volume 0.45).

## Never
A second accent colour, camera moves or shake, hard cuts inside a chapter, captions longer than one line, the reference creator's avatar / handle / wording / icon crops,
paid HyperFrames or HeyGen features, uploading the user's voice or footage anywhere.
