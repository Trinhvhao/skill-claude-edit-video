---
name: my-style-card-fx
description: "Bộ hiệu ứng CARD FX của kênh Trinh Hao IT: 17 hiệu ứng đặt lên khoảnh khắc bất kỳ của video nói (talking head), theo tên hoặc Claude tự chọn làm điểm nhấn; tools/fx.py tách nền host, canh theo lời, thêm SFX nhỏ, render HyperFrames. Tên hiệu ứng: Quỹ đạo/orbit, Tường tranh/couch wall, Thế giới UI/UI world, Phá khung/frame break, Zoom số/digital zoom, Khung điện thoại/phone mock-up, Checklist, Tường báo/headline wall, Zoom xuyên cắt/zoom-through cut, Biểu đồ mọc/chart grow, Lùi lộ khung/pull-back reveal, Phông xanh/green screen, Giấy cắt/paper cut, Nét vẽ rung/doodle boil, Vertigo, Bìa tạp chí/cover story, Chữ kính/glass type. Use when the user names one of these effects, says 'card fx', 'hiệu ứng talking head', 'thêm điểm nhấn', 'thêm hiệu ứng cho video nói', 'làm video showcase hiệu ứng', or asks to make a talking-head video less boring."
---

# CARD FX: 17 hiệu ứng cho video talking head

Talk to the user in Vietnamese, plainly. Built on 2026-12-05 from the Instagram reel `DfgiBYTIUmV`
(research: `<ROOT>/styles/card-fx/ANALYSIS.md`). Render with free local HyperFrames only, never HeyGen.

Files:
- `tools/fx.py`: the only entry point. `python -I tools/fx.py <spec.json> [--render]`.
- `tools/fxlib.py`: the 17 effects (markup, GSAP, sound, defaults). Edit an effect here and every video gets it.
- `tools/page.html`: the page for both layouts. It holds the scene transitions, the showcase header, the effect list and the end card.
- `assets/sfx/` (+ `CREDITS.md`), `assets/fonts/`.
- `sample.mp4`, `sheet.png`: the 17 effects in the showcase layout. This is the look to match.

## Two layouts
- **`reel`** (the normal case): the whole source plays full-frame 9:16 with its own sound. Each effect plays over its window, starting from the plain frame. It fades back to the base video in the last 0.22 s, so it reads as an accent rather than a cut.
- **`showcase`**: only the windows, back to back, on the grid page. Above them sit the title and the effect list with a progress fill; each effect has its badge and name pill, and an end card closes the video. Use it for "khoe hiệu ứng" videos.

## Spec (spec.json)
```json
{ "source": "D:/.../raw.mp4", "out": "<ROOT>/projects/<slug>", "layout": "reel", "lang": "vi", "volume": 0.5,
  "effects": [
    {"fx": "checklist", "from": 12.4, "to": 16.9, "title": "3 BƯỚC",
     "items": [{"text": "Cài đặt", "at": "@cài"}, {"text": "Chạy thử", "at": "@chạy"}, {"text": "Xuất video", "at": "@xuất"}]},
    {"fx": "zoom-through", "from": 31.0, "to": 33.2}
  ] }
```
- `from`/`to` are seconds on the **source** clock. Times inside an effect are seconds from `from`, or a cue:
  - `"@word"`: when that word is said in the window. `"@word#2"` is the second time it is said; `"@word+0.2"` adds an offset.
  - If a cue word is not heard, the run stops and prints the words whisper heard in that window.
- `fx` takes the English id, the Vietnamese name with or without accents (`"Phá khung"`, `"pha khung"`), or the effect's number in the showcase (1–17, the order of the table below, e.g. `"4"`). The user may say "effect số 4" because the sample video numbers them.
- Horizontal sources are cropped to 9:16 around the person (RVM finds them). Pass `crop_x` to force the crop centre.
- Outputs: `<out>/hf/` is the HyperFrames project, `<out>/work/resolved.json` holds every effect's final params and the head position, and `--render` writes `<out>/<slug>.mp4`.
- Re-runs are cached: only changed windows are cut and cut out again.

## The 17 effects and their params (all optional)
| id | Tên | Cut-out | Params (defaults are sensible) | Good for |
|---|---|---|---|---|
| `orbit` | Quỹ đạo | – | `icons` (play, burst, heart, note, star, chat, bolt), `speed` | hook, intro, "kênh này nói về…" |
| `couch-wall` | Tường tranh | ✓ | `posters` [[x,y,w,h,css-bg,icon]…] | personal story, "ở nhà tôi…" |
| `ui-world` | Thế giới UI | – | `app`, `file`, `prompt`, `chips`, times `chip type0 type1 send done` | "tôi chỉ cần gõ…", AI/tool demos |
| `frame-break` | Phá khung | ✓ | `at`, `inset` [top, side, bottom] | strong claim, breaking a rule |
| `digital-zoom` | Zoom số | – | `zooms` [{at, z}] | emphasis words, punchline |
| `phone` | Khung điện thoại | – | `handle`, `caption`, `likes`, `comments`, `ui`, `tap`, `hearts` | talking about social, views, followers |
| `checklist` | Checklist | – | `title`, `items` [{text, at}] | lists, steps, "3 điều" |
| `headline-wall` | Tường báo | ✓ | `clips` [{text, sub, at, pos:[x,y,w]}] | news, quotes, "mọi người nói…" |
| `zoom-through` | Zoom xuyên cắt | – | `at` (zoom start), `cut`, `word` | **transition** at an idea change, on the last 1 s before a cut |
| `chart-grow` | Biểu đồ mọc | – | `label`, `value`, `prefix`, `suffix`, `badge`, `c0`, `c1` | any number, growth, results |
| `pull-back` | Lùi lộ khung | – | `app`, `file`, `tracks`, `pb` | "video này được dựng bằng…", behind the scenes |
| `green-screen` | Phông xanh | ✓ | `bg` (space, sunset), `at`, `label1`, `label2`, `prop` ("shark"), `shark` | imagination, "tưởng tượng…", a place |
| `paper-cut` | Giấy cắt | ✓ + viền | `slap` | childhood, memories, crafty topics |
| `doodle-boil` | Nét vẽ rung | ✓ + viền | `word`, `at`, `crown star heart lines arrow` | feelings, fun, "chill", reactions |
| `vertigo` | Vertigo | ✓ | `color`, `color2` | realisation, "điều quan trọng nhất là…" |
| `cover-story` | Bìa tạp chí | ✓ | `title`, `issue`, `date`, `number`, `lines` [{text, at}], `quote`, `quote_at`, `n_at`, `band`, `band_at` | personal brand, "tôi là ai", intro |
| `glass-type` | Chữ kính | ✓ | `text`, `at`, `y`, `chips` [{text, at, x, y}] | one key word, a big statement |

Windows: 2.5–5.5 s. `ui-world`, `pull-back` and `phone` need at least 2.8 s. `zoom-through` works best in the last ~1 s before an idea change.
Cut-out effects need one person against a plain-ish background. On a busy background, check the edge in a snapshot before rendering.

## When the user names an effect
Use exactly that effect on the moment they point to, or on the line where it fits best if they name none. Then say which second it covers.

## When Claude picks accents itself
Do this when the user says "thêm điểm nhấn", "cho bớt nhàm", "làm cho sinh động", or "dùng card fx" without naming effects.
1. Transcribe the whole video with `whisper-cpp` (`-ml 1 -sow` for word times). Read it and find:
   - the hook (first 3 s);
   - lists;
   - numbers;
   - strong claims;
   - idea changes;
   - the CTA.
2. Dose: **1 effect per 8–12 s** of video, never two in a row, and keep at least 3 s of plain talking between them. A 60 s video gets 5–7.
3. Matching:

   | Moment | Effect |
   |---|---|
   | hook | `orbit`, `cover-story` or `glass-type` |
   | list | `checklist` |
   | number | `chart-grow` |
   | claim | `frame-break`, `vertigo` or `digital-zoom` |
   | quote or "people say" | `headline-wall` |
   | tool or AI | `ui-world` or `pull-back` |
   | social | `phone` |
   | feeling | `doodle-boil` |
   | place or imagination | `green-screen` |
   | idea change | `zoom-through` |

   Don't repeat an effect in one video unless it is `digital-zoom` or `zoom-through`.
4. Land every reveal on a word (`@word`). Keep on-screen text short: 1–4 words, Vietnamese for the user's videos.
5. Tell the user the list: time → effect → why, so they can swap any.

## Inside another saved style
The effects need talking-head footage of the host. In Paper Host or Funny Face videos built from the user's own footage, run `fx.py` with `layout: reel` on the raw clip first. Then use the output as the host clip. Never put effects on a faceless video (UI Grid, Pixel Mosaic).

## Check and render
1. Run `fx.py spec.json`.
2. Run `node "<ROOT>/.claude/skills/hyperframes/scripts/plugin-cli.mjs" check --json` in `<out>/hf`. Lint and runtime must be clean; the contrast and safe-zone warnings from the list text are expected.
3. Take snapshots at each effect's peak (`snapshot --at …`) and look at them. Check:
   - doodle and checklist positions against the face;
   - the cut-out edge.
4. Run `fx.py spec.json --render`, or the CLI `render -o …`. Then send the MP4.
5. Sound: SFX are quiet (`volume` 0.5). `ding` and `whistle-down` are CC BY: put `assets/sfx/CREDITS.md` lines in the description when they are used.

## Rules that bit us
- The showcase layout is measured from the reference frame (1080×1920):
  - title lines at y 96 and 200, fitted to ≤960 px wide;
  - list rows 28 px with a 36 px pitch from y 302, columns at x 88 and 553;
  - card scaled 0.57 at 232,670 (616×1095);
  - pill at y 1731, avatar at 879,1635.
  Keep these numbers. With the earlier, bigger card and tiny list, the video looked cropped on Instagram.
- Always export at 1080×1920, 9:16. Instagram's feed preview crops to 4:5 (y 285–1635) and the grid to 3:4, but the reel itself plays in full. Keep faces and key text inside y 285–1635.
- Never cut a window on the source's own burned-in titles or B-roll inserts. Check a contact sheet of each window first; the reference test had a board close-up and a title card that broke the cut-out.
- Use `fromTo` with `immediateRender:false` everywhere. Tween `clip-path` with `fromTo` and full `inset(t r b l round R)` strings, because GSAP cannot interpolate a shortened computed value.
- A `.clip` video is never tweened with display or visibility. Fade it with opacity, or wipe it with `clip-path`.
- Never put a CSS transform on an element GSAP moves, except `.slot` (layout only) and the tapes.
