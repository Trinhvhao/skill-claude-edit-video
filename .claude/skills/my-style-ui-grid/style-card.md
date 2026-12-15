# Style card — UI explainer (paper grid, faceless)

Measured from the ref-2 rebuild (projects/ref2-rebuild, 720×1280). Every number here is in 720-wide pixels; ×1.5 for 1080.

## Idea
One continuous page with a faint grid, almost no hard cuts. Whatever the voice names **grows on the page** as UI: a window, a card,
a chip, a counter, a node diagram. The host is only a small round avatar in a bottom corner. Every phrase changes something on the page (every 0.6–1.5 s).

## Palette (CSS variables in template/index.html)
| Token | Value | Use |
|---|---|---|
| `--paper` | `#fbfbfb` | page |
| grid | straight, even: 48 px cells, 1.5 px black lines at 10 % (darker at the crossings), whole frame | floor (assets/grid.svg, tools/make_grid.py) |
| `--ink` | `#111111` | text, pill border, dark chips |
| `--ink-said` | `#8c8c8c` | caption words already spoken |
| `--muted` | `#737379` | tracker labels not reached yet (original used `#a2a2aa`, too faint for phones) |
| `--line` | `#dcdce0` | window outline |
| `--track` | `#e6e6ea` | empty progress bars, rails |
| `--blue` | `#3b6fd8` | THE accent: numbers, labels, boxes, bars, buttons, links |
| `--blue-hi` | `#6f95ff` | accent on dark windows, scan lines, sparkles |
| `--blue-soft` | `rgba(59,111,216,.13)` | caption box fill, halos |
| `--red` | `#e5484d` | only for "wrong / limit / danger" |
| `--green` | `#2fa35a` | only for "done / fixed / free" (`#44d07a` on dark) |
| `--code-bg` | `#0d0f14` | dark code / terminal windows |
| window dots | `#ff5f57 #febc2e #28c840` | 10 px, title bar 44 px |

One accent (blue). Red and green carry meaning, never decoration.

## Type
- **Captions:** Manrope 500; a boxed plain word is Manrope 700, a boxed serif word stays Instrument Serif italic 400, one box may mix both (`[three *prompts.*]`) (font files ship in template/assets/fonts, Vietnamese included; it is the reference reels' face, taller and narrower than Inter), 39 px, one line centred at y≈197 (top 172). Bold words Manrope 700. Feeling word: Instrument Serif italic 47 px (template/assets/fonts/instrument-serif-italic.ttf, OFL; the matched face of the reference reels. Its file has no precomposed Vietnamese letters, but Chrome builds them from its combining marks, so Vietnamese renders cleanly; fallback EB Garamond).
  Key word: Figma-style box — `--blue-soft` fill, 1.5 px `#4a74d6` inset outline, 6 px blue handles at top-left and bottom-right.
- **Pill name:** Manrope 700 41 px (JetBrains Mono 38 px for commands), subtitle JetBrains Mono 14.5 px, `--blue`, letter-spacing .08em, ALL CAPS: `LỆNH 01 · CẤT TẠM`.
- **Tracker:** JetBrains Mono 13 px at y 61, 5 px bars at y 84.
- **UI text:** Manrope 600 for rows (21–25 px), JetBrains Mono for code (17.5–21 px) and chips with values.
- **Chapter numeral:** JetBrains Mono 800, 330 px, `--blue`, flashes ~0.4 s before the pill.
- Fonts handle Vietnamese. Reading text ≥ 19 px; small mono labels are allowed as texture.

## Layout (720×1280)
| Zone | y | What |
|---|---|---|
| Tracker | 61–89 | 2–5 chapters across x 40–680 |
| Caption | 172–232 | one line, 1–5 words |
| Name pill | 288–385 | 3 px ink border, radius 50, icon tile 74 px + name + mono subtitle |
| Badge | 400 | small black "Official · X" chip (optional) |
| Stage | 467–1010 | windows (x 40–680 or 61–659), diagrams, chips under the window at y≈820–960 |
| Avatar | centre (114,1138) or (607,1137) | 82 px circle with the host's photo (Trinh Hao IT), 2 px blue ring, switches side each chapter with a dashed whoosh; the channel name + handle sit in the other bottom corner (x 40 or right 40, y≈1112) and swap with it |

## Motion
- **Enter `E()`:** from opacity 0, y +18, scale .95, blur 8 px → clear in 0.3 s `power3.out`. Pills and chips use `back.out(1.6–2)`.
- **Exit `OUT()`:** blur 10 px, scale .96, opacity 0 in 0.22 s `power2.in`. Old content always leaves before the new arrives; the page never cuts.
- **Chapter change:** numeral blurs in (0.25 s), holds ~0.4 s, blurs out bigger (scale 1.04), pill pops in 0.15 s later; tracker label turns blue, previous one turns black with √.
- **Typing:** `clip-path inset` with `steps(n)` + a block caret moving by the mono advance (15.65 px at 25 px).
- **Counters:** proxy tween + onUpdate textContent (`COUNT()`), never `tl.call` (not seek-safe).
- **Lists:** rows stagger 0.05–0.12 s; status flips (`checking…` → `checked`, grey → green tick).
- **Scan line:** 3 px blue line with glow moving down a window, then the flagged row gets a red tint + 4 px left bar.
- **Strike & fix:** grey strike scales in from left, rows below slide down one line, the fix row wipes in with a green tint.
- **Cursor:** black arrow + "you" pill, glides in, button squishes to .94 on click.
- **Captions:** words blur in at their spoken time (+0.15 s lag), newest is ink, earlier grey; the line blurs out 0.12 s before the next.
- The grid stays still and straight (never warped, never breathing). It slides up two cells with the page at each chapter change (`PAGE_SCROLLS` in index.html). No camera moves, no shake.

## Script shape
1. Hook 0–3 s: talk from frame 0, a promise with a number ("Dùng X mà chưa biết 3 cái này…").
2. Numbered body: `Một / Hai / Ba…` — each item: problem → what it does → payoff, 2–4 short sentences, 5–10 s.
3. Outro: one-line wrap, CTA "Comment <KEYWORD>" (button types the keyword, cursor clicks, DM card with the list answers).
4. Voice dry and fast (2–3.6 words/s), pauses cut, light music −25…−30 dB under it, master −14 LUFS.

## Brand title (hook / thumbnail)
See `library/brand/BRAND.md`: ink lead-in with gradient underline, Be Vietnam Pro 900 payoff in the gradient `#ff5a10 → #ff7400 → #ab4169 → #2504fe → #0070fd`,
pill gradient `#13b3f0 → #0040f8 → #0e11aa → #130276` with white Be Vietnam Pro 600. No outlines.

## Not ours
The reference creator's cartoon avatar, handle, plugin list wording and icon crops. Use the user's own face/photo, topic, words and real logos of the tools they name.
