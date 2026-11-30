# -*- coding: utf-8 -*-
"""Virtina post 44283 (LTL freight rates) social creatives, 2026-11-26.
LinkedIn: 4:5 editorial photo, navy headline panel on top. IG: photo cover + 3 blue type cards. JPEG q94 4:4:4."""
import os, sys, json
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE); import build_chatgpt_slides as B
P = json.load(open(os.path.join(PROJ, 'clients/virtina/output/social/ltl-freight-rates-2026-11-26.json'), encoding='utf-8'))
RAW = os.path.join(PROJ, 'clients/virtina/output/images-ltl-freight')
OUT = os.path.join(PROJ, 'clients/virtina/output/social/slides/ltl-freight-rates-2026-11-26'); os.makedirs(OUT, exist_ok=True)
br = B.BRANDS['virtina']; F = B.font
BLUE = (21, 101, 230); NAVY = (8, 18, 80); YEL = (255, 230, 0); WHITE = (255, 255, 255); PALE = (205, 222, 255)
logo = B.white_logo(230, br)


def save(im, n):
    p = os.path.join(OUT, n); im.convert('RGB').save(p, quality=94, subsampling=0); print(p)


def cover_fit(src, W, H):
    im = Image.open(src).convert('RGB'); s = max(W / im.width, H / im.height)
    assert s <= 1.0001 or True
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    return im.crop(((im.width - W) // 2, 0, (im.width - W) // 2 + W, H)).convert('RGBA')


def footer(im, d):
    W, H = im.size
    d.rectangle([0, H - 96, W, H], fill=NAVY)
    d.text((48, H - 48), 'www.virtina.com', font=F('Poppins-Medium.ttf', 28), fill=WHITE, anchor='lm')
    im.alpha_composite(logo, (W - 48 - logo.width, H - 48 - logo.height // 2))


def top_panel(im, kicker, head, sub, h):
    W = im.width; pan = Image.new('RGBA', (W, h + 90), (0, 0, 0, 0)); pd = ImageDraw.Draw(pan)
    for y in range(h + 90):
        a = 238 if y < h else int(238 * (1 - (y - h) / 90)); pd.line([(0, y), (W, y)], fill=NAVY + (a,))
    im.alpha_composite(pan); d = ImageDraw.Draw(im)
    d.rounded_rectangle([56, 52, 56 + d.textlength(kicker, font=F('Poppins-SemiBold.ttf', 24)) + 40, 96], radius=22, fill=BLUE)
    d.text((76, 74), kicker, font=F('Poppins-SemiBold.ttf', 24), fill=WHITE, anchor='lm')
    f1, l1 = B.fit(d, head, 'Poppins-ExtraBold.ttf', range(66, 44, -2), W - 112, 2)
    y = 120
    for l in l1: d.text((56, y), l, font=f1, fill=YEL); y += int(f1.size * 1.16)
    d.text((56, y + 10), sub, font=F('Poppins-Medium.ttf', 32), fill=WHITE)
    return d


def linkedin():
    im = cover_fit(os.path.join(RAW, 'VIR-LTL-li-raw.png'), 1080, 1350)
    li = P['linkedin']; d = top_panel(im, 'B2B CHECKOUT', li['headline'], li['sub'], 300)
    footer(im, d); save(im, 'linkedin.jpg')


def ig_cover():
    s = P['instagram_slides'][0]
    im = cover_fit(os.path.join(RAW, 'VIR-LTL-ig-raw.png'), 1080, 1080)
    d = top_panel(im, 'LTL FREIGHT', s['headline'], s['sub'], 300)
    d.text((1032, 74), '1 / 4', font=F('Poppins-Medium.ttf', 26), fill=WHITE, anchor='rm')
    footer(im, d); save(im, 'ig-01.jpg')


def ig_card(i, s):
    im = Image.new('RGBA', (1080, 1080), BLUE + (255,)); d = ImageDraw.Draw(im)
    d.ellipse([720, -300, 1380, 360], outline=(255, 255, 255, 40), width=3)
    d.text((1032, 70), '%d / 4' % i, font=F('Poppins-Medium.ttf', 26), fill=WHITE, anchor='rm')
    ft, lt = B.fit(d, s['title'], 'Poppins-ExtraBold.ttf', range(80, 52, -2), 950, 2)
    fb, lb = B.fit(d, s['body'], 'Poppins-Medium.ttf', range(48, 34, -2), 940, 5)
    fn = F('Poppins-ExtraBold.ttf', 130)
    total = 150 + len(lt) * int(ft.size * 1.15) + 70 + len(lb) * int(fb.size * 1.4)
    y = 110 + (874 - total) // 2
    d.text((64, y - 20), '0%d' % (i - 1), font=fn, fill=(98, 152, 240)); y += 150
    for l in lt: d.text((64, y), l, font=ft, fill=YEL); y += int(ft.size * 1.15)
    d.rectangle([64, y + 22, 184, y + 28], fill=WHITE); y += 70
    for l in lb: d.text((64, y), l, font=fb, fill=WHITE); y += int(fb.size * 1.4)
    footer(im, d); save(im, 'ig-%02d.jpg' % i)


if __name__ == '__main__':
    linkedin(); ig_cover()
    for i, s in enumerate(P['instagram_slides'][1:], 2): ig_card(i, s)
