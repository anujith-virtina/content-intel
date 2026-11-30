"""Rebuild /volusion-migration-services/ (page 34736) body in the .vrd design system from the live page.
Every heading, paragraph, list, table cell, FAQ and link is carried over verbatim (inline links kept)."""
import re, html
from bs4 import BeautifulSoup, NavigableString

live = open('live34736_before.html', encoding='utf-8', errors='ignore').read()
s = BeautifulSoup(live, 'html.parser')
ed = s.find(id='tve_editor') or s.find(class_='tve_flt')
kids = ed.find_all(recursive=False)
assert len(kids) == 26, len(kids)

CSS = open('vrd_only.css', encoding='utf-8').read()
EXTRA = re.search(r'EXTRA = """(.*?)"""', open('build_migration_vrd.py', encoding='utf-8').read(), re.S).group(1)
EXTRA2 = """
.vrd .mg-g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px}
.vrd .mg-g3.five .card:nth-child(n+4){grid-column:span 1}
.vrd .mg-plat{flex-direction:row;gap:20px;align-items:flex-start}
.vrd .mg-plat img{width:64px;height:64px;object-fit:contain;flex:none}
.vrd .mg-plat h3{margin-bottom:8px}
.vrd .mg-plat .logo-bg{background:#7f54b3;border-radius:14px;padding:8px;flex:none}
.vrd .mg-scard .mg-no{font-size:13px;font-weight:800;letter-spacing:2px;color:var(--blue)}
.vrd .mg-scard h4{font-size:19px;line-height:28px;color:var(--navy);margin:0;font-weight:700}
.vrd .mg-tablewrap{overflow-x:auto;border-radius:22px;box-shadow:var(--cardshadow);background:#fff;margin:8px 0 18px}
.vrd .mg-tablewrap table{width:100%;border-collapse:collapse;min-width:560px}
.vrd .mg-tablewrap th{background:var(--navy);color:#fff;padding:16px 22px;text-align:left;font-size:16px;font-weight:700}
.vrd .mg-tablewrap td{padding:16px 22px;border-bottom:1px solid var(--line);font-size:16px;line-height:25px;color:var(--navy);vertical-align:top}
.vrd .mg-tablewrap tr:nth-child(even) td{background:#f6fbfa}
.vrd .mg-tablewrap td:first-child{font-weight:700}
.vrd .mg-sub{font-size:26px;line-height:36px;margin:48px 0 20px;text-align:left;color:var(--navy)}
.vrd .mg-note{font-size:15px;line-height:24px;color:var(--muted);margin-bottom:8px}
.vrd .mg-quote{font-size:17px;line-height:29px;color:var(--navy)}
.vrd .mg-quote::before{content:"\\201C";display:block;font-size:56px;line-height:40px;color:var(--teal2);font-weight:800}
.vrd .mg-fgroup{font-size:24px;line-height:32px;margin:44px 0 18px;max-width:900px;margin-left:auto;margin-right:auto;text-align:left}
.vrd .faq .ans{padding:0 30px 24px;font-size:16px;line-height:28px;color:var(--muted)}
.vrd .faq .ans p{margin:0 0 10px;color:var(--muted)}
.vrd .faq .ans ul,.vrd .faq .ans ol{margin:0 0 10px 20px}
.vrd .faq summary .sign{transition:transform .2s}
.vrd .faq[open] summary .sign{transform:rotate(45deg)}
.vrd .mg-pill-card{align-items:flex-start}
.vrd .mg-sec h2.left{text-align:left}
.vrd .mg-final{background:linear-gradient(115deg,#1e8fe6 0%,#27b4ea 45%,#34dcd6 100%);padding:72px 0;text-align:center}
.vrd .mg-final h2{color:#fff;max-width:900px;margin:0 auto 28px}
.vrd .mg-final .mg-ctas{justify-content:center}
@media (max-width:900px){.vrd .mg-g2{grid-template-columns:1fr}.vrd .mg-plat{flex-direction:column}}
"""

KEEP = ('href', 'target', 'rel', 'data-toggle', 'data-target', 'id')
def clean(e):
    c = BeautifulSoup(str(e), 'html.parser')
    for x in c.find_all(['svg', 'style', 'script', 'noscript']): x.decompose()
    for t in c.find_all(True):
        for a in list(t.attrs):
            if a not in KEEP: del t.attrs[a]
    return c
def inner(e):
    return ''.join(str(x) for x in clean(e).find().contents).strip()
def txt(e): return re.sub(r'\s+', ' ', e.get_text(' ')).strip()
def esc(t): return html.escape(t, quote=False)
def P(e): return '<p>%s</p>' % inner(e)

def pairs(kid, tag='h3'):
    """(heading, [p html]) for every heading in kid"""
    out = []
    for h in kid.find_all(tag):
        p = []
        for n in h.find_all_next():
            if n.name in ('h2', 'h3', 'h4') or (kid not in n.parents): break
            if n.name == 'p': p.append(P(n))
        out.append((txt(h), p))
    return out

secs = []
def sec(inner_html, cls='mg-sec', id=None, style=''):
    if not inner_html.startswith('<div class="wrap">'): inner_html = '<div class="wrap">%s</div>' % inner_html
    secs.append('<section class="%s"%s%s>%s</section>' % (cls, ' id="%s"' % id if id else '', ' style="%s"' % style if style else '', inner_html))
def head(eyebrow, title, lead=''):
    return '<div class="n-head"><div class="eyebrow">%s</div><h2>%s</h2>%s</div>' % (esc(eyebrow), esc(title), '<p class="lead">%s</p>' % lead if lead else '')
def btn(label, href='#', cls='btn-teal', modal=None):
    if modal: return '<a class="btn %s" href="#" data-toggle="modal" data-target="%s">%s</a>' % (cls, modal, esc(label))
    return '<a class="btn %s" href="%s">%s</a>' % (cls, href, esc(label))

# 1. Why migrate
cards = []
for k in kids[1:4]:
    for t, ps in pairs(k): cards.append('<div class="card"><h3>%s</h3>%s</div>' % (esc(t), ''.join(ps)))
sec(head('The problem', txt(kids[0])) + '<div class="mg-g3">%s</div>' % ''.join(cards), 'mg-sec mint', 'why-migrate')

# 2. Our promise (band)
k = kids[4]
h2 = txt(k.find('h2')); h4 = txt(k.find('h4'))
ps = [P(p) for p in k.find_all('p') if not p.find('a')]
a = k.find('a')
sec('<div class="wrap"><div class="band mg-band"><div><h2>%s</h2>%s</div><div><h3 style="margin-bottom:20px">%s</h3><div class="mg-ctas" style="margin-top:0">%s</div></div></div></div>' % (esc(h2), ''.join(ps), esc(h4), btn(txt(a), cls='btn-orange', modal=a['data-target'])), 'mg-sec', 'promise', 'padding-top:24px')

# 3. Why choose virtina
k = kids[5]
intro = [P(p) for p in k.find_all('p')]
why = []
for kk in kids[6:9]:
    for t, ps in pairs(kk): why.append('<div class="card"><h3>%s</h3>%s</div>' % (esc(t), ''.join(ps)))
btns = kids[9].find_all('a')
cta = ''.join(btn(txt(b), cls=('btn-teal' if i == 0 else 'btn-orange'), modal=b.get('data-target')) if b.get('data-target') else btn(txt(b), b['href'], 'btn-orange') for i, b in enumerate(btns))
sec('<div class="n-head"><div class="eyebrow">Why Virtina</div><h2>%s</h2><div class="lead">%s</div></div><div class="mg-g3">%s</div><div class="mg-ctas" style="justify-content:center;margin-top:44px">%s</div>' % (esc(txt(k.find('h2'))), ''.join(intro), ''.join(why), cta), 'mg-sec mint', 'why-virtina')

# 4. Platforms
k = kids[10]
plat = []
for h in k.find_all('h3'):
    p = h.find_next('p'); box = h.parent.parent
    img = None
    for n in h.find_all_previous('img'):
        img = n; break
    plat.append('<div class="card mg-plat"><img src="%s" alt="%s logo" width="64" height="64" loading="lazy"><div><h3>%s</h3>%s</div></div>' % (img['src'], esc(txt(h)), esc(txt(h)), P(p)))
card_ps = set()
for h in k.find_all('h3'):
    card_ps.add(id(h.find_next('p')))
extra_ps = [P(p) for p in k.find_all('p') if id(p) not in card_ps]
sec(head('Where you can go', txt(k.find('h2'))) + '<div class="mg-g2">%s</div>' % ''.join(plat) + ''.join('<div class="mg-intro" style="margin:40px auto 0">%s</div>' % x for x in extra_ps), 'mg-sec', 'platforms')

# 5. BigCommerce block
k = kids[11]
rend = k.find(class_='tve_shortcode_rendered') or k
wrap = None
for d in rend.find_all('div'):
    if d.find('h2'): wrap = d; break
items = [e for e in (wrap or rend).find_all(['h2', 'h3', 'p', 'table', 'span'], recursive=True) if (not e.find_parent('table') or e.name == 'table') and (e.name != 'span' or txt(e).endswith('?'))]
body = []
steps = []
i = 0
html_parts = []
cur_steps = []
def flush_steps():
    global cur_steps
    if cur_steps:
        html_parts.append('<div class="mg-g3 mg-steps">%s</div>' % ''.join(cur_steps)); cur_steps = []
state = {}
seq = [e for e in items if e.name in ('h2', 'h3', 'p', 'table', 'span')]
j = 0
faq_items = []
while j < len(seq):
    e = seq[j]
    if e.name == 'h2':
        h2_bc = txt(e)
    elif e.name == 'h3':
        flush_steps()
        t = txt(e)
        html_parts.append('<h3 class="mg-sub">%s</h3>' % esc(t))
        if 'FAQs' in t: state['faq'] = True
    elif e.name == 'table':
        flush_steps()
        c = clean(e).find('table')
        for x in c.find_all(['thead', 'tbody']): pass
        html_parts.append('<div class="mg-tablewrap">%s</div>' % str(c))
    elif e.name == 'span':
        flush_steps()
        ans = seq[j + 1]
        html_parts.append('<div class="faqs" style="margin:0 0 14px;max-width:none"><details class="faq"><summary>%s<span class="sign" aria-hidden="true"></span></summary><div class="ans"><p>%s</p></div></details></div>' % (esc(txt(e)), inner(ans))); j += 1
    elif e.name == 'p':
        t = txt(e)
        if re.fullmatch(r'STEP \d+', t):
            cur_steps.append('<div class="card mg-scard"><span class="mg-no">%s</span><h4>%s</h4><p>%s</p></div>' % (t, esc(txt(seq[j + 1])), inner(seq[j + 2]))); j += 2
        elif e.find('a') and txt(e) == txt(e.find('a')):
            flush_steps(); html_parts.append('<div class="mg-center" style="margin-top:36px">%s</div>' % btn(txt(e.find('a')), e.find('a')['href'], 'btn-teal'))
        else:
            flush_steps()
            html_parts.append('<p class="%s">%s</p>' % ('mg-note' if t.startswith('Timelines are') else 'mg-intro', inner(e)))
    j += 1
flush_steps()
# faq spans: question spans followed by answer p
spans = [sp for sp in rend.find_all('span') if txt(sp).endswith('?')]
bc_html = ''.join(html_parts)
sec(head('Volusion to BigCommerce', h2_bc) + '<div style="max-width:1000px;margin:0 auto">%s</div>' % bc_html, 'mg-sec', 'volusion-to-bigcommerce')

# 6. Checklist
k = kids[12]
cps = [P(p) for p in k.find_all('p')]
a = kids[13].find('a')
sec('<div class="wrap"><div class="band mg-band"><div><h2>%s</h2></div><div>%s<div class="mg-ctas">%s</div></div></div></div>' % (esc(txt(k.find('h2'))), ''.join(cps), btn(txt(a), a['href'], 'btn-orange')), 'mg-sec', 'checklist', 'padding:24px 0')

# 7. Success stories
k = kids[14]
ps = k.find_all('p')
sub = txt(ps[0]); quotes = [P(p) for p in ps[1:]]
sec(head('Client success stories', txt(k.find('h2')), esc(sub)) + '<div class="mg-g3">%s</div>' % ''.join('<div class="card mg-quote">%s</div>' % q.replace('<p>', '<div>').replace('</p>', '</div>') for q in quotes) + '<div class="mg-center" style="margin-top:44px">%s</div>' % btn('View all', 'https://virtina.com/testimonials/', 'btn-teal'), 'mg-sec mint', 'success')

# 8. Platform partner
k = kids[15]
ps = [P(p) for p in k.find_all('p')]
strong = k.find('strong'); a = k.find('a', attrs={'data-target': True})
sec('<div class="wrap"><div class="band mg-band"><div><h2>%s</h2></div><div>%s%s<div class="mg-ctas">%s</div></div></div></div>' % (esc(txt(k.find('h2'))), ''.join(ps), ('<p><strong>%s</strong></p>' % esc(txt(strong))) if strong else '', btn(txt(a), cls='btn-orange', modal=a['data-target'])), 'mg-sec', 'partner', 'padding:24px 0')

# 9. FAQs
faq_html = []
for gi in range(17, 25, 2):
    gname = txt(kids[gi]); tg = kids[gi + 1]
    fa = []
    first = (gi == 17)
    # each toggle item: h4 question, answer area
    for it in tg.find_all('h4'):
        q = txt(it)
        node = it
        # climb to the item container that also holds an answer paragraph
        anc = it.parent
        while anc is not None and anc is not tg and not anc.find('p'): anc = anc.parent
        ans = ''.join(str(clean(x)) for x in anc.find_all(['p', 'ul', 'ol']))
        fa.append('<details class="faq"%s><summary>%s<span class="sign" aria-hidden="true"></span></summary><div class="ans">%s</div></details>' % (' open' if (first and not fa) else '', esc(q), ans))
    faq_html.append('<h3 class="mg-fgroup">%s</h3><div class="faqs">%s</div>' % (esc(gname), ''.join(fa)))
sec(head('Questions', txt(kids[16])) + ''.join(faq_html), 'mg-sec mint', 'faqs')

# 10. Final CTA
k = kids[25]
btns = k.find_all('a')
fin = ''
for b in btns:
    if b.get('data-target'): fin += btn(txt(b), cls='btn-teal', modal=b['data-target'])
    else: fin += '<a class="btn btn-orange" href="%s">%s</a>' % (b['href'], esc(txt(b)))
secs.append('<section class="mg-final" id="contact"><div class="wrap"><h2>%s</h2><div class="mg-ctas">%s</div></div></section>' % (esc(txt(k.find('h2'))), fin))

page = '<div class="vrd"><style>' + CSS + EXTRA + EXTRA2 + '</style>' + ''.join(secs).replace('<div class="band mg-band">', '<div class="band mg-band">') + '</div>'
open('migration_vrd_34736.html', 'w', encoding='utf-8').write(page)
print('wrote', len(page), 'sections', len(secs), 'faq groups', len(faq_html))
