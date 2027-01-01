# Run 102 ridgeline v2 (PIL only): true overlapping filled ridges, back to front, blue (maintenance) and violet (protection).
# Same data as v1: a05_ubersuggest_raw.json keyword_overview monthly_searches, Oct 2025 to Sep 2026.
import json, sys
from PIL import Image, ImageDraw, ImageFont
S = 2
F = "/usr/share/fonts/opentype/inter/"
def font(w, size): return ImageFont.truetype(F + {"b": "Inter-Bold.otf", "s": "Inter-SemiBold.otf", "r": "Inter-Regular.otf"}[w], int(size * S))
INK, MUTED, LINE, BG = (17, 24, 39), (75, 85, 99), (209, 213, 219), (255, 255, 255)
BLUE, BLUE_D, BLUE_F = (37, 99, 235), (30, 64, 175), (178, 201, 248)
VIO, VIO_D, VIO_F = (124, 58, 237), (91, 33, 182), (214, 196, 250)
MONTHS = ["202510","202511","202512","202601","202602","202603","202604","202605","202606","202607","202608","202609"]
ABBR = ["Oct","Nov","Dec","Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep"]
def fmt(v): return f"{v:,}"
def tw(d, s, f): return d.textlength(s, font=f)
def R(x0, y0, x1, y1): return [x0 * S, y0 * S, x1 * S, y1 * S]
def PT(pts): return [(x * S, y * S) for x, y in pts]

def pchip(xs, ys, n=16):
    # monotone cubic (Fritsch-Carlson): smooth, never overshoots a data point
    k = len(xs); h = [xs[i + 1] - xs[i] for i in range(k - 1)]
    dl = [(ys[i + 1] - ys[i]) / h[i] for i in range(k - 1)]
    m = [dl[0]] + [0.0] * (k - 2) + [dl[-1]]
    for i in range(1, k - 1):
        if dl[i - 1] * dl[i] <= 0: m[i] = 0.0
        else:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / dl[i - 1] + w2 / dl[i])
    out = []
    for i in range(k - 1):
        for s in range(n):
            t = s / n; t2, t3 = t * t, t * t * t
            h00, h10, h01, h11 = 2*t3 - 3*t2 + 1, t3 - 2*t2 + t, -2*t3 + 3*t2, t3 - t2
            out.append((xs[i] + t * h[i], h00*ys[i] + h10*h[i]*m[i] + h01*ys[i+1] + h11*h[i]*m[i+1]))
    out.append((xs[-1], ys[-1])); return out

def ridgeline(out, raw_path):
    raw = {r["keyword"]: r for r in json.load(open(raw_path))["results"] if "monthly_searches" in r}
    rows = [("interior car detailing near me", ["Interior", "detailing"], "m"),
            ("mobile car detailing near me", ["Mobile", "detailing"], "m"),
            ("ceramic coating near me", ["Ceramic", "coating"], "p"),
            ("paint protection film near me", ["Paint", "protection film"], "p"),
            ("paint correction near me", ["Paint", "correction"], "p")]
    W = 1080; X0, X1 = 390, 1020; top = 330; gap = 205; amp = 340
    base0 = top + amp
    H = base0 + 4 * gap + 190
    im = Image.new("RGB", (W * S, H * S), BG); d = ImageDraw.Draw(im)
    d.text((56 * S, 40 * S), "Two demand curves", font=font("b", 52), fill=INK)
    d.text((56 * S, 110 * S), "US monthly \"near me\" searches, Oct 2025 to Sep 2026.", font=font("r", 36), fill=MUTED)
    d.text((56 * S, 158 * S), "Each ridge has its own scale.", font=font("r", 36), fill=MUTED)
    ly = 228
    for lab, col, x in [("Maintenance", BLUE, 56), ("Protection", VIO, 420)]:
        d.rounded_rectangle(R(x, ly + 6, x + 40, ly + 42), radius=8 * S, fill=col)
        d.text(((x + 56) * S, ly * S), lab, font=font("s", 38), fill=INK)
    xs = [X0 + (X1 - X0) * j / 11 for j in range(12)]
    # faint month guides behind everything
    for j in (0, 3, 6, 9, 11):
        d.line(PT([(xs[j], top - 20), (xs[j], base0 + 4 * gap)]), fill=(236, 238, 242), width=2 * S)
    f_t, f_v = font("b", 38), font("s", 36)
    used = {}
    for i, (kw, name, kind) in enumerate(rows):   # back (top) to front (bottom): later ridges overlap earlier ones
        ser = {m["period"]: m["search_volume"] for m in raw[kw]["monthly_searches"]}
        v = [ser[m] for m in MONTHS]; used[kw] = v
        mx, mn = max(v), min(v)
        base = base0 + i * gap
        col, dcol, fill = (BLUE, BLUE_D, BLUE_F) if kind == "m" else (VIO, VIO_D, VIO_F)
        mix = [0.50, 0.70, 0.48, 0.64, 0.80][i]          # each ridge its own tint, so overlaps stay readable
        fill = tuple(int(c + (255 - c) * mix) for c in col)
        curve = pchip(xs, [base - amp * val / mx for val in v])
        poly = [(X0, base)] + curve + [(X1, base)]
        layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).polygon(PT(poly), fill=fill + (235,))
        im.paste(Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")); d = ImageDraw.Draw(im)
        d.line(PT(curve), fill=BG, width=11 * S, joint="curve")   # white edge separates overlapping ridges
        d.line(PT(curve), fill=col, width=5 * S, joint="curve")
        d.line(PT([(X0 - 6, base), (X1, base)]), fill=(156, 163, 175), width=2 * S)
        # label column (left of the plot, never covered by a ridge)
        ty = base - amp * 0.62 - 70   # label block centred on the ridge body, beside its own curve
        for k, ln in enumerate(name):
            d.text((56 * S, (ty + k * 46) * S), ln, font=f_t, fill=INK)
        d.text((56 * S, (ty + 2 * 46 + 4) * S), f"{fmt(mn)} to {fmt(mx)}", font=f_v, fill=dcol)
        assert tw(d, f"{fmt(mn)} to {fmt(mx)}", f_v) < (X0 - 70) * S, kw
        assert max(tw(d, ln, f_t) for ln in name) < (X0 - 70) * S, kw
    yb = base0 + 4 * gap + 22
    f_m = font("s", 36)
    for j in (0, 3, 6, 9, 11):
        t = ABBR[j]; xx = min(max(xs[j] * S - tw(d, t, f_m) / 2, X0 * S), X1 * S - tw(d, t, f_m))
        d.text((xx, yb * S), t, font=f_m, fill=MUTED)
    d.text((56 * S, (yb + 64) * S), "Range under each name: lowest to highest month.", font=font("r", 36), fill=MUTED)
    im.convert("RGB").resize((W, H), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)
    return {"size": [W, H], "data": used}

if __name__ == "__main__":
    print(json.dumps(ridgeline(sys.argv[1], sys.argv[2])))
