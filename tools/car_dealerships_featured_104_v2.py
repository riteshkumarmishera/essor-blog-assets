# Run 104 featured v2 (Gate 4 r1: A12 F1/F2, A08 BRF-001d, A12 A4): badge-cluster house style, PIL only.
# Icons: tall key fob with metal blade and padlock buttons (sales), showroom with awning and flag (dealership),
# oil can with a drop (service/parts badge; replaces the map pin that echoed 1997/1852). Emerald background, hue ~152.
import math, random
from PIL import Image, ImageDraw, ImageFilter
W, H, S = 1536, 864, 2
BG1, BG2 = (16, 160, 93), (9, 96, 55)            # emerald, hue ~152 both ends
DARK, ACC, ACC2 = (8, 47, 73), (250, 176, 5), (253, 224, 71)
METAL, METAL_D = (148, 163, 184), (100, 116, 139)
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

def padlock(d, k, ox, oy, cx, cy, open_, g=1.35):
    # shackle (arc) above a solid body, drawn in DARK on a yellow button; g scales the glyph
    w = max(1, int(3.2*k))
    sx = cx - 6*g if not open_ else cx - 1*g
    d.arc([ox+sx*k, oy+(cy-13*g)*k, ox+(sx+12*g)*k, oy+(cy+1*g)*k], 180, 360 if not open_ else 320, fill=DARK, width=w)
    d.line([ox+sx*k, oy+(cy-6*g)*k, ox+sx*k, oy+(cy-1*g)*k], fill=DARK, width=w)
    if not open_:
        d.line([ox+(sx+12*g)*k, oy+(cy-6*g)*k, ox+(sx+12*g)*k, oy+(cy-1*g)*k], fill=DARK, width=w)
    rrect(d, k, ox, oy, cx-8*g, cy-1*g, cx+8*g, cy+9*g, 2, fill=DARK)

def key_fob(d, k, ox, oy):
    # metal blade with teeth out of the top, ring hole at the blade tip
    rrect(d, k, ox, oy, 42, 0, 58, 36, 3, fill=METAL)
    for ty in (12, 20, 28):
        d.polygon(P([(58, ty), (64, ty + 3), (58, ty + 6)], k, ox, oy), fill=METAL)
    d.line([ox+50*k, oy+10*k, ox+50*k, oy+32*k], fill=METAL_D, width=max(1, int(2*k)))
    circ(d, k, ox, oy, 50, 5, 3.2, fill=WHITE)
    # tall fob body (about 1:1.5)
    rrect(d, k, ox, oy, 27, 30, 73, 100, 15, fill=DARK)
    # two buttons with padlock glyphs (locked / unlocked)
    rrect(d, k, ox, oy, 34, 38, 66, 64, 7, fill=ACC)
    padlock(d, k, ox, oy, 50, 51, False)
    rrect(d, k, ox, oy, 34, 69, 66, 94, 7, fill=ACC2)
    padlock(d, k, ox, oy, 50, 81, True)

def showroom(d, k, ox, oy):
    d.line(P([(14, 6), (14, 44)], k, ox, oy), fill=DARK, width=int(5*k))
    d.polygon(P([(16, 7), (40, 14), (16, 22)], k, ox, oy), fill=ACC)
    rrect(d, k, ox, oy, 8, 44, 92, 96, 4, fill=DARK)
    d.rectangle([ox+4*k, oy+38*k, ox+96*k, oy+50*k], fill=ACC)
    for i in range(6):
        x = 4 + i * 92 / 6 + 92 / 12
        circ(d, k, ox, oy, x, 50, 92 / 12, fill=ACC)
    rrect(d, k, ox, oy, 18, 62, 82, 90, 3, fill=ACC2)
    d.polygon(P([(28, 84), (32, 76), (42, 72), (58, 72), (66, 77), (74, 79), (74, 84)], k, ox, oy), fill=DARK)
    circ(d, k, ox, oy, 38, 85, 4.5, fill=DARK)
    circ(d, k, ox, oy, 64, 85, 4.5, fill=DARK)

def oil_can(d, k, ox, oy):
    # handle loop on the right
    d.rounded_rectangle([ox+62*k, oy+40*k, ox+94*k, oy+78*k], radius=int(12*k), outline=DARK, width=int(8*k))
    # long spout rising to the upper left
    d.polygon(P([(30, 56), (4, 30), (9, 25), (40, 50)], k, ox, oy), fill=DARK)
    # body: wide base tapering to a shoulder
    d.polygon(P([(22, 92), (82, 92), (76, 52), (30, 52)], k, ox, oy), fill=DARK)
    rrect(d, k, ox, oy, 18, 86, 86, 96, 4, fill=DARK)
    # cap on top
    rrect(d, k, ox, oy, 44, 40, 62, 53, 3, fill=DARK)
    rrect(d, k, ox, oy, 40, 36, 66, 42, 3, fill=ACC)
    # label band
    rrect(d, k, ox, oy, 30, 66, 76, 78, 3, fill=ACC)
    # oil drop falling from the spout tip
    d.polygon(P([(6, 37), (1, 47), (11, 47)], k, ox, oy), fill=ACC)
    circ(d, k, ox, oy, 6, 48, 5, fill=ACC)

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
        c = random.choice([WHITE, ACC2, (167, 243, 208)])
        dd.ellipse([x*S - r, y*S - r, x*S + r, y*S + r], fill=c)
    specs = [(key_fob, 8, 170, 305, 2), (showroom, -5, 612, 160, 1), (oil_can, -8, 1040, 312, 3)]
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
