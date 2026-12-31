# Run 101 featured image: badge-cluster house style, PIL only. Icons: brake disc with caliper (fix), price tag (price), shield with check (proof).
import math, random
from PIL import Image, ImageDraw, ImageFilter
W, H, S = 1536, 864, 2
BG1, BG2 = (225, 29, 72), (136, 19, 55)          # saturated rose-red to deep crimson
DARK, ACC, ACC2 = (76, 5, 25), (250, 176, 5), (253, 224, 71)

def grad(w, h):
    im = Image.new("RGB", (w, h)); px = im.load()
    for y in range(h):
        for x in range(w):
            t = x / w * 0.55 + y / h * 0.45
            px[x, y] = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3))
    return im

def P(pts, k, ox, oy): return [(ox + x * k, oy + y * k) for x, y in pts]

def brake_disc(d, k, ox, oy):
    def circ(cx, cy, r, fill): d.ellipse([ox+(cx-r)*k, oy+(cy-r)*k, ox+(cx+r)*k, oy+(cy+r)*k], fill=fill)
    circ(46, 54, 44, DARK)                                  # rotor
    for i in range(10):                                     # drilled holes
        a = 2*math.pi*i/10
        circ(46+31*math.cos(a), 54+31*math.sin(a), 4, (255, 255, 255))
    circ(46, 54, 19, ACC)                                   # hub
    for i in range(5):                                      # lug holes
        a = 2*math.pi*i/5 - math.pi/2
        circ(46+10*math.cos(a), 54+10*math.sin(a), 3.2, DARK)
    circ(46, 54, 4, (255, 255, 255))
    band = []                                               # caliper clamped on the upper right edge
    for t in range(-95, -9, 3):
        a = math.radians(t); band.append((46+52*math.cos(a), 54+52*math.sin(a)))
    for t in range(-10, -96, -3):
        a = math.radians(t); band.append((46+34*math.cos(a), 54+34*math.sin(a)))
    d.polygon(P(band, k, ox, oy), fill=ACC2, outline=DARK, width=int(3*k))

def tag(d, k, ox, oy):
    pts = [(2, 50), (30, 18), (98, 18), (98, 82), (30, 82)]
    c = (52, 50); a = math.radians(-35); sc = 1.0
    def R(x, y):
        x, y = (x-c[0])*sc, (y-c[1])*sc
        return (c[0] + x*math.cos(a) - y*math.sin(a), c[1] + 6 + x*math.sin(a) + y*math.cos(a))
    d.polygon(P([R(x, y) for x, y in pts], k, ox, oy), fill=DARK)
    hx, hy = R(26, 50)
    d.ellipse([ox+(hx-7)*k, oy+(hy-7)*k, ox+(hx+7)*k, oy+(hy+7)*k], fill=(255, 255, 255))
    gx, gy = R(66, 50)
    d.ellipse([ox+(gx-17)*k, oy+(gy-17)*k, ox+(gx+17)*k, oy+(gy+17)*k], fill=ACC)
    d.ellipse([ox+(gx-8)*k, oy+(gy-8)*k, ox+(gx+8)*k, oy+(gy+8)*k], fill=ACC2)
    string = [(hx, hy)] + [(hx - 16*math.sin(t/10*math.pi*0.9), hy - 30*t/10) for t in range(1, 11)]
    d.line(P(string, k, ox, oy), fill=ACC, width=int(4.5*k), joint="curve")

def shield(d, k, ox, oy):
    def bez(p0, p1, p2, n=24):
        return [((1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0], (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]) for t in [i/n for i in range(n+1)]]
    right = [(50, 3), (92, 16), (92, 44)] + bez((92, 44), (90, 82), (50, 98))[1:]
    left = [(100 - x, y) for x, y in reversed(right[1:-1])]
    d.polygon(P(right + left, k, ox, oy), fill=DARK)
    d.line(P([(29, 50), (44, 65), (72, 34)], k, ox, oy), fill=ACC, width=int(12*k), joint="curve")
    for x, y in [(29, 50), (72, 34)]:
        d.ellipse([ox+(x-6)*k, oy+(y-6)*k, ox+(x+6)*k, oy+(y+6)*k], fill=ACC)

def badge(icon_fn, rot):
    B = 310 * S
    im = Image.new("RGBA", (B, B), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, B - 1, B - 1], radius=int(B * 0.22), fill=(255, 255, 255, 255))
    isz = B * 0.65
    icon_fn(d, isz / 100, (B - isz) / 2, (B - isz) / 2)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)

def main(out):
    random.seed(101)
    base = grad(W * S // 4, H * S // 4).resize((W * S, H * S), Image.BICUBIC).convert("RGBA")
    blobs = Image.new("RGBA", base.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(blobs)
    bd.ellipse([1100*S, -300*S, 1800*S, 380*S], fill=(255, 255, 255, 38))
    bd.ellipse([-260*S, 520*S, 460*S, 1200*S], fill=(255, 255, 255, 34))
    base = Image.alpha_composite(base, blobs); dd = ImageDraw.Draw(base)
    for _ in range(42):
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 150 < x < 1390 and 110 < y < 770: continue
        r = random.choice([4, 5, 6, 7]) * S
        c = random.choice([(255, 255, 255), ACC2, (254, 205, 211)])
        dd.ellipse([x*S - r, y*S - r, x*S + r, y*S + r], fill=c)
    specs = [(brake_disc, 7, 235, 300, 2), (tag, -6, 600, 170, 1), (shield, -9, 960, 320, 3)]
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
    import sys; main(sys.argv[1])
