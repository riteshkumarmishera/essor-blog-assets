# Run 103 featured image v2 (graphite background per A12 F1): badge-cluster house style, PIL only.
# Icons: tire with tread and rim (tire shops), car front view (dealers / collision), magnifier with check mark (fit check).
import math, random
from PIL import Image, ImageDraw, ImageFilter
W, H, S = 1536, 864, 2
BG1, BG2 = (71, 85, 105), (30, 41, 59)           # v2: low-saturation graphite (A12 103 F1), no live post uses it
DARK, ACC, ACC2 = (30, 14, 72), (250, 176, 5), (253, 224, 71)

def grad(w, h):
    im = Image.new("RGB", (w, h)); px = im.load()
    for y in range(h):
        for x in range(w):
            t = x / w * 0.55 + y / h * 0.45
            px[x, y] = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3))
    return im

def P(pts, k, ox, oy): return [(ox + x * k, oy + y * k) for x, y in pts]

def circ(d, k, ox, oy, cx, cy, r, fill):
    d.ellipse([ox + (cx - r) * k, oy + (cy - r) * k, ox + (cx + r) * k, oy + (cy + r) * k], fill=fill)

def tire(d, k, ox, oy):
    cx, cy = 50, 50
    circ(d, k, ox, oy, cx, cy, 48, DARK)            # rubber, one solid ring
    for i in range(22):                             # chevron tread grooves cut into the ring
        a = 2 * math.pi * i / 22
        p1 = (cx + 47 * math.cos(a - 0.06), cy + 47 * math.sin(a - 0.06))
        p2 = (cx + 40 * math.cos(a + 0.05), cy + 40 * math.sin(a + 0.05))
        d.line(P([p1, p2], k, ox, oy), fill=(100, 116, 139), width=int(3.2 * k))
    circ(d, k, ox, oy, cx, cy, 36, DARK)
    circ(d, k, ox, oy, cx, cy, 29, ACC)             # rim
    circ(d, k, ox, oy, cx, cy, 23, ACC2)
    for i in range(5):                              # spokes
        a = 2 * math.pi * i / 5 - math.pi / 2
        d.line(P([(cx + 8 * math.cos(a), cy + 8 * math.sin(a)), (cx + 24 * math.cos(a), cy + 24 * math.sin(a))], k, ox, oy), fill=DARK, width=int(5.5 * k))
    circ(d, k, ox, oy, cx, cy, 9, DARK)             # hub
    circ(d, k, ox, oy, cx, cy, 3.5, (255, 255, 255))

def car_front(d, k, ox, oy):
    # roof and windshield
    d.polygon(P([(24, 38), (32, 14), (68, 14), (76, 38)], k, ox, oy), fill=DARK)
    d.polygon(P([(30, 36), (36, 19), (64, 19), (70, 36)], k, ox, oy), fill=ACC2)
    # body
    d.rounded_rectangle(P([(8, 36), (92, 74)], k, ox, oy), radius=int(10 * k), fill=DARK)
    # wheels under the body
    d.rounded_rectangle(P([(14, 66), (30, 90)], k, ox, oy), radius=int(5 * k), fill=DARK)
    d.rounded_rectangle(P([(70, 66), (86, 90)], k, ox, oy), radius=int(5 * k), fill=DARK)
    # headlights
    circ(d, k, ox, oy, 23, 52, 8, ACC)
    circ(d, k, ox, oy, 77, 52, 8, ACC)
    circ(d, k, ox, oy, 23, 52, 3.5, (255, 255, 255))
    circ(d, k, ox, oy, 77, 52, 3.5, (255, 255, 255))
    # grille
    d.rounded_rectangle(P([(38, 46), (62, 60)], k, ox, oy), radius=int(3 * k), fill=ACC2)
    for x in (44, 50, 56):
        d.line(P([(x, 48), (x, 58)], k, ox, oy), fill=DARK, width=int(2.4 * k))
    # side mirrors
    d.ellipse(P([(1, 33), (13, 43)], k, ox, oy), fill=ACC)
    d.ellipse(P([(87, 33), (99, 43)], k, ox, oy), fill=ACC)

def magnifier(d, k, ox, oy):
    # handle first, lens on top
    d.line(P([(60, 60), (92, 92)], k, ox, oy), fill=DARK, width=int(21 * k))
    circ(d, k, ox, oy, 91, 91, 10.5, DARK)
    circ(d, k, ox, oy, 40, 40, 36, DARK)
    circ(d, k, ox, oy, 40, 40, 26, ACC2)
    d.line(P([(26, 41), (36, 52), (55, 30)], k, ox, oy), fill=ACC, width=int(9 * k), joint="curve")
    for x, y in [(26, 41), (55, 30)]:
        circ(d, k, ox, oy, x, y, 4.5, ACC)
    circ(d, k, ox, oy, 24, 24, 5, (255, 255, 255))   # glint

def badge(icon_fn, rot):
    B = 310 * S
    im = Image.new("RGBA", (B, B), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, B - 1, B - 1], radius=int(B * 0.22), fill=(255, 255, 255, 255))
    isz = B * 0.65
    icon_fn(d, isz / 100, (B - isz) / 2, (B - isz) / 2)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)

def main(out):
    random.seed(103)
    base = grad(W * S // 4, H * S // 4).resize((W * S, H * S), Image.BICUBIC).convert("RGBA")
    blobs = Image.new("RGBA", base.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(blobs)
    bd.ellipse([-320 * S, -360 * S, 520 * S, 360 * S], fill=(255, 255, 255, 36))
    bd.ellipse([1120 * S, 520 * S, 1880 * S, 1240 * S], fill=(255, 255, 255, 32))
    base = Image.alpha_composite(base, blobs); dd = ImageDraw.Draw(base)
    for _ in range(46):
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 150 < x < 1390 and 110 < y < 770: continue
        r = random.choice([4, 5, 6, 7]) * S
        c = random.choice([(255, 255, 255), ACC2, (203, 213, 225)])
        dd.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=c)
    specs = [(tire, -7, 225, 305, 2), (car_front, 5, 612, 165, 1), (magnifier, -8, 990, 315, 3)]
    for fn, rot, left, top, z in sorted(specs, key=lambda s: s[4]):
        b = badge(fn, rot); pad = 90 * S
        sh = Image.new("RGBA", (b.width + 2 * pad, b.height + 2 * pad), (0, 0, 0, 0))
        sh.paste((0, 0, 0, 95), (pad, pad), mask=b.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(26 * S))
        cx, cy = (left + 155) * S, (top + 155) * S
        base.alpha_composite(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2 + 28 * S)))
        base.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))
    im = base.convert("RGB").resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)

if __name__ == "__main__":
    import sys; main(sys.argv[1])
