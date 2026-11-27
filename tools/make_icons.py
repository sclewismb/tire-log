"""Draws the Tire Log home-screen icon (a tire on the app's blue) as PNGs, no libraries needed.

Run:  python tools/make_icons.py      -> writes icons/*.png
"""
import math, os, struct, zlib

OUT = os.path.join(os.path.dirname(__file__), '..', 'icons')

BG = (28, 107, 214)        # app accent blue
TREAD = (24, 27, 32)       # tire rubber
SIDE = (46, 51, 59)        # sidewall
RIM = (205, 213, 223)      # alloy rim
RIM_DARK = (150, 160, 173)
HUB = (22, 33, 44)
NUT = (205, 213, 223)


def colour_at(x, y):
    """x, y in -1..1 (centre 0,0). Returns an RGB tuple."""
    r = math.hypot(x, y)
    a = math.atan2(y, x)
    R_OUT = 0.80
    if r > R_OUT:
        return BG
    # Tread blocks: notches cut into the outer edge.
    if r > 0.70:
        blocks = 24
        phase = (a / (2 * math.pi) * blocks) % 1.0
        if phase < 0.28 and r > 0.745:
            return BG
        return TREAD
    if r > 0.62:
        return SIDE
    if r > 0.585:
        return TREAD
    if r > 0.50:
        return RIM
    # Five spokes between rim and hub.
    if r > 0.20:
        spokes = 5
        phase = ((a + math.pi / 2) / (2 * math.pi) * spokes) % 1.0
        d = min(phase, 1 - phase)
        width = 0.11 + 0.05 * (0.5 - r)  # spokes taper outward
        return RIM if d < width else RIM_DARK if d < width + 0.015 else HUB
    if r > 0.19:
        return RIM_DARK
    # Hub with five lug nuts.
    for i in range(5):
        na = -math.pi / 2 + i * 2 * math.pi / 5
        if math.hypot(x - 0.11 * math.cos(na), y - 0.11 * math.sin(na)) < 0.035:
            return NUT
    return RIM if r < 0.045 else HUB


def render(size, ss):
    rows = []
    for py in range(size):
        row = bytearray([0])
        for px in range(size):
            acc = [0, 0, 0]
            for sy in range(ss):
                for sx in range(ss):
                    x = ((px + (sx + 0.5) / ss) / size) * 2 - 1
                    y = ((py + (sy + 0.5) / ss) / size) * 2 - 1
                    c = colour_at(x, y)
                    acc[0] += c[0]; acc[1] += c[1]; acc[2] += c[2]
            n = ss * ss
            row += bytes((acc[0] // n, acc[1] // n, acc[2] // n))
        rows.append(bytes(row))
    return b''.join(rows)


def png(path, size, raw):
    def chunk(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0))
    data += chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(data)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, size, ss in [('icon-512.png', 512, 3), ('icon-192.png', 192, 4),
                           ('apple-touch-icon.png', 180, 4), ('favicon-32.png', 32, 6)]:
        png(os.path.join(OUT, name), size, render(size, ss))
        print('wrote', name)
