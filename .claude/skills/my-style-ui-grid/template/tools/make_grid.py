# Straight, even grid measured from the reference (styles/ui-grid/refs/ref-1.mp4):
# 48 px square cells, 1.5 px lines in black at 10 % (crossings come out darker, like the original),
# covering the whole frame. Taller than the frame so the page can scroll up by whole cells.
import sys
W, STEP, LINE, ALPHA = 720, 48, 1.5, 0.10
ROWS_EXTRA = 24                      # cells of scroll room below the frame
H = 1280 + STEP * ROWS_EXTRA
lines = []
for x in range(0, W + 1, STEP):
    lines.append(f'<rect x="{x}" y="0" width="{LINE}" height="{H}"/>')
for y in range(0, H + 1, STEP):
    lines.append(f'<rect x="0" y="{y}" width="{W}" height="{LINE}"/>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<g fill="#000" fill-opacity="{ALPHA}">{"".join(lines)}</g></svg>')
open(sys.argv[1] if len(sys.argv) > 1 else "assets/grid.svg", "w").write(svg)
print("grid ok", W, "x", H)
