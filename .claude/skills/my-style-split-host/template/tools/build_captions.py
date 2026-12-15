"""Build compositions/captions.html for the split-host style: ONE word on screen at a time.

lines.txt, one spoken line per row:
    @3.0 full  Muốn [miễn phí] thì dùng *ngay* nhé
    ^start ^mode ^words
Mode (where the word sits, must match MODES in index.html):
    split  between the top window and the host frame (top 1040), black      — default
    low    no host on screen, under the big window (top 1250), black
    full   over the full-face host (top 1480), white with soft shadow
    dark   dark scene, under the window (top 1250), white
Markup:
    [word]      white on a blue rounded box (numbers, names, the key word). Spaces allowed: [7 giây] is one token.
    *word*      italic serif in blue (feeling word)
    **word**    bold sans in blue (secondary numbers)
Timing:
    1) Manual: @seconds per line + "@end <seconds>". Words are spread evenly across the line.
    2) Word timestamps: --words words.json (whisper.cpp -oj -ml 1, or [{"w":..,"t":..}]). Tokens must match 1:1 (a [boxed phrase] counts
       as one token here, so box single words in this mode); @times are then ignored, modes are kept.
Usage:  python tools/build_captions.py lines.txt [--words words.json] [--lag 0.05]
"""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKEN = re.compile(r'\[[^\]]+\]|\*\*[^*]+\*\*|\*[^*]+\*|\S+')
TOP = {"split": 1040, "low": 1250, "full": 1480, "dark": 1250}

ap = argparse.ArgumentParser()
ap.add_argument('lines')
ap.add_argument('--words')
ap.add_argument('--lag', type=float, default=0.05)
ap.add_argument('--out', default=str(ROOT / 'compositions' / 'captions.html'))
a = ap.parse_args()

rows, end = [], None
for l in Path(a.lines).read_text(encoding='utf-8').splitlines():
    l = l.strip()
    if not l or l.startswith('#'):
        continue
    m = re.match(r'@end\s+([\d.]+)', l)
    if m:
        end = float(m.group(1)); continue
    m = re.match(r'(?:@([\d.]+)\s+)?(?:(split|low|full|dark)\s+)?(.*)', l)
    rows.append((float(m.group(1)) if m.group(1) else None, m.group(2) or 'split', m.group(3)))

toks = [(li, w) for li, (_, _, text) in enumerate(rows) for w in TOKEN.findall(text)]
if a.words:
    data = json.loads(Path(a.words).read_text(encoding='utf-8'))
    if isinstance(data, dict):
        times = [o['offsets']['from'] / 1000 for o in data['transcription'] if o['text'].strip()]
    else:
        times = [o['t'] for o in data]
    assert len(times) == len(toks), f'{len(toks)} caption tokens vs {len(times)} transcript tokens: fix lines.txt'
    times = [t + a.lag for t in times]
    end = end or times[-1] + 0.8
else:
    assert all(r[0] is not None for r in rows), 'manual mode: every line needs @seconds'
    assert end is not None, 'manual mode: add "@end <seconds>"'
    times = []
    for li, (st, _, text) in enumerate(rows):
        n = len(TOKEN.findall(text))
        en = rows[li + 1][0] if li + 1 < len(rows) else end
        step = (en - st - 0.1) / max(n, 1)
        times += [st + i * step for i in range(n)]

spans, cues = [], []
for i, ((li, w), t) in enumerate(zip(toks, times)):
    mode = rows[li][1]
    nxt = times[i + 1] if i + 1 < len(times) else end
    cls, txt = 'w', w
    if w.startswith('['):
        cls, txt = 'w k', w[1:-1]
    elif w.startswith('**'):
        cls, txt = 'w b', w[2:-2]
    elif w.startswith('*'):
        cls, txt = 'w s', w[1:-1]
    cls += f' m-{mode}'
    spans.append(f'      <span id="cw{i:03}" class="{cls}" style="top:{TOP[mode]}px">{html.escape(txt)}</span>')
    cues.append(f'[{i},{t:.3f},{nxt:.3f}]')

doc = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    #capL {{ position: absolute; inset: 0; z-index: 9; }}
    .w {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; opacity: 0;
      font-family: "Manrope", sans-serif; font-weight: 800; font-size: 74px; line-height: 1.1; letter-spacing: -0.02em; color: #111; white-space: nowrap; }}
    .k {{ background: #1f8bff; color: #fff; padding: 0 20px 6px; border-radius: 16px; }}
    .b {{ color: #1f8bff; }}
    .s {{ font-family: "Instrument Serif", serif; font-style: italic; font-weight: 400; font-size: 90px; color: #1f8bff; }}
    .m-full, .m-dark {{ color: #fff; text-shadow: 0 4px 22px rgba(0,0,0,.55); }}
    .m-full.k, .m-dark.k {{ text-shadow: none; }}
    .m-full.s, .m-dark.s {{ color: #fff; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
    <div id="capL" class="clip" data-start="0" data-duration="{end:.3f}" data-track-index="0">
{chr(10).join(spans)}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    // [index, in, out]: one word at a time, pop in, cut out when the next word lands
    const cues = [{",".join(cues)}];
    cues.forEach(([i, t0, t1]) => {{
      const sel = "#cw" + String(i).padStart(3, "0");
      tl.fromTo(sel, {{ opacity: 0, scale: 0.86, filter: "blur(6px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.12, ease: "back.out(2)" }}, t0);
      tl.set(sel, {{ opacity: 0 }}, t1);
    }});
    window.__timelines["captions"] = tl;
  </script>
</template>
'''
Path(a.out).write_text(doc, encoding='utf-8')
print(f'captions: {len(rows)} lines, {len(toks)} words, end {end:.2f}s -> {a.out}')
