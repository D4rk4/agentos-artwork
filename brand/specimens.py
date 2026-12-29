"""Artwork proofs. The compact lettering here covers the specimens only."""
from identity import Grid, ROOT, SPEC, X, index, logo
from draw import draw

# Seven five-bit rows per character. Leave one left and two right bearings.
GLYPHS = {
    ' ': '00000000000000', '.': '00000000000606', '=': '00001f001f0000',
    '/': '01010204081010', '#': '0a0a1f0a1f0a0a', '-': '0000001f000000',
    '0': '0e11131519110e', '1': '040c040404040e', '2': '0e11010204081f',
    '3': '1e01010e01011e', '4': '02060a121f0202', '5': '1f10101e01011e',
    '6': '0608101e11110e', '7': '1f010102040808', '8': '0e11110e11110e',
    '9': '0e11110f01020c', 'A': '0e11111f111111', 'B': '1e11111e11111e',
    'C': '0f10101010100f', 'D': '1c12111111121c', 'E': '1f10101e10101f',
    'F': '1f10101e101010', 'G': '0f10101311110f', 'H': '1111111f111111',
    'I': '0e04040404040e', 'J': '0702020202120c', 'K': '11121418141211',
    'L': '1010101010101f', 'M': '111b1515111111', 'N': '11191915131311',
    'O': '0e11111111110e', 'P': '1e11111e101010', 'Q': '0e11111115120d',
    'R': '1e11111e141211', 'S': '0f10100e01011e', 'T': '1f040404040404',
    'U': '1111111111110e', 'V': '11111111110a04', 'W': '11111115151b11',
    'X': '11110a040a1111', 'Y': '11110a04040404', 'Z': '1f01020408101f',
    'a': '00000e010f110f', 'b': '10101e1111111e', 'c': '00000f1010100f',
    'd': '01010f1111110f', 'e': '00000e111f100f', 'f': '0304040e040404',
    'g': '00000f11110f010e', 'h': '10101e11111111', 'i': '04000c0404040e',
    'j': '020006020202020c', 'k': '10101214181412', 'l': '0c04040404040e',
    'm': '00001a15151515', 'n': '00001e11111111', 'o': '00000e1111110e',
    'p': '00001e11111e1010', 'q': '00000f11110f0101', 'r': '00001619101010',
    's': '00000f100e011e', 't': '04041f04040403', 'u': '0000111111110f',
    'v': '00001111110a04', 'w': '0000111115150a', 'x': '0000110a040a11',
    'y': '00001111110f010e', 'z': '00001f0204081f',
}


def label(grid, x, y, string, ink, terminal=False):
    for ch in string:
        glyph = bytes.fromhex(GLYPHS[ch])
        scan = [0,1,1,2,2,3,4,4,5,5,6,7] if terminal else range(len(glyph))
        for dy, row_index in enumerate(scan):
            if row_index >= len(glyph):
                continue
            row = glyph[row_index]
            for dx in range(5):
                if row & (16 >> dx):
                    grid.box(x+dx+1, y+dy, 1, 1, ink)
        x += 8


def diagnostic(name):
    t = SPEC['fatal']
    w, h = t['columns'], t['rows']
    assert (w, h) == (80, 25) and not t['decoration']
    g = Grid(w*8, h*16, index(t['background']))
    lines = (ROOT / 'trap' / (name+'.txt')).read_text(encoding='ascii').splitlines()
    assert len(lines) <= h and max(map(len, lines)) <= w and 'AgeNTOS' in lines
    for i, line in enumerate(lines):
        label(g, 0, i*16+2, line, index(t['foreground']), terminal=True)
    assert set(g.pixels()) == {0, 15}
    return g


def specimen():
    navy, white, black, cyan = map(index, ('navy', 'white', 'black', 'cyan'))
    g = Grid(600, 490, white)
    g.box(0, 0, 600, 134, navy)
    label(g, 24, 19, '01 / NIGHT', cyan)
    label(g, 424, 19, '16 PX GRID   VGA 16', cyan)
    g.paste(logo('night'), 124, 45, 4)
    label(g, 24, 155, '02 / PAPER', navy)
    label(g, 324, 155, '03 / MONO', black)
    g.box(299, 154, 1, 70, index('silver'))
    g.paste(logo('paper'), 24, 181, 2)
    g.paste(logo('mono'), 324, 181, 2)
    for i, name in enumerate(('navy', 'cyan', 'yellow', 'white', 'teal', 'black')):
        x = i*100
        g.box(x, 245, 100, 54, index(name))
        ink = white if name in ('navy', 'black', 'teal') else navy
        label(g, x+12, 258, name.upper(), ink)
        label(g, x+12, 280, SPEC['colors'][name], ink)
    g.box(0, 299, 600, 101, index('silver'))
    label(g, 24, 319, '04 / MARK', black)
    for x, scale in [(24, 1), (64, 2), (120, 3)]:
        g.box(x, 362-scale*8, 16*scale, 16*scale, navy)
        g.paste(logo('night', False), x, 362-scale*8, scale)
    label(g, 324, 319, '05 / ATLAS 16', black)
    for i, name in enumerate(['computer', 'group', 'terminal', 'paint', 'clock']):
        for p, color in enumerate(draw(name, 32)):
            if color != X:
                g.box(324+i*54+p%32, 346+p//32, 1, 1, color)
    g.box(0, 400, 600, 90, index('teal'))
    label(g, 24, 418, '06 / LAGOON', white)
    g.paste(logo('lagoon'), 24, 441, 2)
    for i, name in enumerate(('purple', 'fuchsia')):
        x = 324 + 126*i
        g.box(x, 425, 100, 25, index(name))
        label(g, x, 461, SPEC['colors'][name], white)
    return g


def about():
    """A specimen dialog at native desktop scale, not a screen capture."""
    navy, white, black, face = map(index, ('navy', 'white', 'black', 'silver'))
    g = Grid(416, 236, black)
    g.box(1, 1, 414, 234, face)
    g.box(4, 4, 408, 228, black)
    g.box(5, 5, 406, 226, white)
    g.box(5, 5, 406, 17, navy)
    g.box(5, 5, 17, 17, face)
    g.box(8, 12, 11, 3, black)
    g.box(9, 13, 9, 1, white)
    label(g, 156, 10, 'About AgeNTOS', white)
    g.paste(logo('paper'), 32, 38, 4)
    label(g, 120, 115, 'Agent Operation System', navy)
    g.box(32, 137, 352, 1, face)
    label(g, 44, 151, 'AgeNTOS boots from LiveCD via UEFI.', black)
    label(g, 44, 165, 'Restarting discards all session changes.', black)
    g.box(165, 191, 86, 28, black)
    g.box(167, 193, 82, 24, white)
    g.box(169, 195, 80, 22, index('silver'))
    g.box(247, 195, 2, 22, 8)
    g.box(169, 215, 78, 2, 8)
    label(g, 200, 201, 'OK', black)
    return g
