---
name: my-style-funny-face
description: "Style riêng FUNNY FACE của kênh Trinh Hao IT: mặt host tách nền thành nhân vật hoạt hình bị 'hành' (nảy, búa, đấm, đá văng vào camera làm chuyển cảnh), chữ BONK!/POW!, rung màn hình, SFX hoạt hình. Có menu 12 gag (tools/add_gags.py) đặt lên video của style khác, chỉ khi được yêu cầu, tiếng nhỏ mặc định. Use when the user says 'style hài', 'style funny', 'mặt bị đánh', 'bị hành', 'đá văng chuyển cảnh', 'style mặt nhảy', 'làm theo style hài đã lưu', 'thêm hiệu ứng vui nhộn', 'bóp mặt', 'thả tim', 'hôn gió', 'giật mình', or asks for a comedic reel/transition with their own face."
---

# Style FUNNY FACE: mặt sticker bị "hành", cú đá làm chuyển cảnh

Talk to the user in Vietnamese, plainly. Saved on 2026-12-03 from the user's own idea ("mặt tôi nhảy này kia, bị đánh đập các kiểu, đá sang, lồng ghép chuyển"). The user approved the test and its sound ("Đã rồi").
Render with free, local HyperFrames only, never HeyGen or paid services.

Files next to this one:
- `style-card.md`: palette, sizes, every move with its numbers, and the sound map. **Read it fully before building.**
- `template/`: a working 12 s HyperFrames project. Copy the whole folder, then rewrite it.
  - `index.html`: everything is in one file. It holds:
    - the helpers `SQUASH()`, `SHAKE()`, `BURST()` and `LINE()`;
    - six beats: drop and bounce, hammer, punch, kick into the camera (the transition), tumble back in with shades and a dance, and the fly-across wipe to the end card;
    - the `<audio>` cues, one per hit.
  - `assets/head.png`: the host's cut-out head. The same file is `library/brand/host-head.png`.
  - `assets/sfx/*.wav`: the cartoon sound kit, already trimmed and levelled. `CREDITS.md` lists the CC BY credits to put in the video description.
  - `assets/fonts/`: Manrope, including Vietnamese.
  - `tools/make_head.py`: makes a new head sticker from any portrait. It removes the background locally, crops, and masks it to an ellipse.
- `sample.mp4`, `sheet.png`: the rendered template, the look to match.
- Research notes: `<ROOT>/styles/funny-face/NOTES.md`.

## Make a new video

1. If anything is missing, ask once: the topic or script, and whether the face is cut into a talking video or the clip is a standalone gag. Length follows the script: about 1.5–2 s per hit, plus 2 s of hook and 2 s for the end card.
2. Copy `template/` to `<ROOT>\projects\<slug>\`. Rewrite the caption lines (`#l1…`) and the end-card text. Keep the lines short; one line on screen at a time.
3. **Standalone gag:** re-time the beats. Each hit gets its burst word, a `SHAKE`, and its sound at the same second. Leave a short reaction after each hit: dizzy stars, the slide back.
4. **Inside a talking video:**
   - Put the clip in `assets/`, play it as a muted `<video>` in the background layer with its sound as one `<audio>` on the same file, and run the head beats over it.
   - Use the **kick** wherever the talk changes idea. At ×9 the head covers the frame, so the cut to the next clip goes under it (a hidden cut).
   - Transcribe with `whisper-cpp` and land hits on the words that deserve them.
5. A different photo or expression? Run `python tools/make_head.py <photo> --crop W:H:X:Y`, then check the result on a green background. Use the user's own photos only.
6. Rules that bit us:
   - Never put a CSS transform on an element GSAP moves. The head is `#h` (position, spin, scale) wrapping `#hs` (squash only).
   - A full-frame wipe that the head must fly over has to live inside `#stage`, next to the head. `#stage` gets a transform from `SHAKE`, which creates its own stacking layer.
   - Place emoji props by snapshot. A glyph's visual centre is not its box centre, so check the hammer on the top of the head at the impact frame.
   - Use `fromTo` with `immediateRender: false` for repeats, and no random values.
7. Check and render. PATH must start with `<ROOT>\tools\runtime\bin`. Run `node "<ROOT>/.claude/skills/hyperframes/scripts/plugin-cli.mjs" lint`, then `... snapshot --at <every hit> --no-end -o snaps` and look at each hit. Then run `... render . --fps 30 -o <name>.mp4`.
8. Check the sound by its waveform: the loud peaks must sit on the hit frames. Send the MP4 and list the CC BY credits the description needs.

## Gags inside another style (UI Grid, Pixel Mosaic, Paper Host…): only on request

**Add gags only when the user asks for them** ("cho vui nhộn", "thêm hiệu ứng hài", "đá chuyển cảnh", "thả tim", names a gag...). Never add them on your own to a video in another style. If the user asks for "vui nhộn" without saying which, pick from the menu by video type (below) and say which gags you used and where, so they can swap them.

The gags work as a layer **with no background** on top of any project: the page, grid and colours stay the host style's.

### Menu: 12 gags
| Type | Tiếng Việt | What happens | Default word | Good for |
|---|---|---|---|---|
| `kick` | đá văng | kicked INTO the camera, covers the frame | BỐP! | chapter change (transition) |
| `spin` | xoáy | whirls faster and grows until it fills the frame | — | softer transition, "next topic" |
| `bonk` | búa gõ | hammer flattens the head, dizzy stars, pops back | BONK! | "mistake!", a dumb idea |
| `punch` | đấm bay | glove punches the head out of the frame | POW! | throwing out a wrong idea |
| `anvil` | tạ đè | "1 TẤN" weight drops, pancake, boing back | RẦM! | heavy news, a crushing number |
| `squeeze` | bóp mặt | two hands squeeze the cheeks x3, squeak, blush | BÓP! | cute, teasing, "dễ thương quá" |
| `hearts` | thả tim | happy wiggle, blush, hearts float up | — | thanks, "yêu", follow ask |
| `love-eyes` | mắt yêu | heart eyes beat twice, blush, head tilt | — | showing a tool or result they love |
| `kiss` | hôn gió | leans in, kiss mark slams onto the lens | CHỤT! | outro, thank-you, flirty hook |
| `shock` | giật mình | jumps with a stretch, "!" and a sweat drop | HẢ?! | surprising fact, plot twist |
| `peek` | ló đầu nói | slides in from the side, says `say` in a bubble | — | asides, "psst", follow reminder |
| `dance` | ăn mừng | shades on, bounces to the beat, confetti | YEAH! | done, success, end card |

Every gag's `t` is its main beat: the blow, the kiss, the jump. The head comes in 0.3–0.9 s before `t`.

### Options (all optional) in `gags.json`
- `"pos"`: `center` (default), `low-left`, `low-right`, `top-left`, `top-right`. Corners are half size, for a small gag beside the content.
- `"x"`, `"y"`: px offset added on top of `pos`. The head's feet stand at x 360, y 912.
- `"scale"`: size of the whole gag (head, props, burst). It overrides the `pos` size.
- `"word"`: burst text. `""` means no burst. Affection gags use a pink heart burst; the rest use a comic star.
- `"say"`, `"side"`: the bubble text for `peek`, and which edge it slides in from (`right` or `left`).
- `"stay"`: seconds the head stays after the beat. It does not apply to `kick`, `spin` or `punch`, which leave by themselves.
- `"sound": false` makes the gag silent. `"volume"` sets this gag's level, multiplied by the master level.
- File form: either a list of gags, or `{"volume": 0.45, "gags": [...]}`. The master level defaults to **0.45**, which is quiet. The user asked for quiet effects, so do not raise it unless they ask.

### How much, by video type
| Video | Dose | Use |
|---|---|---|
| Tutorial / tool list (UI Grid, Pixel Mosaic) | 1 gag per chapter at most; mostly transitions | `kick`/`spin` at chapter changes, a small corner `bonk`/`shock` on a "sai" moment, `dance` or `hearts` on the end card |
| Story / talking head (Paper Host) | 2–4 in the whole video, on the words that deserve them | `shock` on the twist, `peek` for an aside, `anvil` on a painful number |
| Comedy reel / Funny Face standalone | every 1.5–2 s, centred, big | any mix; chain hits, end with `kick` or `dance` |
| Cute / thank-you / follow ask | 2–3, soft | `hearts`, `love-eyes`, `squeeze`, `kiss`, `peek` with "follow nha" |

Keep gags off the captions and the key UI. Use a corner `pos` when the content is busy. Never stack two gags in the same second.

### Steps
1. Write `gags.json` in the project, for example:
   `{"volume": 0.45, "gags": [{"type":"kick","t":8.45}, {"type":"shock","t":12.2,"pos":"low-right"}, {"type":"peek","t":20,"say":"Follow nha!","side":"left"}, {"type":"hearts","t":23.5}]}`
2. Run `python "<ROOT>/.claude/skills/my-style-funny-face/tools/add_gags.py" <project> gags.json`.
   - It writes `compositions/gags.html` with the sound cues, copies `assets/gag/` (head, sounds, fonts), and mounts the layer at the end of the root.
   - Re-run it after editing `gags.json`.
3. Colours follow the host style. Set these in the host's `:root`: `--gag-1` (kick, spin, dance), `--gag-2` (bonk, anvil), `--gag-3` (punch, shock), `--gag-love` (heart burst), `--gag-ink` (outlines and the weight).
   - UI Grid: blue `#3b6fd8` for 1 and 3, red `#e5484d` for 2, pink `#ff5fa2` for love, ink `#111`.
   - Pixel Mosaic: its blue slam colour.
   - Paper Host: its paper-ink colours.
4. **Transitions:** cut the host scene while the head covers the frame.
   - `kick` covers it from t+0.25 to t+0.55, so set `t` about 0.45 s before the new chapter.
   - `spin` covers it from t+0.35 to t+0.75, so set `t` about 0.55 s before.
   - UI Grid example: ch1 leaves at 8.75 and the "02" numeral comes in at 8.95, so the kick is at 8.45.
5. Snapshot every `t` (and t-0.25, t+0.45) and look. Check the sound against the waveform, then render.
6. Lint reports `nested_media_start_basis_ambiguous` for the sound cues. It is harmless because the layer always mounts at `data-start="0"`.
7. Examples:
   - `<ROOT>/projects/gag-catalog/` shows all 12 gags one after another. Its render is `Gag-Catalog-12.mp4`.
   - `<ROOT>/projects/gag-demo-uigrid/` is the UI Grid template with 2 kick transitions and a small bonk.

## Never
- Someone else's face, logo or handle.
- A head without the white sticker outline.
- Real gore or anything that reads as real violence. It stays cartoon: emoji props, bursts, squash.
- Random shake.
- Synthesized "beep" sounds in place of the sound kit (the user found them weak).
- Loud effects: the master level stays at 0.45 or lower unless the user asks.
- Gags in another style's video when the user did not ask for them.
- Paid HeyGen features.
- Uploading the user's photos anywhere.
