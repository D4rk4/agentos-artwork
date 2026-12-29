"""AgeNTOS pixel masters. Coordinates are cells, colours are Atlas 16 indices."""
import json
from pathlib import Path
import struct
import sys
import zlib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'icons'))
from build import PAL, X, check_ico, chunk, dib, ico

SPEC = json.loads((ROOT / 'brand/brand.json').read_text(encoding='utf-8'))
assert PAL == (ROOT / SPEC['paletteSource']).read_text().split()


def index(name):
    return PAL.index(SPEC['colors'][name][1:].lower())


# I: left stroke / L: right stroke / C: independent cursor.
MARK = """
................
......IILL......
......IILL......
.....IIILLL.....
.....IIILLL.....
....III..LLL....
....III..LLL....
...IIII..LLLL...
...III....LLL...
..IIII....LLLL..
..III.CCCC.LLL..
.IIII.CCCC.LLLL.
.III..CCCC..LLL.
IIII........LLLL
IIII........LLLL
................
""".strip().split()
# Twelve rows, including a two-cell descender. A g e N T O S.
TYPE = {
    'A': '3c 7e e7 c3 c3 ff ff c3 c3 c3 00 00',
    'g': '00 00 7f ff c3 c3 c3 ff 7f 03 03 7e',
    'e': '00 00 7e ff c3 ff fe c0 ff 7e 00 00',
    'N': 'c3 e3 e3 f3 db db cf c7 c7 c3 00 00',
    'T': 'ff ff 18 18 18 18 18 18 18 18 00 00',
    'O': '7e ff c3 c3 c3 c3 c3 c3 ff 7e 00 00',
    'S': '7f ff c0 c0 7e 7f 03 03 ff fe 00 00',
}


class Grid:
    def __init__(self, width, height, fill=X):
        self.w, self.h = width, height
        self.rows = [bytearray([fill]) * width for _ in range(height)]

    def box(self, x, y, w, h, color):
        left, right = max(0, x), min(self.w, x + w)
        if right > left:
            for j in range(max(y, 0), min(self.h, y + h)):
                self.rows[j][left:right] = bytes([color]) * (right - left)

    def paste(self, source, x, y, scale=1):
        for j, row in enumerate(source.rows):
            for i, pixel in enumerate(row):
                if pixel != X:
                    self.box(x+i*scale, y+j*scale, scale, scale, pixel)

    def pixels(self):
        return b''.join(self.rows)

    def png(self, zoom=1):
        transparent = X in self.pixels()
        palette = bytes.fromhex(''.join(PAL)) + (bytes(3) if transparent else b'')
        ihdr = struct.pack('>IIBBBBB', self.w*zoom, self.h*zoom, 8, 3, 0, 0, 0)
        data = b''.join((b'\0' + b''.join(bytes([p])*zoom for p in row))*zoom
                        for row in self.rows)
        return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'PLTE', palette)
                + (chunk(b'tRNS', b'\xff'*16+b'\0') if transparent else b'')
                + chunk(b'IDAT', zlib.compress(data, 9)) + chunk(b'IEND', b''))

    def svg(self, title):
        paths = {}
        for y, row in enumerate(self.rows):
            x = 0
            while x < self.w:
                p, start = row[x], x
                while x < self.w and row[x] == p:
                    x += 1
                if p != X:
                    paths.setdefault(p, []).append(f'M{start} {y}h{x-start}v1H{start}Z')
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w*4}" '
                 f'height="{self.h*4}" viewBox="0 0 {self.w} {self.h}" '
                 f'shape-rendering="crispEdges" role="img"><title>{title}</title>']
        for p, segments in paths.items():
            parts.append(f'<path fill="#{PAL[p]}" d="{"".join(segments)}"/>')
        return ('\n'.join(parts) + '\n</svg>\n').encode()


def logo(theme, full=True):
    colors = SPEC['themes'][theme]
    ink, link, cursor = [index(colors[k]) for k in ('ink', 'link', 'cursor')]
    grid = Grid(*SPEC['geometry']['lockup' if full else 'mark'])
    assert len(MARK) == 16 and all(len(row) == 16 for row in MARK)
    for y, line in enumerate(MARK):
        for x, letter in enumerate(line):
            grid.rows[y][x] = {'.': X, 'I': ink, 'L': link, 'C': cursor}[letter]
    if full:
        for i, letter in enumerate(SPEC['name']):
            for y, bits in enumerate(bytes.fromhex(TYPE[letter])):
                for x in range(8):
                    if bits & (128 >> x):
                        grid.rows[y+3][20+10*i+x] = link if letter in 'NT' else ink
    return grid


def masters():
    for theme in SPEC['themes']:
        for name in ('mark', 'lockup'):
            grid = logo(theme, name == 'lockup')
            yield f'brand/assets/{name}-{theme}.svg', grid.svg('AgeNTOS')
    avatar = Grid(24, 24, index('navy'))
    avatar.paste(logo('night', False), 4, 4)
    yield 'brand/assets/avatar.png', avatar.png(20)
    frames = {}
    for size in (16, 32, 48, 64):
        tile = Grid(size, size, index('navy'))
        tile.paste(logo('night', False), 0, 0, size//16)
        frames[size] = tile.pixels()
        if size == 16:
            yield 'brand/assets/mark-16.png', tile.png()
    data = ico({s: dib(p, s) for s, p in frames.items()})
    check_ico(data, frames)
    yield 'brand/assets/agentos.ico', data
