# Run 100 body images (PIL only): Venn (installer vs module-maker SEO), small-multiples sparklines
# (customer-facing Ubersuggest US series, pulled 2026-12-31), annotated sample proposal (illustrative).
import json, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = "/usr/share/fonts/opentype/inter/"
def f(w, s): return ImageFont.truetype(F + {"r": "Inter-Regular.otf", "m": "Inter-Medium.otf", "s": "Inter-SemiBold.otf", "b": "Inter-Bold.otf"}[w] + "", s)
NAVY, INK, MUTE, ORANGE, BLUE, RED, BG = (30, 41, 82), (31, 41, 55), (100, 116, 139), (234, 88, 12), (37, 99, 235), (220, 38, 38), (255, 255, 255)
SS = 2

def ctext(d, xy, s, font, fill):
    w = d.textlength(s, font=font); d.text((xy[0] - w / 2, xy[1]), s, font=font, fill=fill)

def venn(out):
    W, H = 1200, 920
    im = Image.new("RGB", (W * SS, H * SS), BG); d = ImageDraw.Draw(im, "RGBA")
    k = SS
    ctext(d, (W * k / 2, 34 * k), "Which proposal items fit a module maker?", f("b", 40 * k), NAVY)
    ctext(d, (W * k / 2, 88 * k), "Most of a plan should sit in the right circle or the overlap", f("r", 27 * k), MUTE)
    R, cy, c1, c2 = 335, 560, 420, 780
    d.ellipse([(c1 - R) * k, (cy - R) * k, (c1 + R) * k, (cy + R) * k], fill=ORANGE + (38,), outline=ORANGE + (255,), width=4 * k)
    d.ellipse([(c2 - R) * k, (cy - R) * k, (c2 + R) * k, (cy + R) * k], fill=BLUE + (38,), outline=BLUE + (255,), width=4 * k)
    ctext(d, (300 * k, 160 * k), "Installer SEO", f("b", 34 * k), (194, 65, 12))
    ctext(d, (900 * k, 160 * k), "Module maker SEO", f("b", 34 * k), (29, 78, 216))
    ctext(d, (600 * k, 330 * k), "Both", f("b", 34 * k), NAVY)
    def items(x, y0, lst, gap=50):
        for i, s in enumerate(lst):
            ctext(d, (x * k, (y0 + i * gap) * k), s, f("m", 27 * k), INK)
    items(275, 420, ["Map listings", "City pages", "Financing FAQs", "Battery FAQs", "Homeowner reviews"], 56)
    items(925, 395, ["Spec values as text", "Certification pages", "Where-to-buy pages", "Installer program", "Origin pages", "Datasheets, PAN files"], 52)
    items(600, 410, ["Crawlable site", "Structured data", "Search Console", "Earned links"], 62)
    im.resize((W, H), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)

MON = {"01": "Jan", "02": "Feb", "03": "Mar", "04": "Apr", "05": "May", "06": "Jun", "07": "Jul", "08": "Aug", "09": "Sep", "10": "Oct", "11": "Nov", "12": "Dec"}
def lab(p): return MON[p[4:]] + " " + p[:4]

def sparks(out, data_path):
    data = json.load(open(data_path))["sparkline_terms"]
    order = ["solar module manufacturers", "made in usa solar panels", "wholesale solar panels", "solar panel distributors"]
    W, H = 1200, 900; k = SS
    im = Image.new("RGB", (W * k, H * k), BG); d = ImageDraw.Draw(im, "RGBA")
    ctext(d, (W * k / 2, 30 * k), "Trade-buyer searches rise and fall by month", f("b", 40 * k), NAVY)
    ctext(d, (W * k / 2, 84 * k), "US monthly searches, last 12 months Ubersuggest reports for each term", f("r", 26 * k), MUTE)
    for idx, term in enumerate(order):
        m = data[term]["monthly"]; keys = sorted(m)[-12:]; vals = [m[x] for x in keys]
        col, row = idx % 2, idx // 2
        x0, y0, pw, ph = 50 + col * 565, 140 + row * 375, 535, 345
        d.rounded_rectangle([x0 * k, y0 * k, (x0 + pw) * k, (y0 + ph) * k], radius=18 * k, fill=(248, 250, 252), outline=(226, 232, 240), width=2 * k)
        d.text(((x0 + 24) * k, (y0 + 18) * k), f'"{term}"', font=f("s", 28 * k), fill=NAVY)
        d.text(((x0 + 24) * k, (y0 + 56) * k), f"{lab(keys[0])} to {lab(keys[-1])}", font=f("r", 22 * k), fill=MUTE)
        gx0, gx1, gy0, gy1 = x0 + 40, x0 + pw - 40, y0 + 150, y0 + 280
        lo, hi = min(vals), max(vals)
        def pt(i, v): return ((gx0 + (gx1 - gx0) * i / 11) * k, (gy1 - (gy1 - gy0) * (v - lo) / (hi - lo)) * k)
        pts = [pt(i, v) for i, v in enumerate(vals)]
        d.polygon(pts + [(gx1 * k, (gy1 + 8) * k), (gx0 * k, (gy1 + 8) * k)], fill=ORANGE + (30,))
        d.line(pts, fill=ORANGE, width=5 * k, joint="curve")
        ih, il = vals.index(hi), vals.index(lo)
        for i, c in ((ih, BLUE), (il, NAVY)):
            x, y = pts[i]; d.ellipse([x - 9 * k, y - 9 * k, x + 9 * k, y + 9 * k], fill=c, outline=BG, width=3 * k)
        x, y = pts[-1]; d.ellipse([x - 7 * k, y - 7 * k, x + 7 * k, y + 7 * k], fill=ORANGE)
        def note(i, txt, c, above):
            x, y = pts[i]; fnt = f("s", 22 * k); w = d.textlength(txt, font=fnt)
            tx = min(max(x - w / 2, (x0 + 14) * k), (x0 + pw - 14) * k - w)
            ty = y - 42 * k if above else y + 16 * k
            d.text((tx, ty), txt, font=fnt, fill=c)
        note(ih, f"High {hi:,} ({lab(keys[ih])})", BLUE, True)
        note(il, f"Low {lo:,} ({lab(keys[il])})", NAVY, False)
        lt = f"Latest: {vals[-1]:,}"; lf = f("m", 22 * k); d.text(((x0 + pw - 24) * k - d.textlength(lt, font=lf), (y0 + 56) * k), lt, font=lf, fill=ORANGE)
    im.resize((W, H), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)

def proposal(out):
    W, H = 1200, 1000; k = SS
    im = Image.new("RGB", (W * k, H * k), (241, 245, 249)); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, 0, W * k, 74 * k], fill=NAVY)
    ctext(d, (W * k / 2, 20 * k), "SAMPLE PROPOSAL WRITTEN FOR THIS GUIDE, NOT FROM ANY REAL AGENCY", f("b", 26 * k), BG)
    # paper with shadow
    px0, py0, px1, py1 = 50, 115, 640, 960
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.rectangle([(px0 + 8) * k, (py0 + 12) * k, (px1 + 8) * k, (py1 + 12) * k], fill=(0, 0, 0, 60))
    sh = sh.filter(ImageFilter.GaussianBlur(14 * k)); im.paste(sh, (0, 0), sh); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([px0 * k, py0 * k, px1 * k, py1 * k], fill=BG)
    d.text(((px0 + 36) * k, (py0 + 34) * k), "SEO proposal (illustrative)", font=f("b", 30 * k), fill=NAVY)
    d.text(((px0 + 36) * k, (py0 + 76) * k), "Prepared for a module maker, made-up example", font=f("r", 21 * k), fill=MUTE)
    def bars(y, n, w=500):
        for i in range(n):
            d.rounded_rectangle([(px0 + 36) * k, (y + i * 24) * k, (px0 + 36 + (w if i < n - 1 else w * 0.6)) * k, (y + i * 24 + 10) * k], radius=5 * k, fill=(226, 232, 240))
    flagged = []
    def line(y, txt, tag):
        fnt = f("s", 23 * k); w = d.textlength(txt, font=fnt)
        d.rectangle([(px0 + 28) * k, (y - 6) * k, (px0 + 44) * k + w, (y + 34) * k], fill=(254, 226, 226))
        d.text(((px0 + 36) * k, y * k), txt, font=fnt, fill=(153, 27, 27))
        flagged.append(((px0 + 44) * k + w, (y + 14) * k, tag))
    y = py0 + 130; bars(y, 3); y += 90
    line(y, "Guaranteed #1 ranking on Google", 0); y += 64; bars(y, 3); y += 95
    line(y, "City pages for all 50 states", 1); y += 64; bars(y, 4); y += 115
    line(y, "\u201cAmerican-made\u201d on every product page", 2); y += 64; bars(y, 3); y += 90
    d.text(((px0 + 36) * k, y * k), "Monthly report: rankings and traffic", font=f("m", 22 * k), fill=INK); y += 44; bars(y, 2)
    # callouts
    notes = [
        ("Google:", "\u201cNo one can guarantee a #1 ranking", "on Google.\u201d", RED),
        ("Installer tactic:", "trade buyers order nationally,", "not by city", RED),
        ("FTC:", "unqualified Made in USA means", "\u201call or virtually all\u201d US content", RED),
    ]
    cx0 = 690
    for (ax, ay, tag) in flagged:
        h, l1, l2, c = notes[tag]
        by = ay / k - 52
        d.rounded_rectangle([cx0 * k, by * k, 1160 * k, (by + 116) * k], radius=14 * k, fill=BG, outline=c, width=3 * k)
        d.text(((cx0 + 22) * k, (by + 12) * k), h, font=f("b", 23 * k), fill=c)
        d.text(((cx0 + 22) * k, (by + 46) * k), l1, font=f("r", 22 * k), fill=INK)
        d.text(((cx0 + 22) * k, (by + 76) * k), l2, font=f("r", 22 * k), fill=INK)
        d.line([ax + 6 * k, ay, cx0 * k, ay], fill=c, width=3 * k)
        d.ellipse([ax, ay - 6 * k, ax + 12 * k, ay + 6 * k], fill=c)
    # missing-item callout
    my = 815
    d.rounded_rectangle([cx0 * k, my * k, 1160 * k, (my + 130) * k], radius=14 * k, fill=(255, 247, 237), outline=ORANGE, width=3 * k)
    d.text(((cx0 + 22) * k, (my + 12) * k), "Missing from the whole page:", font=f("b", 23 * k), fill=(194, 65, 12))
    d.text(((cx0 + 22) * k, (my + 48) * k), "datasheets, certification listings,", font=f("r", 22 * k), fill=INK)
    d.text(((cx0 + 22) * k, (my + 80) * k), "where-to-buy pages, a claims reviewer", font=f("r", 22 * k), fill=INK)
    im.resize((W, H), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)

if __name__ == "__main__":
    base, data = sys.argv[1], sys.argv[2]
    venn(base + "-venn.webp"); sparks(base + "-buyer-demand.webp", data); proposal(base + "-sample-proposal.webp")
