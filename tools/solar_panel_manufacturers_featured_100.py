# Run 100 featured image: badge-cluster house style, rendered with PIL (no Playwright in this sandbox).
# Badges: solar module with sun (the product), pennant flag (red flags), key (who holds the logins). No text.
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter
W, H, S = 1536, 864, 2
BG1, BG2 = (249, 115, 22), (194, 65, 12)      # saturated orange to burnt orange
DARK, ACC, RED, SKY = (30, 41, 82), (250, 204, 21), (220, 38, 38), (59, 130, 246)

def grad(w, h):
    im = Image.new("RGB", (w, h)); px = im.load()
    for y in range(h):
        for x in range(w):
            t = x / w * 0.55 + y / h * 0.45
            px[x, y] = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3))
    return im

def P(pts, k, ox, oy):
    return [(ox + x * k, oy + y * k) for x, y in pts]

def solar(d, k, ox, oy):
    # sun top-right
    cx, cy = 84, 12
    for a in range(0, 360, 45):
        r = math.radians(a)
        d.line(P([(cx + 13 * math.cos(r), cy + 13 * math.sin(r)), (cx + 20 * math.cos(r), cy + 20 * math.sin(r))], k, ox, oy), fill=ACC, width=int(4 * k))
    d.ellipse([ox + (cx - 10) * k, oy + (cy - 10) * k, ox + (cx + 10) * k, oy + (cy + 10) * k], fill=ACC)
    # tilted panel (parallelogram) with 4x3 cell grid
    A, B, C, D = (12, 34), (76, 34), (94, 80), (-6, 80)
    d.polygon(P([A, B, C, D], k, ox, oy), fill=DARK)
    def lerp(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    inset = 0.0
    for i in range(1, 4):            # verticals
        t = i / 4
        d.line(P([lerp(A, B, t), lerp(D, C, t)], k, ox, oy), fill=SKY, width=int(3 * k))
    for j in range(1, 3):            # horizontals
        t = j / 3
        d.line(P([lerp(A, D, t), lerp(B, C, t)], k, ox, oy), fill=SKY, width=int(3 * k))
    # stand
    d.rectangle([ox + 39 * k, oy + 80 * k, ox + 49 * k, oy + 93 * k], fill=DARK)
    d.rounded_rectangle([ox + 26 * k, oy + 90 * k, ox + 62 * k, oy + 97 * k], radius=3 * k, fill=DARK)

def flag(d, k, ox, oy):
    d.rounded_rectangle([ox + 14 * k, oy + 6 * k, ox + 26 * k, oy + 96 * k], radius=5 * k, fill=DARK)   # pole
    d.ellipse([ox + 11 * k, oy + 0 * k, ox + 29 * k, oy + 18 * k], fill=ACC)                          # finial
    pts = [(26, 12), (98, 12), (78, 38), (98, 64), (26, 64)]                                       # swallowtail pennant
    d.polygon(P(pts, k, ox, oy), fill=RED)
    d.rounded_rectangle([ox + 2 * k, oy + 89 * k, ox + 40 * k, oy + 99 * k], radius=4 * k, fill=DARK)

def key(d, k, ox, oy):
    d.ellipse([ox + 0 * k, oy + 20 * k, ox + 56 * k, oy + 76 * k], fill=DARK)        # bow
    d.ellipse([ox + 15 * k, oy + 35 * k, ox + 41 * k, oy + 61 * k], fill=ACC)        # hole
    d.rounded_rectangle([ox + 48 * k, oy + 40 * k, ox + 100 * k, oy + 56 * k], radius=4 * k, fill=DARK)   # shaft
    d.rectangle([ox + 70 * k, oy + 54 * k, ox + 80 * k, oy + 72 * k], fill=DARK)     # teeth
    d.rectangle([ox + 86 * k, oy + 54 * k, ox + 98 * k, oy + 78 * k], fill=DARK)

def badge(icon_fn, rot):
    B = 310 * S
    im = Image.new("RGBA", (B, B), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, B - 1, B - 1], radius=int(B * 0.22), fill=(255, 255, 255, 255))
    isz = B * 0.65
    icon_fn(d, isz / 100, (B - isz) / 2, (B - isz) / 2)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)

def main(out):
    random.seed(100)
    base = grad(W * S // 4, H * S // 4).resize((W * S, H * S), Image.BICUBIC).convert("RGBA")
    blobs = Image.new("RGBA", base.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(blobs)
    bd.ellipse([1100 * S, -300 * S, 1800 * S, 380 * S], fill=(255, 255, 255, 40))
    bd.ellipse([-260 * S, 470 * S, 420 * S, 1150 * S], fill=(255, 255, 255, 34))
    base = Image.alpha_composite(base, blobs); dd = ImageDraw.Draw(base)
    for _ in range(42):
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 120 < x < 1430 and 110 < y < 775: continue
        r = random.choice([4, 5, 6, 7]) * S
        c = random.choice([(255, 255, 255), ACC, (254, 215, 170)])
        dd.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=c)
    specs = [(solar, -7, 205, 320, 2), (flag, 6, 612, 165, 1), (key, -9, 1015, 315, 3)]
    for fn, rot, left, top, z in sorted(specs, key=lambda s: s[4]):
        b = badge(fn, rot); pad = 90 * S
        sh = Image.new("RGBA", (b.width + 2 * pad, b.height + 2 * pad), (0, 0, 0, 0))
        sh.paste((0, 0, 0, 90), (pad, pad), mask=b.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(26 * S))
        cx, cy = (left + 155) * S, (top + 155) * S
        base.alpha_composite(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2 + 28 * S)))
        base.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))
    im = base.convert("RGB").resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)

if __name__ == "__main__":
    main(sys.argv[1])
