# Run 104 featured image: badge-cluster house style, PIL only. Icons: key fob (sales), showroom with awning and flag (dealership), map pin (local).
import math, random
from PIL import Image, ImageDraw, ImageFilter
W, H, S = 1536, 864, 2
BG1, BG2 = (6, 182, 212), (14, 86, 110)          # saturated cyan to deep teal
DARK, ACC, ACC2 = (8, 47, 73), (250, 176, 5), (253, 224, 71)
WHITE = (255, 255, 255)

def grad(w, h):
    im = Image.new("RGB", (w, h)); px = im.load()
    for y in range(h):
        for x in range(w):
            t = x / w * 0.55 + y / h * 0.45
            px[x, y] = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3))
    return im

def P(pts, k, ox, oy): return [(ox + x * k, oy + y * k) for x, y in pts]
def circ(d, k, ox, oy, cx, cy, r, **kw): d.ellipse([ox+(cx-r)*k, oy+(cy-r)*k, ox+(cx+r)*k, oy+(cy+r)*k], **kw)
def rrect(d, k, ox, oy, x0, y0, x1, y1, r, **kw): d.rounded_rectangle([ox+x0*k, oy+y0*k, ox+x1*k, oy+y1*k], radius=r*k, **kw)

def key_fob(d, k, ox, oy):
    # key ring at top left, fob body tilted feel via layout, three round buttons
    circ(d, k, ox, oy, 24, 14, 13, outline=ACC, width=int(7*k))
    rrect(d, k, ox, oy, 32, 18, 48, 34, 4, fill=DARK)            # ring loop
    rrect(d, k, ox, oy, 16, 26, 84, 100, 28, fill=DARK)          # fob body
    circ(d, k, ox, oy, 50, 50, 13, fill=ACC)                     # lock
    circ(d, k, ox, oy, 50, 50, 5, fill=DARK)
    circ(d, k, ox, oy, 35, 79, 10, fill=ACC2)                    # unlock
    circ(d, k, ox, oy, 65, 79, 10, fill=ACC2)                    # trunk

def showroom(d, k, ox, oy):
    d.line(P([(14, 6), (14, 44)], k, ox, oy), fill=DARK, width=int(5*k))      # flag pole
    d.polygon(P([(16, 7), (40, 14), (16, 22)], k, ox, oy), fill=ACC)           # pennant
    rrect(d, k, ox, oy, 8, 44, 92, 96, 4, fill=DARK)                           # building
    # scalloped awning
    d.rectangle([ox+4*k, oy+38*k, ox+96*k, oy+50*k], fill=ACC)
    for i in range(6):
        x = 4 + i * 92 / 6 + 92 / 12
        circ(d, k, ox, oy, x, 50, 92 / 12, fill=ACC)
    # big showroom window with a car silhouette
    rrect(d, k, ox, oy, 18, 62, 82, 90, 3, fill=ACC2)
    d.polygon(P([(28, 84), (32, 76), (42, 72), (58, 72), (66, 77), (74, 79), (74, 84)], k, ox, oy), fill=DARK)
    circ(d, k, ox, oy, 38, 85, 4.5, fill=DARK)
    circ(d, k, ox, oy, 64, 85, 4.5, fill=DARK)

def map_pin(d, k, ox, oy):
    pts = []
    for t in range(-210, 31, 3):                     # circle arc top
        a = math.radians(t); pts.append((50 + 34 * math.cos(a), 40 + 34 * math.sin(a)))
    pts.append((50, 98))
    d.polygon(P(pts, k, ox, oy), fill=DARK)
    circ(d, k, ox, oy, 50, 40, 17, fill=ACC)
    circ(d, k, ox, oy, 50, 40, 7, fill=ACC2)
    d.ellipse([ox+28*k, oy+93*k, ox+72*k, oy+101*k], fill=ACC)   # ground shadow ring

def badge(icon_fn, rot):
    B = 310 * S
    im = Image.new("RGBA", (B, B), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, B - 1, B - 1], radius=int(B * 0.22), fill=(255, 255, 255, 255))
    isz = B * 0.65
    icon_fn(d, isz / 100, (B - isz) / 2, (B - isz) / 2)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)

def main(out):
    random.seed(104)
    base = grad(W * S // 4, H * S // 4).resize((W * S, H * S), Image.BICUBIC).convert("RGBA")
    blobs = Image.new("RGBA", base.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(blobs)
    bd.ellipse([-220*S, -320*S, 520*S, 360*S], fill=(255, 255, 255, 40))
    bd.ellipse([1080*S, 500*S, 1820*S, 1180*S], fill=(255, 255, 255, 34))
    base = Image.alpha_composite(base, blobs); dd = ImageDraw.Draw(base)
    for _ in range(44):
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 110 < x < 1430 and 110 < y < 770: continue
        r = random.choice([4, 5, 6, 7]) * S
        c = random.choice([WHITE, ACC2, (165, 243, 252)])
        dd.ellipse([x*S - r, y*S - r, x*S + r, y*S + r], fill=c)
    specs = [(key_fob, 8, 170, 305, 2), (showroom, -5, 612, 160, 1), (map_pin, -8, 1040, 312, 3)]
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
