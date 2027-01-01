# Run 102 featured image: badge-cluster house style, PIL only. No text.
# Badges: car side view with shine sparkles (the finished car), spray bottle (detailing work), camera (photo proof).
# Shield dropped after contact sheet: run 101's featured already uses a shield with a check.
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter
W, H, S = 1536, 864, 2
BG1, BG2 = (8, 150, 204), (7, 84, 128)      # saturated cyan to deep ocean, hue ~197
DARK, ACC, SKY, WHITE = (22, 33, 72), (250, 204, 21), (125, 211, 252), (255, 255, 255)

def grad(w, h):
    im = Image.new("RGB", (w, h)); px = im.load()
    for y in range(h):
        for x in range(w):
            t = x / w * 0.55 + y / h * 0.45
            px[x, y] = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3))
    return im

def P(pts, k, ox, oy): return [(ox + x * k, oy + y * k) for x, y in pts]

def sparkle(d, k, ox, oy, cx, cy, r, col):
    pts = [(cx, cy - r), (cx + r * .28, cy - r * .28), (cx + r, cy), (cx + r * .28, cy + r * .28),
           (cx, cy + r), (cx - r * .28, cy + r * .28), (cx - r, cy), (cx - r * .28, cy - r * .28)]
    d.polygon(P(pts, k, ox, oy), fill=col)

def car(d, k, ox, oy):
    body = [(2, 70), (4, 58), (16, 52), (30, 50), (42, 36), (70, 36), (84, 50), (96, 54), (99, 64), (98, 72), (2, 72)]
    d.polygon(P(body, k, ox, oy), fill=DARK)
    d.polygon(P([(46, 40), (56, 40), (56, 50), (36, 50)], k, ox, oy), fill=SKY)      # rear window
    d.polygon(P([(60, 40), (68, 40), (79, 50), (60, 50)], k, ox, oy), fill=SKY)      # front window
    for cx in (24, 78):
        d.ellipse(P([(cx - 11, 61), (cx + 11, 83)], k, ox, oy), fill=DARK)
        d.ellipse(P([(cx - 5, 67), (cx + 5, 77)], k, ox, oy), fill=ACC)
    sparkle(d, k, ox, oy, 24, 20, 13, ACC)
    sparkle(d, k, ox, oy, 86, 14, 9, ACC)
    sparkle(d, k, ox, oy, 52, 10, 6, SKY)

def spray(d, k, ox, oy):
    d.polygon(P([(40, 6), (80, 6), (84, 30), (44, 30)], k, ox, oy), fill=DARK)          # trigger head
    d.rectangle(P([(22, 10), (42, 20)], k, ox, oy), fill=DARK)                          # nozzle
    d.rectangle(P([(16, 11), (23, 19)], k, ox, oy), fill=ACC)                           # nozzle tip
    d.polygon(P([(48, 30), (56, 30), (52, 48), (44, 46)], k, ox, oy), fill=ACC)         # trigger
    d.rectangle(P([(58, 30), (74, 40)], k, ox, oy), fill=DARK)                          # neck
    d.rounded_rectangle(P([(46, 38), (88, 100)], k, ox, oy), radius=10 * k, fill=DARK)  # bottle
    d.rounded_rectangle(P([(52, 56), (82, 80)], k, ox, oy), radius=4 * k, fill=SKY)     # label
    for x, y, r in [(8, 6, 3.5), (4, 16, 4), (9, 26, 3.5), (0, 30, 2.5), (-1, 9, 2.5)]:
        d.ellipse(P([(x - r, y - r), (x + r, y + r)], k, ox, oy), fill=ACC)

def shield(d, k, ox, oy):
    pts = [(50, 0), (92, 14), (92, 46)]
    outline = [(50, 0), (94, 15), (92, 50), (80, 76), (50, 100), (20, 76), (8, 50), (6, 15)]
    d.polygon(P(outline, k, ox, oy), fill=DARK)
    inner = [(50, 11), (84, 22), (82, 50), (72, 70), (50, 88)]
    d.polygon(P(inner, k, ox, oy), fill=SKY)
    d.line(P([(30, 50), (45, 65), (72, 36)], k, ox, oy), fill=ACC, width=int(11 * k), joint="curve")
    for x, y in [(30, 50), (45, 65), (72, 36)]:
        d.ellipse(P([(x - 5.5, y - 5.5), (x + 5.5, y + 5.5)], k, ox, oy), fill=ACC)

def camera(d, k, ox, oy):
    d.rounded_rectangle(P([(30, 14), (62, 30)], k, ox, oy), radius=5 * k, fill=DARK)   # top hump
    d.rounded_rectangle(P([(0, 24), (100, 88)], k, ox, oy), radius=14 * k, fill=DARK)  # body
    d.ellipse(P([(26, 30), (74, 78)], k, ox, oy), fill=WHITE)
    d.ellipse(P([(32, 36), (68, 72)], k, ox, oy), fill=SKY)
    d.ellipse(P([(42, 46), (58, 62)], k, ox, oy), fill=DARK)
    d.ellipse(P([(45, 43), (52, 50)], k, ox, oy), fill=WHITE)
    d.rounded_rectangle(P([(78, 32), (92, 42)], k, ox, oy), radius=3 * k, fill=ACC)    # flash

def badge(icon_fn, rot):
    B = 310 * S
    im = Image.new("RGBA", (B, B), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, B - 1, B - 1], radius=int(B * 0.22), fill=(255, 255, 255, 255))
    isz = B * 0.65
    icon_fn(d, isz / 100, (B - isz) / 2, (B - isz) / 2)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)

def main(out):
    random.seed(102)
    base = grad(W * S // 4, H * S // 4).resize((W * S, H * S), Image.BICUBIC).convert("RGBA")
    blobs = Image.new("RGBA", base.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(blobs)
    bd.ellipse([-240 * S, -320 * S, 520 * S, 360 * S], fill=(255, 255, 255, 38))
    bd.ellipse([1080 * S, 480 * S, 1820 * S, 1180 * S], fill=(255, 255, 255, 32))
    base = Image.alpha_composite(base, blobs); dd = ImageDraw.Draw(base)
    for _ in range(44):
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 120 < x < 1430 and 110 < y < 775: continue
        r = random.choice([4, 5, 6, 7]) * S
        c = random.choice([(255, 255, 255), ACC, (186, 230, 253)])
        dd.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=c)
    specs = [(car, 6, 200, 300, 2), (spray, -6, 612, 170, 1), (camera, 8, 1020, 310, 3)]
    for fn, rot, left, top, z in sorted(specs, key=lambda s: s[4]):
        b = badge(fn, rot); pad = 90 * S
        sh = Image.new("RGBA", (b.width + 2 * pad, b.height + 2 * pad), (0, 0, 0, 0))
        sh.paste((0, 0, 0, 95), (pad, pad), mask=b.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(26 * S))
        cx, cy = (left + 155) * S, (top + 155) * S
        base.alpha_composite(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2 + 28 * S)))
        base.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))
    base.convert("RGB").resize((W, H), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)

if __name__ == "__main__":
    main(sys.argv[1])
