# Run 098 body images (PIL): machine lifecycle loop and buying-calendar dumbbell chart.
import math, sys
from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/opentype/inter/"
S = 2
NAVY, INK, MUTED, LINE = (23, 37, 84), (31, 41, 55), (90, 99, 112), (209, 213, 219)
AMBER, BLUE, BG = (217, 119, 6), (37, 99, 235), (248, 250, 252)

def font(w, size):
    return ImageFont.truetype(F + {"b": "Inter-Bold.otf", "s": "Inter-SemiBold.otf", "r": "Inter-Regular.otf"}[w], size * S)

def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines

def arrowhead(d, x, y, ang, col, size=16):
    a1, a2 = ang + math.radians(150), ang - math.radians(150)
    d.polygon([(x, y), (x + size*S*math.cos(a1), y + size*S*math.sin(a1)), (x + size*S*math.cos(a2), y + size*S*math.sin(a2))], fill=col)

def lifecycle(out):
    W, H = 1600, 920
    im = Image.new("RGB", (W*S, H*S), BG); d = ImageDraw.Draw(im)
    d.text((W*S/2, 50*S), "One machine, five search moments", font=font("b", 42), fill=NAVY, anchor="mm")
    d.text((W*S/2, 100*S), "Each stage needs its own page, and each page links forward to the next", font=font("r", 25), fill=MUTED, anchor="mm")
    stages = [
        ("1  SIZE CLASS", "Page: machine-class page", '"compact track loader"', "9,900 searches/mo", "Signal: visits into model pages"),
        ("2  MODEL COMPARISON", "Page: model page with full specs", '"cat 320 excavator specs"', "590 searches/mo", "Signal: clicks to dealer pages"),
        ("3  DEALER PURCHASE", "Page: dealer-location pages", '"construction equipment|dealers near me"', "1,600 searches/mo", "Signal: leads routed by type"),
        ("4  OWNERSHIP", "Page: attachment fit, manuals, serial lookup", '"excavator attachments"', "1,900 searches/mo", "Signal: manual views and parts leads"),
        ("5  REPLACEMENT", "Page: legacy model page", '"used heavy equipment for sale"', "3,600 searches/mo", "Signal: trade-in requests"),
    ]
    cw, ch = 440, 240
    centers = [(290, 290), (800, 290), (1310, 290), (1055, 690), (545, 690)]
    def card(cx, cy, st):
        x0, y0 = (cx - cw/2)*S, (cy - ch/2)*S
        d.rounded_rectangle([x0+6*S, y0+8*S, x0+cw*S+6*S, y0+ch*S+8*S], radius=18*S, fill=(226, 232, 240))
        d.rounded_rectangle([x0, y0, x0+cw*S, y0+ch*S], radius=18*S, fill=(255, 255, 255), outline=LINE, width=2*S)
        d.rounded_rectangle([x0, y0, x0+cw*S, y0+52*S], radius=18*S, fill=NAVY)
        d.rectangle([x0, y0+30*S, x0+cw*S, y0+52*S], fill=NAVY)
        d.text((x0+20*S, y0+26*S), st[0], font=font("b", 24), fill=(255, 255, 255), anchor="lm")
        y = y0 + 66*S
        for ln in wrap(d, st[1], font("s", 21), (cw-40)*S):
            d.text((x0+20*S, y), ln, font=font("s", 21), fill=INK); y += 28*S
        y += 4*S
        for ln in [l for part in st[2].split("|") for l in wrap(d, part, font("r", 21), (cw-40)*S)]:
            d.text((x0+20*S, y), ln, font=font("r", 21), fill=INK); y += 28*S
        d.text((x0+20*S, y), st[3], font=font("b", 24), fill=BLUE); y += 36*S
        d.text((x0+20*S, y), st[4], font=font("r", 20), fill=MUTED)
    def arrow(p0, p1, col, w=8):
        d.line([p0[0]*S, p0[1]*S, p1[0]*S, p1[1]*S], fill=col, width=w*S)
        ang = math.atan2(p1[1]-p0[1], p1[0]-p0[0])
        arrowhead(d, p1[0]*S + 10*S*math.cos(ang), p1[1]*S + 10*S*math.sin(ang), ang, col, 26)
    G = (148, 163, 184)
    arrow((290+cw/2+8, 290), (800-cw/2-22, 290), G)
    arrow((800+cw/2+8, 290), (1310-cw/2-22, 290), G)
    arrow((1310, 290+ch/2+12), (1120, 690-ch/2-24), G)
    arrow((1055-cw/2-8, 690), (545+cw/2+22, 690), G)
    # amber trade-in loop: from card 5 up to card 1
    arrow((480, 690-ch/2-12), (300, 290+ch/2+26), AMBER, 10)
    d.text((165*S, 540*S), "Trade-in loops back", font=font("b", 24), fill=AMBER, anchor="mm")
    d.text((165*S, 572*S), "to the next machine", font=font("b", 24), fill=AMBER, anchor="mm")
    for (cx, cy), st in zip(centers, stages):
        card(cx, cy, st)
    d.text((W*S/2, (H-30)*S), "Search volumes: Ubersuggest, US monthly, December 2026", font=font("r", 21), fill=MUTED, anchor="mm")
    im.resize((W, H), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)

def dumbbell(out):
    W, H = 1600, 1000
    im = Image.new("RGB", (W*S, H*S), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((70*S, 52*S), "Lowest vs highest month, US searches", font=font("b", 38), fill=NAVY, anchor="lm")
    d.text((70*S, 98*S), "Each row spans one 13-month Ubersuggest window; windows end Sep to Dec 2026. Log scale.", font=font("r", 22), fill=MUTED, anchor="lm")
    rows = [
        ("mini excavator for sale", 18100, "Nov 2026", 40500, "Mar, Apr 2026"),
        ("skid steer attachments", 12100, "Jul, Sep 2026", 22200, "Oct 2025"),
        ("compact track loader", 8100, "Nov 2025; Jun to Aug 2026", 14800, "Jan, Mar 2026"),
        ("excavator attachments", 1300, "Jul 2026", 2900, "Feb 2026"),
        ("construction equipment dealers near me", 1000, "Nov 2025", 2900, "Oct 2026"),
    ]
    xl, xr = 640, 1530
    lo, hi = math.log10(700), math.log10(60000)
    X = lambda v: (xl + (math.log10(v) - lo) / (hi - lo) * (xr - xl)) * S
    top, step = 190, 140
    for t, lab in [(1000, "1k"), (2000, "2k"), (5000, "5k"), (10000, "10k"), (20000, "20k"), (50000, "50k")]:
        d.line([X(t), (top-40)*S, X(t), (top + step*4 + 85)*S], fill=(229, 231, 235), width=2*S)
        d.text((X(t), (top + step*4 + 108)*S), lab, font=font("r", 20), fill=MUTED, anchor="mm")
    for i, (name, lv, lm, hv, hm) in enumerate(rows):
        y = (top + i*step)*S
        d.text((70*S, y), name, font=font("s", 24), fill=INK, anchor="lm")
        d.line([X(lv), y, X(hv), y], fill=(203, 213, 225), width=8*S)
        r = 13*S
        d.ellipse([X(lv)-r, y-r, X(lv)+r, y+r], fill=(148, 163, 184))
        d.ellipse([X(hv)-r, y-r, X(hv)+r, y+r], fill=AMBER)
        d.text((X(lv), y + 26*S), f"{lv:,}", font=font("b", 20), fill=MUTED, anchor="mt")
        d.text((X(lv), y + 50*S), lm, font=font("r", 17), fill=MUTED, anchor="mt")
        d.text((X(hv), y - 24*S), f"{hv:,}  {hm}", font=font("b", 20), fill=AMBER, anchor="mb")
    ly = (H - 40)*S
    d.ellipse([70*S, ly-10*S, 90*S, ly+10*S], fill=(148, 163, 184)); d.text((100*S, ly), "Lowest month", font=font("r", 20), fill=INK, anchor="lm")
    d.ellipse([300*S, ly-10*S, 320*S, ly+10*S], fill=AMBER); d.text((330*S, ly), "Highest month", font=font("r", 20), fill=INK, anchor="lm")
    d.text((W*S - 70*S, ly), "Source: Ubersuggest, US monthly estimates, December 2026", font=font("r", 20), fill=MUTED, anchor="rm")
    im.resize((W, H), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)

if __name__ == "__main__":
    lifecycle(sys.argv[1]); dumbbell(sys.argv[2])
