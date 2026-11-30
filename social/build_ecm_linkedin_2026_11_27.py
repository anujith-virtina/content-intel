# -*- coding: utf-8 -*-
"""ECM 284775 LinkedIn: 6-slide text-led document carousel (1080x1350), no photo, so it differs
from the IG poster and the FB photo. Content is the article's "What Might the First Month Look Like?"
section (labelled hypothetical, as in the article)."""
import os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE); import build_chatgpt_slides as B
F = B.font
W, H = 1080, 1350
MAROON = (110, 24, 32); CREAM = (252, 246, 236); GOLD = (196, 150, 72); INK = (52, 34, 30); WHITE = (255, 255, 255)
D = os.path.join(PROJ, 'clients/eldercarematters/output/social/slides/long-distance-caregiving-2026-11-27')
logo = Image.open(os.path.join(HERE, 'brand', 'ecm-logo.png')).convert('RGBA')
L = logo.resize((200, round(logo.height * 200 / logo.width)), Image.LANCZOS)


def text_block(d, x, y, text, name, sizes, maxw, maxlines, fill, lead=1.25):
    f, lines = B.fit(d, text, name, sizes, maxw, maxlines)
    for l in lines:
        d.text((x, y), l, font=f, fill=fill); y += int(f.size * lead)
    return y


def footer(im, d, n, dark):
    col = (255, 255, 255, 200) if dark else MAROON
    d.text((80, H - 92), '%d / 6' % n, font=F('Poppins-Medium.ttf', 30), fill=col)
    if dark:
        d.rounded_rectangle([W - 80 - L.width - 28, H - 80 - L.height - 22, W - 80, H - 80 + 2], radius=14, fill=(255, 255, 255, 240))
    im.alpha_composite(L, (W - 80 - 14 - L.width, H - 80 - 10 - L.height))


paths = []
def save(im, n):
    p = os.path.join(D, 'li-%02d.jpg' % n); im.convert('RGB').save(p, quality=94, subsampling=0); paths.append(p); print(p)

# 1 cover
im = Image.new('RGBA', (W, H), MAROON + (255,)); d = ImageDraw.Draw(im)
d.rounded_rectangle([80, 440, 190, 450], radius=5, fill=GOLD)
y = text_block(d, 80, 490, 'Caring for a parent from another state?', 'Poppins-SemiBold.ttf', range(84, 50, -2), 920, 3, WHITE, 1.16)
y += 50
text_block(d, 80, y, 'One way your first month could go, week by week.', 'Poppins-Regular.ttf', range(46, 30, -2), 900, 3, (245, 225, 215), 1.3)
footer(im, d, 1, True); save(im, 1)

weeks = [
    ('Week 1', 'Agree on one point person', 'Call your parent and your siblings. Decide who keeps everyone updated.'),
    ('Week 2', 'Ask about permission', "Ask the doctor's office for its permission form. Call the Area Agency on Aging through the Eldercare Locator."),
    ('Week 3', 'Find help nearby', 'Line up one local helper. Start a shared record of medications, doctors and contacts.'),
    ('Week 4', 'Plan for the bad day', 'Write the emergency plan, send it to your local person and siblings, and book a visit.'),
]
for i, (wk, head, body) in enumerate(weeks, 2):
    im = Image.new('RGBA', (W, H), CREAM + (255,)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 14], fill=MAROON)
    d.rounded_rectangle([80, 360, 80 + 250, 360 + 74], radius=37, fill=GOLD)
    d.text((80 + 125, 360 + 37), wk.upper(), font=F('Poppins-SemiBold.ttf', 34), fill=WHITE, anchor='mm')
    y = text_block(d, 80, 510, head, 'Poppins-SemiBold.ttf', range(76, 50, -2), 920, 2, MAROON, 1.15)
    y += 40; d.rectangle([80, y, 200, y + 6], fill=GOLD); y += 50
    text_block(d, 80, y, body, 'Poppins-Regular.ttf', range(46, 32, -2), 900, 6, INK, 1.4)
    footer(im, d, i, False); save(im, i)

# 6 close
im = Image.new('RGBA', (W, H), MAROON + (255,)); d = ImageDraw.Draw(im)
d.rounded_rectangle([80, 440, 190, 450], radius=5, fill=GOLD)
y = text_block(d, 80, 490, "This is a sketch, not a promise.", 'Poppins-SemiBold.ttf', range(72, 46, -2), 920, 2, WHITE, 1.16)
y += 50
y = text_block(d, 80, y, "Real timelines depend on your parent's health and what's available near them. Do what fits your family.", 'Poppins-Regular.ttf', range(44, 30, -2), 900, 5, (245, 225, 215), 1.35)
y += 60
text_block(d, 80, y, 'Full plan at eldercarematters.com', 'Poppins-Medium.ttf', range(40, 28, -2), 900, 2, GOLD, 1.3)
footer(im, d, 6, True); save(im, 6)

ims = [Image.open(p).convert('RGB') for p in paths]
pp = os.path.join(D, 'long-distance-caregiving-linkedin.pdf')
ims[0].save(pp, save_all=True, append_images=ims[1:], resolution=100); print(pp)
