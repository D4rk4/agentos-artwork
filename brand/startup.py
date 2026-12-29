"""AgeNTOS UEFI menu specimens and BVID0002 artwork. No OS checkout needed."""
import struct
from itertools import groupby

from identity import Grid, PAL, ROOT, logo
from retrowave import star, sun, palm
from specimens import GLYPHS, label
from atlas_base import K, N, T, B, F, C, W, Y, P, S

GLYPHS.update({
    ':': '00060600060600', '(': '02040808080402', ')': '08040202020408',
    ',': '0000000000060604', ';': '0006060006060604', '!': '04040404040004',
    '"': '0a0a0a00000000', '$': '040f140e051e04', '%': '19190204081313',
    '&': '0c12140815120d', "'": '04040800000000', '*': '0004150e150400',
    '+': '0004041f040400', '<': '01020408040201', '>': '10080402040810',
    '?': '0e110102040004', '@': '0e11151716100e', '[': '0e08080808080e',
    ']': '0e02020202020e', '\\': '10100804020101', '^': '040a1100000000',
    '_': '000000000000001f', '`': '08040000000000', '{': '02040408040402',
    '|': '04040404040404', '}': '08040402040408', '~': '00000916000000',
})
assert set(GLYPHS) == set(map(chr, range(32, 127)))


def menu(advanced=False):
    screen = Grid(640, 400, K)
    lines = [''] * 25

    def put(row, col, text, fg=S, bg=K):
        assert len(text)+col <= 79 and not lines[row]
        lines[row] = ' '*col + text.rstrip()
        screen.box(col*8, row*16, len(text)*8, 16, bg)
        label(screen, col*8, row*16+2, text, fg, terminal=True)

    put(1, 0, 'AgeNTOS Advanced Options Menu' if advanced else
        'Please select the operating system to start:', C)
    choices = (['Boot Normally', 'Enable Boot Logging', 'Return to OS Choices Menu']
               if advanced else ['AgeNTOS', 'AgeNTOS (Boot Logging)'])
    for i, choice in enumerate(choices):
        active = i == int(advanced)
        put(4+i, 4, f' {choice:<57}', W if active else S, T if active else K)
    put(9, 0, 'Use the up and down arrow keys to move the highlight to your choice.')
    put(10, 0, 'Press ENTER to choose.')
    if not advanced:
        put(13, 0, 'Seconds until highlighted choice will be started automatically: 3', Y)
    put(19, 0, 'Press ESC to return to the OS Choices Menu.' if advanced else
        'For troubleshooting and advanced startup options, press F8.', C)
    return screen.png(), ('\n'.join(lines).rstrip()+'\n').encode('ascii')


def bmp(g):
    assert g.w % 8 == 0 and max(g.pixels()) < 16
    pixels = bytes((a << 4) + b for r in reversed(g.rows) for a,b in zip(r[::2], r[1::2]))
    colors = b''.join(bytes.fromhex(c)[::-1] + b'\0' for c in PAL)
    return (struct.pack('<2sIII', b'BM', 118+len(pixels), 0, 118)
            + struct.pack('<IiiHHIIiiII', 40, g.w, g.h, 1, 4, 0, len(pixels), 0, 0, 16, 0)
            + colors + pixels)


def trollface(g):
    """Overlay the indexed PNG37 artwork without replacing the sun or its gaps."""
    mask = (ROOT / 'boot/retrowave/trollface.mask').read_text(encoding='ascii').splitlines()
    assert len(mask) == 69 and all(len(row) == 85 for row in mask)
    colors = {'#': K, 'W': W}
    for y, row in enumerate(mask, 208):
        # PNG37 faces left. Mirror only the overlay so it faces right.
        for x, cell in enumerate(reversed(row), 278):
            if cell != '.':
                assert (x-320)**2 + (y-251)**2 <= 55**2
                g.rows[y][x] = colors[cell]


def splash():
    g = Grid(640, 480, N)
    for x, y, r in [(52,52,4),(116,169,3),(410,39,2),(572,82,3),(528,173,3),
                    (226,196,2),(81,180,1),(576,201,1),(200,30,1)]:
        star(g, x, y, r)
    g.paste(logo('night'), 100, 57, 5)
    title = Grid(176, 8)
    label(title, 0, 0, 'Agent Operation System', C)
    g.paste(title, 144, 158, 2)
    for y, color in [(217, P),(243, T),(266, C),(280, N),(298, K)]:
        g.box(0, y, 640, 480-y, color)
    sun(g, 320, 251, 55)
    trollface(g)
    g.box(0, 280, 640, 66, K)
    for y in range(66):
        for i in range(-23, 24):
            x = 320+i*(y+14)
            g.box(x-max(0,i), 280+y, max(1, abs(i)), 1, T)
    for y in (280,284,291,303,321,345):
        g.box(0, y, 640, 1, F if y > 280 else W)
    for x, sign in [(37, 1), (604, -1)]:
        palm(g, x, 307, 116, sign)
        palm(g, x+sign*60, 302, 70, sign)
        for i in range(160):
            g.box(i if sign == 1 else 639-i, 276+i//15, 1, 45-i//4, K)
    label(g, 148, 361, 'Starting up...', W, terminal=True)
    g.box(148, 382, 344, 16, C)
    g.box(149, 383, 342, 14, K)
    g.box(150, 384, 340, 12, N)
    return g


def assets():
    root = 'boot/retrowave/'
    for name in ('menu', 'advanced'):
        png, txt = menu(name == 'advanced')
        yield root+name+'.png', png
        yield root+name+'.txt', txt
    font = Grid(128, 208, K)
    for c in range(32, 256):
        label(font, c%16*8, c//16*13+1, chr(c) if c < 127 else '?', W, terminal=True)
    assert set(font.pixels()) == {K, W}
    strip = Grid(640, 6, T)
    for i, color in enumerate([N, P, F, Y, W, C]):
        strip.box(192+i*32, 0, 32, 6, color)
    g = splash()
    runs = sum(1 for row in g.rows for _ in groupby(row))
    size = 16 + 64 + 256*13 + 640*3 + 2*runs
    assert size <= 49152, size
    assert all(row[150:490] == bytes([N])*340 for row in g.rows[384:396])
    for name, grid in [('splash', g), ('activity', strip), ('font', font)]:
        yield root+name+'.bmp', bmp(grid)
    # Preview only. Firmware owns both the measured fill and the moving strip.
    g.paste(strip, 0, 474)
    g.box(150, 384, 170, 12, W)
    yield root+'preview.png', g.png()
