"""Render the actual packed CUR masks against three AgeNTOS backgrounds."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "brand"))
from identity import Grid, PAL
from specimens import label

groups = ["NORMAL", "IBEAM", "WAIT", "CROSS", "UP", "SIZE", "ICON",
          "SIZENWSE", "SIZENESW", "SIZEWE", "SIZENS"]
# Use two free palette slots for the literal XOR colours in the proof.
PAL[9] = "ff7f7f"
PAL[11] = "ffff7f"
canvas = Grid(11*88+32, 360, 4)
canvas.box(0, 40, canvas.w, 108, 6)
canvas.box(0, 148, canvas.w, 108, 15)
label(canvas, 20, 16, "AgeNTOS  /  X11", 15)
label(canvas, 838, 16, "3X   /   3X   /   1X", 14)
for i, name in enumerate(groups):
    data = (HERE / (name + ".CUR")).read_bytes()
    cx = 60 + i*88
    label(canvas, cx-len(name)*4, 322, name, 15)
    dots = {}
    for y in range(32):
        for x in range(32):
            byte = 70 + (31-y)*4 + x//8
            bit = 128 >> (x%8)
            keep = bool(data[byte+128] & bit)
            flip = bool(data[byte] & bit)
            if not keep or flip:
                dots[x, y] = (keep, flip)
    xs, ys = zip(*dots)
    for cy, bg, zoom in [(94, 6, 3), (202, 15, 3), (284, 4, 1)]:
        for (x,y), (keep,flip) in dots.items():
            xx = cx + x*zoom - (min(xs)+max(xs)+1)*zoom//2
            yy = cy + y*zoom - (min(ys)+max(ys)+1)*zoom//2
            invert = {4: 11, 6: 9, 15: 0}
            color = invert[bg] if keep else (15 if flip else 0)
            canvas.box(xx, yy, zoom, zoom, color)
(HERE / "cursors.png").write_bytes(canvas.png())
