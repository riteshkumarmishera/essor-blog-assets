"""Images for Essor post p093 "vacation rental seo" (PIL only).

Builds:
  vacation-rental-seo-featured.webp      badge-cluster featured image, violet lane (~272 deg)
  vacation-rental-seo-traveler-searches.webp  stat-tile row, 5 traveler (customer) searches
  vacation-rental-seo-gbp-eligibility.webp    crop of a real screenshot of Google's
                                              Business Profile eligibility page (13763036)

Usage: python vacation_rental_seo_images.py <screenshot.png> <out_dir>
"""
import math
import random
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1536, 864
SS = 2  # supersample factor
FONT_DIR = "/usr/share/fonts/opentype/inter/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


# ---------------------------------------------------------------- featured
BG1 = (139, 50, 224)    # #8B32E0, hue ~272
BG2 = (92, 24, 168)     # deeper violet, same hue family
DARK = (62, 14, 120)    # icon primary
LIGHT = (201, 166, 245)  # icon secondary (lavender)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(w, h):
    im = Image.new("RGB", (w, h))
    px = im.load()
    for y in range(h):
        for x in range(0, w):
            t = (x / w * 0.6 + y / h * 0.4)
            px[x, y] = lerp(BG1, BG2, t)
    return im


def icon_cabin(d, box):
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    # body
    d.rectangle([P(20, 48), P(80, 92)], fill=LIGHT)
    # roof (pitched)
    d.polygon([P(6, 54), P(50, 12), P(94, 54)], fill=DARK)
    # chimney, drawn after the roof so it sits on the slope
    d.rectangle([P(66, 14), P(78, 42)], fill=DARK)
    # door
    d.rounded_rectangle([P(42, 64), P(58, 92)], radius=s * 0.03, fill=DARK)
    # small round window in gable
    cx, cy = P(50, 38)
    r = s * 0.06
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LIGHT)


def icon_key(d, box):
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    # Draw a key pointing right, then the canvas is rotated by the badge.
    # bow (ring)
    cx, cy = P(28, 38)
    R, r = s * 0.22, s * 0.09
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=DARK)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    # shaft
    d.rounded_rectangle([P(46, 32), P(97, 44)], radius=s * 0.02, fill=DARK)
    # teeth (different lengths so it never reads as a letter)
    d.rectangle([P(82, 42), P(90, 60)], fill=DARK)
    d.rectangle([P(68, 42), P(75, 54)], fill=DARK)
    # tag hanging from the bow on a cord
    d.line([P(24, 58), P(20, 66)], fill=LIGHT, width=int(s * 0.035))
    tag = [P(2, 64), P(34, 64), P(42, 79), P(34, 96), P(2, 96)]
    d.polygon(tag, fill=LIGHT)
    hx, hy = P(32, 80)
    hr = s * 0.035
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(255, 255, 255))


def icon_calendar(d, box):
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    d.rounded_rectangle([P(10, 18), P(90, 92)], radius=s * 0.08, fill=LIGHT)
    d.rounded_rectangle([P(10, 18), P(90, 38)], radius=s * 0.08, fill=DARK)
    d.rectangle([P(10, 30), P(90, 38)], fill=DARK)
    # binder rings
    for u in (30, 70):
        d.rounded_rectangle([P(u - 4, 8), P(u + 4, 28)], radius=s * 0.03, fill=DARK)
    # big check mark
    d.line([P(28, 64), P(44, 79), P(73, 49)], fill=DARK, width=int(s * 0.09), joint="curve")
    for (u, v) in ((28, 64), (44, 79), (73, 49)):
        cx, cy = P(u, v)
        r = s * 0.045
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=DARK)


def badge(icon_fn, size):
    pad = int(size * 0.35)
    full = size + 2 * pad
    layer = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    # shadow
    sh = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    off = int(size * 0.06)
    sd.rounded_rectangle([pad + off * 0.3, pad + off, pad + size + off * 0.3, pad + size + off],
                         radius=int(size * 0.22), fill=(30, 0, 60, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(size * 0.06))
    layer.alpha_composite(sh)
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([pad, pad, pad + size, pad + size], radius=int(size * 0.22), fill=(255, 255, 255, 255))
    isz = size * 0.65
    icon_fn(d, (pad + (size - isz) / 2, pad + (size - isz) / 2, isz))
    return layer


def featured(out):
    w, h = W * SS, H * SS
    im = gradient(w, h).convert("RGBA")
    blobs = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blobs)
    bd.ellipse([-260 * SS, -300 * SS, 420 * SS, 360 * SS], fill=(255, 255, 255, 34))
    bd.ellipse([1060 * SS, 470 * SS, 1760 * SS, 1160 * SS], fill=(255, 255, 255, 26))
    im.alpha_composite(blobs)

    random.seed(93)
    dots = ImageDraw.Draw(im)
    placed = 0
    while placed < 26:
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 170 < x < 1370 and 100 < y < 760:
            continue
        r = random.choice([3, 4, 5, 6])
        c = random.choice([(255, 255, 255, 230), (220, 196, 250, 230), (255, 214, 102, 230)])
        dots.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=c)
        placed += 1

    size = 345 * SS
    specs = [  # icon, centre x, centre y, rotation (deg)
        (icon_cabin, 420, 480, 8),
        (icon_key, 768, 330, -5),
        (icon_calendar, 1116, 495, -9),
    ]
    order = [1, 0, 2]  # middle badge underneath the outer two for overlap
    for i in order:
        fn, cx, cy, rot = specs[i]
        b = badge(fn, size).rotate(rot, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(b, (int(cx * SS - b.width / 2), int(cy * SS - b.height / 2)))
    im = im.convert("RGB").resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)
    return out


# ---------------------------------------------------------------- stat tiles
TILES = [  # (term, monthly US searches, peak note or None)
    ("pet friendly vacation rentals", "9,900", None),
    ("vacation rentals by owner", "2,900", "Peaked at 6,600 in June 2026"),
    ("cabin rentals with hot tubs", "2,900", "Peaked at 9,900 in January 2025"),
    ("vacation rentals with private pool", "1,600", "Peaked at 5,400 in July 2026"),
    ("large group vacation rentals", "720", None),
]
INK = (34, 20, 54)
SUB = (104, 92, 122)
ACCENT = (124, 40, 210)
TILE_BG = (246, 241, 253)


def wrap(text, f, maxw, d):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    lines.append(cur)
    return lines


def stat_tiles(out):
    s = SS
    im = Image.new("RGB", (W * s, H * s), (255, 255, 255))
    d = ImageDraw.Draw(im)
    f_title = font("Inter-Bold.otf", 46 * s)
    f_sub = font("Inter-Medium.otf", 24 * s)
    f_num = font("Inter-ExtraBold.otf", 66 * s)
    f_unit = font("Inter-Medium.otf", 19 * s)
    f_term = font("Inter-SemiBold.otf", 23 * s)
    f_peak = font("Inter-SemiBold.otf", 18 * s)
    f_src = font("Inter-Medium.otf", 18 * s)

    d.text((72 * s, 70 * s), "What travelers search for each month", font=f_title, fill=INK)
    d.text((72 * s, 134 * s), "US Google searches for five vacation rental features guests filter by",
           font=f_sub, fill=SUB)

    n, gap, left = 5, 22, 72
    tw = (W - 2 * left - gap * (n - 1)) / n
    top, th = 220, 520
    for i, (term, vol, peak) in enumerate(TILES):
        x0 = left + i * (tw + gap)
        d.rounded_rectangle([x0 * s, top * s, (x0 + tw) * s, (top + th) * s], radius=26 * s, fill=TILE_BG)
        d.rounded_rectangle([x0 * s, top * s, (x0 + tw) * s, (top + 10) * s], radius=5 * s, fill=ACCENT)
        d.text(((x0 + 26) * s, (top + 54) * s), vol, font=f_num, fill=ACCENT)
        d.text(((x0 + 28) * s, (top + 140) * s), "searches a month", font=f_unit, fill=SUB)
        d.line([((x0 + 26) * s, (top + 190) * s), ((x0 + tw - 26) * s, (top + 190) * s)],
               fill=(222, 210, 240), width=2 * s)
        y = top + 214
        for line in wrap(term, f_term, (tw - 52) * s, d):
            d.text(((x0 + 26) * s, y * s), line, font=f_term, fill=INK)
            y += 33
        if peak:
            py = top + th - 112
            d.rounded_rectangle([(x0 + 18) * s, py * s, (x0 + tw - 18) * s, (py + 86) * s],
                                radius=16 * s, fill=(255, 255, 255))
            yy = py + 14
            for line in wrap(peak, f_peak, (tw - 64) * s, d):
                d.text(((x0 + 32) * s, yy * s), line, font=f_peak, fill=ACCENT)
                yy += 26
    d.text((72 * s, 780 * s), "Source: Ubersuggest, US monthly search volume and monthly history, December 2026.",
           font=f_src, fill=SUB)
    im = im.resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)
    return out


# ---------------------------------------------------------------- screenshot crop
def screenshot_crop(src, out):
    """Crop the real screenshot to the 'Ineligible businesses' passage and add a
    thin highlight box around the vacation-homes bullet. No text is altered."""
    im = Image.open(src).convert("RGB")
    crop = im.crop((150, 120, 930, 480))  # heading + full ineligible list
    crop = crop.resize((crop.width * 2, crop.height * 2), Image.LANCZOS)
    d = ImageDraw.Draw(crop)
    # bullet 1 sits at y 210-256 in the source -> (210-120)*2 .. (256-120)*2
    d.rounded_rectangle([(186 - 150) * 2, (206 - 120) * 2, (902 - 150) * 2, (260 - 120) * 2],
                        radius=12, outline=(124, 40, 210), width=5)
    frame = Image.new("RGB", (crop.width + 48, crop.height + 48), (243, 238, 251))
    frame.paste(crop, (24, 24))
    frame.save(out, "WEBP", quality=92, method=6)
    return out


if __name__ == "__main__":
    shot, out_dir = sys.argv[1], sys.argv[2].rstrip("/")
    print(featured(f"{out_dir}/vacation-rental-seo-featured.webp"))
    print(stat_tiles(f"{out_dir}/vacation-rental-seo-traveler-searches.webp"))
    print(screenshot_crop(shot, f"{out_dir}/vacation-rental-seo-gbp-eligibility.webp"))
