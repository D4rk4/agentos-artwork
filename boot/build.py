"""Generate AgeNTOS startup bitmaps from the Atlas 16 monitor and custom type."""
from pathlib import Path
import math
import struct
from font import glyph

HERE = Path(__file__).resolve().parent
ATLAS = HERE.parent / "icons/atlas"
PALETTE = (ATLAS / "maps/palette.txt").read_text().split()
# The monitor leaves five VGA slots free for the blue band and its highlights.
for i, rgb in [(1,"081b4c"), (3,"153778"), (5,"1267b8"), (9,"389cda"), (13,"a7daf5")]:
    PALETTE[i] = rgb

BLACK, NIGHT, NAVY, BLUE, GREY, DARK, AZURE, SKY, WHITE = 0,1,3,5,7,8,9,13,15


def bitmap(name, rows):
    w, h = len(rows[0]), len(rows)
    assert w % 8 == 0 and all(len(row) == w and max(row) < 16 for row in rows)
    body = bytes((a << 4) + b for row in reversed(rows) for a,b in zip(row[::2], row[1::2]))
    colors = b"".join(bytes.fromhex(c)[::-1] + b"\0" for c in PALETTE)
    head = struct.pack("<2sIII", b"BM", 118 + len(body), 0, 118)
    info = struct.pack("<IiiHHIIiiII", 40, w, h, 1, 4, 0, len(body), 0, 0, 16, 0)
    (HERE / name).write_bytes(head + info + colors + body)


def box(image, x, y, w, h, ink):
    for line in image[y:y+h]:
        line[x:x+w] = bytes([ink]) * w


def text(image, x, y, message, ink, step=8):
    for ch in message:
        for dy, bits in enumerate(glyph(ch)):
            for dx in range(8):
                if bits & (128 >> dx):
                    image[y + dy][x + dx] = ink
        x += step


def monitor(image, x, y):
    ico = (ATLAS / "ico/computer.ico").read_bytes()
    for i in range(struct.unpack_from("<H", ico, 4)[0]):
        w,h,_,_,planes,bits,size,start = struct.unpack_from("<4B2H2I", ico, 6 + 16*i)
        if (w,h) != (128,128):
            continue
        assert (planes,bits,size) == (1,4,10344)
        data = ico[start+104:start+size]
        for j in range(128):
            for i in range(128):
                if data[8192 + j*16 + i//8] & (128 >> (i%8)):
                    continue
                ink = (data[j*64 + i//2] >> (4 if i%2 == 0 else 0)) & 15
                assert ink not in (1,3,5,9,13)
                image[y + 127-j][x+i] = ink
        return
    raise ValueError("Missing Atlas monitor")


def mark(image, left, top):
    """AgeNTOS wordmark, 306x66. Draw the outlines at four samples per axis."""
    grid = [bytearray(306*4) for _ in range(66*4)]
    def path(origin, commands, ink=1):
        points = []
        for cmd in commands:
            if len(cmd)==2:
                points.append((cmd[0]+origin,cmd[1]+1))
                continue
            a,b = points[-1]
            c,d,e,f,g,h = cmd
            for n in range(1,21):
                u=n/20
                v=1-u
                x=a*v**3+3*(c+origin)*v*v*u+3*(e+origin)*v*u*u+(g+origin)*u**3
                y=b*v**3+3*(d+1)*v*v*u+3*(f+1)*v*u*u+(h+1)*u**3
                points.append((x,y))
        for r,row in enumerate(grid):
            z=(r+0.5)/4
            xs=sorted(a+(c-a)*(z-b)/(d-b) for (a,b),(c,d) in zip(points,points[1:]+points[:1])
                      if min(b,d)<=z<max(b,d))
            for a,b in zip(xs[::2],xs[1::2]):
                x0,x1=round(a*4),round(b*4)
                row[x0:x1]=bytes([ink])*(x1-x0)
    def oval(x,y,w,h,ink):
        a,b=w/2,h/2
        for r,row in enumerate(grid):
            d=((r+0.5)/4-y-1-b)/b
            if abs(d)<1:
                k=math.sqrt(1-d*d)
                start,end=round(4*(x+a-a*k)),round(4*(x+a+a*k))
                row[start:end]=bytes([ink])*(end-start)
    # A, double-countered g and open e
    path(0,[(0,49),(18,0),(31,0),(49,49),(37,49),(34,39),(14,39),(11,49)])
    path(0,[(17,30),(24,9),(31,30)],0)
    path(50,[(36,13),(36,46),(36,62,23,67,3,61),(3,52),
             (17,58,26,55,26,45),(26,42),(14,55,0,45,0,31),
             (0,15,14,7,26,17),(26,13)])
    oval(60,20,16,21,0)
    path(90,[(36,34),(11,34),(12,44,25,44,33,38),(33,46),
             (19,55,0,49,0,31),(0,5,39,4,36,34)])
    path(90,[(11,27),(12,17,26,17,26,27)],0)
    # NT
    path(132,[(0,49),(0,0),(13,0),(32,32),(32,0),(43,0),(43,49),
              (31,49),(11,17),(11,49)],2)
    path(179,[(0,0),(40,0),(40,10),(26,10),(26,49),(14,49),(14,10),(0,10)],2)
    # OS
    oval(218,-1,47,51,1)
    oval(230,9,23,31,0)
    path(269,[(35,2),(35,12),(24,6,12,8,12,13),(12,19,37,19,37,34),
              (37,52,14,53,1,47),(1,36),(9,42,25,43,25,36),
              (25,29,0,29,0,14),(0,0,19,-4,35,2)])
    for y in range(66):
        for x in range(306):
            raw=sum(sum(grid[y*4+j][x*4:x*4+4]) for j in range(4))
            blue=132<=x<219
            shades=(WHITE,SKY,AZURE,BLUE) if blue else (WHITE,GREY,DARK,BLACK)
            image[top+y][left+x]=shades[min(3,(raw//(2 if blue else 1)+2)//5)]


def splash():
    image = [bytearray([WHITE])*640 for _ in range(480)]
    monitor(image,256,33)
    mark(image,167,168)
    caption="Agent Operation System"
    text(image,320-len(caption)*5,243,caption,NAVY,10)
    # Layered sky over the blue command area.
    for x in range(640):
        rise=(x-320)/320
        edge=round(309-17*rise-8*rise*rise)
        for offset,ink in [(0,SKY),(3,AZURE),(6,BLUE),(11,NAVY),(35,NIGHT)]:
            for y in range(edge+offset,480):
                image[y][x]=ink
    text(image,147,360,"Starting up...",WHITE)
    box(image,148,382,344,16,SKY)
    box(image,149,383,342,14,NIGHT)
    box(image,150,384,340,12,NAVY)
    bitmap("splash.bmp",image)


def activity():
    rows = [bytearray(640) for _ in range(6)]
    for x in range(640):
        d = abs(x-320)
        ink=next(color for limit,color in [(10,WHITE),(24,SKY),(59,AZURE),
                                          (95,BLUE),(169,NAVY),(321,NIGHT)] if d<limit)
        for y in range(6):
            rows[y][x]=ink
    bitmap("activity.bmp",rows)


def terminal():
    image=[bytearray(128) for _ in range(208)]
    for c in range(32,256):
        text(image,(c%16)*8,(c//16)*13,chr(c),WHITE)
    bitmap("font.bmp",image)


if __name__=="__main__":
    splash()
    activity()
    terminal()
