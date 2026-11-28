"""Illustrations des pages de l'onglet Autres (images/autres/)."""
import os, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
W, H = 1200, 500
# --- Transmogrification : triptyque de tenues (captures officielles de la galerie)
def cover(p, w, h, fx=0.5, fy=0.4):
    im = Image.open(p).convert("RGB"); r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))
out = Image.new("RGB", (W, H), (20, 16, 12)); d = ImageDraw.Draw(out)
cols = [("images/galerie/17.jpg", .45, .3), ("images/galerie/19.jpg", .5, .25), ("images/galerie/16.jpg", .5, .2)]
cw = W // 3
for i, (p, fx, fy) in enumerate(cols):
    im = ImageEnhance.Color(cover(p, cw, H, fx, fy)).enhance(1.15)
    out.paste(im, (i * cw, 0))
for i in (1, 2):
    d.rectangle((i * cw - 3, 0, i * cw + 3, H), fill=(214, 170, 72))
d.rectangle((0, 0, W - 1, H - 1), outline=(214, 170, 72), width=4)
out.save("images/autres/transmogrification.jpg", quality=85, optimize=True)
# --- Foire de Sombrelune : illustration originale (tentes, lune, lanternes)
random.seed(7)
im = Image.new("RGB", (W, H))
px = im.load()
for y in range(H):
    t = y / H
    c = (int(28 + 40 * t), int(14 + 18 * t), int(58 + 30 * t))
    for x in range(W): px[x, y] = c
d = ImageDraw.Draw(im, "RGBA")
for _ in range(220):
    x, y = random.randrange(W), random.randrange(int(H * .62)); r = random.choice((1, 1, 1, 2))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 245, 220, random.randint(120, 255)))
# lune et halo
glow = Image.new("RGBA", (W, H)); g = ImageDraw.Draw(glow)
g.ellipse((860, 30, 1080, 250), fill=(200, 170, 255, 120)); glow = glow.filter(ImageFilter.GaussianBlur(40)); im.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(im, "RGBA")
d.ellipse((900, 70, 1040, 210), fill=(240, 232, 255)); d.ellipse((930, 60, 1070, 200), fill=(38, 20, 70))  # croissant
# collines
d.polygon([(0, 360), (200, 330), (420, 350), (650, 320), (900, 345), (1200, 325), (1200, 500), (0, 500)], fill=(24, 34, 30))
def tent(cx, base, w, h, c1, c2):
    n = 8
    for k in range(n):
        x0 = cx - w / 2 + k * w / n; x1 = x0 + w / n
        d.polygon([(cx, base - h), (x0, base - h * .35), (x1, base - h * .35)], fill=c1 if k % 2 == 0 else c2)
        d.rectangle((x0, base - h * .35, x1, base), fill=c1 if k % 2 == 0 else c2)
    d.rectangle((cx - w * .12, base - h * .28, cx + w * .12, base), fill=(20, 10, 30))
    d.line((cx, base - h, cx, base - h - 26), fill=(230, 190, 90), width=3)
    d.polygon([(cx, base - h - 26), (cx + 26, base - h - 19), (cx, base - h - 12)], fill=(214, 170, 72))
tent(260, 420, 260, 210, (122, 44, 150), (230, 190, 90))
tent(600, 440, 330, 260, (150, 30, 60), (238, 220, 180))
tent(930, 425, 250, 200, (40, 70, 150), (230, 190, 90))
# guirlande de fanions et lanternes
pts = [(60 + i * 60, 250 + 28 * math.sin(i / 3.2)) for i in range(19)]
d.line(pts, fill=(200, 180, 140), width=2)
for i, (x, y) in enumerate(pts[:-1]):
    col = [(230, 190, 90), (150, 30, 60), (122, 44, 150), (40, 120, 150)][i % 4]
    d.polygon([(x + 6, y + 2), (x + 30, y + 2), (x + 18, y + 26)], fill=col)
lg = Image.new("RGBA", (W, H)); l = ImageDraw.Draw(lg)
for x in (120, 440, 770, 1110):
    l.ellipse((x - 40, 380, x + 40, 460), fill=(255, 190, 90, 150))
lg = lg.filter(ImageFilter.GaussianBlur(18)); im.paste(lg, (0, 0), lg)
d = ImageDraw.Draw(im, "RGBA")
for x in (120, 440, 770, 1110):
    d.line((x, 470, x, 410), fill=(60, 40, 30), width=4); d.ellipse((x - 9, 398, x + 9, 418), fill=(255, 210, 120))
d.rectangle((0, 470, W, H), fill=(18, 24, 20))
d.rectangle((0, 0, W - 1, H - 1), outline=(214, 170, 72), width=4)
im.save("images/autres/sombrelune-dessin.jpg", quality=88, optimize=True)
print("ok")
