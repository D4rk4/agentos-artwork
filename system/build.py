"""Generate AgeNTOS USER stock resources. Python 3.10+, standard library only."""
from pathlib import Path
import struct

HERE = Path(__file__).resolve().parent
ATLAS = HERE.parent / "icons/atlas/ico"

# Monochrome cursor pixel bits are (AND << 1) | XOR.
BLACK, WHITE, CLEAR, INVERT = range(4)


def blank():
    return [bytearray([CLEAR]) * 32 for _ in range(32)]


def box(image, left, top, right, bottom, ink):
    for row in image[top:bottom+1]:
        row[left:right+1] = bytes([ink]) * (right-left+1)


def stroke(image, start, end, ink=BLACK):
    x, y = start
    dx, dy = end[0]-x, end[1]-y
    length = max(abs(dx), abs(dy), 1)
    for i in range(length+1):
        col = round(x + i*dx / length)
        row = round(y + i*dy / length)
        image[row][col] = ink


def shape(image, vertices):
    edges = list(zip(vertices, vertices[1:] + vertices[:1]))
    for y, row in enumerate(image):
        crossings = sorted(a + (y-b)*(c-a)/(d-b) for (a,b),(c,d) in edges
                           if min(b,d) <= y < max(b,d))
        for a,b in zip(crossings[::2], crossings[1::2]):
            for x in range(round(a), round(b) + 1):
                row[x] = WHITE
    for start,end in edges:
        stroke(image, start, end)


def pointer():
    image = blank()
    shape(image, [(0,0),(1,0),(15,14),(9,14),(13,22),(9,24),(5,15),(0,20)])
    return image


def text():
    image = blank()
    stroke(image, (15,6), (15,26), INVERT)
    for y,d in [(5,1), (27,-1)]:
        for i in [-1,1]:
            stroke(image, (15,y+d), (15+2*i,y), INVERT)
            stroke(image, (15+2*i,y), (15+5*i,y), INVERT)
    return image


def cross():
    image = blank()
    stroke(image, (2,16), (28,16), INVERT)
    stroke(image, (15,3), (15,29), INVERT)
    for x in (4,26):
        stroke(image, (x,14), (x,18), INVERT)
    for y in (5,27):
        stroke(image, (13,y), (17,y), INVERT)
    return image


def wait():
    image = blank()
    shape(image, [(8,6),(24,6),(24,9),(18,16),(24,23),(24,26),(8,26),(8,23),
                  (14,16),(8,9)])
    for top in [3,26]:
        box(image, 6,top,26,top+3,BLACK)
        box(image, 8,top+1,24,top+1,WHITE)
    for i in range(5):
        box(image, 12+i,10+i,20-i,10+i,BLACK)
        box(image, 11+i,24-i,21-i,24-i,BLACK)
    image[16][16] = image[18][16] = BLACK
    return image


def up():
    image = blank()
    shape(image, [(7,0),(14,9),(10,9),(10,23),(4,23),(4,9),(0,9)])
    return image


def drag():
    image = blank()
    box(image, 2,2,23,19,BLACK)
    box(image, 3,3,22,18,WHITE)
    box(image, 3,4,22,6,BLACK)
    box(image, 4,5,6,5,WHITE)
    box(image, 20,5,21,5,WHITE)
    shape(image, [(8,8),(9,8),(24,22),(17,22),(21,29),(18,31),(13,23),(8,27)])
    return image


def move():
    image = blank()
    # Four heads around (14,16), with a single continuous white shaft.
    quarter = [(0,-13),(5,-8),(2,-8),(2,-2),(8,-2),(8,-5)]
    points = []
    for _ in range(4):
        points.extend((14+x,16+y) for x,y in quarter)
        quarter = [(-y,x) for x,y in quarter]
    shape(image, points)
    return image


def resize(horizontal):
    image = blank()
    length = 13 if horizontal else 10
    head = [(length,0),(length-5,5),(length-5,2),
            (5-length,2),(5-length,5)]
    points = head + [(-x,-y) for x,y in head]
    if horizontal:
        shape(image, [(17+x,8+y) for x,y in points])
    else:
        shape(image, [(14+y,10+x) for x,y in points])
    return image


def diagonal(mirror):
    image = blank()
    points = [(7,6),(16,6),(13,9),(21,17),(24,14),
              (24,23),(15,23),(18,20),(10,12),(7,15)]
    shape(image, [(31-x if mirror else x,y) for x,y in points])
    return image


def resources():
    yield "NORMAL", (0,0), pointer()
    yield "IBEAM", (15,16), text()
    yield "WAIT", (16,16), wait()
    yield "CROSS", (15,16), cross()
    yield "UP", (7,0), up()
    yield "SIZE", (14,16), move()
    yield "ICON", (8,8), drag()
    yield "SIZENWSE", (7,6), diagonal(False)
    yield "SIZENESW", (24,6), diagonal(True)
    yield "SIZEWE", (17,8), resize(True)
    yield "SIZENS", (14,10), resize(False)


def directory(kind, colors, fields, size):
    return struct.pack("<3H4B2H2I", 0,1 if kind=="ICO" else 2,1,
                       32,32,colors,0,*fields,size,22)


def cursor(image, hot):
    assert image[hot[1]][hot[0]] != CLEAR
    planes = bytearray()
    for bit in (1,2):
        for row in reversed(image):
            assert len(row) == 32
            plane = sum((1 << (31-x)) for x,ink in enumerate(row) if ink & bit)
            planes.extend(plane.to_bytes(4,"big"))
    header = struct.pack("<IiiHHIIiiII", 40,32,64,1,1,0,len(planes),0,0,2,0)
    dib = header + struct.pack("<II", 0,0xffffff) + planes
    return directory("CUR",0,hot,len(dib)) + dib


def icon(role):
    data = (ATLAS / (role + ".ico")).read_bytes()
    for n in range(struct.unpack_from("<H",data,4)[0]):
        w,h,colors,_,planes,depth,size,offset = struct.unpack_from("<4B2H2I",data,6+16*n)
        if (w,h,colors,planes,depth) == (32,32,16,1,4):
            dib = data[offset:offset+size]
            assert len(dib) == 744
            return directory("ICO",16,(1,4),len(dib)) + dib
    raise ValueError(f"No 32px Atlas 16 frame for {role}")


ICONS = {"SAMPLE":"window", "HAND":"cross", "QUES":"help", "BANG":"warning", "NOTE":"info"}


def verify_cursor(raw, original, hot):
    assert struct.unpack_from("<3H4B2H2I", raw) == (0, 2, 1, 32, 32, 0, 0, *hot, 304, 22)
    assert struct.unpack_from("<IiiHHI", raw, 22) == (40, 32, 64, 1, 1, 0)
    assert struct.unpack_from("<II", raw, 62) == (0, 0xffffff)
    assert len(raw) == 326
    for y, row in enumerate(original):
        for x, expected in enumerate(row):
            pos = 70 + (31-y)*4 + x//8
            mask = 128 >> (x%8)
            decoded = 2*bool(raw[pos+128] & mask) + bool(raw[pos] & mask)
            assert decoded == expected, (x, y, decoded, expected)


def verify_icon(raw):
    assert struct.unpack_from("<3H4B2H2I", raw) == (0, 1, 1, 32, 32, 16, 0, 1, 4, 744, 22)
    assert struct.unpack_from("<IiiHHI", raw, 22) == (40, 32, 64, 1, 4, 0)
    pixels = raw[126:638]
    mask = raw[638:]
    assert len(mask) == 128 and any(mask) and any(n != 255 for n in mask)
    for i in range(1024):
        if mask[i//8] & (128 >> (i%8)):
            assert (pixels[i//2] >> (4 if i%2 == 0 else 0)) & 15 == 0


def generate():
    for name, hot, image in resources():
        data = cursor(image, hot)
        verify_cursor(data, image, hot)
        yield name + ".CUR", data
    for name, role in ICONS.items():
        data = icon(role)
        verify_icon(data)
        yield name + ".ICO", data


if __name__ == "__main__":
    for name, data in generate():
        (HERE / name).write_bytes(data)
