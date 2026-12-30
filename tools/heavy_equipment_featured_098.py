# Run 098 featured image: badge-cluster house style, rendered with PIL (no Playwright in this sandbox).
import math, random
from PIL import Image, ImageDraw, ImageFilter
W, H, S = 1536, 864, 2           # final size, supersample factor
BG1, BG2 = (37, 99, 235), (30, 58, 138)   # saturated blue to deep navy
DARK, ACC, ACC2 = (23, 37, 84), (245, 158, 11), (251, 191, 36)

def grad(w, h):
    im = Image.new("RGB", (w, h))
    px = im.load()
    for y in range(h):
        for x in range(0, w):
            t = (x / w * 0.55 + y / h * 0.45)
            px[x, y] = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3))
    return im

def P(pts, k, ox, oy):  # map 0-100 icon space to pixels
    return [(ox + x * k, oy + y * k) for x, y in pts]

def excavator(d, k, ox, oy):
    d.rounded_rectangle([ox+6*k, oy+70*k, ox+66*k, oy+90*k], radius=10*k, fill=DARK)
    for cx in (16, 28, 40, 52):
        d.ellipse([ox+(cx-4)*k, oy+76*k, ox+(cx+4)*k, oy+84*k], fill=ACC)
    d.rounded_rectangle([ox+10*k, oy+50*k, ox+58*k, oy+70*k], radius=4*k, fill=DARK)   # house
    d.rounded_rectangle([ox+14*k, oy+28*k, ox+36*k, oy+52*k], radius=4*k, fill=DARK)   # cab
    d.rounded_rectangle([ox+18*k, oy+32*k, ox+32*k, oy+44*k], radius=2*k, fill=ACC)    # window
    d.line(P([(50, 56), (70, 18)], k, ox, oy), fill=DARK, width=int(11*k))             # boom
    d.line(P([(70, 18), (88, 44)], k, ox, oy), fill=DARK, width=int(9*k))              # arm
    for (x, y, r) in [(50, 56, 6), (70, 18, 6), (88, 44, 5)]:
        d.ellipse([ox+(x-r)*k, oy+(y-r)*k, ox+(x+r)*k, oy+(y+r)*k], fill=DARK)
    d.polygon(P([(82, 42), (98, 48), (94, 66), (80, 60)], k, ox, oy), fill=ACC)         # bucket
    d.polygon(P([(80, 60), (94, 66), (92, 70), (78, 64)], k, ox, oy), fill=DARK)        # bucket teeth edge

def pin(d, k, ox, oy):
    pts = []
    for a in range(-35, 216, 4):   # arc over the top, right side to left side
        r = math.radians(a)
        pts.append((50 + 34 * math.cos(r), 38 - 34 * math.sin(r)))
    pts = [(50, 96)] + pts
    d.polygon(P(pts, k, ox, oy), fill=DARK)
    d.ellipse([ox+36*k, oy+24*k, ox+64*k, oy+52*k], fill=ACC)

def gear(d, k, ox, oy):
    pts = []
    n = 10
    for i in range(n * 4):
        a = 2 * math.pi * i / (n * 4)
        r = 46 if (i % 4) in (0, 1) else 34
        pts.append((50 + r * math.cos(a), 50 + r * math.sin(a)))
    d.polygon(P(pts, k, ox, oy), fill=DARK)
    d.ellipse([ox+28*k, oy+28*k, ox+72*k, oy+72*k], fill=DARK)
    d.ellipse([ox+34*k, oy+34*k, ox+66*k, oy+66*k], fill=ACC)
    d.ellipse([ox+43*k, oy+43*k, ox+57*k, oy+57*k], fill=DARK)

def badge(icon_fn, rot):
    B = 310 * S
    im = Image.new("RGBA", (B, B), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, B - 1, B - 1], radius=int(B * 0.22), fill=(255, 255, 255, 255))
    isz = B * 0.65
    icon_fn(d, isz / 100, (B - isz) / 2, (B - isz) / 2)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)

def main(out):
    random.seed(98)
    base = grad(W * S // 4, H * S // 4).resize((W * S, H * S), Image.BICUBIC).convert("RGBA")
    blobs = Image.new("RGBA", base.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(blobs)
    bd.ellipse([-200*S, -260*S, 420*S, 360*S], fill=(255, 255, 255, 38))
    bd.ellipse([1056*S, 500*S, 1756*S, 1200*S], fill=(255, 255, 255, 34))
    base = Image.alpha_composite(base, blobs)
    dd = ImageDraw.Draw(base)
    for _ in range(40):
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 150 < x < 1380 and 110 < y < 770:
            continue
        r = random.choice([4, 5, 6, 7]) * S
        c = random.choice([(255, 255, 255), ACC2, (147, 197, 253)])
        dd.ellipse([x*S - r, y*S - r, x*S + r, y*S + r], fill=c)
    specs = [(excavator, -8, 245, 330, 2), (pin, 5, 590, 165, 1), (gear, 9, 935, 320, 3)]
    for fn, rot, left, top, z in sorted(specs, key=lambda s: s[4]):
        b = badge(fn, rot)
        pad = 90 * S
        sh = Image.new("RGBA", (b.width + 2 * pad, b.height + 2 * pad), (0, 0, 0, 0))
        sh.paste((0, 0, 0, 85), (pad, pad), mask=b.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(26 * S))
        cx, cy = (left + 155) * S, (top + 155) * S
        base.alpha_composite(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2 + 28 * S)))
        base.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))
    im = base.convert("RGB").resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)
    im.save(out.replace(".webp", ".png"))

if __name__ == "__main__":
    import sys
    main(sys.argv[1])
