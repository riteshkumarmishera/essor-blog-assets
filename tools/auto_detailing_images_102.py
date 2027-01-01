# Run 102 body visuals (PIL only): six-frame evidence storyboard (film strip) and a ridgeline chart of customer searches.
import json, sys
from PIL import Image, ImageDraw, ImageFont
S = 2
F = "/usr/share/fonts/opentype/inter/"
def font(w, size): return ImageFont.truetype(F + {"b": "Inter-Bold.otf", "s": "Inter-SemiBold.otf", "r": "Inter-Regular.otf"}[w], int(size * S))
INK, MUTED, LINE, BG = (17, 24, 39), (75, 85, 99), (209, 213, 219), (255, 255, 255)
FILM, HOLE = (31, 41, 55), (229, 231, 235)
BLUE, BLUE_D, AMBER, AMBER_D = (37, 99, 235), (30, 64, 175), (234, 88, 12), (194, 65, 12)
PAINT_DULL, PAINT, GLOSS, TAPE = (148, 163, 184), (30, 64, 175), (191, 219, 254), (250, 204, 21)

def save(im, out, w, h): im.convert("RGB").resize((w, h), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)
def tw(d, s, f): return d.textlength(s, font=f)
def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(d, t, f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines
def R(x0, y0, x1, y1): return [x0 * S, y0 * S, x1 * S, y1 * S]
def PT(pts): return [(x * S, y * S) for x, y in pts]

def car_side(d, x, y, w, col, glossy):
    k = w / 100
    body = [(2, 70), (4, 58), (16, 52), (30, 50), (42, 36), (70, 36), (84, 50), (96, 54), (99, 64), (98, 72), (2, 72)]
    d.polygon(PT([(x + a * k, y + b * k) for a, b in body]), fill=col)
    d.polygon(PT([(x + a * k, y + b * k) for a, b in [(46, 40), (56, 40), (56, 50), (36, 50)]]), fill=(226, 232, 240))
    d.polygon(PT([(x + a * k, y + b * k) for a, b in [(60, 40), (68, 40), (79, 50), (60, 50)]]), fill=(226, 232, 240))
    for cx in (24, 78):
        d.ellipse(R(x + (cx - 11) * k, y + 61 * k, x + (cx + 11) * k, y + 83 * k), fill=INK)
        d.ellipse(R(x + (cx - 5) * k, y + 67 * k, x + (cx + 5) * k, y + 77 * k), fill=(203, 213, 225))
    if glossy:
        d.line(PT([(x + 14 * k, y + 60 * k), (x + 40 * k, y + 56 * k)]), fill=GLOSS, width=int(4 * S))
        d.line(PT([(x + 60 * k, y + 58 * k), (x + 88 * k, y + 60 * k)]), fill=GLOSS, width=int(4 * S))

def marker(d, cx, cy):
    # ground marker: an X on the floor where the camera stands
    d.line(PT([(cx - 14, cy - 10), (cx + 14, cy + 10)]), fill=AMBER, width=5 * S)
    d.line(PT([(cx - 14, cy + 10), (cx + 14, cy - 10)]), fill=AMBER, width=5 * S)

def swirls(d, x0, y0, x1, y1, n=7):
    import random
    rnd = random.Random(7)
    for _ in range(n):
        cx, cy = rnd.uniform(x0 + 40, x1 - 40), rnd.uniform(y0 + 30, y1 - 30); r = rnd.uniform(18, 34)
        d.arc(R(cx - r, cy - r, cx + r, cy + r), rnd.randint(0, 180), rnd.randint(200, 340), fill=(241, 245, 249), width=3 * S)

def frame_art(d, i, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    d.rectangle(R(x0, y0, x1, y1), fill=(241, 245, 249))
    if i in (1, 4):
        d.rectangle(R(x0, y0 + h * 0.74, x1, y1), fill=(226, 232, 240))   # floor
        car_side(d, x0 + w * 0.14, y0 + h * 0.02, w * 0.72, PAINT_DULL if i == 1 else PAINT, i == 4)
        marker(d, x0 + w * 0.5, y0 + h * 0.88)
    elif i == 2:
        d.rectangle(R(x0 + 20, y0 + 20, x1 - 20, y1 - 20), fill=PAINT_DULL)
        swirls(d, x0 + 20, y0 + 20, x1 - 20, y1 - 20, 9)
        for cx, cy in [(x0 + w * 0.72, y0 + h * 0.62), (x0 + w * 0.8, y0 + h * 0.4)]:
            d.ellipse(R(cx - 4, cy - 4, cx + 4, cy + 4), fill=INK)          # rock chips
        # handheld light: body + beam
        lx, ly = x0 + 36, y1 - 44
        d.polygon(PT([(lx + 70, ly - 20), (x0 + w * 0.78, y0 + 30), (x1 - 30, y0 + h * 0.55)]), fill=(254, 249, 195))
        d.rounded_rectangle(R(lx, ly - 30, lx + 80, ly - 8), radius=8 * S, fill=INK)
        swirls(d, x0 + w * 0.5, y0 + 30, x1 - 40, y0 + h * 0.5, 4)
    elif i == 3:
        mid = x0 + w / 2
        d.rectangle(R(x0 + 20, y0 + 20, mid, y1 - 20), fill=PAINT_DULL)
        swirls(d, x0 + 20, y0 + 20, mid, y1 - 20, 5)
        d.rectangle(R(mid, y0 + 20, x1 - 20, y1 - 20), fill=PAINT)
        d.line(PT([(mid + 30, y1 - 50), (x1 - 60, y0 + 50)]), fill=GLOSS, width=6 * S)
        d.rectangle(R(mid - 9, y0 + 12, mid + 9, y1 - 12), fill=TAPE)
    elif i == 5:
        d.rounded_rectangle(R(x0 + w * 0.12, y0 + h * 0.16, x0 + w * 0.5, y1 - 22), radius=8 * S, fill=PAINT)   # box
        d.rectangle(R(x0 + w * 0.12, y0 + h * 0.36, x0 + w * 0.5, y0 + h * 0.46), fill=TAPE)
        d.rounded_rectangle(R(x0 + w * 0.56, y0 + h * 0.3, x0 + w * 0.9, y1 - 30), radius=10 * S, fill=BG, outline=LINE, width=3 * S)  # card
        for k in range(3):
            yy = y0 + h * (0.44 + k * 0.13)
            d.rounded_rectangle(R(x0 + w * 0.6, yy, x0 + w * 0.86 - k * 20, yy + 10), radius=5 * S, fill=LINE)
        cx, cy = x0 + w * 0.82, y0 + h * 0.38
        d.line(PT([(cx - 14, cy), (cx - 4, cy + 10), (cx + 14, cy - 10)]), fill=(5, 150, 105), width=5 * S)
    elif i == 6:
        d.rectangle(R(x0 + 20, y0 + 20, x1 - 20, y1 - 20), fill=PAINT)
        import random
        rnd = random.Random(3)
        for _ in range(26):
            cx, cy = rnd.uniform(x0 + 40, x1 - 40), rnd.uniform(y0 + 40, y1 - 40); r = rnd.uniform(7, 17)
            d.ellipse(R(cx - r, cy - r, cx + r, cy + r), fill=(147, 197, 253))
            d.ellipse(R(cx - r * 0.5, cy - r * 0.6, cx - r * 0.05, cy - r * 0.15), fill=BG)

LABELS = ["Before: mark the spot and the angle", "Defect close-up under an inspection light",
          "Split panel with a tape line", "After: same angle, same light",
          "Product box and warranty card", "Water beading on coated paint"]

def storyboard(out):
    W, H = 1080, 1590
    im = Image.new("RGB", (W * S, H * S), BG); d = ImageDraw.Draw(im)
    d.text((56 * S, 40 * S), "Six frames for every", font=font("b", 48), fill=INK)
    d.text((56 * S, 100 * S), "protection job", font=font("b", 48), fill=INK)
    d.text((56 * S, 172 * S), "Caption each: service, year, make, model, month", font=font("s", 34), fill=MUTED)
    top = 240
    d.rectangle(R(20, top, W - 20, H - 24), fill=FILM)
    for y in range(top + 24, H - 40, 56):                     # sprocket holes
        d.rounded_rectangle(R(34, y, 56, y + 30), radius=5 * S, fill=HOLE)
        d.rounded_rectangle(R(W - 56, y, W - 34, y + 30), radius=5 * S, fill=HOLE)
    cw, ch = 440, 416; gx = [82, 82 + cw + 36]; gy = [top + 26 + r * (ch + 20) for r in range(3)]
    f_lab, f_num = font("b", 36), font("b", 34)
    for n in range(6):
        cx, cy = gx[n % 2], gy[n // 2]
        d.rounded_rectangle(R(cx, cy, cx + cw, cy + ch), radius=14 * S, fill=BG)
        frame_art(d, n + 1, cx + 14, cy + 14, cx + cw - 14, cy + 250)
        d.ellipse(R(cx + 24, cy + 24, cx + 76, cy + 76), fill=INK)
        t = str(n + 1); d.text(((cx + 50) * S - tw(d, t, f_num) / 2, (cy + 30) * S), t, font=f_num, fill=BG)
        lines = wrap(d, LABELS[n], f_lab, (cw - 40) * S)
        for j, ln in enumerate(lines[:3]):
            d.text(((cx + 20) * S, (cy + 272 + j * 44) * S), ln, font=f_lab, fill=INK)
    save(im, out, W, H)

MONTHS = ["202510","202511","202512","202601","202602","202603","202604","202605","202606","202607","202608","202609"]
ABBR = ["Oct","Nov","Dec","Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep"]
def fmt(v): return f"{v:,}"
def ridgeline(out, raw_path):
    raw = {r["keyword"]: r for r in json.load(open(raw_path))["results"] if "monthly_searches" in r}
    rows = [("interior car detailing near me", BLUE, BLUE_D), ("mobile car detailing near me", BLUE, BLUE_D),
            ("ceramic coating near me", AMBER, AMBER_D), ("paint protection film near me", AMBER, AMBER_D),
            ("paint correction near me", AMBER, AMBER_D)]
    W, H = 1080, 1900
    im = Image.new("RGB", (W * S, H * S), BG); d = ImageDraw.Draw(im)
    d.text((56 * S, 40 * S), "Two demand curves", font=font("b", 52), fill=INK)
    d.text((56 * S, 110 * S), "US monthly searches, Oct 2025 to Sep 2026.", font=font("r", 36), fill=MUTED)
    d.text((56 * S, 158 * S), "Each ridge has its own scale.", font=font("r", 36), fill=MUTED)
    ly = 228
    for lab, col, x in [("Maintenance", BLUE, 56), ("Protection", AMBER, 420)]:
        d.rounded_rectangle(R(x, ly + 6, x + 40, ly + 42), radius=8 * S, fill=col)
        d.text(((x + 56) * S, ly * S), lab, font=font("s", 38), fill=INK)
    X0, X1 = 70, 1010; top = 320; band = 290; amp = 170
    f_t, f_v = font("b", 38), font("s", 36)
    used = {}
    for i, (kw, col, dcol) in enumerate(rows):
        ser = {m["period"]: m["search_volume"] for m in raw[kw]["monthly_searches"]}
        v = [ser[m] for m in MONTHS]; used[kw] = v
        mx, mn = max(v), min(v)
        base = top + i * band + 64 + amp
        d.text((X0 * S, (top + i * band) * S), kw, font=f_t, fill=INK)
        rng = f"{fmt(mn)} to {fmt(mx)}"
        d.text((X1 * S - tw(d, rng, f_v), (top + i * band + 2) * S), rng, font=f_v, fill=dcol)
        xs = [X0 + (X1 - X0) * j / 11 for j in range(12)]
        ys = [base - amp * val / mx for val in v]
        light = tuple(int(c + (255 - c) * 0.72) for c in col)
        d.polygon(PT([(X0, base)] + list(zip(xs, ys)) + [(X1, base)]), fill=light)
        d.line(PT(list(zip(xs, ys))), fill=col, width=5 * S, joint="curve")
        d.line(PT([(X0, base), (X1, base)]), fill=LINE, width=2 * S)
        for j, val in enumerate(v):
            if val == mx: d.ellipse(R(xs[j] - 9, ys[j] - 9, xs[j] + 9, ys[j] + 9), fill=dcol)
            if val == mn: d.ellipse(R(xs[j] - 9, ys[j] - 9, xs[j] + 9, ys[j] + 9), fill=BG, outline=dcol, width=4 * S)
    yb = top + 5 * band + 10
    f_m = font("s", 36)
    for j in (0, 3, 6, 9, 11):
        x = X0 + (X1 - X0) * j / 11; t = ABBR[j]
        xx = min(max(x * S - tw(d, t, f_m) / 2, X0 * S), X1 * S - tw(d, t, f_m))
        d.text((xx, yb * S), t, font=f_m, fill=MUTED)
    d.text((X0 * S, (yb + 60) * S), "Filled dot: peak. Open dot: low.", font=font("r", 36), fill=MUTED)
    save(im, out, W, H)
    return used

if __name__ == "__main__":
    storyboard(sys.argv[1])
    print(json.dumps(ridgeline(sys.argv[2], sys.argv[3])))
