"""Run from any directory with Python 3.10+ and the Atlas 16 sources."""
import argparse
import sys
import zlib

sys.dont_write_bytecode = True
from identity import ROOT, SPEC, masters
from landscape import lake
from retrowave import cover, desktop
from startup import assets
from specimens import about, diagnostic, specimen


def outputs():
    yield from masters()
    yield from assets()
    yield 'brand/examples/cover.png', cover().png(2)
    yield 'brand/examples/desktop.png', desktop().png(2)
    yield 'brand/examples/lake-cover.png', lake(600, 315).png(2)
    yield 'brand/examples/lake-desktop.png', lake(512, 384, True).png(2)
    yield 'brand/examples/sheet.png', specimen().png(2)
    yield 'brand/examples/about.png', about().png()
    for name in ('trap', 'stop'):
        yield f'trap/{name}.png', diagnostic(name).png()


def unpack(data):
    # Different zlib releases may produce different valid deflate streams.
    if not data.startswith(b'\x89PNG\r\n\x1a\n'):
        return data
    parts, offset = [], 8
    while offset < len(data):
        end = offset + 8 + int.from_bytes(data[offset:offset+4], 'big')
        tag, body = data[offset+4:offset+8], data[offset+8:end]
        assert zlib.crc32(tag+body) == int.from_bytes(data[end:end+4], 'big')
        parts.append((tag, zlib.decompress(body) if tag == b'IDAT' else body))
        offset = end + 4
    return parts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='verify without writing')
    check = parser.parse_args().check
    if not __debug__:
        parser.error('run without -O')
    assert SPEC['name'] == 'AgeNTOS' and SPEC['slug'] == 'agentos'
    count = 0
    for relative, expected in outputs():
        path = ROOT / relative
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(expected)
        if not path.is_file() or unpack(path.read_bytes()) != unpack(expected):
            raise SystemExit(f'Stale or missing asset: {relative}')
        count += 1
    for path in SPEC['assets'].values():
        assert (ROOT / path).is_file(), path
    print(f'{count} assets verified. Atlas palette, ICO frames and 80x25 fixtures OK.')


if __name__ == '__main__':
    main()
