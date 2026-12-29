"""Two VGA compositions. No imported bitmaps or interpolated colours."""
from math import isqrt
from random import Random

from identity import Grid, logo
from atlas_base import K, N, T, B, F, C, W, Y, P, S, D

# Ordered 4x4 dither for ink transitions in the sky.
BAYER = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))


def sky(g, start, end, stops):
    for y in range(start, end):
        band, mix = divmod((y-start)*16*(len(stops)-1)//(end-start), 16)
        for x in range(g.w):
            g.rows[y][x] = stops[band + (BAYER[y%4][x%4] < mix)]


def sun(g, cx, cy, r):
    for dy in range(-r, r+1):
        a = isqrt(r*r-dy*dy)
        row = (dy+r)*100//(2*r)
        if row > 34 and (dy+r) % 8 < (row-25)//13:
            continue
        ink = W if row < 12 else Y if row < 47 else F
        g.box(cx-a, cy+dy, a*2+1, 1, ink)
        if 37 < row < 47 and row % 3 == 0:
            g.box(cx-a, cy+dy, a*2+1, 1, F)


def star(g, x, y, r):
    g.box(x-r, y, r*2+1, 1, C)
    g.box(x, y-r, 1, r*2+1, W)
    if r > 3:
        g.box(x-1, y-1, 3, 3, W)


def palm(g, x, base, height, side, ink=K):
    """Trunk curves inwards. Leaves bow independently with split tips."""
    for d in range(height):
        cx = x + side*(height**2 - (height-d)**2)//(5*height)
        thick = max(1, (height-d//2)//32)
        g.box(cx-thick, base-d, 2*thick+1, 1, ink)
    cy = base-height
    for direction in (-1, 1):
        for j, (length, rise, drop) in enumerate([(30, 47, 29), (48, 34, 36),
                                                  (56, 20, 42), (37, 10, 47),
                                                  (18, 8, 47)]):
            length = max(5, (length + direction*(j*5%9))*height//124)
            for i in range(length):
                u = i/length
                y = cy + round((drop*u*u-rise*u)*height/70)
                a = cx + i*direction
                fringe = max(1, round(10*height/125*(1-u)))
                g.box(a, y, 1, max(1, fringe//2), ink)
                if i%4 != 2:
                    for k in range(fringe + i%3):
                        g.box(a+k*direction//2, y+k, 1, 1, ink)


def cover():
    g = Grid(600, 315, N)
    rng = Random(1988)
    horizon = 230
    sky(g, 106, horizon, [N, P, F, T, C])
    for i in range(120):
        x, y = rng.randrange(600), rng.randrange(154)
        if 101 < x < 499 and 13 < y < 115:
            continue
        if i % 12 == 0:
            star(g, x, y, rng.randrange(2, 5))
        else:
            g.box(x, y, 1, 1, rng.choice([W, F, C]))
    sun(g, 300, 182, 63)
    # A distant teal skyline, then navy roofs with lit windows.
    for layer, ink in enumerate([T, N]):
        x = 0
        while x < g.w:
            w = rng.randrange(5, 15) + 3*layer
            h = rng.randrange(12, 91-20*layer)*min(100, abs(300-x))//100
            y = horizon-h
            if h > 9:
                g.box(x, y, w, h, ink)
                g.box(x+2, y-3, w-4, 4, ink)
                if h > 53:
                    g.box(x+w//2, y-15, 1, 15, ink)
                    g.box(x+w//2, y-16, 1, 1, W)
                g.box(x if x > 300 else x+w-1, y, 1, h, C if layer else S)
                for k in range(y+4, horizon-2, 4):
                    for j in range(x+2, x+w-2, 4):
                        if rng.randrange(3) == 1:
                            g.box(j, k, 2, 1, rng.choice([C, W, F, Y]))
            x += w + rng.randrange(1, 5)
    g.box(0, horizon, 600, 85, K)
    for d in range(85):
        for k in range(-36, 37):
            x = 300 + round(k*(d+8)*0.93)
            last = 300 + round(k*(d+7)*0.93)
            g.box(min(last, x), horizon+d, max(1, abs(last-x))+(d>58), 1,
                  T if d < 24 else C)
    for d in (0, 2, 5, 9, 15, 24, 37, 56, 83):
        g.box(0, horizon+d, 600, 1+(d>55), F if d else W)
    for x, h, direction in [(34,138,1), (102,94,1), (568,146,-1), (508,91,-1)]:
        palm(g, x, 259, h, direction)
    # Reflected silhouettes end in low, stepped shorelines.
    for x in range(162):
        h = 2+(162-x)**2//760
        for a in (x, 599-x):
            g.box(a, horizon, 1, h, K)
    g.paste(logo('night'), 124, 32, 4)
    return g


def desktop():
    g = Grid(512, 384, T)
    # The portal and stairs occupy the right half, leaving the workspace clear.
    for y in range(297, 384):
        size = y-273
        line = 320//size
        for x in range(512):
            if ((x-326)//(size*2) + line) % 2:
                g.rows[y][x] = N
    g.box(0, 296, 512, 2, C)
    g.box(243, 70, 170, 226, P)
    g.box(235, 62, 170, 234, W)
    g.box(238, 65, 167, 231, S)
    g.box(246, 73, 148, 223, D)
    window = Grid(140, 216, N)
    sky(window, 0, 140, [N, P, T])
    sun(window, 73, 94, 54)
    window.box(0, 138, 140, 78, N)
    window.box(0, 138, 140, 2, C)
    rng = Random(1994)
    for i in range(166):
        x, y = rng.randrange(140), rng.randrange(140, 216)
        window.box(x, y, rng.randrange(2, 20), 1, rng.choice([C, B, T]))
        if i%3 == 0:
            window.box(73+rng.randrange(-17, 18), y, rng.randrange(1, 20), 1, F)
    palm(window, 7, 182, 99, 1)
    for x in range(46):
        window.box(x, 175+x//5, 1, 21-x//3, K)
    g.paste(window, 254, 80)
    for i in range(7):
        x, y = 247-i*10, 286+i*11
        g.box(x, y, 154+i*20, 11, S)
        g.box(x, y, 154+i*20, 4, W)
        g.box(x, y+10, 154+i*20, 1, D)
    for x, y, r in [(418, 229, 37), (214, 115, 18)]:
        for dy in range(-r, r+1):
            half = isqrt(r*r-dy*dy)
            for dx in range(-half, half+1):
                level = (dy*2 + (dx*dx)//r)*10//r
                color = N if level < -13 else B if level < -9 else C if level < -3 else W
                if level >= 0:
                    color = K if level < 3 else P if level < 8 else F if level < 15 else N
                if dx*dx+dy*dy > (r-2)**2:
                    color = W if dx+dy < 0 else C
                g.box(x+dx, y+dy, 1, 1, color)
        star(g, x-r//2, y-r*3//4, 7)
    for x, y, r in [(213,201,4),(422,114,4),(462,175,2),(191,254,3),(440,42,3)]:
        star(g, x, y, r)
    g.paste(logo('lagoon'), 236, 16, 2)
    return g
