# -*- coding: utf-8 -*-
"""ECM PACE (post 284765) social creatives, 2026-11-26.
IG: 3-slide carousel = photo cover with maroon label + 2 cream checklist cards (new layout).
FB: 4:5 porch photo with a maroon caption strip. JPEG q94 4:4:4, downscale only."""
import os, sys, json
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE); import build_chatgpt_slides as B
P = json.load(open(os.path.join(PROJ, 'clients/eldercarematters/output/social/pace-program-social-2026-11-26.json'), encoding='utf-8'))
IMG = os.path.join(PROJ, 'clients/eldercarematters/output/images-pace')
OUT = os.path.join(PROJ, 'clients/eldercarematters/output/social/slides/pace-program-2026-11-26'); os.makedirs(OUT, exist_ok=True)
MAROON = (110, 24, 32); DEEP = (58, 12, 18); CREAM = (252, 246, 236); GOLD = (196, 150, 72); INK = (52, 34, 30); WHITE = (255, 255, 255)
F = lambda n, s: ImageFont.truetype(os.path.join(HERE, 'fonts', n), s)
logo = Image.open(os.path.join(HERE, 'brand', 'ecm-logo.png')).convert('RGBA')


def logo_w(w):
    return logo.resize((w, round(logo.height * w / logo.width)), Image.LANCZOS)


def save(img, name):
    p = os.path.join(OUT, name); img.convert('RGB').save(p, quality=94, subsampling=0); print(p); return p


def cover():
    s = P['instagram_slides'][0]
    im = Image.open(os.path.join(IMG, 'ECM-PACE-IG.png')).convert('RGB'); side = min(im.size)
    im = im.crop(((im.width - side) // 2, (im.height - side) // 2, (im.width + side) // 2, (im.height + side) // 2)).resize((1080, 1080), Image.LANCZOS).convert('RGBA')
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for y in range(560, 1080):
        t = (y - 560) / 520; gd.line([(0, y), (1080, y)], fill=DEEP + (int(min(1, t * 1.25) * 235),))
    im.alpha_composite(g); d = ImageDraw.Draw(im)
    d.rounded_rectangle([56, 56, 392, 112], radius=28, fill=MAROON)
    d.text((224, 84), 'ASK ABOUT PACE', font=F('Poppins-SemiBold.ttf', 26), fill=WHITE, anchor='mm')
    d.text((1026, 86), '1 / 3', font=F('Poppins-Medium.ttf', 26), fill=(0, 0, 0), anchor='rm'); d.text((1024, 84), '1 / 3', font=F('Poppins-Medium.ttf', 26), fill=WHITE, anchor='rm')
    f1, l1 = B.fit(d, s['headline'], 'Poppins-ExtraBold.ttf', range(70, 46, -2), 960, 2)
    f2, l2 = B.fit(d, s['sub'], 'Poppins-Medium.ttf', range(36, 26, -1), 960, 2)
    y = 990 - 10 - len(l1) * int(f1.size * 1.15) - 20 - len(l2) * int(f2.size * 1.3)
    for l in l1: d.text((60, y), l, font=f1, fill=WHITE); y += int(f1.size * 1.15)
    d.rectangle([60, y + 14, 160, y + 18], fill=GOLD); y += 36
    for l in l2: d.text((60, y), l, font=f2, fill=(244, 230, 214)); y += int(f2.size * 1.3)
    return save(im, 'ig-01.jpg')


def card(i, s):
    im = Image.new('RGBA', (1080, 1080), CREAM + (255,)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1080, 14], fill=MAROON)
    d.text((1024, 70), '%d / 3' % i, font=F('Poppins-Medium.ttf', 26), fill=INK, anchor='rm')
    fb = F('Poppins-Medium.ttf', 46); ft, lt = B.fit(d, s['title'], 'Poppins-ExtraBold.ttf', range(80, 52, -2), 920, 2)
    rows = [B.wrap(d, b, fb, 800) for b in s['bullets']]
    total = 40 + len(lt) * int(ft.size * 1.15) + 60 + sum(max(64, len(r) * 58) + 50 for r in rows) - 50
    y = 140 + (780 - total) // 2
    d.text((80, y), 'PACE: THE FIRST CALL' if i == 2 else 'BEFORE YOU CALL', font=F('Poppins-SemiBold.ttf', 28), fill=GOLD); y += 46
    for l in lt: d.text((80, y), l, font=ft, fill=MAROON); y += int(ft.size * 1.15)
    y += 60
    for k, lines in enumerate(rows, 1):
        d.ellipse([80, y, 144, y + 64], fill=MAROON)
        d.text((112, y + 32), str(k), font=F('Poppins-ExtraBold.ttf', 32), fill=WHITE, anchor='mm')
        for j, l in enumerate(lines): d.text((176, y + 6 + j * 58), l, font=fb, fill=INK)
        y += max(64, len(lines) * 58) + 50
    d.line([(80, 930), (1000, 930)], fill=GOLD, width=2)
    d.text((80, 990), 'eldercarematters.com', font=F('Poppins-Medium.ttf', 28), fill=INK, anchor='lm')
    lg = logo_w(250); im.alpha_composite(lg, (1000 - lg.width, 990 - lg.height // 2))
    return save(im, 'ig-%02d.jpg' % i)


def facebook():
    im = Image.open(os.path.join(IMG, 'ECM-PACE-FB.png')).convert('RGB'); w, h = im.size
    tw = min(w, int(h * 4 / 5)); th = int(tw * 5 / 4)
    im = im.crop(((w - tw) // 2, (h - th) // 2, (w - tw) // 2 + tw, (h - th) // 2 + th)).resize((1080, 1350), Image.LANCZOS).convert('RGBA')
    d = ImageDraw.Draw(im)
    d.rectangle([0, 1170, 1080, 1350], fill=MAROON)
    d.rectangle([0, 1170, 1080, 1176], fill=GOLD)
    fs, ls = B.fit(d, P['facebook']['strip'], 'Poppins-SemiBold.ttf', range(46, 32, -2), 700, 2)
    y = 1260 - len(ls) * int(fs.size * 1.2) // 2
    for l in ls: d.text((56, y), l, font=fs, fill=WHITE); y += int(fs.size * 1.2)
    lg = logo_w(220)
    pill = Image.new('RGBA', (lg.width + 36, lg.height + 24), (0, 0, 0, 0)); ImageDraw.Draw(pill).rounded_rectangle([0, 0, pill.width - 1, pill.height - 1], radius=14, fill=CREAM + (255,))
    pill.alpha_composite(lg, (18, 12)); im.alpha_composite(pill, (1080 - 40 - pill.width, 1260 - pill.height // 2))
    return save(im, 'facebook.jpg')


if __name__ == '__main__':
    cover(); card(2, P['instagram_slides'][1]); card(3, P['instagram_slides'][2])
    if os.path.exists(os.path.join(IMG, 'ECM-PACE-FB.png')): facebook()
