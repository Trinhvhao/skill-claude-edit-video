# Claude Edit: video workspace

The user makes vertical 9:16 reels, mostly in Vietnamese. Talk to them in Vietnamese, plainly.
Render with free local HyperFrames only, never paid HeyGen services. Put `tools/runtime/bin` first on PATH for ffmpeg.

**Paths:** `<ROOT>` in any skill or note means this workspace's root folder (the one holding this `CLAUDE.md`). Skills never hard-code a drive letter.

## Export size and safe zones (every style)

**Export:**
- 1080×1920 (9:16 vertical), 30 fps, H.264 `yuv420p`, square pixels (SAR 1:1), AAC audio, −14 LUFS.
- A horizontal source is cropped to 9:16 around the person. It is never letterboxed and never squeezed.

**Before sending a video,** check with `ffprobe` that it is 1080×1920 with SAR 1:1.

**Where things land on the frame:**
- The reel plays in full, but the app covers parts of it:
  - top ~220 px: header;
  - bottom ~380 px: caption, name, music;
  - right ~140 px from y 1000 down: like/comment/share buttons.
- The previews crop it:
  - Instagram feed: 4:5, keeps y 285–1635;
  - profile grid: 3:4, keeps y 240–1680.

**So:**
- Faces, the key word and the main card stay inside y 285–1635 and x 60–940.
- The top and bottom bands hold only things that may be cut: page title, pill, avatar.
- Each style's own layout numbers (e.g. Card FX's measured showcase grid) take precedence where the skill states them.

**Sound (every style):**
- The delivered file sits at −14 LUFS integrated (±1) with true peak ≤ −1 dBTP, AAC 192 kbps at 48 kHz stereo. Instagram, TikTok and YouTube all turn louder uploads down and quieter ones are left quiet; peaks above −1 dBTP crackle after their re-encode.
- Normalise the voice with **two-pass** `loudnorm` (`linear=true`):
  - Pass 1 measures; pass 2 applies one gain to the whole voice.
  - Never use one-pass `loudnorm` on the final voice: it pumps the level up and down.
  - Never just raise `volume` until it sounds loud: that clips.
- Keep intermediates as 24-bit WAV. Encode to AAC once, at the end.
- Music sits under the voice:
  - about −24 to −28 LUFS before mixing, i.e. 10–14 LU under the voice;
  - duck it a further 4–6 dB while someone speaks.
- SFX are short accents, peaking about 10 dB under the voice, never louder than the word they land on.
- Every cut between audio pieces gets a 20–30 ms fade, so there are no clicks.
- Mix with `amix ... normalize=0` (otherwise amix silently lowers every input).
- After rendering, measure the final MP4: `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -`.
  - If it is off, fix the audio only (`-c:v copy`) with two-pass `loudnorm`.
  - Card FX's `fx.py --render` does this check by itself (`master_check`).

## Where things go

| Folder | Holds |
|---|---|
| `references/` | Inbox only: reference videos just downloaded or dropped in, not analysed yet. Empty when tidy. |
| `styles/<style>/` | Research behind a style: `refs/` (the reference videos), `analysis/` (sheets, stills, transcripts), notes (`STYLE.md` or `ANALYSIS.md`). |
| `.claude/skills/<style>/` | How to make a video in a style: `SKILL.md`, style card, template, sample. A saved style is always a skill **here**, not in `~/.claude/skills`, because it needs the project's `hyperframes`, `whisper-cpp` and `ffmpeg-skill`. |
| `projects/<slug>/` | One folder per video or test build (footage layout per the `footage-director` skill). |
| `library/` | Footage, logos and music shared across videos, listed in `library/manifest.csv`. |
| `tools/runtime/` | Local ffmpeg and runtimes. |
| `.claude/skills-archive/` | Retired skills, not loaded. |

When a reference becomes a style: move it from `references/` to `styles/<style>/refs/`, write the analysis there, and make or update the skill in `.claude/skills/<style>/`. Never copy a reference's footage, logo, handle or words into a video.

## Saved styles

| Style | Skill | Research | Look |
|---|---|---|---|
| **Paper Host** (giấy + host) | `my-style-paper-host` | `styles/paper-host/` | Paper background, cut-out host, step titles, phrase captions |
| **UI Grid** (lưới + UI tự dựng) | `my-style-ui-grid` | `styles/ui-grid/` | Grid page, word-by-word captions, chapter numerals, self-building UI, host photo + "Trinh Hao IT" in the bottom corners |
| **Pixel Mosaic** (sàn pixel) | `my-style-pixel-mosaic` | `styles/pixel-mosaic/` | Pixel-mosaic floor (light/dark), blue slam word, UI cards that dissolve into pixels |
| **Card FX** (17 hiệu ứng talking head) | `my-style-card-fx` | `styles/card-fx/` | 17 named effects (frame break, checklist, glass type, green screen…) put on chosen moments of any talking video by `tools/fx.py`, by name or as accents Claude picks; also a showcase layout |
| **Funny Face** (mặt bị "hành") | `my-style-funny-face` | `styles/funny-face/` | Host's cut-out head as a slapstick cartoon: bounce, hammer, punch, kick into camera as the transition, cartoon SFX. Its 12 gags (incl. squeeze, hearts, kiss) go into other styles' videos only when asked, quiet by default |
| **Split Host** (talking head chia đôi) | `my-style-split-host` | `styles/split-host/` | Real host footage in the bottom half, real proof on top (page shots, GitHub star zoom + counter, click/scroll recordings and real terminal runs that Claude captures itself with `tools/capture.mjs`), one-word captions, full-face punch + "Comment [KEYWORD]" CTA |

**Which style?** When the words could fit several, decide by what is on screen:

| The video has | Use |
|---|---|
| The host on camera **and** real pages/repos/terminals as proof (tool intro, "N công cụ / plugin") | Split Host |
| No face on camera, UI built in code (list, workflow, tutorial; "style plugin", "style lưới giấy") | UI Grid |
| Host cut out, standing on a plain paper page, step titles ("style giấy") | Paper Host |
| No host, heavy headline + pixel floor | Pixel Mosaic |
| An existing talking video that needs accents | Card FX (serious) or Funny Face gags (comic), only when asked |

Still unclear? Ask once, naming the two closest styles.

Every saved style skill is named `my-style-<look>` and its research lives in `styles/<look>/`; built-in tools (e.g. `style-sampling`) never use that prefix. Channel brand kit (title colours, avatar, name corner): `library/brand/BRAND.md`.

To clone a new style from a video, use `reverse-any-video` (one video) or `style-sampling` (built-in proven styles).
