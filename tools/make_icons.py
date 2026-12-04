#!/usr/bin/env python3
"""Draws the VOLTEDGE pixel-art icon (a neon blade + lightning bolt on a CRT-dark tile)
and writes PNGs at every size the web, Mac, Android and Windows builds need.
Pure standard library: no Pillow required."""
import os, struct, zlib, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = 32  # design grid

def hexc(h, a=255):
    h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

BG0, BG1 = hexc('#07051a'), hexc('#2a0d3a')
PINK, CYAN, GOLD, WHITE = hexc('#ff2a85'), hexc('#00f0ff'), hexc('#ffd23f'), hexc('#ffffff')

def design():
    px = [[None] * G for _ in range(G)]
    # background gradient with scanlines
    for y in range(G):
        t = y / (G - 1)
        c = tuple(int(BG0[i] + (BG1[i] - BG0[i]) * t) for i in range(3)) + (255,)
        if y % 2: c = tuple(int(v * 0.82) for v in c[:3]) + (255,)
        for x in range(G): px[y][x] = c
    # sun
    cx, cy, r = 16, 13, 9
    for y in range(G):
        for x in range(G):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r and y < 19:
                t = (y - (cy - r)) / (2 * r)
                px[y][x] = tuple(int(GOLD[i] + (PINK[i] - GOLD[i]) * t) for i in range(3)) + (255,)
    for y in (14, 16, 18):
        for x in range(G):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r: px[y][x] = BG1
    # horizon grid
    for x in range(G): px[20][x] = PINK
    for y in range(21, G):
        for x in range(G):
            if (y - 21) % 3 == 2: px[y][x] = tuple(int(v * 0.6) for v in PINK[:3]) + (255,)
        for k in range(-4, 5):
            x = int(16 + k * (y - 19) * 0.9)
            if 0 <= x < G: px[y][x] = tuple(int(v * 0.6) for v in PINK[:3]) + (255,)
    # diagonal blade (cyan with white core) from bottom-left to top-right
    for i in range(4, 28):
        x, y = i, 31 - i
        for dx, dy, c in ((0, 0, WHITE), (1, 0, CYAN), (0, -1, CYAN), (-1, 0, CYAN), (0, 1, CYAN)):
            if 0 <= x + dx < G and 0 <= y + dy < G: px[y + dy][x + dx] = c if c != CYAN or px[y + dy][x + dx] != WHITE else WHITE
    # hilt
    for (x, y) in ((3, 27), (4, 28), (2, 26), (5, 29), (3, 29), (5, 27)):
        px[y][x] = GOLD
    return px

def rounded_mask(size, radius_frac):
    if radius_frac <= 0: return None
    r = size * radius_frac
    def inside(x, y):
        cx = min(max(x + 0.5, r), size - r); cy = min(max(y + 0.5, r), size - r)
        return (x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2 <= r * r
    return inside

def render(size, pad_frac=0.0, radius_frac=0.0):
    src = design()
    inner = size - 2 * int(size * pad_frac)
    off = int(size * pad_frac)
    mask = rounded_mask(inner, radius_frac)
    rows = []
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            ix, iy = x - off, y - off
            if 0 <= ix < inner and 0 <= iy < inner and (mask is None or mask(ix, iy)):
                c = src[iy * G // inner][ix * G // inner]
            else:
                c = (0, 0, 0, 0)
            row += bytes(c)
        rows.append(bytes(row))
    return b''.join(rows)

def png(path, size, **kw):
    raw = render(size, **kw)
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 6, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b'')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f: f.write(data)

def ico(path, sizes=(16, 32, 48, 64, 128, 256)):
    """Windows .ico containing PNG-compressed images."""
    blobs = []
    for s in sizes:
        tmp = path + f'.{s}.png'; png(tmp, s, radius_frac=0.12)
        with open(tmp, 'rb') as f: blobs.append(f.read())
        os.remove(tmp)
    hdr = struct.pack('<HHH', 0, 1, len(sizes)); off = 6 + 16 * len(sizes); ent = b''
    for s, b in zip(sizes, blobs):
        ent += struct.pack('<BBBBHHII', s % 256, s % 256, 0, 0, 1, 32, len(b), off); off += len(b)
    with open(path, 'wb') as f: f.write(hdr + ent + b''.join(blobs))

if __name__ == '__main__':
    web = os.path.join(ROOT, 'web', 'icons')
    for s in (192, 512): png(os.path.join(web, f'icon-{s}.png'), s, radius_frac=0.12)
    png(os.path.join(web, 'icon-maskable-512.png'), 512, pad_frac=0.0)
    png(os.path.join(web, 'apple-touch-icon.png'), 180)
    # macOS iconset (squircle-ish with padding like Big Sur icons)
    iset = os.path.join(ROOT, 'build', 'VOLTEDGE.iconset')
    for s in (16, 32, 128, 256, 512):
        png(os.path.join(iset, f'icon_{s}x{s}.png'), s, pad_frac=0.09, radius_frac=0.2)
        png(os.path.join(iset, f'icon_{s}x{s}@2x.png'), s * 2, pad_frac=0.09, radius_frac=0.2)
    # Android launcher icons
    for d, s in (('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)):
        png(os.path.join(ROOT, 'android', 'app', 'src', 'main', 'res', f'mipmap-{d}', 'ic_launcher.png'), s, radius_frac=0.12)
    # Windows
    ico(os.path.join(ROOT, 'desktop', 'icon.ico'))
    png(os.path.join(ROOT, 'desktop', 'icon.png'), 512, radius_frac=0.12)
    print('icons written')
