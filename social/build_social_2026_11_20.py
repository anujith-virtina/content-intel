# -*- coding: utf-8 -*-
"""Build 2026-11-20 per-channel social creatives for Virtina 44254, ChatSKU 4427, ECM 284726.
Scenes are copied from ~/Downloads (ChatGPT, section-specific). LinkedIn/IG via build_chatgpt_slides;
FB = text-free 4:5 photos; ECM IG = new quote-card layout (not the maroon band used on 11-18/11-19)."""
import os, sys, json, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE); import build_chatgpt_slides as B
DL = os.path.expanduser('~/Downloads')
def scenes(client, folder, names):
    d = os.path.join(PROJ, 'clients', client, 'output', 'social', folder); os.makedirs(d, exist_ok=True)
    out = []
    for n in names:
        dst = os.path.join(d, n.replace('so20-', '')); shutil.copy(os.path.join(DL, n), dst); out.append(dst)
    return out
def derived(pack_path, suffix, slides):
    p = json.load(open(pack_path, encoding='utf-8'))
    q = {'client': p['client'], 'slug': p['slug'] + '-' + suffix, 'slides': slides}
    dp = pack_path.replace('.json', '-%s.json' % suffix)
    json.dump(q, open(dp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return dp
def li_slides(pack):
    s = pack['linkedin_slides']
    return [dict(type='cover', headline=s[0]['headline'], body=s[0]['body'])] + [dict(type='point', headline=x['headline'], body=x['body']) for x in s[1:]]
def fb_photo(src, dst):
    im = Image.open(src).convert('RGB'); w, h = im.size
    tw = min(w, int(h * 4 / 5)); th = int(tw * 5 / 4)
    im = im.crop(((w - tw) // 2, (h - th) // 2, (w - tw) // 2 + tw, (h - th) // 2 + th)).resize((1080, 1350), Image.LANCZOS)
    im.save(dst, quality=94, subsampling=0); print(dst)

# Virtina
vp = os.path.join(PROJ, 'clients/virtina/output/social/elogic-commerce-or-virtina-2026-11-20.json'); V = json.load(open(vp, encoding='utf-8'))
sv = scenes('virtina', 'scenes-elogic-2026-11-20', ['so20-v-li1.png', 'so20-v-li2.png', 'so20-v-li3.png', 'so20-v-li4.png', 'so20-v-ig.png'])
B.build(derived(vp, 'li', li_slides(V)), sv[:4])
B.build(derived(vp, 'ig', [dict(type='cover', headline=V['instagram_slide']['headline'], body=V['instagram_slide']['body'])]), sv[4:])
# ChatSKU
cp = os.path.join(PROJ, 'clients/chatsku/output/social/chatsku-vs-intercom-fin-2026-11-20.json'); C = json.load(open(cp, encoding='utf-8'))
sc = scenes('chatsku', 'scenes-intercom-fin-2026-11-20', ['so20-c-li1.png', 'so20-c-li2.png', 'so20-c-li3.png', 'so20-c-li4.png', 'so20-c-ig.png', 'so20-c-fb.png'])
B.build(derived(cp, 'li', li_slides(C)), sc[:4])
B.build(derived(cp, 'ig', [dict(type='cover', headline=C['instagram_slide']['headline'], body=C['instagram_slide']['body'])]), sc[4:5])
cfb = os.path.join(PROJ, 'clients/chatsku/output/social/slides/chatsku-vs-intercom-fin-2026-11-20-fb'); os.makedirs(cfb, exist_ok=True)
fb_photo(sc[5], os.path.join(cfb, 'facebook.jpg'))
# ECM
ep = os.path.join(PROJ, 'clients/eldercarematters/output/social/parent-hearing-loss-social-2026-11-20.json'); E = json.load(open(ep, encoding='utf-8'))
se = scenes('eldercarematters', 'scenes-hearing-loss-2026-11-20', ['so20-e-ig.png', 'so20-e-fb.png'])
eo = os.path.join(PROJ, 'clients/eldercarematters/output/social/slides/parent-hearing-loss-social-2026-11-20'); os.makedirs(eo, exist_ok=True)
fb_photo(se[1], os.path.join(eo, 'facebook.jpg'))
# ECM IG quote card: full-bleed photo, soft cream panel top-left with big quote mark, small logo chip bottom-right
W = 1080; F = lambda n, s: ImageFont.truetype(os.path.join(HERE, 'fonts', n), s)
CREAM = (255, 248, 238); MAROON = (82, 20, 24)
im = Image.open(se[0]).convert('RGB').resize((W, W), Image.LANCZOS).convert('RGBA')
d0 = ImageDraw.Draw(im)
q, b = E['instagram_slide']['headline'], E['instagram_slide']['body']
f1, l1 = B.fit(d0, q, 'Poppins-ExtraBold.ttf', range(60, 40, -2), 640, 3)
f2, l2 = B.fit(d0, b, 'Poppins-Medium.ttf', range(32, 24, -1), 640, 2)
ph = 70 + 60 + len(l1) * int(f1.size * 1.2) + 18 + len(l2) * int(f2.size * 1.3) + 40
panel = Image.new('RGBA', (720, ph), CREAM + (238,))
pd = ImageDraw.Draw(panel); pd.rectangle([0, 0, 10, ph], fill=MAROON + (255,))
pd.text((40, 18), '“', font=F('Poppins-ExtraBold.ttf', 110), fill=MAROON + (255,))
y = 120
for l in l1: pd.text((40, y), l, font=f1, fill=MAROON + (255,)); y += int(f1.size * 1.2)
y += 18
for l in l2: pd.text((40, y), l, font=f2, fill=(60, 45, 40, 255)); y += int(f2.size * 1.3)
im.alpha_composite(panel, (48, 48))
logo = Image.open(os.path.join(HERE, 'brand', 'ecm-logo.png')).convert('RGBA'); logo = logo.resize((230, round(logo.height * 230 / logo.width)), Image.LANCZOS)
chip = Image.new('RGBA', (logo.width + 36, logo.height + 24), (255, 255, 255, 235)); chip.alpha_composite(logo, (18, 12))
im.alpha_composite(chip, (W - chip.width - 40, W - chip.height - 40))
p = os.path.join(eo, 'instagram.jpg'); im.convert('RGB').save(p, quality=94, subsampling=0); print(p)

# Instagram singles for Virtina + ChatSKU: boxed headline card top-left (differs from LinkedIn bottom-strip layout)
def ig_card(scene, head, body, panel_rgb, head_rgb, logo_file, recolor, out, bottom=False):
    im = Image.open(scene).convert('RGB'); s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((W, W), Image.LANCZOS).convert('RGBA')
    d0 = ImageDraw.Draw(im)
    f1, l1 = B.fit(d0, head, 'Poppins-ExtraBold.ttf', range(64, 42, -2), 600, 3)
    f2, l2 = B.fit(d0, body, 'Poppins-Medium.ttf', range(30, 24, -1), 600, 3)
    ph = 44 + len(l1) * int(f1.size * 1.18) + 16 + len(l2) * int(f2.size * 1.35) + 40
    panel = Image.new('RGBA', (680, ph), panel_rgb + (240,)); pd = ImageDraw.Draw(panel)
    y = 40
    for l in l1: pd.text((40, y), l, font=f1, fill=head_rgb + (255,)); y += int(f1.size * 1.18)
    y += 16
    for l in l2: pd.text((40, y), l, font=f2, fill=(255, 255, 255, 255)); y += int(f2.size * 1.35)
    im.alpha_composite(panel, (0, W - ph - 64) if bottom else (0, 64))
    lg = Image.open(os.path.join(HERE, 'brand', logo_file)).convert('RGBA')
    if recolor:
        lg = lg.crop(lg.getbbox()); px = lg.load()
        for xx in range(lg.width):
            for yy in range(lg.height):
                if px[xx, yy][3]: px[xx, yy] = (255, 255, 255, px[xx, yy][3])
    lg = lg.resize((220, round(lg.height * 220 / lg.width)), Image.LANCZOS)
    chip = Image.new('RGBA', (lg.width + 40, lg.height + 28), panel_rgb + (235,)); chip.alpha_composite(lg, (20, 14))
    im.alpha_composite(chip, (W - chip.width - 40, 40) if bottom else (W - chip.width - 40, W - chip.height - 40))
    im.convert('RGB').save(out, quality=94, subsampling=0); print(out)
vo = os.path.join(PROJ, 'clients/virtina/output/social/slides/elogic-commerce-or-virtina-2026-11-20-ig/instagram.jpg')
ig_card(sv[4], V['instagram_slide']['headline'], V['instagram_slide']['body'], (21, 101, 230), (255, 230, 0), 'virtina-logo.webp', True, vo)
co = os.path.join(PROJ, 'clients/chatsku/output/social/slides/chatsku-vs-intercom-fin-2026-11-20-ig/instagram.jpg')
ig_card(sc[4], C['instagram_slide']['headline'], C['instagram_slide']['body'], (13, 37, 80), (245, 193, 46), 'chatsku-logo.png', False, co, bottom=True)
