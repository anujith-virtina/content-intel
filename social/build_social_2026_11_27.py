# -*- coding: utf-8 -*-
"""Social creatives for the 2026-11-27 batch (conversational blogs).
Virtina 44291: LinkedIn 4-slide document carousel (photo cover + white number cards) + IG single poster.
ChatSKU 4515: LinkedIn 4-slide document carousel (photo cover + KEEP/MOVE/FIX navy cards), IG single
poster with stat line, FB text-free 4:5 photo.
ECM 284775: IG single full-bleed poster with headline + small logo, FB 4:5 photo with cream "First 30 days" panel.
All JPEG q94 4:4:4, downscale only (raw 1254 / 1122x1402 -> 1080)."""
import os, sys, json
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE); import build_chatgpt_slides as B
F = B.font
RAW = os.path.join(PROJ, 'clients/_social-2026-11-27/raw')
WHITE = (255, 255, 255)


def pack(p):
    return json.load(open(os.path.join(PROJ, p), encoding='utf-8'))


def out_dir(client, name):
    d = os.path.join(PROJ, 'clients', client, 'output/social/slides', name); os.makedirs(d, exist_ok=True); return d


def save(im, d, n):
    p = os.path.join(d, n); im.convert('RGB').save(p, quality=94, subsampling=0); print(p); return p


def fill(src, W, H, anchor_y=0.5):
    im = Image.open(os.path.join(RAW, src)).convert('RGB'); s = max(W / im.width, H / im.height)
    assert s <= 1.0, 'would upscale %s' % src
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - W) // 2; y = int((im.height - H) * anchor_y)
    return im.crop((x, y, x + W, y + H)).convert('RGBA')


def grad(W, H, top, bottom, col, a_max, up=False):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for y in range(top, bottom):
        t = (y - top) / max(1, bottom - top)
        if up: t = 1 - t
        d.line([(0, y), (W, y)], fill=col + (int(min(1, t * 1.25) ** 1.15 * a_max),))
    return g


def pdf(paths, d, name):
    ims = [Image.open(p).convert('RGB') for p in paths]
    p = os.path.join(d, name); ims[0].save(p, save_all=True, append_images=ims[1:], resolution=100); print(p)


# ---------------------------------------------------------------- Virtina
def virtina():
    P = pack('clients/virtina/output/social/tax-exempt-buyers-2026-11-27.json')
    D = out_dir('virtina', 'tax-exempt-buyers-2026-11-27')
    br = B.BRANDS['virtina']; NAVY = (8, 18, 80); BLUE = (21, 101, 230); YEL = (255, 230, 0); INK = (14, 24, 60)
    logo_w = B.white_logo(230, br)
    logo_c = Image.open(os.path.join(HERE, 'brand', 'virtina-logo.webp')).convert('RGBA')
    logo_c = logo_c.crop(logo_c.getbbox()); logo_c = logo_c.resize((230, round(logo_c.height * 230 / logo_c.width)), Image.LANCZOS)

    def navy_footer(im, d):
        W, H = im.size; d.rectangle([0, H - 96, W, H], fill=NAVY)
        d.text((48, H - 48), 'www.virtina.com', font=F('Poppins-Medium.ttf', 28), fill=WHITE, anchor='lm')
        im.alpha_composite(logo_w, (W - 48 - logo_w.width, H - 48 - logo_w.height // 2))

    def bottom_text(im, head, sub, n=None):
        W, H = im.size; im.alpha_composite(grad(W, H, 420, H - 96, NAVY, 240)); d = ImageDraw.Draw(im)
        f1, l1 = B.fit(d, head, 'Poppins-ExtraBold.ttf', range(76, 48, -2), W - 120, 2)
        f2, l2 = B.fit(d, sub, 'Poppins-Medium.ttf', range(36, 28, -1), W - 120, 2)
        h1, h2 = int(f1.size * 1.15), int(f2.size * 1.3)
        y = H - 96 - 50 - len(l1) * h1 - 18 - len(l2) * h2
        for l in l1: d.text((62, y + 3), l, font=f1, fill=(3, 8, 40)); d.text((60, y), l, font=f1, fill=YEL); y += h1
        y += 18
        for l in l2: d.text((60, y), l, font=f2, fill=WHITE); y += h2
        if n: d.text((1032, 52), n, font=F('Poppins-SemiBold.ttf', 26), fill=WHITE, anchor='rm', stroke_width=2, stroke_fill=(3, 8, 40))
        navy_footer(im, d)

    # LinkedIn document carousel
    s = P['linkedin_slides']; paths = []
    im = fill('SOC27-V-linkedin_cover.png', 1080, 1080, 0.35); bottom_text(im, s[0]['headline'], s[0]['sub'], '1 / 4')
    paths.append(save(im, D, 'li-01.jpg'))
    for i, c in enumerate(s[1:], 2):
        im = Image.new('RGBA', (1080, 1080), (246, 249, 255, 255)); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 18, 1080], fill=BLUE)
        d.text((1032, 52), '%d / 4' % i, font=F('Poppins-SemiBold.ttf', 26), fill=BLUE, anchor='rm')
        d.text((64, 46), 'TAX-EXEMPT CHECKOUT TEST', font=F('Poppins-SemiBold.ttf', 24), fill=BLUE)
        ft, lt = B.fit(d, c['title'], 'Poppins-ExtraBold.ttf', range(78, 50, -2), 930, 2)
        fb, lb = B.fit(d, c['body'], 'Poppins-Medium.ttf', range(44, 32, -2), 920, 5)
        tot = 170 + len(lt) * int(ft.size * 1.15) + 72 + len(lb) * int(fb.size * 1.42)
        y = 100 + (884 - tot) // 2
        d.rounded_rectangle([64, y, 184, y + 120], radius=24, fill=BLUE)
        d.text((124, y + 60), '0%d' % (i - 1), font=F('Poppins-ExtraBold.ttf', 60), fill=WHITE, anchor='mm'); y += 170
        for l in lt: d.text((64, y), l, font=ft, fill=INK); y += int(ft.size * 1.15)
        d.rectangle([64, y + 22, 184, y + 30], fill=YEL); y += 72
        for l in lb: d.text((64, y), l, font=fb, fill=(52, 62, 96)); y += int(fb.size * 1.42)
        navy_footer(im, d); paths.append(save(im, D, 'li-%02d.jpg' % i))
    pdf(paths, D, 'tax-exempt-buyers-linkedin.pdf')
    # Instagram single poster
    ig = P['instagram']; im = fill('SOC27-V-instagram_poster.png', 1080, 1080, 0.3); bottom_text(im, ig['headline'], ig['sub'])
    save(im, D, 'ig-poster.jpg')


# ---------------------------------------------------------------- ChatSKU
def chatsku():
    P = pack('clients/chatsku/output/social/why-b2b-customers-still-call-2026-11-27.json')
    D = out_dir('chatsku', 'why-b2b-customers-still-call-2026-11-27')
    br = B.BRANDS['chatsku']; NAVY = (11, 32, 70); DEEP = (6, 17, 39); YEL = (245, 193, 46); TEAL = (78, 221, 204); SUB = (169, 189, 217)
    logo = B.white_logo(220, br)

    def footer(im, d, y0):
        d.text((48, y0), 'chatsku.com', font=F('Poppins-Medium.ttf', 26), fill=SUB, anchor='lm')
        im.alpha_composite(logo, (im.width - 48 - logo.width, y0 - logo.height // 2))

    s = P['linkedin_slides']; paths = []
    im = fill('SOC27-C-linkedin_cover.png', 1080, 1080, 0.3); im.alpha_composite(grad(1080, 1080, 430, 1080, DEEP, 245)); d = ImageDraw.Draw(im)
    f1, l1 = B.fit(d, s[0]['headline'], 'Poppins-ExtraBold.ttf', range(76, 50, -2), 950, 2)
    f2, l2 = B.fit(d, s[0]['sub'], 'Poppins-Medium.ttf', range(36, 28, -1), 950, 2)
    y = 1080 - 110 - len(l1) * int(f1.size * 1.15) - 20 - len(l2) * int(f2.size * 1.3)
    for l in l1: d.text((60, y), l, font=f1, fill=WHITE); y += int(f1.size * 1.15)
    y += 20
    for l in l2: d.text((60, y), l, font=f2, fill=TEAL); y += int(f2.size * 1.3)
    d.text((1032, 52), '1 / 4', font=F('Poppins-SemiBold.ttf', 26), fill=WHITE, anchor='rm', stroke_width=2, stroke_fill=DEEP)
    footer(im, d, 1032); paths.append(save(im, D, 'li-01.jpg'))
    tagcol = {'KEEP': TEAL, 'MOVE': YEL, 'FIX': (255, 120, 104)}
    for i, c in enumerate(s[1:], 2):
        im = Image.new('RGBA', (1080, 1080), NAVY + (255,)); d = ImageDraw.Draw(im)
        d.text((1032, 52), '%d / 4' % i, font=F('Poppins-SemiBold.ttf', 26), fill=SUB, anchor='rm')
        col = tagcol[c['tag']]
        ft, lt = B.fit(d, c['title'], 'Poppins-ExtraBold.ttf', range(68, 46, -2), 960, 2)
        fb, lb = B.fit(d, c['body'], 'Poppins-Medium.ttf', range(42, 30, -2), 940, 5)
        tot = 220 + len(lt) * int(ft.size * 1.15) + 76 + len(lb) * int(fb.size * 1.42)
        y0 = 90 + (880 - tot) // 2
        d.text((60, y0 - 20), c['tag'], font=F('Poppins-ExtraBold.ttf', 150), fill=col)
        y = y0 + 220
        for l in lt: d.text((60, y), l, font=ft, fill=WHITE); y += int(ft.size * 1.15)
        d.rounded_rectangle([60, y + 24, 150, y + 34], radius=5, fill=col); y += 76
        for l in lb: d.text((60, y), l, font=fb, fill=SUB); y += int(fb.size * 1.42)
        footer(im, d, 1020); paths.append(save(im, D, 'li-%02d.jpg' % i))
    pdf(paths, D, 'why-customers-call-linkedin.pdf')
    # Instagram poster with stat line
    ig = P['instagram']; im = fill('SOC27-C-instagram_poster.png', 1080, 1080, 0.25)
    im.alpha_composite(grad(1080, 1080, 480, 1080, DEEP, 245)); d = ImageDraw.Draw(im)
    stat, src = [x.strip() for x in ig['stat'].split('Source:')]
    f1, l1 = B.fit(d, ig['headline'], 'Poppins-ExtraBold.ttf', range(84, 56, -2), 960, 2)
    f2, l2 = B.fit(d, stat, 'Poppins-SemiBold.ttf', range(40, 30, -1), 900, 2)
    y = 1080 - 120 - len(l1) * int(f1.size * 1.12) - 30 - len(l2) * int(f2.size * 1.3) - 44
    for l in l1: d.text((60, y), l, font=f1, fill=WHITE); y += int(f1.size * 1.12)
    y += 30; d.rectangle([60, y + 4, 68, y + len(l2) * int(f2.size * 1.3) - 6], fill=YEL)
    for l in l2: d.text((88, y), l, font=f2, fill=YEL); y += int(f2.size * 1.3)
    d.text((88, y + 4), 'Source: ' + src, font=F('Poppins-Regular.ttf', 24), fill=SUB)
    footer(im, d, 1036); save(im, D, 'ig-poster.jpg')
    # Facebook text-free 4:5
    save(fill('SOC27-C-facebook_photo.png', 1080, 1350), D, 'facebook.jpg')


# ---------------------------------------------------------------- ECM
def ecm():
    P = pack('clients/eldercarematters/output/social/long-distance-caregiving-social-2026-11-27.json')
    D = out_dir('eldercarematters', 'long-distance-caregiving-2026-11-27')
    MAROON = (110, 24, 32); DEEP = (58, 12, 18); CREAM = (252, 246, 236); GOLD = (196, 150, 72); INK = (52, 34, 30)
    logo = Image.open(os.path.join(HERE, 'brand', 'ecm-logo.png')).convert('RGBA')
    lg = lambda w: logo.resize((w, round(logo.height * w / logo.width)), Image.LANCZOS)
    # IG: full-bleed photo, headline in the calm top area, small logo on a white tag bottom-right
    im = fill('SOC27-E-instagram_poster.png', 1080, 1080, 0.5)
    im.alpha_composite(grad(1080, 1080, 0, 430, DEEP, 215, up=True)); d = ImageDraw.Draw(im)
    f1, l1 = B.fit(d, P['instagram']['headline'], 'Poppins-SemiBold.ttf', range(68, 46, -2), 960, 2)
    y = 64
    d.rounded_rectangle([60, y, 150, y + 8], radius=4, fill=GOLD); y += 34
    for l in l1: d.text((60, y), l, font=f1, fill=WHITE); y += int(f1.size * 1.18)
    L = lg(210); d.rounded_rectangle([1080 - 44 - L.width - 28, 1080 - 44 - L.height - 24, 1080 - 44, 1080 - 44], radius=16, fill=(255, 255, 255, 235))
    im.alpha_composite(L, (1080 - 44 - 14 - L.width, 1080 - 44 - 12 - L.height)); save(im, D, 'ig-poster.jpg')
    # FB: photo top + cream panel bottom
    fb = P['facebook']; W, H, ph = 1080, 1350, 860
    im = Image.new('RGBA', (W, H), CREAM + (255,)); im.alpha_composite(fill('SOC27-E-facebook_photo.png', W, ph, 0.15))
    d = ImageDraw.Draw(im); d.rectangle([0, ph, W, ph + 8], fill=MAROON)
    y = ph + 46
    d.text((60, y), fb['panel_title'], font=F('Poppins-SemiBold.ttf', 50), fill=MAROON); y += 84
    for k, it in enumerate(fb['panel_items'], 1):
        d.ellipse([60, y, 112, y + 52], fill=GOLD); d.text((86, y + 26), str(k), font=F('Poppins-SemiBold.ttf', 30), fill=WHITE, anchor='mm')
        d.text((136, y + 26), it, font=F('Poppins-Medium.ttf', 38), fill=INK, anchor='lm'); y += 80
    L = lg(190); im.alpha_composite(L, (W - 52 - L.width, H - 40 - L.height)); save(im, D, 'facebook.jpg')


if __name__ == '__main__':
    for fn in (sys.argv[1:] or ['virtina', 'chatsku', 'ecm']): globals()[fn]()
