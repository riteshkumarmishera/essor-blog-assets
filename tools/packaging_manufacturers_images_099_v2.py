# Run 099 Gate 4 re-render: lollipop (V3) and decision grid (V2), phone-first 1080 px wide,
# every text element >= 40 px. Same data, titles and footers as v1. PIL only.
import sys, os
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SLUG = "seo-for-packaging-manufacturers"
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s):
    return ImageFont.truetype(FD + {"b": "Inter-Bold.otf", "s": "Inter-SemiBold.otf", "r": "Inter-Regular.otf", "m": "Inter-Medium.otf"}[w], s)

NAVY = (30, 27, 75); INK = (51, 51, 77); MUTED = (98, 98, 122)
PURPLE = (109, 40, 217); PURPLE_M = (167, 139, 250); GRID = (226, 226, 236)
W = 1080; M = 60

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def block(d, x, y, text, font, fill, maxw, lh):
    for ln in wrap(d, text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def lollipop():
    data = [("custom mailer boxes", 2400), ("custom rigid boxes", 1900), ("cardboard packaging manufacturers", 880),
            ("folding cartons manufacturers", 590), ("custom stand up pouches", 480), ("flexible packaging manufacturers", 320)]
    H = 1900
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    y = block(d, M, 60, "Buyers search by packaging format", F("b", 62), NAVY, W - 2 * M, 76)
    y = block(d, M, y + 14, "US monthly searches, six format and supplier terms", F("r", 40), MUTED, W - 2 * M, 52)
    x0, x1, vmax = M, 880, 2500
    top = y + 50; row = 170
    axis_y = top + row * len(data) + 10
    for t in (0, 1000, 2000):
        x = x0 + (x1 - x0) * t / vmax
        d.line([(x, top - 10), (x, axis_y)], fill=GRID, width=3)
        d.text((x, axis_y + 14), f"{t:,}", font=F("r", 40), fill=MUTED, anchor="ma" if t else "la")
    for i, (lab, v) in enumerate(data):
        ry = top + i * row
        d.text((x0, ry), lab, font=F("s", 44), fill=INK)
        ly = ry + 100
        xe = x0 + (x1 - x0) * v / vmax
        d.line([(x0, ly), (xe, ly)], fill=PURPLE_M, width=12)
        d.ellipse([xe - 24, ly - 24, xe + 24, ly + 24], fill=PURPLE)
        d.text((xe + 40, ly), f"{v:,}", font=F("b", 48), fill=NAVY, anchor="lm")
    y = axis_y + 90
    y = block(d, M, y, "Source: Ubersuggest, US monthly search volume, December 2026. Folding cartons and flexible packaging terms swing month to month.", F("r", 40), MUTED, W - 2 * M, 52)
    im = im.crop((0, 0, W, y + 50))
    p = os.path.join(OUT, f"{SLUG}-format-searches-v2.webp"); im.save(p, "WEBP", quality=90, method=6); return p

def grid():
    cols = ["Food", "Cosmetics", "Supplements", "Eco claim"]
    rows = ["Mailer box", "Rigid box", "Folding carton", "Stand-up pouch"]
    OWN, SEC, SKIP = "Own page", "Section", "Skip"
    cells = [[SEC, SEC, SKIP, OWN], [SKIP, OWN, SEC, SEC], [OWN, SEC, OWN, SEC], [OWN, SKIP, SEC, OWN]]
    style = {OWN: ((91, 33, 182), (255, 255, 255)), SEC: ((196, 181, 253), NAVY), SKIP: ((243, 244, 246), (88, 88, 110))}
    H = 1700
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    y = block(d, M, 60, "Does this format and use earn its own page?", F("b", 60), NAVY, W - 2 * M, 74)
    y = block(d, M, y + 14, "Illustrative grid. Real demand and different specs or compliance decide each cell.", F("r", 40), MUTED, W - 2 * M, 52)
    gx, cw = 30, 255
    y += 50
    for j, c in enumerate(cols):
        d.text((gx + j * cw + cw / 2, y), c, font=F("m", 40), fill=INK, anchor="ma")
    y += 70
    ch = 130
    for i, r in enumerate(rows):
        d.text((gx + 8, y), r, font=F("b", 44), fill=NAVY)
        y += 62
        for j in range(4):
            v = cells[i][j]; bg, fg = style[v]; x = gx + j * cw
            d.rounded_rectangle([x + 8, y, x + cw - 8, y + ch], radius=20, fill=bg)
            d.text((x + cw / 2, y + ch / 2), v, font=F("b", 44), fill=fg, anchor="mm")
        y += ch + 30
    y += 20
    for v, label in ((OWN, "Own page: demand plus different specs"), (SEC, "Section on the parent page"), (SKIP, "Skip")):
        bg, _ = style[v]
        d.rounded_rectangle([M, y, M + 56, y + 56], radius=12, fill=bg, outline=(200, 200, 210), width=2)
        d.text((M + 80, y + 28), label, font=F("m", 40), fill=INK, anchor="lm")
        y += 76
    y += 20
    d.text((M, y), "Compiled for this guide. Not tool data.", font=F("r", 40), fill=MUTED)
    y += 70
    im = im.crop((0, 0, W, y))
    p = os.path.join(OUT, f"{SLUG}-page-decision-grid-v2.webp"); im.save(p, "WEBP", quality=90, method=6); return p

if __name__ == "__main__":
    for f in (lollipop, grid):
        p = f(); print(p, Image.open(p).size, os.path.getsize(p))
