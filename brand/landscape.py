"""Signal Lake. Draw pixel rows on the Atlas grid, then double for display."""
from math import isqrt
from random import Random

from identity import Grid, index, logo

K, N, T, B, Y, C, W = map(index, 'black navy teal blue yellow cyan white'.split())


def lake(width, height, desktop=False):
    rng = Random(31)
    g = Grid(width, height, N)
    horizon = height - (49 if desktop else 63)
    sun = width*34//100
    radius = 27 if desktop else 36
    sky = horizon - radius + 1
    # Stars stay outside the title's clear space.
    for i in range(190):
        x, y = rng.randrange(width), rng.randrange(horizon - 10)
        if desktop and (y < height//2 or x < 128):
            continue
        if not desktop and 92 < x < width-92 and 25 < y < 141:
            continue
        r = 2 if i % 19 == 0 else 0
        for d in range(-r, r+1):
            g.box(x+d, y, 1, 1, C if r else B)
            g.box(x, y+d, 1, 1, C if r else rng.choice([C, W, B]))
        if r:
            g.box(x, y, 1, 1, W)
    # A band of ordered dots increases the apparent luminance at the waterline.
    for y in range(horizon-60, horizon):
        for x in range(width):
            if (x + 2*(y % 2)) % 4 == 0 and y % (8 if y < horizon-32 else 2) == 0:
                g.box(x, y, 1, 1, B)
    for dy in range(-radius, radius+1):
        half = isqrt(radius**2 - dy**2)
        if dy > 2 and dy % 6 < (dy//12+1):
            continue
        g.box(sun-half, sky+dy, 2*half+1, 1, Y)
    for i in range(34):
        x, y = rng.randrange(width), rng.randrange(horizon-54, horizon-2)
        g.box(x, y, rng.randrange(6, 50), 1, B)
        g.box(x-5, y+2, rng.randrange(3, 17), 1, B)

    def range_of_peaks(points, body, light, shadow):
        anchors = [(int(x*width/100), horizon-y) for x, y in points]
        jitter = 0
        for (x0, y0), (x1, y1) in zip(anchors, anchors[1:]):
            for x in range(x0, x1):
                jitter = max(-3, min(3, jitter + rng.choice([-1, 0, 0, 1])))
                top = y0 + (y1-y0)*(x-x0)//(x1-x0) + jitter
                g.box(x, top, 1, horizon-top, body)
                lit = (y1 < y0) == (x > sun)
                length = rng.randrange(2, 11) + (x*7 % 23)//4
                for d in range(min(length, horizon-top)):
                    if d < 2 or (d < length//2 and (x+d)%3) or rng.randrange(6) == 0:
                        g.box(x, top+d, 1, 1, light if lit else shadow)
                if lit and top < horizon-36 and x % 5:
                    g.box(x, top, 1, 1, W)

    range_of_peaks([(0,62),(4,53),(10,73),(17,31),(21,42),(29,17),(33,8),
                    (38,12),(45,32),(49,26),(55,55),(58,48),(61,58),
                    (65,36),(74,78),(77,64),(80,68),(90,33),(100,70)], B, C, T)
    range_of_peaks([(0,46),(8,28),(14,39),(23,11),(28,14),(37,1),(47,11),
                    (53,26),(57,21),(62,32),(65,25),(71,42),(77,26),
                    (84,53),(89,42),(96,66),(100,61)], N, T, B)
    g.box(0, horizon, width, 2, C)
    for y in range(horizon+2, height):
        depth = y-horizon
        for j in range(15):
            g.box(rng.randrange(width), y, rng.randrange(2, 24), 1,
                  rng.choice([B, C, B, T]) if depth < 17 else B)
        x = sun + rng.randrange(-depth//3, depth//3+1)
        if depth % 3 and depth < height-horizon-4:
            half = rng.randrange(2, max(4, radius-depth//2))
            g.box(x-half, y, half*2, 1, Y)
            g.box(x+half+4, y, rng.randrange(1, 6), 1, Y)
    # Black ridges, short conifers and a pair of line-of-sight beacons.
    for side, limit, rise in [(0, 34, 41), (1, 47, 66)]:
        extent = width*limit//100
        for a in range(extent):
            x = width-1-a if side else a
            top = horizon+17 - (extent-a)*rise//extent + rng.randrange(-1, 2)
            shore = horizon + 16 + (extent-a)*(56 if side else 37)//extent
            shore += int(1.5*((a//14)%2))
            g.box(x, top, 1, shore-top, K)
            if a % 13 == 0:
                g.box(x-5, shore+2, 15, 1, K)
                g.box(x, shore+4, 9, 1, K)
            if a % 4 == 0 and rng.randrange(5):
                h = 3 + rng.randrange(4, 20)*(extent-a)//extent
                g.box(x, top-h, 1, h+2, K)
                for d in range(2, h):
                    span = d//4 if d%3 else d//6
                    g.box(x-span, top-h+d, span*2+1, 1, K)
        x = width - 58 if side else 43
        y = horizon + 16 - (extent-(width-x if side else x))*rise//extent
        mast = 78
        for j in range(mast):
            span = (mast-j)//10
            for sign in (-1, 1):
                g.box(x+sign*span, y-j, 2, 1, K)
            if j%8 == 0:
                g.box(x-span-2, y-j, 2*span+6, 2, K)
            g.box(x+round(span*(abs(j%12-6)-3)/3), y-j, 1, 1, K)
        for j in (mast-14, mast-22):
            g.box(x-7, y-j, 16, 2, K)
            g.box(x-5, y-j-1, 4, 1, C)
        g.box(x-1, y-mast-3, 4, 4, Y)
        g.box(x, y-mast-2, 2, 2, W)
        for r in (7, 12):
            for d in range(-r//2, r//2+1):
                for sign in (-1, 1):
                    g.box(x+sign*isqrt(r*r-d*d), y-mast-1+d, 1, 1, C)
    if desktop:
        g.paste(logo('night'), width-104, 16)
    else:
        g.paste(logo('night'), (width-352)//2, 52, 4)
    return g
