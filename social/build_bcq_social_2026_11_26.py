# -*- coding: utf-8 -*-
"""ChatSKU post 4493 (buyer chat questions) per-channel creatives, built 2026-11-26.
IG = 4-slide quote-card carousel (2 photo cards + 2 navy type cards), LinkedIn = 4:5 editorial photo
with headline panel, Facebook = 1:1 photo with A/B/C poll panel. Export JPEG q94 4:4:4."""
import os, sys, json
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE); import build_chatgpt_slides as B

PACK = os.path.join(PROJ, 'clients/chatsku/output/social/buyer-chat-questions-catalog-gaps-2026-11-24.json')
P = json.load(open(PACK, encoding='utf-8'))
BASE = os.path.join(PROJ, 'clients/chatsku/output/social/slides/buyer-chat-questions-2026-11-24')
RAW = os.path.join(BASE, 'raw'); OUT = os.path.join(BASE, 'final'); os.makedirs(OUT, exist_ok=True)
brand = B.BRANDS['chatsku']
NAVY = (11, 32, 70); DEEP = (6, 17, 39); YEL = (245, 193, 46); TEAL = (78, 221, 204); WHITE = (255, 255, 255); SUB = (169, 189, 217)
F = B.font
logo = B.white_logo(220, brand)


def square(src, side=1080):
    im = Image.open(src).convert('RGB'); s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    return im.resize((side, side), Image.LANCZOS).convert('RGBA')


def vgrad(w, h, top, a_max, col=DEEP):
    g = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for y in range(top, h):
        t = (y - top) / max(1, h - top); d.line([(0, y), (w, y)], fill=col + (int(min(1, t * 1.3) ** 1.1 * a_max),))
    return g


def footer(img, d, y0):
    W = img.width
    d.text((48, y0), 'chatsku.com', font=F('Poppins-Medium.ttf', 26), fill=SUB, anchor='lm')
    img.alpha_composite(logo, (W - 48 - logo.width, y0 - logo.height // 2))


def quote_block(d, s, mx, y_bottom, maxw, big=False):
    fk = F('Poppins-SemiBold.ttf', 26)
    fq, lq = B.fit(d, s['quote'], 'Poppins-ExtraBold.ttf', range(84 if big else 64, 42, -2), maxw, 3)
    ff, lf = B.fit(d, s['fix'], 'Poppins-Medium.ttf', range(34, 26, -1), maxw, 3)
    hq = int(fq.size * 1.18); hf = int(ff.size * 1.3)
    total = 40 + 46 + len(lq) * hq + 26 + len(lf) * hf
    y = y_bottom - total
    d.text((mx, y), s['kicker'].upper(), font=fk, fill=TEAL); y += 40
    d.rounded_rectangle([mx, y + 8, mx + 90, y + 18], radius=5, fill=YEL); y += 46
    for l in lq: d.text((mx + 2, y + 2), l, font=fq, fill=(2, 8, 30)); d.text((mx, y), l, font=fq, fill=WHITE); y += hq
    y += 26
    d.rectangle([mx, y + 6, mx + 6, y + len(lf) * hf - 10], fill=YEL)
    for l in lf: d.text((mx + 24, y), l, font=ff, fill=WHITE); y += hf


def ig_slides():
    sl = P['instagram_slides']; paths = []
    for i, s in enumerate(sl, 1):
        if i <= 2:
            img = square(os.path.join(RAW, 'bcq-ig%d.png' % i))
            img.alpha_composite(vgrad(1080, 1080, 380, 238))
        else:  # navy type card
            img = Image.new('RGBA', (1080, 1080), NAVY + (255,)); g = ImageDraw.Draw(img)
            for y in range(1080):
                t = y / 1080; c = tuple(int(NAVY[k] * (1 - t) + DEEP[k] * t) for k in range(3)); g.line([(0, y), (1080, y)], fill=c + (255,))
            g.ellipse([620, -260, 1340, 460], outline=TEAL + (60,), width=3)
            g.ellipse([700, -180, 1260, 380], outline=YEL + (45,), width=2)
        d = ImageDraw.Draw(img)
        d.text((1080 - 40, 40), '%d / %d' % (i, len(sl)), font=F('Poppins-Medium.ttf', 26), fill=WHITE, anchor='ra')
        quote_block(d, s, 64, 960 if i <= 2 else 820, 1080 - 128, big=i > 2)
        footer(img, d, 1030)
        p = os.path.join(OUT, 'ig-%02d.jpg' % i); img.convert('RGB').save(p, quality=94, subsampling=0); paths.append(p)
    return paths


def linkedin():
    im = Image.open(os.path.join(RAW, 'bcq-li.png')).convert('RGB')
    W, H = 1080, 1350; s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H)).convert('RGBA')
    panel = Image.new('RGBA', (W, 420), (0, 0, 0, 0)); pd = ImageDraw.Draw(panel)
    for y in range(420):
        a = 245 if y < 300 else int(245 * (1 - (y - 300) / 120)); pd.line([(0, y), (W, y)], fill=DEEP + (a,))
    im.alpha_composite(panel)
    d = ImageDraw.Draw(im)
    d.text((64, 56), 'THE WEEKLY CATALOG ROUTINE', font=F('Poppins-SemiBold.ttf', 26), fill=TEAL)
    f1, l1 = B.fit(d, 'Your buyers are already writing your catalog backlog.', 'Poppins-ExtraBold.ttf', range(62, 44, -2), W - 128, 3)
    y = 104
    for k, l in enumerate(l1):
        d.text((64, y), l, font=f1, fill=YEL if k == len(l1) - 1 else WHITE); y += int(f1.size * 1.18)
    d.text((64, y + 14), 'Tag it. Route it. Count the re-asks.', font=F('Poppins-Medium.ttf', 32), fill=SUB)
    im.alpha_composite(vgrad(W, H, 1180, 230))
    footer(im, d, 1296)
    p = os.path.join(OUT, 'linkedin.jpg'); im.convert('RGB').save(p, quality=94, subsampling=0); return p


def facebook():
    img = square(os.path.join(RAW, 'bcq-fb.png'))
    img.alpha_composite(vgrad(1080, 1080, 520, 248))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([48, 40, 300, 92], radius=26, fill=YEL)
    d.text((174, 66), 'QUICK POLL', font=F('Poppins-ExtraBold.ttf', 28), fill=DEEP, anchor='mm')
    fq = F('Poppins-ExtraBold.ttf', 44)
    y = 650
    d.text((58, y), 'Which question do your', font=fq, fill=WHITE); y += 54
    d.text((58, y), 'buyers ask most?', font=fq, fill=YEL); y += 70
    opts = [('A', 'Price per piece or per box?'), ('B', 'Equivalent for this part number?'), ('C', 'Will this fit my equipment?')]
    fo = F('Poppins-Medium.ttf', 31)
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    ys = []
    for letter, t in opts:
        od.rounded_rectangle([56, y, 1024, y + 62], radius=31, fill=(6, 17, 39, 170), outline=TEAL + (255,), width=2); ys.append(y); y += 76
    img.alpha_composite(ov); d = ImageDraw.Draw(img)
    for (letter, t), yy in zip(opts, ys):
        d.ellipse([64, yy + 7, 112, yy + 55], fill=TEAL)
        d.text((88, yy + 31), letter, font=F('Poppins-ExtraBold.ttf', 28), fill=DEEP, anchor='mm')
        d.text((132, yy + 31), t, font=fo, fill=WHITE, anchor='lm')
    footer(img, d, 1040)
    p = os.path.join(OUT, 'facebook.jpg'); img.convert('RGB').save(p, quality=94, subsampling=0); return p


if __name__ == '__main__':
    for p in ig_slides() + [linkedin(), facebook()]: print(p)
