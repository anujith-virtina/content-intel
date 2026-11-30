# -*- coding: utf-8 -*-
"""Build ElderCareMatters carousel slides: warm photo, soft maroon gradient, cream headline and body,
footer strip with site name and the ECM logo, page counter.
usage: python social/build_ecm_slides.py <slug-date> <scene1> <scene2> ...  with slides defined in SLIDES below (per pack)"""
import os, sys, json
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
FONTS = os.path.join(HERE, 'fonts'); W = 1080
CREAM = (255, 248, 238); MAROON = (82, 20, 24); MAROON_DK = (54, 12, 16)
def font(n, s): return ImageFont.truetype(os.path.join(FONTS, n), s)
def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def fit(d, text, name, sizes, maxw, maxlines):
    for s in sizes:
        f = font(name, s); l = wrap(d, text, f, maxw)
        if len(l) <= maxlines: return f, l
    raise SystemExit('text does not fit: %r' % text)

pack = json.load(open(sys.argv[1], encoding='utf-8'))
slug = pack['slug'] + '-' + pack['date']
scenes = sys.argv[2:]
slides = pack['slides']; assert len(scenes) == len(slides)
out = os.path.join(PROJ, 'clients', 'eldercarematters', 'output', 'social', 'slides', slug); os.makedirs(out, exist_ok=True)
logo = Image.open(os.path.join(HERE, 'brand', 'ecm-logo.png')).convert('RGBA')
FOOT = 104
imgs = []
for n, (sc, s) in enumerate(zip(scenes, slides), 1):
    im = Image.open(sc).convert('RGB').resize((W, W), Image.LANCZOS)
    # bottom gradient from 52% down
    grad = Image.new('RGBA', (W, W), (0, 0, 0, 0)); gd = ImageDraw.Draw(grad); y0 = int(W * 0.52)
    for y in range(y0, W):
        a = min(1.0, (y - y0) / (W - y0)) ** 1.15
        gd.line([(0, y), (W, y)], fill=(MAROON_DK[0], MAROON_DK[1], MAROON_DK[2], int(238 * a)))
    im = Image.alpha_composite(im.convert('RGBA'), grad).convert('RGB')
    d = ImageDraw.Draw(im)
    margin = 64; maxw = W - 2 * margin
    hf, hl = fit(d, s['headline'], 'Poppins-ExtraBold.ttf', [60, 54, 48, 44], maxw, 2)
    bf, bl = fit(d, s['body'], 'Poppins-Medium.ttf', [32, 30, 28, 26], maxw, 3)
    hh = len(hl) * (hf.size + 10); bh = len(bl) * (bf.size + 8)
    y = W - FOOT - 28 - bh - 14 - hh
    for ln in hl: d.text((margin, y), ln, font=hf, fill=CREAM); y += hf.size + 10
    y += 14
    for ln in bl: d.text((margin, y), ln, font=bf, fill=(236, 222, 208)); y += bf.size + 8
    # footer strip
    d.rectangle([0, W - FOOT, W, W], fill=MAROON_DK)
    d.text((margin, W - FOOT + 34), 'www.eldercarematters.com', font=font('Poppins-Medium.ttf', 28), fill=CREAM)
    lh = 62; lw = round(logo.width * lh / logo.height); lg = logo.resize((lw, lh), Image.LANCZOS)
    pad_x, pad_y = 22, 10; px1 = W - margin; px0 = px1 - lw - 2 * pad_x; py0 = W - FOOT + (FOOT - lh - 2 * pad_y) // 2; py1 = py0 + lh + 2 * pad_y
    d.rounded_rectangle((px0, py0, px1, py1), radius=(py1 - py0) // 2, fill=CREAM)
    im.paste(lg, (px0 + pad_x, py0 + pad_y), lg)
    if len(slides) > 1:
        cf = font('Poppins-Medium.ttf', 26); ct = '%d / %d' % (n, len(slides)); tw = d.textlength(ct, font=cf)
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rounded_rectangle((W - margin - tw - 28, 26, W - margin + 14, 74), radius=24, fill=(54, 12, 16, 170))
        im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'); d = ImageDraw.Draw(im)
        d.text((W - margin - tw - 7, 36), ct, font=cf, fill=CREAM)
    fn = os.path.join(out, 'slide-%02d.jpg' % n); im.save(fn, quality=94, subsampling=0); imgs.append(im); print(fn)
sheet = Image.new('RGB', (W * 2 // 2, W * 2 // 2), 'white'); sm = [i.resize((540, 540), Image.LANCZOS) for i in imgs]
for k, i in enumerate(sm): sheet.paste(i, ((k % 2) * 540, (k // 2) * 540))
sheet.save(os.path.join(out, 'contact-sheet.jpg'), quality=90)
