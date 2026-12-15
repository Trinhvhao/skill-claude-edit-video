"""Card FX: put any of the 17 talking-head effects on chosen moments of ANY video, and build a HyperFrames project.

Usage:
    python fx.py <spec.json> [--render] [--check]

spec.json:
{
  "source": "D:/.../video.mp4",          # any talking video, vertical or horizontal
  "out": "<ROOT>/projects/<slug>",
  "layout": "reel",                      # reel: the whole video plays, effects are accents on their windows
                                         # showcase: only the windows, back to back, on the grid page with the effect list
  "lang": "vi",                          # whisper language for "@word" cues
  "volume": 0.5,                         # SFX master level (0 = silent)
  "crop_x": null,                        # horizontal source: x of the 9:16 crop centre in source px (auto = the person)
  "trim": [a, b],                        # reel only: use just this part of the source (seconds); effect times stay on the source clock
  "title1": "...", "title2": "...", "end": "...",      # showcase header and end card (HTML allowed: <span>, <i>)
  "effects": [ {"fx": "frame-break", "from": 32.1, "to": 35.9, "at": "@dropped"}, ... ]
}
Effect times ("from"/"to") are seconds on the SOURCE clock. Times inside an effect are seconds from its "from",
or "@word" = when that word is said inside the window ("@word#2" second time, "@word+0.2" offset).
Names: English id, Vietnamese name (accents optional) or showcase number 1-17 (fxlib.ALIASES).
Outputs <out>/hf (HyperFrames project), <out>/work (cache), and with --render <out>/<slug>.mp4.
"""
from pathlib import Path
import json, re, shutil, subprocess, sys, unicodedata, hashlib
from types import SimpleNamespace

TOOLS = Path(__file__).resolve().parent
SKILL = TOOLS.parent
WS = SKILL.parents[2]   # workspace root: <ROOT>/.claude/skills/my-style-card-fx
sys.path.insert(0, str(WS / 'tools' / 'runtime' / 'matting-runtime'))
sys.path.insert(0, str(TOOLS))
import os
import numpy as np
import fxlib

FF = str(WS / 'tools' / 'runtime' / 'bin' / 'ffmpeg.exe')
FP = str(WS / 'tools' / 'runtime' / 'bin' / 'ffprobe.exe')
WHISPER = WS / 'tools' / 'runtime' / 'whisper-v183-download'
CLI = WS / '.claude' / 'skills' / 'hyperframes' / 'scripts' / 'plugin-cli.mjs'
W, H, FPS = 1080, 1920, 30


def run(args, **kw):
    return subprocess.run([FF, '-v', 'error', '-y', *args], check=True, **kw)


def probe(path):
    o = json.loads(subprocess.run([FP, '-v', 'error', '-show_entries', 'stream=codec_type,width,height:format=duration',
                                   '-of', 'json', str(path)], capture_output=True, check=True).stdout)
    v = next(s for s in o['streams'] if s['codec_type'] == 'video')
    return v['width'], v['height'], float(o['format']['duration']), any(s['codec_type'] == 'audio' for s in o['streams'])


def loud_stats(path, pre=''):
    """Measured loudness of a file's audio (ffmpeg loudnorm pass 1): dict with input_i, input_tp, input_lra, input_thresh, target_offset."""
    r = subprocess.run([FF, '-hide_banner', '-nostats', '-i', str(path), '-vn', '-af', (pre + ',' if pre else '') + 'loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json',
                        '-f', 'null', '-'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    t = r.stderr
    return json.loads(t[t.rindex('{'):t.rindex('}') + 1])


def loudnorm2(src_wav, out_wav, pre=''):
    """Two-pass loudness to -14 LUFS, true peak <= -1.5 dBTP. Pass 2 is linear (one gain for the whole file),
    so speech never 'pumps' the way one-pass loudnorm can."""
    m = loud_stats(src_wav, pre)
    ln = (f'loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={m["input_i"]}:measured_TP={m["input_tp"]}:measured_LRA={m["input_lra"]}'
          f':measured_thresh={m["input_thresh"]}:offset={m["target_offset"]}:linear=true')
    run(['-i', str(src_wav), '-af', (pre + ',' if pre else '') + ln + ',aresample=48000', '-ac', '2', '-c:a', 'pcm_s16le', str(out_wav)])


def master_check(mp4):
    """After render: the delivered file must sit at -14 LUFS (+-1) with true peak <= -1 dBTP. If not, fix the audio only (video copied)."""
    m = loud_stats(mp4)
    i, tp = float(m['input_i']), float(m['input_tp'])
    print(f'audio: {i:.1f} LUFS, true peak {tp:.1f} dBTP', flush=True)
    if abs(i + 14) <= 1 and tp <= -1: return
    tmp = Path(mp4).with_suffix('.fix.mp4')
    ln = (f'loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={m["input_i"]}:measured_TP={m["input_tp"]}:measured_LRA={m["input_lra"]}'
          f':measured_thresh={m["input_thresh"]}:offset={m["target_offset"]}:linear=true,aresample=48000')
    run(['-i', str(mp4), '-map', '0:v', '-map', '0:a', '-c:v', 'copy', '-af', ln, '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', str(tmp)])
    os.replace(tmp, mp4)
    m = loud_stats(mp4); print(f'audio fixed: {float(m["input_i"]):.1f} LUFS, true peak {float(m["input_tp"]):.1f} dBTP', flush=True)


_model = None


def rvm():
    global _model
    if _model is None:
        import onnxruntime as ort
        cfg = ort.SessionOptions(); cfg.intra_op_num_threads = 12
        _model = ort.InferenceSession(str(WS / 'tools' / 'runtime' / 'rvm' / 'rvm_mobilenetv3_fp32.onnx'),
                                      sess_options=cfg, providers=['CPUExecutionProvider'])
    return _model


def frames(path, w, h, ss=None, n=None, fps=None):
    args = [FF, '-v', 'error']
    if ss is not None: args += ['-ss', f'{ss}']
    args += ['-i', str(path)]
    if fps: args += ['-vf', f'fps={fps}']
    if n: args += ['-frames:v', str(n)]
    args += ['-f', 'rawvideo', '-pix_fmt', 'rgb24', 'pipe:1']
    p = subprocess.Popen(args, stdout=subprocess.PIPE)
    while True:
        d = p.stdout.read(w * h * 3)
        if len(d) != w * h * 3: break
        yield np.frombuffer(d, np.uint8).reshape(h, w, 3)
    p.wait()


def alpha_of(arr, state=None, warm=1, ratio=.25):
    m = rvm()
    st = state or [np.zeros((1, 1, 1, 1), np.float32) for _ in range(4)]
    inp = np.ascontiguousarray(arr.transpose(2, 0, 1)[None].astype(np.float32) / 255)
    for _ in range(warm):
        fgr, pha, *st = m.run(None, dict(src=inp, r1i=st[0], r2i=st[1], r3i=st[2], r4i=st[3], downsample_ratio=np.array([ratio], np.float32)))
    return np.uint8(np.clip((pha[0, 0] - .06) / .9, 0, 1) * 255), st


def head_of(alpha):
    rows = np.nonzero((alpha > 128).sum(1) > 16)[0]
    top = int(rows[0]) if len(rows) else 150
    xs = np.nonzero(alpha[top:top + 260] > 128)[1]
    return dict(x=int(np.median(xs)) if len(xs) else 540, top=top)


def person_cx(src, sw, sh, t):
    """centre x (source px) of the person at time t, by RVM on a small frame"""
    sw2, sh2 = 512, int(512 * sh / sw) // 2 * 2
    raw = subprocess.run([FF, '-v', 'error', '-ss', f'{t}', '-i', str(src), '-frames:v', '1', '-vf', f'scale={sw2}:{sh2}',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', 'pipe:1'], capture_output=True, check=True).stdout
    arr = np.frombuffer(raw, np.uint8).reshape(sh2, sw2, 3)
    a, _ = alpha_of(arr, warm=8, ratio=.5)
    xs = np.nonzero(a[: int(sh2 * .55)] > 128)[1]
    return float(np.median(xs)) * sw / sw2 if len(xs) else sw / 2


def crop_filter(sw, sh, cx):
    if sw / sh > W / H + 0.01:                      # wider than 9:16: crop width
        cw = int(round(sh * W / H / 2) * 2)
        x0 = int(np.clip(cx - cw / 2, 0, sw - cw))
        return f'crop={cw}:{sh}:{x0}:0,scale={W}:{H}:flags=lanczos'
    return f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}'


def norm(w):
    w = unicodedata.normalize('NFC', w.lower())
    return re.sub(r"[^\w]", '', w)


def words_for(src, a, b, lang, work):
    key = hashlib.md5(f'{src}|{a}|{b}|{lang}'.encode()).hexdigest()[:10]
    jf = work / f'words_{key}.json'
    if jf.exists():
        return json.loads(jf.read_text(encoding='utf-8'))
    wav = work / f'w_{key}.wav'
    run(['-ss', f'{a}', '-t', f'{b - a}', '-i', str(src), '-vn', '-ac', '1', '-ar', '16000', str(wav)])
    subprocess.run([str(WHISPER / 'unpacked' / 'Release' / 'whisper-cli.exe'), '-m', str(WHISPER / 'small-q5-verified.bin'),
                    '-f', str(wav), '-l', lang, '-t', '8', '-ml', '1', '-sow', '-oj', '-of', str(work / f'w_{key}')], check=True, capture_output=True)
    js = json.loads((work / f'w_{key}.json').read_text(encoding='utf-8'))
    out = [dict(t=round(x['offsets']['from'] / 1000, 3), w=x['text'].strip()) for x in js['transcription'] if x['text'].strip()]
    jf.write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
    return out


def resolve(v, words, label):
    if isinstance(v, dict): return {k: resolve(x, words, label) for k, x in v.items()}
    if isinstance(v, list): return [resolve(x, words, label) for x in v]
    if isinstance(v, str) and v.startswith('@'):
        m = re.match(r'@([^#+\-]+)(?:#(\d+))?([+\-][\d.]+)?$', v)
        if not m: raise SystemExit(f'{label}: bad cue {v}')
        target, nth, off = norm(m.group(1)), int(m.group(2) or 1), float(m.group(3) or 0)
        hits = [w['t'] for w in words if norm(w['w']).startswith(target)]
        if len(hits) < nth:
            raise SystemExit(f'{label}: word "{m.group(1)}" not heard in window. Heard: ' + ' '.join(w['w'] for w in words))
        return round(max(0, hits[nth - 1] + off), 3)
    return v


def needs_words(v):
    if isinstance(v, dict): return any(needs_words(x) for x in v.values())
    if isinstance(v, list): return any(needs_words(x) for x in v)
    return isinstance(v, str) and v.startswith('@')


# ------------------------------------------------------------------------------------- build
def main():
    spec_path = Path(sys.argv[1])
    spec = json.loads(spec_path.read_text(encoding='utf-8'))
    src = Path(spec['source'])
    out = Path(spec['out']); hf = out / 'hf'; A = hf / 'assets'; work = out / 'work'
    for d in (A / 'fonts', A / 'sfx', work): d.mkdir(parents=True, exist_ok=True)
    layout = spec.get('layout', 'reel'); reel = layout == 'reel'
    lang = spec.get('lang', 'vi'); master = float(spec.get('volume', .5))
    for f in (SKILL / 'assets' / 'fonts').iterdir(): shutil.copy(f, A / 'fonts' / f.name)
    for f in (SKILL / 'assets' / 'sfx').iterdir(): shutil.copy(f, A / 'sfx' / f.name)
    shutil.copy(WS / 'library' / 'brand' / 'host-avatar.png', A / 'host-avatar.png')
    (hf / 'hyperframes.json').write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}, "media": {"autoProxy": True},
        "authoringSkill": "hyperframes"}, indent=2))
    sw, sh, sdur, has_a = probe(src)
    cache_f = work / 'cache.json'
    cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}

    effs = []
    for k, e in enumerate(spec['effects'], 1):
        name = fxlib.ALIASES.get(fxlib.norm(e['fx']), e['fx'])
        if name not in fxlib.FX: raise SystemExit(f'unknown effect {e["fx"]}. Known: ' + ', '.join(fxlib.FX))
        a, b = float(e['from']), float(e['to'])
        effs.append(dict(id=f'e{k}', n=k, fx=name, a=a, b=b, D=round(b - a, 3), raw={x: y for x, y in e.items() if x not in ('fx', 'from', 'to')}))
    effs_sorted = sorted(effs, key=lambda e: e['a'])
    if reel:
        for e1, e2 in zip(effs_sorted, effs_sorted[1:]):
            if e2['a'] < e1['b']: raise SystemExit(f'{e1["id"]} and {e2["id"]} overlap')

    # ---- footage ----
    if reel:
        cx = spec.get('crop_x')
        if cx is None and sw / sh > W / H + .01:
            cx = float(np.median([person_cx(src, sw, sh, sdur * f) for f in (.1, .3, .5, .7, .9)]))
        vf = crop_filter(sw, sh, cx or sw / 2)
        ta, tb = spec.get('trim', [0, sdur])
        sig = f'{src}|{vf}|{ta}|{tb}|audio2'
        if cache.get('base') != sig or not (A / 'base.mp4').exists():
            print('base video ...', flush=True)
            run(['-ss', f'{ta}', '-i', str(src), '-t', f'{tb - ta}', '-an', '-vf', f'fps={FPS},{vf}', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-g', '30', str(A / 'base.mp4')])
            if has_a:
                run(['-ss', f'{ta}', '-i', str(src), '-t', f'{tb - ta}', '-vn', '-af', 'aresample=48000,afade=t=in:d=0.05', '-ac', '2', '-c:a', 'pcm_s24le', str(work / 'voice_raw.wav')])
                loudnorm2(work / 'voice_raw.wav', A / 'voice.wav')
            cache['base'] = sig
        for e in effs:
            e['S'] = round(e['a'] - ta, 3)
            if e['a'] < ta or e['b'] > tb: raise SystemExit(f'{e["id"]} is outside trim {ta}-{tb}')
        total = round(tb - ta, 3)
    else:
        t = 0.0
        for e in effs: e['S'] = round(t, 3); t += e['D']
        total = round(t + 2.4, 3)

    for e in effs:
        sig = f'{src}|{e["a"]}|{e["b"]}|{layout}|{spec.get("crop_x")}|{spec.get("trim")}'
        mp4 = A / f'{e["id"]}.mp4'
        if cache.get(e['id']) != sig or not mp4.exists():
            print(f'{e["id"]} {e["fx"]}: footage', flush=True)
            if reel:
                run(['-ss', f'{e["S"]}', '-i', str(A / 'base.mp4'), '-t', f'{e["D"]}', '-an', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-g', '15', str(mp4)])
            else:
                cx = spec.get('crop_x') or (np.mean([person_cx(src, sw, sh, e['a'] + e['D'] * f) for f in (.25, .5, .75)]) if sw / sh > W / H + .01 else sw / 2)
                run(['-ss', f'{e["a"]}', '-i', str(src), '-t', f'{e["D"]}', '-an', '-vf', f'fps={FPS},{crop_filter(sw, sh, cx)}',
                     '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-g', '15', str(mp4)])
            for f in A.glob(f'{e["id"]}*.webm'): f.unlink()
            cache.pop(e['id'] + ':head', None)
            cache[e['id']] = sig
        fxd = fxlib.FX[e['fx']]
        webm = A / f'{e["id"]}.webm'
        if fxd['cut'] and not webm.exists():
            print(f'{e["id"]} {e["fx"]}: cut-out', flush=True)
            enc = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pixel_format', 'rgba', '-video_size', f'{W}x{H}', '-framerate', str(FPS),
                                    '-i', 'pipe:0', '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '0', '-crf', '22', '-g', '15',
                                    '-auto-alt-ref', '0', '-row-mt', '1', '-deadline', 'good', '-cpu-used', '5', str(webm)], stdin=subprocess.PIPE)
            st, first = None, True
            for arr in frames(mp4, W, H):
                al, st = alpha_of(arr, st, warm=10 if first else 1)
                if first: cache[e['id'] + ':head'] = head_of(al); first = False
                enc.stdin.write(np.ascontiguousarray(np.dstack([arr, al])).tobytes())
            enc.stdin.close(); enc.wait()
        if fxd['sticker'] and not (A / f'{e["id"]}s.webm').exists():
            dil = ','.join(['dilation'] * 15)
            fc = (f'[0:v]format=rgba,split[o][m];[m]alphaextract,{dil},gblur=sigma=1.5,lutyuv=y=if(gt(val\\,90)\\,255\\,0)[d];'
                  f'color=white:s={W}x{H}:r={FPS}:d={e["D"]}[w];[w][d]alphamerge[wo];[wo][o]overlay=shortest=1:format=auto,format=yuva420p')
            run(['-c:v', 'libvpx-vp9', '-i', str(webm), '-filter_complex', fc, '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '0', '-crf', '24',
                 '-g', '15', '-auto-alt-ref', '0', '-row-mt', '1', '-cpu-used', '5', str(A / f'{e["id"]}s.webm')])
        if e['id'] + ':head' not in cache:
            hs = []
            for f in (.25, .5, .75):
                arr = next(frames(mp4, W, H, ss=e['D'] * f, n=1))
                al, _ = alpha_of(arr, warm=10); hs.append(head_of(al))
            cache[e['id'] + ':head'] = dict(x=int(np.mean([h['x'] for h in hs])), top=int(np.mean([h['top'] for h in hs])))
        e['h'] = cache[e['id'] + ':head']
        cache_f.write_text(json.dumps(cache, indent=1))

    if not reel:   # voice = the windows end to end
        parts, lab = [], []
        for k, e in enumerate(effs):
            parts += ['-ss', f'{e["a"]}', '-t', f'{e["D"]}', '-i', str(src)]
            lab.append(f'[{k}:a]aresample=48000,afade=t=in:d=0.025,afade=t=out:st={e["D"] - .03:.3f}:d=0.03[a{k}]')
        fc = ';'.join(lab) + ';' + ''.join(f'[a{k}]' for k in range(len(effs))) + f'concat=n={len(effs)}:v=0:a=1[o]'
        run([*parts, '-filter_complex', fc, '-map', '[o]', '-ac', '2', '-ar', '48000', '-c:a', 'pcm_s24le', str(work / 'voice_raw.wav')])
        loudnorm2(work / 'voice_raw.wav', A / 'voice.wav')

    # ---- params ----
    for e in effs:
        p = fxlib.FX[e['fx']]['defaults'](e['D'], reel)
        raw = e['raw']
        if needs_words(raw):
            words = words_for(src, e['a'], e['b'], lang, work)
            raw = resolve(raw, words, e['id'])
        p.update(raw)
        e['p'] = p

    # ---- html ----
    fr = 0 if reel else 64
    scenes, js, sfx = [], [], []
    for e in effs:
        fxd = fxlib.FX[e['fx']]
        def vid(kind, cls='', style='', e=e):
            src_ = {'m': f'{e["id"]}.mp4', 'w': f'{e["id"]}.webm', 's': f'{e["id"]}s.webm'}[kind]
            st = f' style="{style}"' if style else ''
            return (f'<video id="{e["id"]}-{kind}" class="clip fill {cls}" src="assets/{src_}" muted playsinline data-start="{e["S"]}" '
                    f'data-duration="{e["D"]}" data-track-index="{10 + "mws".index(kind)}"{st}></video>')
        badge = '' if reel else f'<div class="badge">{e["n"]:02d}/{len(effs):02d}</div>'
        c = SimpleNamespace(id=e['id'], S=e['S'], D=e['D'], p=e['p'], h=e['h'], reel=reel, vid=vid, badge=badge, fr=fr)
        inner = f'<div class="fx" id="{e["id"]}">{fxd["html"](c)}</div>'
        if reel:
            scenes.append(f'<div class="scene" id="{e["id"]}-sc">{inner}</div>')
        else:
            scenes.append(f'<div class="scene" id="{e["id"]}-sc"><div class="slot">{inner}</div><div class="pill">{fxlib.esc(fxd["name_vi"])}</div></div>')
        js.append('{ const id=%s, S=%s, D=%s, p=%s, h=%s, reel=%s; const q = s => "#" + id + s;\n%s\n}' % (
            json.dumps(e['id']), e['S'], e['D'], json.dumps(e['p'], ensure_ascii=False), json.dumps(e['h']), 'true' if reel else 'false', fxd['js']))
        sfx += [(e['S'] + t, s, g) for t, s, g in fxd['sfx'](c)]
        if not reel and e['n'] > 1: sfx.append((e['S'] - .16, 'whoosh-short', .3))

    names = [fxlib.FX[e['fx']]['name_vi'] for e in effs]
    n = len(effs)
    rows = 9 if n > 9 else n
    lis = ''.join(f'<div class="li" id="li{k + 1}" style="left:{88 + (k // rows) * 465}px;top:{302 + (k % rows) * 36}px"><i class="lf"></i>'
                  f'<em>{k + 1:02d}</em>{fxlib.esc(nm)}<b>✓</b></div>' for k, nm in enumerate(names))
    tpl = (TOOLS / 'page.html').read_text(encoding='utf-8')
    page = (tpl.replace('{{FXCSS}}', fxlib.CSS).replace('{{TOTAL}}', str(total)).replace('{{LAYOUT}}', layout)
            .replace('{{FR}}', str(fr)).replace('{{SCENES}}', '\n'.join(scenes)).replace('{{FXJS}}', '\n'.join(js))
            .replace('{{SEGS}}', json.dumps([dict(id=e['id'], n=e['n'], S=e['S'], D=e['D'], fx=e['fx']) for e in effs]))
            .replace('{{LIST}}', '' if reel else lis)
            .replace('{{T1}}', spec.get('title1', f'<span>{n}</span> hiệu ứng video'))
            .replace('{{T2}}', spec.get('title2', '<i>Talking head</i> dựng bằng code'))
            .replace('{{END}}', spec.get('end', f'<div class="n">{n}/{n}</div><div class="q">Bạn thích hiệu ứng<br><i>số mấy?</i></div>'))
            .replace('{{ENDS}}', str(round(effs[-1]['S'] + effs[-1]['D'], 3)))
            .replace('{{BASE}}', f'<video id="base" class="clip fill" src="assets/base.mp4" muted playsinline data-start="0" data-duration="{total}" data-track-index="2"></video>' if reel else '')
            .replace('{{VOICE}}', f'<audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="{total if reel else round(effs[-1]["S"] + effs[-1]["D"], 3)}" data-track-index="1"></audio>'
                     if (A / 'voice.wav').exists() else '')
            .replace('{{SFX}}', f'<audio id="sfx" class="clip" src="assets/sfx_mix.wav" data-start="0" data-duration="{total}" data-track-index="3"></audio>' if (sfx and master > 0) else ''))
    (hf / 'index.html').write_text(page, encoding='utf-8')

    # ---- sfx mix ----
    if sfx and master > 0:
        sfx = [(max(0, t), s, g) for t, s, g in sorted(sfx)]
        ins, lab = [], []
        for k, (t, s, g) in enumerate(sfx):
            ins += ['-i', str(A / 'sfx' / f'{s}.wav')]
            ms = int(t * 1000)
            lab.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g * master:.3f},adelay={ms}|{ms}[s{k}]')
        fc = ';'.join(lab) + ';' + ''.join(f'[s{k}]' for k in range(len(sfx))) + f'amix=inputs={len(sfx)}:normalize=0:duration=longest,apad=whole_dur={total}[o]'
        run([*ins, '-filter_complex', fc, '-map', '[o]', '-t', f'{total}', '-ar', '48000', '-ac', '2', str(A / 'sfx_mix.wav')])
    (work / 'resolved.json').write_text(json.dumps([dict(id=e['id'], fx=e['fx'], S=e['S'], D=e['D'], head=e['h'], params=e['p']) for e in effs], ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'built {hf / "index.html"}  ({layout}, {n} effects, {total}s)')

    if '--check' in sys.argv or '--render' in sys.argv:
        subprocess.run(['node', str(CLI), 'check', '--json'], cwd=hf, capture_output=True)
    if '--render' in sys.argv:
        dst = out / f'{out.name}.mp4'
        subprocess.run(['node', str(CLI), 'render', '-o', str(dst), '--quiet'], cwd=hf, check=True)
        master_check(dst)
        print('rendered', dst)


if __name__ == '__main__':
    main()
