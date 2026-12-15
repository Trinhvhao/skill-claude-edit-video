"""Scan a video project's footage and keep footage/manifest.csv up to date.

Usage:
    python scan_footage.py <project-dir>          # scans <project>/inbox and <project>/footage/**
    python scan_footage.py <library-dir> --library # scans every folder of a shared library

For each media file it measures duration, size, fps and audio, writes a frame grid
to footage/_sheets/<id>.jpg, and adds a draft row to the manifest. Rows that already
exist keep everything the AI or the person filled in; a file that was moved is matched
by name and size and only its path is updated. Nothing is uploaded or changed in place.
"""
from pathlib import Path
import argparse, csv, json, shutil, subprocess, sys

VIDEO = {'.mp4', '.mov', '.m4v', '.mkv', '.webm', '.avi', '.mts'}
IMAGE = {'.jpg', '.jpeg', '.png', '.webp', '.heic'}
AUDIO = {'.wav', '.mp3', '.m4a', '.aac', '.flac', '.ogg'}
COLUMNS = ['id', 'file', 'type', 'style', 'description', 'usable_in', 'usable_out',
           'duration', 'width', 'height', 'fps', 'orientation', 'has_audio', 'tone',
           'keywords', 'source', 'license', 'size_bytes', 'notes']
SKIP_DIRS = {'_sheets'}


def find_tool(name):
    ws = Path(__file__).resolve().parents[4]          # <ROOT>
    local = ws / 'tools' / 'runtime' / 'bin' / f'{name}.exe'
    if local.exists():
        return str(local)
    found = shutil.which(name)
    if not found:
        sys.exit(f'{name} not found: put it in tools/runtime/bin or on PATH')
    return found


FFPROBE, FFMPEG = find_tool('ffprobe'), find_tool('ffmpeg')


def probe(path):
    out = subprocess.run([FFPROBE, '-v', 'error', '-print_format', 'json', '-show_streams',
                          '-show_format', str(path)], capture_output=True, text=True)
    if out.returncode != 0:
        return None
    data = json.loads(out.stdout or '{}')
    v = next((s for s in data.get('streams', []) if s.get('codec_type') == 'video'), {})
    a = any(s.get('codec_type') == 'audio' for s in data.get('streams', []))
    w, h = int(v.get('width', 0) or 0), int(v.get('height', 0) or 0)
    rot = 0
    for sd in v.get('side_data_list', []) or []:
        rot = abs(int(sd.get('rotation', 0) or 0))
    if rot in (90, 270):
        w, h = h, w
    fps = ''
    if v.get('avg_frame_rate', '0/0') not in ('0/0', ''):
        n, d = v['avg_frame_rate'].split('/')
        fps = round(int(n) / int(d), 3) if int(d) else ''
    dur = float(data.get('format', {}).get('duration', 0) or 0)
    orient = '' if not w else ('doc' if h > w * 1.05 else 'ngang' if w > h * 1.05 else 'vuong')
    return dict(duration=round(dur, 2) if dur else '', width=w or '', height=h or '', fps=fps,
                orientation=orient, has_audio='co' if a else 'khong')


def make_sheet(path, kind, duration, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if kind == 'image':
        vf = 'scale=480:-2'
        cmd = [FFMPEG, '-v', 'error', '-y', '-i', str(path), '-vf', vf, '-frames:v', '1', str(dest)]
    else:
        rate = 12 / max(float(duration or 1), 1)
        # Stamp the source time before fps picks frames, so each label matches its frame.
        vf = ("scale=240:-2,"
              "drawtext=text='%{pts\\:hms}':x=6:y=6:fontsize=16:fontcolor=white:box=1:boxcolor=black@0.55,"
              f'fps={rate:.5f},tile=4x3:padding=4:color=white')
        cmd = [FFMPEG, '-v', 'error', '-y', '-i', str(path), '-an', '-vf', vf, '-frames:v', '1', str(dest)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 and kind != 'image':
        # drawtext needs a font on some builds: retry without timestamps.
        vf = f'fps={12 / max(float(duration or 1), 1):.5f},scale=240:-2,tile=4x3:padding=4:color=white'
        r = subprocess.run([FFMPEG, '-v', 'error', '-y', '-i', str(path), '-an', '-vf', vf,
                            '-frames:v', '1', str(dest)], capture_output=True, text=True)
    return r.returncode == 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('root', type=Path)
    ap.add_argument('--library', action='store_true', help='root is a shared library folder')
    opt = ap.parse_args()
    root = opt.root.resolve()
    if opt.library:
        base, scan_dirs = root, [root]
    else:
        base = root / 'footage'
        scan_dirs = [root / 'inbox', base]
        for t in ('a-roll', 'b-roll', 'screen', 'product', 'stock', 'ai'):
            (base / t).mkdir(parents=True, exist_ok=True)
        (root / 'inbox').mkdir(exist_ok=True)
    manifest, sheets = base / 'manifest.csv', base / '_sheets'

    rows = []
    if manifest.exists():
        with manifest.open(encoding='utf-8-sig', newline='') as f:
            rows = list(csv.DictReader(f))
    by_path = {r['file']: r for r in rows}

    files = []
    for d in scan_dirs:
        if d.exists():
            files += [p for p in d.rglob('*') if p.is_file() and not (SKIP_DIRS & set(p.parts))
                      and p.suffix.lower() in VIDEO | IMAGE | AUDIO]
    seen, added, moved = set(), 0, 0
    used_ids = {r['id'] for r in rows}
    next_n = 1
    for p in sorted(files):
        rel = p.relative_to(root).as_posix()
        seen.add(rel)
        size = str(p.stat().st_size)
        row = by_path.get(rel)
        if row is None:
            # Moved file: same name and size, old path gone.
            row = next((r for r in rows if Path(r['file']).name == p.name and r.get('size_bytes') == size
                        and not (root / r['file']).exists()), None)
            if row is not None:
                row['file'] = rel; moved += 1
        if row is None:
            while f'c{next_n:02}' in used_ids:
                next_n += 1
            row = {c: '' for c in COLUMNS}
            row['id'] = f'c{next_n:02}'; used_ids.add(row['id'])
            row['file'] = rel
            parent = p.parent.name
            row['type'] = parent if parent in ('a-roll', 'b-roll', 'screen', 'product', 'stock', 'ai') else ''
            rows.append(row); added += 1
        kind = 'image' if p.suffix.lower() in IMAGE else 'audio' if p.suffix.lower() in AUDIO else 'video'
        info = probe(p) or {}
        for k, v in info.items():
            row[k] = v
        row['size_bytes'] = size
        if kind == 'audio':
            row['orientation'] = ''
        if kind == 'image':
            row['duration'] = row['fps'] = ''
        parent = p.parent.name
        if not row.get('type') and parent in ('a-roll', 'b-roll', 'screen', 'product', 'stock', 'ai'):
            row['type'] = parent
        sheet = sheets / f"{row['id']}.jpg"
        if kind != 'audio' and not sheet.exists():
            if not make_sheet(p, kind, row.get('duration'), sheet):
                row['notes'] = (row.get('notes') or '') + ' [khong tao duoc luoi khung]'
        dur = f"{row['duration']}s" if row.get('duration') != '' else '-'
        res = f"{row['width']}x{row['height']}" if row.get('width') else '-'
        print(f"{row['id']:>4}  {kind:<5}  {dur:>7}  {res:>9}  am thanh: {row.get('has_audio', '')}  {rel}")

    missing = [r for r in rows if r['file'] not in seen]
    for r in missing:
        if '[mat file]' not in (r.get('notes') or ''):
            r['notes'] = (r.get('notes') or '') + ' [mat file]'
    base.mkdir(parents=True, exist_ok=True)
    with manifest.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)
    print(f'\n{len(files)} file | them {added} | doi cho {moved} | mat {len(missing)} -> {manifest}')


if __name__ == '__main__':
    main()
