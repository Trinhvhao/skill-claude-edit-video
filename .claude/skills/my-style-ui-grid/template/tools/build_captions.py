"""Build compositions/captions.html for the UI-explainer style.

One caption line at a time, centred at ~15% H. Words blur in at their time; the newest word is ink,
earlier words turn grey; the line blurs out when the next one starts.

Markup in lines.txt (one caption line per text line):
    **bold**        heavier word
    *serif*         italic serif word (the "feeling" word)
    [boxed]         Figma-style blue selection box (max one per sentence)
    [*boxed serif*] both
    [bold *serif*]  one box mixing both, e.g. [three *prompts.*]
A plain box is always bold sans; serif inside a box stays light italic (as in the reference reels).
Timing, two modes:
    1) Manual (no voice yet):   start each line with @seconds, e.g. "@3.5 [git stash.]"
       Words are spread through the first part of the line's span. Last line: "@end 23.8".
    2) Word timestamps:         --words words.json  (whisper.cpp -oj -ml 1 output, or [{"w":..,"t":..}])
       Words in lines.txt (markup removed) must match the transcript tokens 1:1; @times are ignored.

Usage:  python tools/build_captions.py lines.txt [--words words.json] [--lag 0.15]
"""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKEN = re.compile(r'\[\*[^\]]+\*\]|\[[^\]]+\]|\*\*[^*]+\*\*|\*[^*]+\*|\S+')

ap = argparse.ArgumentParser()
ap.add_argument('lines')
ap.add_argument('--words')
ap.add_argument('--lag', type=float, default=0.15, help='captions trail the voice slightly')
ap.add_argument('--out', default=str(ROOT / 'compositions' / 'captions.html'))
a = ap.parse_args()

raw = [l.rstrip() for l in Path(a.lines).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
end = None
lines, manual = [], []
for l in raw:
    m = re.match(r'@end\s+([\d.]+)', l)
    if m:
        end = float(m.group(1)); continue
    m = re.match(r'@([\d.]+)\s+(.*)', l)
    manual.append(float(m.group(1)) if m else None)
    lines.append(m.group(2) if m else l)

words = [(li, w) for li, line in enumerate(lines) for w in TOKEN.findall(line)]

if a.words:
    data = json.loads(Path(a.words).read_text(encoding='utf-8'))
    if isinstance(data, dict):  # whisper.cpp JSON
        times = [o['offsets']['from'] / 1000 for o in data['transcription'] if o['text'].strip()]
    else:
        times = [o['t'] for o in data]
    assert len(times) == len(words), f'{len(words)} caption words vs {len(times)} transcript tokens — fix lines.txt'
    times = [t + a.lag for t in times]
    if end is None:
        end = times[-1] + 1.0
else:
    assert all(t is not None for t in manual), 'manual mode: every line needs an @seconds start'
    assert end is not None, 'manual mode: add "@end <seconds>"'
    times = []
    for li, line in enumerate(lines):
        n = len(TOKEN.findall(line))
        st, en = manual[li], (manual[li + 1] if li + 1 < len(lines) else end)
        step = min(0.32, (en - st) * 0.7 / max(n, 1))
        times += [st + i * step for i in range(n)]

starts = {}
for (li, _), t in zip(words, times):
    starts.setdefault(li, t)

blocks, rows = [], []
for li in range(len(lines)):
    st = max(0.0, starts[li] - 0.06)
    en = (starts[li + 1] - 0.06) if li + 1 < len(lines) else end
    spans = []
    for (wl, w), t in zip(words, times):
        if wl != li:
            continue
        cls, txt = 'w', w
        if w.startswith('[*'):
            cls, txt = 'w k s', w[2:-2]
        elif w.startswith('['):
            cls, txt = 'w k', w[1:-1]
        elif w.startswith('**'):
            cls, txt = 'w b', w[2:-2]
        elif w.startswith('*'):
            cls, txt = 'w s', w[1:-1]
        inner = re.sub(r"\*([^*]+)\*", r'<span class="s">\1</span>', html.escape(txt))
        if 'k' in cls.split():
            inner += '<i class="h1"></i><i class="h2"></i>'
        spans.append(f'<span class="{cls}" data-t="{max(st, t - 0.05):.3f}">{inner}</span>')
    cid = f'L{li:02}'
    blocks.append(f'    <div id="{cid}" class="cap clip" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="0"><div class="line">{" ".join(spans)}</div></div>')
    rows.append(f'["#{cid}",{st:.3f},{en:.3f}]')

doc = f'''<template>
  <style>
    @font-face {{ font-family: "Manrope"; font-weight: 400 800; src: url("assets/fonts/manrope-vietnamese.woff2") format("woff2");
      unicode-range: U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB; }}
    @font-face {{ font-family: "Manrope"; font-weight: 400 800; src: url("assets/fonts/manrope-latin-ext.woff2") format("woff2");
      unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF; }}
    @font-face {{ font-family: "Manrope"; font-weight: 400 800; src: url("assets/fonts/manrope-latin.woff2") format("woff2");
      unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }}
    @font-face {{ font-family: "Instrument Serif"; font-style: italic; font-weight: 400; src: url("assets/fonts/instrument-serif-italic.ttf") format("truetype"); }}
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cap {{ position: absolute; left: 0; width: 720px; top: 172px; height: 60px; text-align: center; z-index: 30; }}
    .line {{ display: inline-block; white-space: nowrap; font-family: "Manrope", sans-serif; font-weight: 500; font-size: 39px; line-height: 50px;
      letter-spacing: -0.015em; color: #111; }}
    .w {{ display: inline-block; position: relative; }}
    .b, .k {{ font-weight: 700; }}
    .k .s {{ margin-left: 0.12em; }}
    .s {{ font-family: "Instrument Serif", "EB Garamond", serif; font-style: italic; font-weight: 400; font-size: 47px; letter-spacing: -0.005em; }}
    .k {{ padding: 0 6px; background: rgba(59, 111, 216, 0.13); box-shadow: inset 0 0 0 1.5px #4a74d6; }}
    .k i {{ position: absolute; width: 6px; height: 6px; border-radius: 50%; background: #3b6fd8; }}
    .k .h1 {{ left: -3px; top: -3px; }} .k .h2 {{ right: -3px; bottom: -3px; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="720" data-height="1280">
{chr(10).join(blocks)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    const cues = [{",".join(rows)}];
    cues.forEach(([sel, st, en]) => {{
      const ws = document.querySelectorAll(sel + " .w");
      ws.forEach((w, i) => {{
        const at = parseFloat(w.dataset.t);
        tl.fromTo(w, {{ opacity: 0, filter: "blur(7px)", color: "#111111" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.2, ease: "power2.out" }}, at);
        if (i + 1 < ws.length) tl.to(w, {{ color: "#8c8c8c", duration: 0.15 }}, parseFloat(ws[i + 1].dataset.t) + 0.05);
      }});
      tl.to(sel + " .line", {{ opacity: 0, filter: "blur(8px)", duration: 0.12, ease: "power2.in" }}, en - 0.12);
    }});
    window.__timelines["captions"] = tl;
  </script>
</template>
'''
Path(a.out).write_text(doc, encoding='utf-8')
print(f'captions: {len(lines)} lines, {len(words)} words, end {end:.2f}s -> {a.out}')
