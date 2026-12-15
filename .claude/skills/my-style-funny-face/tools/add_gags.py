"""Add Funny Face gags (the host's cut-out head) to ANY HyperFrames project, on top of its own style. 12 gags, all optional.

Only add gags when the user asks for them. The layer has no background: the page and colours stay the host style's.
Colours come from CSS variables the host can set in its :root (fallbacks in brackets):
    --gag-1 (kick/spin/dance burst)  --gag-2 (bonk/anvil)  --gag-3 (punch/shock)  --gag-love (heart burst, pink)  --gag-ink (outline, #111)

Usage:
    python add_gags.py <project_dir> <gags.json>

gags.json is a list of gags, or {"volume": 0.45, "gags": [...]} to set the master sound level (default 0.45, quiet).
Each gag: {"type": ..., "t": seconds on the film's clock, the main beat (the blow, the kiss, the jump...)}

  type        what happens                                          default word   window
  kick        kicked INTO the camera, covers the frame (transition) BỐP!           cut at t+0.25..0.55
  spin        whirls and grows until it fills the frame (transition) -             cut at t+0.35..0.75
  bonk        hammer flattens the head, stars, pops back             BONK!
  punch       glove punches the head out of the frame                POW!
  anvil       a "1 TẤN" weight drops and squashes it flat            RẦM!
  squeeze     two hands squeeze the cheeks (squeak x3), blush        BÓP!
  hearts      hearts float up around a happy, wiggling head          -
  love-eyes   heart eyes that beat, blush, head tilt                 -
  kiss        leans in, a kiss mark slams onto the lens              CHỤT!
  shock       jumps with stretch, "!" and a sweat drop               HẢ?!
  peek        slides in from the side, says "say" in a bubble        -
  dance       shades on, bounces to a beat, confetti                 YEAH!

Optional per gag:
  "pos":   center (default) | low-left | low-right | top-left | top-right   (corner = half size)
  "x"/"y": px offset added on top of pos (the head stands at x 360, y 912 = its feet)
  "scale": whole gag size (head, props, burst); overrides the pos size
  "word":  burst text; "" or false = no burst
  "say":   bubble text (peek; default "Psst!")      "side": "right" (default) | "left" (peek)
  "stay":  seconds the head stays after the beat (not for kick/spin/punch)
  "sound": false = silent      "volume": this gag's level (x master)
Re-run after editing gags.json; it rewrites compositions/gags.html and mounts it once in index.html.
"""
import json, re, shutil, sys, html
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TPL = SKILL / "template" / "assets"
proj, raw = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
cfg = raw["gags"] if isinstance(raw, dict) else raw
MASTER = float(raw.get("volume", 0.45)) if isinstance(raw, dict) else 0.45

# ---- assets ----
dst = proj / "assets" / "gag"
(dst / "sfx").mkdir(parents=True, exist_ok=True); (dst / "fonts").mkdir(exist_ok=True)
head_src = SKILL.parents[2] / "library" / "brand" / "host-head.png"
shutil.copy(head_src if head_src.exists() else TPL / "head.png", dst / "head.png")
for f in (TPL / "sfx").glob("*.wav"): shutil.copy(f, dst / "sfx" / f.name)
shutil.copy(TPL / "sfx" / "CREDITS.md", dst / "sfx" / "CREDITS.md")
for f in (TPL / "fonts").glob("*.woff2"): shutil.copy(f, dst / "fonts" / f.name)

idx = proj / "index.html"
html_idx = idx.read_text(encoding="utf-8")
dur = re.search(r'data-composition-id="main"[^>]*data-duration="([\d.]+)"', html_idx) or re.search(r'data-duration="([\d.]+)"', html_idx)
DUR = float(dur.group(1))

STAR = '<polygon points="165,8 196,105 290,52 240,140 322,175 232,200 270,300 182,240 150,322 128,232 30,282 88,196 6,160 94,130 50,40 140,96"'
HEART = '<path d="M165 305 C 45 215, 2 140, 38 76 C 74 18, 146 26, 165 92 C 184 26, 256 18, 292 76 C 328 140, 285 215, 165 305 Z"'
TYPES = ["kick", "spin", "bonk", "punch", "anvil", "squeeze", "hearts", "love-eyes", "kiss", "shock", "peek", "dance"]
LOVE = {"squeeze", "hearts", "love-eyes", "kiss"}
FILL = {"kick": 1, "spin": 1, "dance": 1, "bonk": 2, "anvil": 2, "punch": 3, "shock": 3}
WORD = {"kick": "BỐP!", "bonk": "BONK!", "punch": "POW!", "anvil": "RẦM!", "squeeze": "BÓP!", "kiss": "CHỤT!", "shock": "HẢ?!", "dance": "YEAH!"}
BPOS = {"kick": (20, 640), "spin": (195, 260), "bonk": (400, 520), "punch": (400, 470), "anvil": (400, 440), "squeeze": (420, 440),
        "hearts": (400, 330), "love-eyes": (400, 380), "kiss": (20, 260), "shock": (400, 420), "peek": (195, 260), "dance": (410, 400)}
STAY = {"bonk": 0.6, "anvil": 0.6, "squeeze": 0.5, "hearts": 1.6, "love-eyes": 1.4, "kiss": 0.9, "shock": 1.0, "peek": 1.6, "dance": 1.6}
POS = {"center": (0, 0, 1), "low-left": (-200, 170, 0.5), "low-right": (200, 170, 0.5), "top-left": (-200, -430, 0.5), "top-right": (200, -430, 0.5)}
# (sound, offset from t, duration, volume before master). Every file's attack is at 0 s (whoosh peaks at +0.16, kiss at +0.22).
# "@in" / "@out" offsets are filled per gag (entry and exit times).
SND = {
    "kick":      [("pop", "@in", 0.14, 0.8), ("whoosh-short", -0.30, 0.57, 0.6), ("kick", -0.01, 0.8, 0.5), ("whistle-up", 0.05, 0.7, 0.6), ("whoosh", 0.30, 0.57, 0.7)],
    "spin":      [("pop", "@in", 0.14, 0.8), ("spin", -0.05, 1.0, 1.0), ("whoosh", 0.25, 0.57, 0.9)],
    "bonk":      [("pop", "@in", 0.14, 0.8), ("whoosh-short", -0.30, 0.57, 0.6), ("bonk", 0.0, 0.9, 0.6), ("sparkle", 0.08, 1.2, 0.55), ("boing", 0.55, 0.8, 0.9), ("whistle-down", "@out", 0.6, 0.6)],
    "punch":     [("pop", "@in", 0.14, 0.8), ("whoosh-short", -0.30, 0.57, 0.6), ("punch", -0.02, 0.7, 0.7), ("whistle-up", 0.05, 0.7, 0.6)],
    "anvil":     [("pop", "@in", 0.14, 0.8), ("whistle-down", -0.62, 0.6, 0.7), ("thud", 0.0, 0.85, 0.8), ("sparkle", 0.08, 1.2, 0.5), ("boing", 0.72, 0.8, 0.9), ("whistle-down", "@out", 0.6, 0.5)],
    "squeeze":   [("pop", "@in", 0.14, 0.8), ("squeak", -0.03, 0.7, 0.9), ("boing", 0.62, 0.8, 0.6)],
    "hearts":    [("pop", "@in", 0.14, 0.8), ("twinkle", 0.0, 1.5, 0.8), ("pop", 0.15, 0.14, 0.5), ("pop", 0.45, 0.14, 0.5)],
    "love-eyes": [("pop", "@in", 0.14, 0.8), ("pop", 0.0, 0.14, 0.9), ("twinkle", 0.05, 1.5, 0.7), ("thud", 0.35, 0.4, 0.35), ("thud", 0.6, 0.4, 0.35)],
    "kiss":      [("pop", "@in", 0.14, 0.8), ("kiss", -0.22, 0.32, 1.0), ("twinkle", 0.05, 1.2, 0.6)],
    "shock":     [("pop", "@in", 0.14, 0.8), ("surprise", -0.06, 0.75, 1.0), ("boing", 0.38, 0.8, 0.5)],
    "peek":      [("pop", "@in", 0.14, 0.7), ("pop", 0.05, 0.14, 0.6), ("whoosh-short", "@out", 0.57, 0.5)],
    "dance":     [("pop", "@in", 0.14, 0.8), ("party-horn", -0.02, 1.05, 0.8), ("boing", 0.4, 0.8, 0.35), ("boing", 1.2, 0.8, 0.35)],
}
ENTRY = {"kick": -0.62, "spin": -0.55, "bonk": -0.82, "punch": -0.72, "anvil": -0.9, "squeeze": -0.7, "hearts": -0.5, "love-eyes": -0.5,
         "kiss": -0.9, "shock": -0.6, "peek": -0.3, "dance": -0.5}
# when the head leaves, relative to t (stay is added for gags that have one)
EXIT = {"bonk": 0.65, "anvil": 0.75, "squeeze": 0.62, "hearts": 0.0, "love-eyes": 0.0, "kiss": 0.3, "shock": 0.0, "peek": 0.0, "dance": 0.0}

def esc(s): return html.escape(str(s))

def extras(ty, p, side):
    """Props and face overlays for one gag. Face overlays live in the head's squash box (300 x 407: eyes at 96/196, 227; mouth 146, 343)."""
    face, props, front = "", "", ""
    blush = f'<div class="gk" id="{p}-k"><i style="left:44px;top:268px"></i><i style="left:184px;top:268px"></i></div>'
    if ty in ("kick", "bonk", "punch"):
        props = f'<div class="gp" id="{p}-p">{ {"kick": "👟", "bonk": "🔨", "punch": "🥊"}[ty] }</div>'
    if ty in ("bonk", "anvil"):
        props += f'<div class="gs" id="{p}-s"><span style="left:-150px;top:-20px">⭐</span><span style="left:110px;top:-40px">💫</span><span style="left:-20px;top:-90px">⭐</span></div>'
    if ty == "anvil":
        props += f'<div class="gwt" id="{p}-p"><span>1 TẤN</span></div>'
    if ty == "squeeze":
        face = blush
        props = f'<div class="gp" id="{p}-p" style="left:85px;top:690px;font-size:190px">✋</div><div class="gp" id="{p}-q" style="left:445px;top:690px;font-size:190px">✋</div>'
    if ty == "hearts":
        face = blush
        spots = [(120, 800, 104, "❤️"), (500, 760, 116, "💖"), (215, 870, 84, "💕"), (430, 880, 92, "❤️"), (60, 660, 76, "💗"), (575, 640, 80, "💕"), (310, 900, 96, "💖")]
        front = f'<div id="{p}-v">' + "".join(f'<span class="gv" id="{p}-v{j}" style="left:{x}px;top:{y}px;font-size:{s}px">{e}</span>' for j, (x, y, s, e) in enumerate(spots)) + "</div>"
    if ty == "love-eyes":
        face = blush + f'<span class="ge" id="{p}-e1" style="left:48px;top:181px">❤️</span><span class="ge" id="{p}-e2" style="left:148px;top:181px">❤️</span>'
    if ty == "kiss":
        face = blush
        front = f'<div class="gp" id="{p}-p" style="left:240px;top:520px;font-size:240px">💋</div>'
    if ty == "shock":
        props = f'<div class="gp" id="{p}-p" style="left:300px;top:330px;font-size:150px">❗</div><div class="gp" id="{p}-q" style="left:505px;top:600px;font-size:80px">💦</div>'
    if ty == "dance":
        # black shades drawn in SVG (the emoji renders purple and off the eyes); lenses centred on the eyes at (96, 227) and (196, 227)
        face = (f'<div class="ge" id="{p}-e1" style="left:30px;top:192px;width:232px;height:78px">'
                '<svg viewBox="0 0 232 78" width="232" height="78">'
                '<path d="M4 8 H228" stroke="#0a0a0a" stroke-width="9" stroke-linecap="round"/>'
                '<path d="M10 8 H106 Q108 52 82 66 Q56 76 30 64 Q10 52 10 8 Z" fill="#0a0a0a"/>'
                '<path d="M126 8 H222 Q222 52 202 64 Q176 76 150 66 Q124 52 126 8 Z" fill="#0a0a0a"/>'
                '<path d="M24 18 L52 18 L34 44 Z" fill="#ffffff" opacity="0.28"/><path d="M140 18 L168 18 L150 44 Z" fill="#ffffff" opacity="0.28"/>'
                '</svg></div>')
        cols = ["var(--gag-1, #7c4dff)", "var(--gag-2, #ff4d4d)", "var(--gag-3, #ffb020)", "var(--gag-love, #ff5fa2)"]
        bits = "".join(f'<i class="gc" id="{p}-c{j}" style="left:{70 if j % 2 == 0 else 640}px;top:1000px;background:{cols[j % 4]}"></i>' for j in range(14))
        props = f'<div class="gp" id="{p}-p" style="left:-30px;top:940px;font-size:150px">🎉</div><div class="gp" id="{p}-q" style="left:600px;top:940px;font-size:150px">🎊</div>' + bits
    return face, props, front

body, js, audio = [], [], []
k = 0
for i, g in enumerate(cfg):
    ty, T = g["type"], float(g["t"])
    assert ty in TYPES, f"unknown gag type {ty!r}; use one of {TYPES}"
    px, py, ps = POS[g.get("pos", "center")]
    x, y, sc = px + g.get("x", 0), py + g.get("y", 0), g.get("scale", ps)
    p, side = f"g{i}", g.get("side", "right")
    word = g.get("word", WORD.get(ty, ""))
    stay = float(g.get("stay", STAY.get(ty, 0)))
    face, props, front = extras(ty, p, side)
    burst = ""
    if word:
        shape, fill = (HEART, "var(--gag-love, #ff5fa2)") if ty in LOVE else (STAR, f"var(--gag-{FILL.get(ty, 1)}, {['#7c4dff', '#ff4d4d', '#ffb020'][FILL.get(ty, 1) - 1]})")
        bx, by = BPOS[ty]
        burst = f'<div class="gb" id="{p}-b" style="left:{bx}px;top:{by}px"><svg viewBox="0 0 330 330">{shape} fill="{fill}" stroke="var(--gag-ink, #111)" stroke-width="7" stroke-linejoin="round"/></svg><b>{esc(word)}</b></div>'
    bubble = ""
    if ty == "peek":
        where = "right:240px" if side == "right" else "left:240px"
        bubble = f'<div class="gt gt-{side}" id="{p}-t" style="{where};top:430px">{esc(g.get("say", "Psst!"))}</div>'
    body.append(f'''    <div class="gw" id="{p}" style="left:{x}px;top:{y}px"><div class="gz" style="scale:{sc}">
      {props}
      <div class="gh" id="{p}-h"><div class="ghs" id="{p}-hs"><img src="assets/gag/head.png" alt="" />{face}</div></div>
      {front}{burst}{bubble}
    </div></div>''')
    enter = g.get("enter", "pop" if y < -100 else "rise")
    js.append(f'    GAG["{ty}"]("{p}", {T}, {{ stay: {stay}, word: {"true" if word else "false"}, side: "{side}", enter: "{enter}" }});')
    if g.get("sound", True):
        gv = float(g.get("volume", 1.0)) * MASTER
        t_in, t_out = T + ENTRY[ty], T + EXIT.get(ty, 0) + stay
        for f, off, d, v in SND[ty]:
            st = round(t_in if off == "@in" else t_out if off == "@out" else T + off, 3)
            if st < 0 or st >= DUR: continue
            audio.append(f'    <audio id="{p}-a{k}" class="clip" src="assets/gag/sfx/{f}.wav" data-start="{st}" data-duration="{min(d, round(DUR - st, 3))}" data-volume="{round(v * gv, 3)}" data-track-index="{40 + k}"></audio>')
            k += 1

FONT = "".join(f'''    @font-face {{ font-family: "Manrope"; font-weight: 400 800; src: url("assets/gag/fonts/manrope-{n}.woff2") format("woff2"); unicode-range: {r}; }}
''' for n, r in [("vietnamese", "U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB"),
                  ("latin-ext", "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF"),
                  ("latin", "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD")])

doc = f'''<template>
  <style>
{FONT}    /* Funny Face gags — no background; the host style's page shows through. */
    #gag-root {{ position: absolute; inset: 0; pointer-events: none; overflow: hidden; z-index: 60; }}
    .gw {{ position: absolute; width: 720px; height: 1280px; }}
    .gz {{ position: absolute; inset: 0; transform-origin: 360px 912px; }}
    .gh {{ position: absolute; left: 210px; top: 505px; width: 300px; height: 407px; opacity: 0; transform-origin: 50% 100%; }}
    .ghs {{ position: absolute; inset: 0; transform-origin: 50% 100%; }}
    .ghs img {{ position: absolute; inset: 0; width: 100%; height: 100%;
      filter: drop-shadow(0 0 0 #fff) drop-shadow(4px 0 0 #fff) drop-shadow(-4px 0 0 #fff) drop-shadow(0 4px 0 #fff) drop-shadow(0 -4px 0 #fff) drop-shadow(0 10px 14px rgba(0,0,0,0.25)); }}
    .gp {{ position: absolute; line-height: 1; opacity: 0; font-size: 260px; }}
    .gb {{ position: absolute; width: 330px; height: 330px; opacity: 0; }}
    .gb svg {{ position: absolute; inset: 0; }}
    .gb b {{ position: absolute; left: 0; right: 0; top: 118px; text-align: center; font-family: "Manrope", sans-serif; font-size: 74px; font-weight: 800; font-style: italic;
      letter-spacing: -0.03em; color: #fff; -webkit-text-stroke: 6px var(--gag-ink, #111); paint-order: stroke fill; white-space: nowrap; }}
    .gs {{ position: absolute; left: 360px; top: 520px; width: 0; height: 0; opacity: 0; }}
    .gs span {{ position: absolute; font-size: 54px; line-height: 1; }}
    .gk {{ position: absolute; inset: 0; opacity: 0; }}
    .gk i {{ position: absolute; width: 72px; height: 40px; border-radius: 50%; background: radial-gradient(closest-side, rgba(255,90,130,0.75), rgba(255,90,130,0)); }}
    .ge {{ position: absolute; font-size: 104px; line-height: 1; opacity: 0; }}
    .gv {{ position: absolute; line-height: 1; opacity: 0; }}
    .gc {{ position: absolute; width: 14px; height: 26px; border-radius: 3px; opacity: 0; }}
    .gwt {{ position: absolute; left: 200px; top: 628px; width: 320px; height: 210px; opacity: 0; background: var(--gag-ink, #111);
      clip-path: polygon(18% 0, 82% 0, 100% 100%, 0 100%); display: flex; align-items: center; justify-content: center; }}
    .gwt span {{ font-family: "Manrope", sans-serif; font-weight: 800; font-size: 58px; color: #fff; letter-spacing: -0.02em; padding-top: 40px; }}
    .gt {{ position: absolute; opacity: 0; max-width: 400px; padding: 18px 28px; background: #fff; border: 5px solid var(--gag-ink, #111); border-radius: 30px;
      font-family: "Manrope", sans-serif; font-weight: 800; font-size: 40px; line-height: 1.15; color: var(--gag-ink, #111); }}
    .gt-right {{ border-bottom-right-radius: 6px; transform-origin: 100% 100%; }}
    .gt-left {{ border-bottom-left-radius: 6px; transform-origin: 0 100%; }}
  </style>
  <div id="gag-root" data-composition-id="gags" data-width="720" data-height="1280">
{chr(10).join(body)}
{chr(10).join(audio)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    const SQUASH = (s, t, sx = 1.28, sy = 0.72) => {{
      tl.to(s, {{ scaleX: sx, scaleY: sy, duration: 0.07, ease: "power2.out" }}, t);
      tl.to(s, {{ scaleX: 1, scaleY: 1, duration: 0.45, ease: "elastic.out(1.1, 0.35)" }}, t + 0.07);
    }};
    const SHAKE = (s, t, a = 1) => [[14, -9], [-12, 7], [10, 11], [-8, -7], [5, 5], [-3, -2], [0, 0]]
      .forEach(([x, y], i) => tl.to(s, {{ x: x * a, y: y * a, duration: 0.035, ease: "none" }}, t + i * 0.035));
    const BURST = (p, o, t, rot, hold = 0.6) => {{
      if (!o.word) return;
      const s = `#${{p}}-b`;
      tl.fromTo(s, {{ opacity: 0, scale: 0.2, rotation: rot - 30 }}, {{ opacity: 1, scale: 1, rotation: rot, duration: 0.22, ease: "back.out(3)", immediateRender: false }}, t);
      tl.to(s, {{ opacity: 0, scale: 1.25, duration: 0.2, ease: "power2.in" }}, t + hold);
    }};
    // the head comes in: "rise" pops up from below the frame, "pop" grows in place (for gags high in the frame)
    const IN = (p, t, o) => {{
      if (o.enter === "pop") tl.fromTo(`#${{p}}-h`, {{ opacity: 1, scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, t);
      else tl.fromTo(`#${{p}}-h`, {{ opacity: 1, y: 900 }}, {{ y: 0, duration: 0.32, ease: "back.out(1.4)", immediateRender: false }}, t);
      SQUASH(`#${{p}}-hs`, t + 0.3, 1.15, 0.87);
    }};
    const OUT = (p, t, o) => {{
      if (o.enter === "pop") tl.to(`#${{p}}-h`, {{ scale: 0, rotation: 0, duration: 0.25, ease: "back.in(2)" }}, t);
      else tl.to(`#${{p}}-h`, {{ y: 900, rotation: 0, duration: 0.4, ease: "power2.in" }}, t);
      tl.set(`#${{p}}-h`, {{ opacity: 0 }}, t + 0.41);
    }};
    const FADE = (s, t, d = 0.2) => tl.to(s, {{ opacity: 0, duration: d }}, t);
    const GAG = {{
      // TRANSITION: kicked into the camera; covers the frame from t+0.25 to t+0.55, cut the host scene under it
      kick(p, T, o) {{
        IN(p, T - 0.62, o);
        tl.set(`#${{p}}-p`, {{ left: -60, top: 860 }}, 0);
        tl.fromTo(`#${{p}}-p`, {{ opacity: 1, x: -400, y: 300, rotation: 20 }}, {{ x: -120, y: 120, rotation: 35, duration: 0.25, ease: "power2.out", immediateRender: false }}, T - 0.42);
        tl.to(`#${{p}}-p`, {{ x: 120, y: -40, rotation: -15, duration: 0.15, ease: "power3.in" }}, T - 0.15);
        tl.to(`#${{p}}-hs`, {{ scaleX: 1.25, scaleY: 0.8, duration: 0.05 }}, T);
        BURST(p, o, T, -12, 0.35);
        SHAKE(`#${{p}}`, T, 1.4);
        tl.to(`#${{p}}-p`, {{ x: -500, y: 400, duration: 0.35, ease: "power2.in" }}, T + 0.15);
        tl.to(`#${{p}}-h`, {{ y: -260, x: 40, rotation: 540, scale: 9, duration: 0.55, ease: "power2.in" }}, T + 0.05);
        tl.set(`#${{p}}-h`, {{ opacity: 0 }}, T + 0.62);
      }},
      // TRANSITION: whirls faster and grows until it fills the frame; covers it from t+0.35 to t+0.75
      spin(p, T, o) {{
        IN(p, T - 0.55, o);
        tl.set(`#${{p}}-h`, {{ transformOrigin: "50% 50%" }}, 0);
        tl.to(`#${{p}}-h`, {{ rotation: -25, duration: 0.15, ease: "power2.out" }}, T - 0.15);
        BURST(p, o, T - 0.05, 8, 0.3);
        tl.to(`#${{p}}-h`, {{ rotation: 1440, scale: 10, y: -68, duration: 0.5, ease: "power2.in" }}, T);
        tl.to(`#${{p}}-h`, {{ rotation: 1800, scale: 14, duration: 0.25, ease: "none" }}, T + 0.5);
        tl.set(`#${{p}}-h`, {{ opacity: 0 }}, T + 0.76);
      }},
      // hammer from above: flat, stars, pops back, drops out of frame
      bonk(p, T, o) {{
        IN(p, T - 0.82, o);
        tl.set(`#${{p}}-p`, {{ left: 330, top: 250, fontSize: 280, transformOrigin: "85% 85%" }}, 0);
        tl.fromTo(`#${{p}}-p`, {{ opacity: 1, x: 300, y: -500, rotation: 30 }}, {{ x: 40, y: -170, rotation: -110, duration: 0.35, ease: "power2.out", immediateRender: false }}, T - 0.55);
        tl.to(`#${{p}}-p`, {{ rotation: -55, x: -70, y: 175, duration: 0.14, ease: "power3.in" }}, T - 0.14);
        tl.to(`#${{p}}-hs`, {{ scaleX: 1.55, scaleY: 0.28, duration: 0.05, ease: "power4.out" }}, T);
        BURST(p, o, T, -10);
        SHAKE(`#${{p}}`, T, 1.2);
        tl.to(`#${{p}}-p`, {{ y: -700, x: 250, rotation: 50, duration: 0.4, ease: "power2.in" }}, T + 0.3);
        tl.fromTo(`#${{p}}-s`, {{ opacity: 0, scaleY: 0.6, y: 270 }}, {{ opacity: 1, scaleY: 0.6, y: 270, duration: 0.1, immediateRender: false }}, T + 0.02);
        tl.to(`#${{p}}-s`, {{ rotation: 720, duration: 1.3, ease: "none" }}, T + 0.02);
        tl.to(`#${{p}}-hs`, {{ scaleX: 1, scaleY: 1, duration: 0.7, ease: "elastic.out(1.2, 0.28)" }}, T + 0.6);
        tl.to(`#${{p}}-s`, {{ y: 0, duration: 0.35, ease: "back.out(2)" }}, T + 0.6);
        [[0.95, -10], [1.1, 9]].forEach(([d, r]) => tl.to(`#${{p}}-h`, {{ rotation: r, duration: 0.14, ease: "sine.inOut" }}, T + d));
        FADE(`#${{p}}-s`, T + 0.6 + o.stay);
        OUT(p, T + 0.65 + o.stay, o);
      }},
      // glove from the left: the head is punched out of the frame
      punch(p, T, o) {{
        IN(p, T - 0.72, o);
        tl.set(`#${{p}}-p`, {{ left: -40, top: 560, fontSize: 230, scaleX: -1 }}, 0);
        tl.fromTo(`#${{p}}-p`, {{ opacity: 1, x: -400 }}, {{ x: -260, duration: 0.25, ease: "power2.out", immediateRender: false }}, T - 0.42);
        tl.to(`#${{p}}-p`, {{ x: 170, duration: 0.14, ease: "power3.in" }}, T - 0.14);
        tl.to(`#${{p}}-p`, {{ x: 330, duration: 0.16, ease: "power2.out" }}, T);
        tl.to(`#${{p}}-hs`, {{ scaleX: 0.72, scaleY: 1.12, duration: 0.06 }}, T);
        BURST(p, o, T, 8);
        SHAKE(`#${{p}}`, T, 1);
        tl.to(`#${{p}}-h`, {{ x: 900, y: -200, rotation: 80, duration: 0.5, ease: "power2.in" }}, T + 0.02);
        tl.to(`#${{p}}-p`, {{ x: -500, duration: 0.3, ease: "power2.in" }}, T + 0.2);
        tl.set(`#${{p}}-h`, {{ opacity: 0 }}, T + 0.55);
      }},
      // a "1 TẤN" weight drops: pancake, stars, the weight lifts, the head boings back
      anvil(p, T, o) {{
        IN(p, T - 0.9, o);
        tl.to(`#${{p}}-h`, {{ rotation: -6, duration: 0.2, ease: "sine.out" }}, T - 0.5);
        tl.fromTo(`#${{p}}-p`, {{ opacity: 1, y: -1500 }}, {{ y: 0, duration: 0.36, ease: "power3.in", immediateRender: false }}, T - 0.36);
        tl.to(`#${{p}}-h`, {{ rotation: 0, duration: 0.05 }}, T);
        tl.to(`#${{p}}-hs`, {{ scaleX: 1.75, scaleY: 0.2, duration: 0.05, ease: "power4.out" }}, T);
        BURST(p, o, T, -8);
        SHAKE(`#${{p}}`, T, 1.7);
        tl.fromTo(`#${{p}}-s`, {{ opacity: 0, scaleY: 0.6, y: 290 }}, {{ opacity: 1, scaleY: 0.6, y: 290, duration: 0.1, immediateRender: false }}, T + 0.05);
        tl.to(`#${{p}}-s`, {{ rotation: 720, duration: 1.3, ease: "none" }}, T + 0.05);
        tl.to(`#${{p}}-p`, {{ y: -1500, duration: 0.4, ease: "power2.in" }}, T + 0.55);
        tl.to(`#${{p}}-hs`, {{ scaleX: 1, scaleY: 1, duration: 0.7, ease: "elastic.out(1.2, 0.28)" }}, T + 0.72);
        tl.to(`#${{p}}-s`, {{ y: 0, duration: 0.35, ease: "back.out(2)" }}, T + 0.72);
        FADE(`#${{p}}-s`, T + 0.7 + o.stay);
        OUT(p, T + 0.75 + o.stay, o);
      }},
      // two hands squeeze the cheeks three times (squeak), blush, let go
      squeeze(p, T, o) {{
        IN(p, T - 0.7, o);
        tl.set(`#${{p}}-q`, {{ scaleX: -1 }}, 0);
        tl.fromTo(`#${{p}}-p`, {{ opacity: 1, x: -420 }}, {{ x: -60, duration: 0.25, ease: "power2.out", immediateRender: false }}, T - 0.4);
        tl.fromTo(`#${{p}}-q`, {{ opacity: 1, x: 420 }}, {{ x: 60, duration: 0.25, ease: "power2.out", immediateRender: false }}, T - 0.4);
        [0, 0.22, 0.44].forEach(d => {{
          tl.to(`#${{p}}-hs`, {{ scaleX: 0.62, scaleY: 1.2, duration: 0.06, ease: "power3.out" }}, T + d);
          tl.to(`#${{p}}-p`, {{ x: 0, duration: 0.06, ease: "power3.out" }}, T + d);
          tl.to(`#${{p}}-q`, {{ x: 0, duration: 0.06, ease: "power3.out" }}, T + d);
          tl.to(`#${{p}}-hs`, {{ scaleX: 0.86, scaleY: 1.07, duration: 0.12, ease: "power2.out" }}, T + d + 0.08);
          tl.to(`#${{p}}-p`, {{ x: -35, duration: 0.12 }}, T + d + 0.08);
          tl.to(`#${{p}}-q`, {{ x: 35, duration: 0.12 }}, T + d + 0.08);
        }});
        BURST(p, o, T, 10, 0.55);
        tl.to(`#${{p}}-k`, {{ opacity: 1, duration: 0.2 }}, T + 0.1);
        tl.to(`#${{p}}-p`, {{ x: -520, duration: 0.3, ease: "power2.in" }}, T + 0.62);
        tl.to(`#${{p}}-q`, {{ x: 520, duration: 0.3, ease: "power2.in" }}, T + 0.62);
        tl.to(`#${{p}}-hs`, {{ scaleX: 1, scaleY: 1, duration: 0.6, ease: "elastic.out(1.2, 0.3)" }}, T + 0.62);
        OUT(p, T + 0.62 + o.stay, o);
      }},
      // happy wiggle, blush, hearts float up around the head
      hearts(p, T, o) {{
        IN(p, T - 0.5, o);
        tl.to(`#${{p}}-k`, {{ opacity: 1, duration: 0.25 }}, T);
        [[0, -8], [0.25, 8], [0.5, -8], [0.75, 8], [1.0, 0]].forEach(([d, r]) => tl.to(`#${{p}}-h`, {{ rotation: r, duration: 0.22, ease: "sine.inOut" }}, T + d));
        BURST(p, o, T, -6, 0.9);
        for (let j = 0; j < 7; j++) {{
          const h = `#${{p}}-v${{j}}`, t0 = T + j * 0.13, sw = (j % 2 ? 1 : -1) * (30 + j * 6);
          tl.fromTo(h, {{ opacity: 0, y: 0, scale: 0.3 }}, {{ opacity: 1, y: -110, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, t0);
          tl.to(h, {{ y: -560, x: sw, opacity: 0, duration: 1.3, ease: "sine.in" }}, t0 + 0.3);
        }}
        OUT(p, T + o.stay, o);
      }},
      // heart eyes pop and beat twice, blush, head tilts
      "love-eyes"(p, T, o) {{
        IN(p, T - 0.5, o);
        [`#${{p}}-e1`, `#${{p}}-e2`].forEach(e => {{
          tl.fromTo(e, {{ opacity: 1, scale: 0 }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)", immediateRender: false }}, T);
          [0.35, 0.6].forEach(d => {{
            tl.to(e, {{ scale: 1.28, duration: 0.07, ease: "power2.out" }}, T + d);
            tl.to(e, {{ scale: 1, duration: 0.15, ease: "power2.in" }}, T + d + 0.07);
          }});
        }});
        tl.to(`#${{p}}-k`, {{ opacity: 1, duration: 0.25 }}, T);
        tl.to(`#${{p}}-h`, {{ rotation: -9, y: -20, duration: 0.3, ease: "sine.out" }}, T);
        tl.to(`#${{p}}-h`, {{ rotation: 6, duration: 0.5, ease: "sine.inOut" }}, T + 0.7);
        BURST(p, o, T + 0.05, -6, 0.9);
        OUT(p, T + o.stay, o);
      }},
      // pucker, lean in, a kiss mark slams onto the lens, shy blush
      kiss(p, T, o) {{
        IN(p, T - 0.9, o);
        tl.to(`#${{p}}-hs`, {{ scaleX: 0.9, scaleY: 1.06, duration: 0.15, ease: "power2.out" }}, T - 0.45);
        tl.to(`#${{p}}-h`, {{ scale: 1.22, y: -30, duration: 0.25, ease: "power2.out" }}, T - 0.3);
        tl.fromTo(`#${{p}}-p`, {{ opacity: 1, scale: 0.2, y: 230, rotation: 0 }}, {{ scale: 1.05, x: 150, y: -250, rotation: -15, duration: 0.2, ease: "back.out(1.8)", immediateRender: false }}, T - 0.2);
        SHAKE(`#${{p}}`, T, 0.5);
        BURST(p, o, T, -10, 0.7);
        tl.to(`#${{p}}-h`, {{ scale: 1, y: 0, rotation: -7, duration: 0.3, ease: "back.out(2)" }}, T + 0.1);
        tl.to(`#${{p}}-hs`, {{ scaleX: 1, scaleY: 1, duration: 0.3 }}, T + 0.1);
        tl.to(`#${{p}}-k`, {{ opacity: 1, duration: 0.25 }}, T + 0.15);
        tl.to(`#${{p}}-p`, {{ opacity: 0, scale: 1.3, duration: 0.3, ease: "power2.in" }}, T + o.stay);
        OUT(p, T + 0.3 + o.stay, o);
      }},
      // jumps with a stretch, "!" and a sweat drop, trembles
      shock(p, T, o) {{
        IN(p, T - 0.6, o);
        tl.to(`#${{p}}-h`, {{ y: -150, duration: 0.13, ease: "power2.out" }}, T);
        tl.to(`#${{p}}-hs`, {{ scaleX: 0.78, scaleY: 1.3, duration: 0.06 }}, T);
        tl.to(`#${{p}}-hs`, {{ scaleX: 1, scaleY: 1, duration: 0.2 }}, T + 0.15);
        tl.to(`#${{p}}-h`, {{ y: 0, duration: 0.25, ease: "power2.in" }}, T + 0.15);
        SQUASH(`#${{p}}-hs`, T + 0.4, 1.2, 0.82);
        tl.fromTo(`#${{p}}-p`, {{ opacity: 1, scale: 0, rotation: -20 }}, {{ scale: 1, rotation: 8, duration: 0.25, ease: "back.out(3)", immediateRender: false }}, T);
        tl.fromTo(`#${{p}}-q`, {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 30, duration: 0.5, ease: "power1.in", immediateRender: false }}, T + 0.15);
        BURST(p, o, T, 10, 0.6);
        SHAKE(`#${{p}}`, T, 0.8);
        [0.7, 0.76, 0.82, 0.88].forEach((d, j) => tl.to(`#${{p}}-h`, {{ x: j % 2 ? 4 : -4, duration: 0.03, ease: "none" }}, T + d));
        tl.to(`#${{p}}-h`, {{ x: 0, duration: 0.03 }}, T + 0.94);
        FADE([`#${{p}}-p`, `#${{p}}-q`], T + o.stay - 0.1);
        OUT(p, T + o.stay, o);
      }},
      // slides in from the frame edge, tilted, says something in a bubble, slides out
      peek(p, T, o) {{
        const s = o.side === "left" ? -1 : 1;
        tl.set(`#${{p}}-h`, {{ opacity: 1, x: 620 * s, rotation: -22 * s }}, 0);
        tl.to(`#${{p}}-h`, {{ x: 255 * s, duration: 0.3, ease: "back.out(1.6)" }}, T - 0.3);
        tl.fromTo(`#${{p}}-t`, {{ opacity: 1, scale: 0 }}, {{ scale: 1, duration: 0.25, ease: "back.out(2.5)", immediateRender: false }}, T + 0.05);
        [0.25, 0.55, 0.85].forEach(d => {{
          tl.to(`#${{p}}-hs`, {{ scaleY: 1.05, scaleX: 0.97, duration: 0.1, ease: "sine.out" }}, T + d);
          tl.to(`#${{p}}-hs`, {{ scaleY: 1, scaleX: 1, duration: 0.12, ease: "sine.in" }}, T + d + 0.1);
        }});
        tl.to(`#${{p}}-t`, {{ scale: 0, duration: 0.15, ease: "back.in(2)" }}, T + o.stay - 0.15);
        tl.to(`#${{p}}-h`, {{ x: 620 * s, duration: 0.3, ease: "power2.in" }}, T + o.stay);
        tl.set(`#${{p}}-h`, {{ opacity: 0 }}, T + o.stay + 0.31);
      }},
      // shades drop on, bounces to the beat, confetti from both sides
      dance(p, T, o) {{
        IN(p, T - 0.5, o);
        tl.fromTo(`#${{p}}-e1`, {{ opacity: 1, y: -320 }}, {{ y: 0, duration: 0.22, ease: "bounce.out", immediateRender: false }}, T - 0.25);
        [0, 0.4, 0.8, 1.2].forEach((d, j) => {{
          tl.to(`#${{p}}-h`, {{ y: -70, rotation: j % 2 ? 12 : -12, duration: 0.16, ease: "power2.out" }}, T + d);
          tl.to(`#${{p}}-h`, {{ y: 0, duration: 0.18, ease: "power2.in" }}, T + d + 0.16);
          SQUASH(`#${{p}}-hs`, T + d + 0.34, 1.18, 0.85);
        }});
        tl.fromTo([`#${{p}}-p`, `#${{p}}-q`], {{ opacity: 1, scale: 0 }}, {{ scale: 1, duration: 0.2, ease: "back.out(3)", immediateRender: false }}, T - 0.05);
        for (let j = 0; j < 14; j++) {{
          const L = j % 2 === 0, k = Math.floor(j / 2);
          const dx = (L ? 1 : -1) * (90 + k * 34), up = -380 - (k % 3) * 120;
          tl.fromTo(`#${{p}}-c${{j}}`, {{ opacity: 1, x: 0, y: 0, rotation: 0 }}, {{ x: dx, y: up, rotation: 200 + k * 50, duration: 0.45, ease: "power2.out", immediateRender: false }}, T);
          tl.to(`#${{p}}-c${{j}}`, {{ y: up + 520, x: dx * 1.25, rotation: 540 + k * 40, duration: 1.0, ease: "power1.in" }}, T + 0.45);
          tl.set(`#${{p}}-c${{j}}`, {{ opacity: 0 }}, T + 1.45);
        }}
        BURST(p, o, T, -10, 0.8);
        FADE([`#${{p}}-p`, `#${{p}}-q`], T + 0.9);
        OUT(p, T + o.stay, o);
      }},
    }};
{chr(10).join(js)}
    window.__timelines["gags"] = tl;
  </script>
</template>
'''
(proj / "compositions").mkdir(exist_ok=True)
(proj / "compositions" / "gags.html").write_text(doc, encoding="utf-8")

mount = f'<div id="c-gags" data-composition-id="gags" data-composition-src="compositions/gags.html" data-start="0" data-duration="{DUR:g}" data-track-index="30" data-width="720" data-height="1280"></div>'
if 'data-composition-id="gags"' not in html_idx:
    # last child of the root composition: just before the root's closing tag (the </div> before </body>'s script)
    pos = html_idx.rfind("</div>", 0, html_idx.find("<script", html_idx.find('data-composition-id="main"')))
    html_idx = html_idx[:pos] + "  " + mount + "\n    " + html_idx[pos:]
    idx.write_text(html_idx, encoding="utf-8")
print(f"gags.html: {len(cfg)} gag(s), {k} sound cue(s), master volume {MASTER}; assets in assets/gag/; mounted: {'yes' if 'c-gags' in html_idx else 'no'}")
print("Credits for CC BY sounds: assets/gag/sfx/CREDITS.md")
