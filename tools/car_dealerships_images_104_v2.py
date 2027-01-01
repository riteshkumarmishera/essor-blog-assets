# Run 104 v2 (Gate 4 r1, A12 F3): butterfly bars darkened to (6,122,150) for 4.96:1 white-text contrast; data unchanged.
# Run 104 body visuals (PIL only): page-lifespan Gantt (illustrative) and butterfly chart (Ubersuggest volume vs difficulty).
import json, random, sys
from PIL import Image, ImageDraw, ImageFont
S = 2
F = "/usr/share/fonts/opentype/inter/"
def font(w, size): return ImageFont.truetype(F + {"b": "Inter-Bold.otf", "s": "Inter-SemiBold.otf", "r": "Inter-Regular.otf"}[w], int(size * S))
INK, MUTED, LINE, BG = (17, 24, 39), (75, 85, 99), (209, 213, 219), (255, 255, 255)
GREEN, GREEN_L = (4, 120, 87), (209, 250, 229)
AMBER, AMBER_L = (180, 83, 9), (254, 243, 199)
CRIMSON = (190, 18, 60)
TEAL, TEAL_D = (6, 122, 150), (6, 122, 150)
INDIGO = (67, 56, 202)

def save(im, out, w, h):
    im = im.crop((0, 0, w * S, h * S))
    im.convert("RGB").resize((w, h), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)
def tw(d, s, f): return d.textlength(s, font=f)
def R(d, x0, y0, x1, y1, r, **kw): d.rounded_rectangle([x0*S, y0*S, x1*S, y1*S], radius=r*S, **kw)
def T(d, x, y, s, f, fill): d.text((x*S, y*S), s, font=f, fill=fill)

def gantt(out):
    W, H = 1080, 1640
    im = Image.new("RGB", (W*S, H*S), BG); d = ImageDraw.Draw(im)
    X0, X1 = 60, 1020
    T(d, X0, 36, "How long dealership pages live", font("b", 46), INK)
    T(d, X0, 100, "Illustrative 12 months on one site", font("r", 36), MUTED)
    # legend
    ly = 160; lx = X0
    for lab, col in [("Permanent", GREEN), ("Temporary", AMBER), ("Sold or ended", CRIMSON)]:
        if lab == "Sold or ended":
            d.line([(lx+4)*S, (ly+8)*S, (lx+30)*S, (ly+36)*S], fill=col, width=7*S); d.line([(lx+30)*S, (ly+8)*S, (lx+4)*S, (ly+36)*S], fill=col, width=7*S)
        else:
            R(d, lx, ly+6, lx+34, ly+38, 8, fill=col)
        T(d, lx+46, ly, lab, font("s", 36), INK); lx += 46 + tw(d, lab, font("s", 36))/S + 44
    rows = [
        ("Dealership page", "perm"), ("Department profiles", "perm"), ("Model research pages", "perm"),
        ("Body-style pages", "perm"), ("Service and parts pages", "perm"),
        ("Monthly specials", "spec"), ("Filter pages", "filt"), ("Vehicle detail pages", "vdp"),
    ]
    y = 250; random.seed(104)
    def x_of(m): return X0 + (X1 - X0) * m / 12
    def cross(cx, cy, s=11):
        d.line([(cx-s)*S, (cy-s)*S, (cx+s)*S, (cy+s)*S], fill=CRIMSON, width=6*S); d.line([(cx+s)*S, (cy-s)*S, (cx-s)*S, (cy+s)*S], fill=CRIMSON, width=6*S)
    for lab, kind in rows:
        T(d, X0, y, lab, font("b", 38), INK)
        by = y + 58
        R(d, X0, by, X1, by + 44, 10, fill=(243, 244, 246))
        if kind == "perm":
            R(d, X0, by, X1, by + 44, 10, fill=GREEN)
        elif kind == "spec":
            for m in range(12):
                R(d, x_of(m) + 6, by, x_of(m + 1) - 6, by + 44, 8, fill=AMBER)
                if m < 11: cross(x_of(m + 1), by + 22, 9)
        elif kind == "filt":
            segs = [(0, 2.6), (3.1, 5.9), (6.3, 7.4), (8.0, 12)]
            for a, b in segs:
                R(d, x_of(a), by, x_of(b), by + 44, 8, fill=AMBER)
        elif kind == "vdp":
            R(d, X0, by - 6, X1, by + 124, 12, fill=(243, 244, 246))
            by2 = by
            for lane in range(3):
                t = random.uniform(0, 1.2)
                while t < 11.3:
                    ln = random.uniform(0.9, 2.4); e = min(t + ln, 11.6)
                    R(d, x_of(t), by2, x_of(e) - 4, by2 + 30, 7, fill=AMBER)
                    if e < 12: cross(x_of(e) + 6, by2 + 15, 9)
                    t = e + random.uniform(0.35, 0.9)
                by2 += 44
            y += 88
        y += 130
    # axis
    ay = y + 4
    d.line([X0*S, ay*S, X1*S, ay*S], fill=MUTED, width=3*S)
    for m, lab in [(0, "Month 1"), (6, "Month 6"), (12, "Month 12")]:
        x = x_of(m); d.line([x*S, (ay-10)*S, x*S, (ay+10)*S], fill=MUTED, width=3*S)
        f = font("s", 36); w = tw(d, lab, f)/S
        xx = min(max(x - w/2, X0), X1 - w)
        T(d, xx, ay + 18, lab, f, MUTED)
    save(im, out, W, int(ay + 84))

def butterfly(out, data_path):
    data = {r["keyword"]: r for r in json.load(open(data_path))["results"]}
    order = ["car dealerships near me", "toyota dealership near me", "chevrolet car dealership near me",
             "hyundai car dealership near me", "mazda car dealership near me"]
    W, H = 1080, 1500
    im = Image.new("RGB", (W*S, H*S), BG); d = ImageDraw.Draw(im)
    X0, X1 = 50, 1030; MID = 540
    T(d, X0, 36, "Big searches, very different difficulty", font("b", 44), INK)
    T(d, X0, 98, "Ubersuggest, US, pulled January 1, 2027", font("r", 36), MUTED)
    T(d, X0, 176, "Monthly searches", font("b", 36), TEAL_D)
    f = font("b", 36); lab = "Difficulty (0-100)"
    T(d, X1 - tw(d, lab, f)/S, 176, lab, f, INDIGO)
    y = 262
    vmax = max(data[k]["search_volume"] for k in order)
    for k in order:
        r = data[k]; v, sd = r["search_volume"], r["seo_difficulty"]
        T(d, X0, y, k, font("b", 38), INK)
        by = y + 62
        d.line([MID*S, (by - 10)*S, MID*S, (by + 70)*S], fill=LINE, width=3*S)
        lw = (MID - 14 - X0) * v / vmax
        R(d, MID - 14 - lw, by, MID - 14, by + 60, 10, fill=TEAL)
        rw = (X1 - MID - 14) * sd / 100
        R(d, MID + 14, by, MID + 14 + max(rw, 14), by + 60, 10, fill=INDIGO)
        vs = f"{v:,}"; fv = font("b", 38)
        wv = tw(d, vs, fv)/S
        if lw > wv + 40: T(d, MID - 14 - lw + 18, by + 8, vs, fv, BG)
        else: T(d, MID - 14 - lw - wv - 14, by + 8, vs, fv, INK)
        ss = str(sd)
        T(d, MID + 14 + max(rw, 14) + 14, by + 8, ss, fv, INK)
        y += 200
    T(d, X0, y + 6, "Difficulty is Ubersuggest's estimate,", font("r", 36), MUTED)
    T(d, X0, y + 54, "not a Google metric. Volumes are national totals.", font("r", 36), MUTED)
    save(im, out, W, int((y + 120)))

if __name__ == "__main__":
    butterfly(sys.argv[1], sys.argv[2])
