# Style card: FUNNY FACE (mặt sticker bị "hành")

The host's own face, cut out as a bobble-head sticker, is a cartoon character. It drops and bounces, then gets bonked, punched and kicked.
**Getting kicked is the scene transition.** Slapstick timing, comic bursts, real cartoon sound effects. Approved by the user on 2026-12-03 ("Đã rồi").

## Look
| Part | Value |
|---|---|
| Frame | 720×1280, 30 fps |
| Scene A page | yellow `#ffd83d` + halftone dots (black 9 %, 26 px grid) |
| Scene B page | blue `#2f6df0` + white dots 14 % + slow-turning sun rays (white 16 %, 10° wedges) |
| End card | yellow page, small head bowing, "Trinh Hao IT" Manrope 800 60 px + "@itlamcontent" JetBrains Mono 26 px blue |
| Head | `assets/head.png` (420×570, transparent) shown 300×407, feet on y 912, centred x 360. White 4 px sticker outline + soft shadow via CSS `drop-shadow` |
| Floor shadow | ellipse 230×36, black 22 %, under the head; shrinks while the head is in the air |
| Captions | one short line at top 170, Manrope 800 52 px, −0.03em; the punch word red `#e5484d`; white on blue |
| Bursts | 16-point comic star (SVG) 330 px, black 7 px stroke, fill red `#ff4d4d` / orange `#ffb020` / violet `#7c4dff`; word Manrope 800 italic 74 px, white with 6 px black stroke: BONK! POW! BỐP! |
| Props | big emoji: 🔨 280 px, 🥊 230 px (flipped), 👟 260 px, 🕶️ 150 px on the eyes, ⭐💫 orbiting stars |

## Motion vocabulary (all in template/index.html)
- **SQUASH(t, sx, sy)**: on landing, 0.07 s squash (1.28 / 0.72), then `elastic.out(1.1, 0.35)` back over 0.45 s. Origin at the chin (50 % 100 %).
- **Drop + bounce**: falls in 0.45 s `power2.in`, then bounces 260 → 120 → 45 px, each half `power2.out`/`power2.in`, with a squash on every landing.
- **Hammer**: wind up (rotation −110, above), swing 0.14 s `power3.in` onto the top of the head → head flattens to 1.55 × 0.28 for 0.6 s → pops back `elastic.out(1.2, 0.28)` → stars orbit, head wobbles ±10° (dizzy).
- **Punch**: the glove jabs 0.14 s and follows through; the head flies 230 px sideways, rotates 28°, squeezes to 0.72 × 1.12, then slides back `back.out`.
- **Kick = transition**: the shoe swings up into the chin; the head spins 540° and scales ×9 into the camera in 0.55 s `power2.in`. While it covers the frame the page changes (hidden cut). Then it vanishes and returns from the other side, tumbling (−720°), lands with skid lines.
- **Fly-across wipe**: the head (×2.2, spinning) shoots across the frame dragging a full-frame colour panel (`scaleX` 0 → 1 from the left), which reveals the next card.
- **SHAKE(t, amp)**: fixed offsets, 7 steps × 35 ms, decaying. Use only on hits. Never random.
- **BURST(sel, t)**: pop in 0.22 s `back.out(3)` with a twist, hold 0.6 s, grow out.
- **Dance**: hops of 110 px every 0.35 s, alternating ±12° tilt, a squash on each landing.

## Sound (assets/sfx, every hit lands on its frame)
Each sound file is trimmed so its attack is at 0 s. Play it at the hit frame, except: `boing` 0.05 s early, `whoosh*` peaks 0.16 s in, `whistle-up` peaks at 0.43 s, `laugh` peaks at 0.6 s.
| Moment | File | Vol |
|---|---|---|
| fall | whistle-down | .8 |
| landing / pop-back | boing (quieter each bounce) | 1 → .45 |
| wind-up, swing, fly | whoosh-short / whoosh | .6–1 |
| hammer | bonk (frying pan + head bonk + bass) | 1 |
| dizzy stars | sparkle | .55 |
| punch | punch (cartoon punch + bass) | 1 |
| kick | kick (soccer kick + 8-bit snare + bass) + whistle-up | 1 / .9 |
| tumble in | tumble | 1 |
| shades on | ding | .6 |
| dance hops | pop | .9 |
| end card | laugh (laugh track) | .7 |
The **bass layer under every hit** is what makes it land. Keep it. CC BY credits for the description: `assets/sfx/CREDITS.md`.
**Level:** the user asked for quiet effects ("sound effect cho nhỏ tiếng tránh to quá", 2026-12-03). The Vol column is before the master level; the template now plays everything at x0.45 (about -22 LUFS) and `add_gags.py` uses master 0.45 by default. Hits (kick, bonk, punch) are turned down further so they sit level with the soft gags. Over a voice-over, keep the master at 0.3–0.45; only go above 0.6 if the user asks for louder.
More sounds for the 12 gags: `kiss` (smack peaks at 0.22 s), `squeak` (3 squeaks in 0.6 s), `twinkle`, `party-horn`, `surprise`, `thud`, `spin`.

## Script shape
Hook 0–2 s (a normal moment) → the "bị hành" run, one hit per idea (hammer, punch, kick) → the kick carries into the next part → "vẫn ổn" with shades → end card + laugh.
One hit every 1.5–2 s. Hold a short reaction (dizzy, slide back) after each hit before the next one.
