"""p091 'seo for hotels' proof visual, rebuilt per MASTER R12 as a vertical stack (1080x1350).
Same verified content as the old question-flow image (media 1844). PIL only.
Output: ./out_hotel/seo-for-hotels-question-stack.webp"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_hotel")
os.makedirs(OUT, exist_ok=True)
W, H, SS = 1080, 1350, 2
F = "/usr/share/fonts/opentype/inter/"
DARK, MID, BG, LINE, INK = (11, 62, 76), (31, 143, 152), (243, 248, 248), (207, 227, 228), (29, 43, 48)


def font(name, px):
    return ImageFont.truetype(F + name, px * SS)


def wrap(d, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


ROWS = [
    ("GUEST ASKS GOOGLE", "\u201cCan I bring my dog?\u201d", "dark", None),
    ("GOOGLE LISTING", "Pets amenity set in the profile\u2019s hotel details", "white", "1"),
    ("YOUR SITE", "Pet policy page, plus petsAllowed in Hotel schema", "white", "2"),
    ("BOOKING ENGINE", "On another domain, GA4 cross-domain keeps the _gl link", "white", "3"),
    ("RESULT", "Booking credited to the right source in GA4", "teal", None),
]


def build():
    img = Image.new("RGB", (W * SS, H * SS), BG)
    d = ImageDraw.Draw(img)
    s = lambda v: int(v * SS)
    ft, fh, fb, fn, fside = (font("Inter-ExtraBold.otf", 47), font("Inter-Bold.otf", 44),
                             font("Inter-SemiBold.otf", 48), font("Inter-ExtraBold.otf", 36),
                             font("Inter-Bold.otf", 44))
    # title
    d.text((s(40), s(34)), "One guest question,", font=ft, fill=DARK)
    d.text((s(40 + d.textlength("One guest question, ", font=ft) / SS), s(34)), "three answers", font=ft, fill=MID)
    x0, x1 = 40, 950          # row box; right strip holds the "three places" bracket
    y = 118
    gap = 30
    tops = []
    for head, body, kind, num in ROWS:
        tx = x0 + 40
        lines = wrap(d, body, fb, s(x1 - tx - 30))
        bh = 28 + 56 + len(lines) * 60 + 24
        fill = {"dark": DARK, "teal": MID, "white": (255, 255, 255)}[kind]
        d.rounded_rectangle([s(x0), s(y), s(x1), s(y + bh)], radius=s(28), fill=fill,
                            outline=DARK if kind == "white" else fill, width=s(4))
        hc = (255, 255, 255) if kind != "white" else MID
        bc = (255, 255, 255) if kind != "white" else INK
        if num:
            r = 26
            cx, cy = tx + r, y + 28 + 26
            d.ellipse([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], fill=DARK)
            d.text((s(cx), s(cy)), num, font=fn, fill=(255, 255, 255), anchor="mm")
            hx = tx + 2 * r + 16
        else:
            hx = tx
        d.text((s(hx), s(y + 28 + 26)), head, font=fh, fill=hc, anchor="lm")
        for i, ln in enumerate(lines):
            d.text((s(tx), s(y + 28 + 56 + 6 + i * 60)), ln, font=fb, fill=bc)
        tops.append((y, y + bh))
        y += bh
        if len(tops) < len(ROWS):  # downward connector
            cx = (x0 + x1) / 2
            d.line([s(cx), s(y + 4), s(cx), s(y + gap - 12)], fill=MID, width=s(6))
            d.polygon([(s(cx - 14), s(y + gap - 16)), (s(cx + 14), s(y + gap - 16)), (s(cx), s(y + gap - 2))], fill=MID)
            y += gap
    # bracket grouping rows 2-4 as the three places
    ytop, ybot = tops[1][0] + 10, tops[3][1] - 10
    bx = x1 + 18
    d.line([s(bx), s(ytop), s(bx + 22), s(ytop)], fill=DARK, width=s(5))
    d.line([s(bx + 22), s(ytop), s(bx + 22), s(ybot)], fill=DARK, width=s(5))
    d.line([s(bx), s(ybot), s(bx + 22), s(ybot)], fill=DARK, width=s(5))
    lab = Image.new("RGBA", (s(ybot - ytop), s(56)), (0, 0, 0, 0))
    ImageDraw.Draw(lab).text((lab.width / 2, lab.height / 2), "THREE PLACES", font=fside, fill=DARK, anchor="mm")
    lab = lab.rotate(270, expand=True)
    img.paste(lab, (s(bx + 34), s(ytop)), lab)
    print("content bottom y =", y)
    img = img.resize((W, H), Image.LANCZOS)
    p = os.path.join(OUT, "seo-for-hotels-question-stack.webp")
    img.save(p, "WEBP", quality=90, method=6)
    img.save(p.replace(".webp", ".png"))
    return p


if __name__ == "__main__":
    print(build())
