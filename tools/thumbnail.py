"""Thumbnail maker (1920x1080 + _1280.png):
   python3 thumbnail.py <bg.png | "ai: <english scene prompt>" | "wiki: <search>"> out.png "LINE1" "LINE2" "TAG" [none|down|up]
   Layout: vivid image on the right, dark gradient on the left 60%, big yellow LINE1 (auto-fit, max 2 rows),
   white LINE2, red TAG pill. Keep LINE1 to 2–4 words, LINE2 to 2–4 words."""
import sys, os, math
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

FD = os.path.expanduser("~/.fonts"); RQ = ImageFont.Layout.RAQM
W, H = 1920, 1080
TEXT_W = 1080          # text column width (left side)

src = sys.argv[1]
if src.startswith(("ai:", "wiki:")):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import make_reel as R
    src = R.resolve_visual(src, set(), "/tmp/thumb_bg", 1365, 768, seed=11)

# vivid background (cover-crop, punchy colours)
im = Image.open(src).convert("RGB")
s = max(W / im.width, H / im.height)
im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.35)).enhance(1.15)

# dark gradient only behind the text column
grad = Image.new("L", (W, H)); gd = ImageDraw.Draw(grad)
for x in range(W):
    gd.line([(x, 0), (x, H)], fill=int(235 * max(0.0, min(1.0, 1.25 - x / (W * 0.62)))))
bg = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, grad)
d = ImageDraw.Draw(bg)

l1, l2, tag = sys.argv[3], sys.argv[4], sys.argv[5]
arrow = sys.argv[6] if len(sys.argv) > 6 else "none"
font = lambda n: ImageFont.truetype(f"{FD}/Mukta-ExtraBold.ttf", n, layout_engine=RQ)


def fit(text, start, minimum, max_rows):
    """largest font size where the text wraps into <= max_rows lines of TEXT_W"""
    for n in range(start, minimum - 1, -10):
        f = font(n); words = text.split(); rows = [""]
        for w in words:
            t = (rows[-1] + " " + w).strip()
            if d.textlength(t, font=f) <= TEXT_W: rows[-1] = t
            else: rows.append(w)
        if len(rows) <= max_rows and all(d.textlength(r, font=f) <= TEXT_W for r in rows):
            return f, rows, n
    return font(minimum), [text], minimum


f1, rows1, n1 = fit(l1, 260, 120, 2)
f2, rows2, n2 = fit(l2, 150, 80, 1)
ft = font(76)

block_h = 120 + 30 + len(rows1) * int(n1 * 1.05) + 20 + len(rows2) * int(n2 * 1.1)
y = max(70, (H - block_h) // 2)
x0 = 90
if tag:
    tw = d.textlength(tag, font=ft)
    d.rounded_rectangle([x0, y, x0 + tw + 70, y + 110], radius=26, fill=(225, 25, 25))
    d.text((x0 + 35, y + 55), tag, font=ft, fill="white", anchor="lm")
    y += 140
for r in rows1:
    d.text((x0 + 8, y + 8), r, font=f1, fill=(0, 0, 0), anchor="lt")
    d.text((x0, y), r, font=f1, fill=(255, 214, 0), anchor="lt", stroke_width=7, stroke_fill=(0, 0, 0))
    y += int(n1 * 1.05)
y += 20
for r in rows2:
    d.text((x0 + 6, y + 6), r, font=f2, fill=(0, 0, 0), anchor="lt")
    d.text((x0, y), r, font=f2, fill=(255, 255, 255), anchor="lt", stroke_width=6, stroke_fill=(0, 0, 0))
    y += int(n2 * 1.1)

if arrow in ("down", "up"):   # small arrow on the image side only, never over text
    col = (235, 40, 40) if arrow == "down" else (40, 200, 90)
    pts = [(1560, 300), (1650, 480), (1710, 430), (1800, 760)] if arrow == "down" else [(1560, 760), (1650, 580), (1710, 630), (1800, 300)]
    d.line(pts, fill=col, width=36, joint="curve")
    (px, py), (x, y2) = pts[-2], pts[-1]; a = math.atan2(y2 - py, x - px)
    d.polygon([(x + 60 * math.cos(a), y2 + 60 * math.sin(a)), (x + 66 * math.cos(a + 2.4), y2 + 66 * math.sin(a + 2.4)),
               (x + 66 * math.cos(a - 2.4), y2 + 66 * math.sin(a - 2.4))], fill=col)

d.rectangle([0, 0, W - 1, H - 1], outline=(255, 214, 0), width=12)   # thin yellow frame pops in the feed
bg.save(sys.argv[2]); bg.resize((1280, 720), Image.LANCZOS).save(sys.argv[2].replace(".png", "_1280.png"))
