"""Rebuild a Virtina migration page body in the .vrd design system, carrying over every heading,
paragraph, list item and link from the backed-up page.  Usage: python build_migration_vrd.py 34828"""
import sys, json, re, html
from bs4 import BeautifulSoup

PID = sys.argv[1]
src = json.load(open('migration-page-%s-backup-2026-11-10.json' % PID, encoding='utf-8'))['content']['raw']
soup = BeautifulSoup(src, 'html.parser')
for s in soup.find_all('svg'): s.decompose()
CSS = open('vrd_only.css', encoding='utf-8').read()

EXTRA = """
.vrd .mg-sec{padding:88px 0}
.vrd .mg-g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.vrd .mg-g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.vrd .mg-row{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center;margin-bottom:64px}
.vrd .mg-row:last-child{margin-bottom:0}
.vrd .mg-row.rev .mg-img{order:2}
.vrd .mg-img img{width:100%;height:auto;border-radius:30px;box-shadow:var(--cardshadow);display:block;background:#fff}
.vrd .mg-row h3{font-size:30px;line-height:40px;margin-bottom:14px}
.vrd .mg-row p{font-size:17px;line-height:29px;color:var(--muted);margin:0 0 14px}
.vrd .mg-step{counter-increment:mgs}
.vrd .mg-step .mg-no{display:inline-block;font-size:14px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--blue)}
.vrd .mg-step h3{color:var(--navy)}
.vrd .mg-cat h3{font-size:20px;line-height:28px;color:var(--navy)}
.vrd .mg-cat ul{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.vrd .mg-cat li{position:relative;padding-left:28px;font-size:16px;line-height:24px;color:var(--muted)}
.vrd .mg-cat li::before{content:"";position:absolute;left:0;top:3px;width:18px;height:18px;border-radius:50%;background:var(--grad)}
.vrd .mg-cat li::after{content:"";position:absolute;left:6px;top:7px;width:5px;height:9px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg)}
.vrd .mg-stat{align-items:center;text-align:center;gap:4px}
.vrd .mg-stat b{font-size:46px;line-height:1.1;color:var(--blue);font-weight:800}
.vrd .mg-stat span{font-size:14px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:var(--muted)}
.vrd .mg-tt{text-decoration:none;color:inherit;display:flex;flex-direction:column;gap:16px}
.vrd .mg-tt p{font-size:16px;line-height:27px;color:var(--muted)}
.vrd .mg-tt .who{display:flex;align-items:center;gap:12px;margin-top:auto;font-weight:700;color:var(--navy)}
.vrd .mg-tt img{width:52px;height:52px;border-radius:50%;object-fit:cover}
.vrd .mg-ctas{display:flex;flex-wrap:wrap;gap:16px;margin-top:24px}
.vrd .mg-center{text-align:center}
.vrd .mg-intro{max-width:760px;margin:0 auto 48px;text-align:center;font-size:18px;line-height:30px;color:var(--muted)}
.vrd .mg-sec h2{text-align:center}
.vrd .mg-band h2{text-align:left}
@media (max-width:900px){
.vrd .mg-sec{padding:56px 0}
.vrd .mg-g3,.vrd .mg-g4{grid-template-columns:1fr}
.vrd .mg-row{grid-template-columns:1fr;gap:24px;margin-bottom:44px}
.vrd .mg-row.rev .mg-img{order:0}
.vrd .mg-row h3{font-size:24px;line-height:32px}
}
@media (min-width:901px) and (max-width:1100px){.vrd .mg-g4{grid-template-columns:repeat(2,minmax(0,1fr))}}
"""

def inner(el):
    return ''.join(str(c) for c in el.children).strip()

def after(h, stop=('h2', 'h3', 'h4')):
    out = []
    for e in h.find_all_next():
        if e.name in stop: break
        if e.name == 'p' and not e.find_parent('table') and not e.find_parent('a'): out.append(inner(e))
    return out

H = lambda t: [h for h in soup.find_all(['h2']) if t.lower() in h.get_text().lower()][0]
def esc(t): return html.escape(t, quote=False)

out = []
# ---------- Section 1: process
h2 = H('Migration Process')
steps = [h for h in soup.find_all('h3') if re.match(r'\s*Step \d', h.get_text())]
cards = []
for s in steps:
    m = re.match(r'\s*(Step \d+):\s*(.*)', s.get_text(), re.S)
    p = after(s)
    cards.append('<div class="card mg-step"><span class="mg-no">%s</span><h3>%s</h3>%s</div>' % (esc(m.group(1)), esc(m.group(2).strip()), ''.join('<p>%s</p>' % x for x in p)))
out.append('<section class="mg-sec mint" id="process"><div class="wrap"><div class="n-head"><div class="eyebrow">How it works</div><h2>%s</h2></div><div class="mg-g3">%s</div></div></section>' % (esc(h2.get_text().strip()), ''.join(cards)))

# ---------- Section 2: why leave
h2 = H('Why leave Volusion')
imgs = {i['data-id']: i for i in soup.find_all('img') if i.get('data-id')}
order = [('34836', 'Developer working on a store codebase, illustrating Volusion scaling limits'), ('34835', 'Shopify store editor showing simple customization tools'), ('34834', 'Shopify sales channels and app store connecting to one online store'), ('34833', 'Mobile-responsive Shopify store themes shown on different screens')]
rows = []
for n, (h4, (iid, alt)) in enumerate(zip(soup.find_all('h4'), order)):
    ps = after(h4)
    rows.append('<div class="mg-row%s"><div class="mg-img"><img src="%s" alt="%s" width="560" height="560" loading="lazy"></div><div><h3>%s</h3>%s</div></div>' % (' rev' if n % 2 else '', imgs[iid]['src'], esc(alt), esc(h4.get_text().strip()), ''.join('<p>%s</p>' % x for x in ps)))
out.append('<section class="mg-sec" id="why-shopify"><div class="wrap"><div class="n-head"><div class="eyebrow">Why Shopify</div><h2>%s</h2></div>%s</div></section>' % (esc(h2.get_text().strip()), ''.join(rows)))

# ---------- Section 3: data table
h2 = H('What data can be transferred')
cats = []
for tr in soup.find('table').find_all('tr'):
    tds = tr.find_all('td')
    if len(tds) < 2: continue
    name = tds[0].get_text().strip()
    lis = ''.join('<li>%s</li>' % esc(li.get_text().strip()) for li in tds[1].find_all('li'))
    cats.append('<div class="card mg-cat"><h3>%s</h3><ul>%s</ul></div>' % (esc(name), lis))
out.append('<section class="mg-sec mint" id="data"><div class="wrap"><div class="n-head"><div class="eyebrow">What moves</div><h2>%s</h2></div><div class="mg-g4">%s</div></div></section>' % (esc(h2.get_text().strip()), ''.join(cards_ for cards_ in cats)))

# ---------- Section 4: why hire an expert
h2 = H('Why Hire an Expert')
intro = after(h2)[0]
exp_cards = []
for h3 in [h for h in soup.find_all('h3') if h.get_text().strip() in ('Automated Migration Tools', 'Complex Customizations', 'Store Access Information')]:
    exp_cards.append('<div class="card"><h3>%s</h3>%s</div>' % (esc(h3.get_text().strip()), ''.join('<p>%s</p>' % x for x in after(h3))))
out.append('<section class="mg-sec" id="expert"><div class="wrap"><div class="n-head"><div class="eyebrow">Expert help</div><h2>%s</h2><p class="lead">%s</p></div><div class="mg-g3">%s</div></div></section>' % (esc(h2.get_text().strip()), intro, ''.join(exp_cards)))

# ---------- Section 5: ready band
h2 = H('Are You Ready')
rp = after(h2)[0]
out.append('<section class="mg-sec" id="start" style="padding-top:24px"><div class="wrap"><div class="band mg-band"><div><h2>%s</h2></div><div><p style="margin-top:0">%s</p><div class="mg-ctas"><a class="btn btn-teal" href="#" data-toggle="modal" data-target="#quick-contact">Let us get started</a><a class="btn btn-orange" href="https://virtina.com/get-in-touch/">Get a free store review</a></div></div></div></div></section>' % (esc(h2.get_text().strip()), rp))

# ---------- Section 6: why choose virtina / stats
h2 = H('Why Choose Virtina')
stats = [('2500+', 'Completed Projects'), ('1500+', 'Worked with Clients'), ('10+', 'Expertise in Platforms'), ('5', 'Response Time Minutes'), ('20+', 'Industry Verticals'), ('100%', 'Quality Assurance'), ('100%', 'Client Satisfaction'), ('100%', 'Project Transparency')]
out.append('<section class="mg-sec mint" id="why-virtina"><div class="wrap"><div class="n-head"><div class="eyebrow">Why Virtina</div><h2>%s</h2></div><div class="mg-g4">%s</div></div></section>' % (esc(h2.get_text().strip()), ''.join('<div class="card mg-stat"><b>%s</b><span>%s</span></div>' % (a, b) for a, b in stats)))

# ---------- Section 7: testimonials
h2 = H('Hear from Our Customers')
tp = after(h2)[0]
tt = []
for a in soup.find_all('a', href=re.compile(r'/testimonials/#')):
    p = a.find('p'); img = a.find('img'); nm = a.find('span')
    tt.append('<a class="card mg-tt" href="%s"><p>%s</p><span class="who"><img src="%s" alt="%s" width="52" height="52" loading="lazy">%s</span></a>' % (a['href'], esc(p.get_text().strip()), img.get('data-lazy') or img['src'], esc(nm.get_text().strip().lstrip('-')), esc(nm.get_text().strip())))
out.append('<section class="mg-sec" id="testimonials"><div class="wrap"><div class="n-head"><div class="eyebrow">Testimonials</div><h2>%s</h2><p class="lead">%s</p></div><div class="mg-g3">%s</div><div class="mg-center" style="margin-top:44px"><a class="btn btn-teal" href="https://virtina.com/testimonials/">View all</a></div></div></section>' % (esc(h2.get_text().strip()), tp, ''.join(tt)))

page = '<div class="vrd"><style>' + CSS + EXTRA + '</style>' + ''.join(out) + '</div>'
open('migration_vrd_%s.html' % PID, 'w', encoding='utf-8').write(page)
print('wrote', len(page), 'chars; steps', len(cards), 'rows', len(rows), 'cats', len(cats), 'testimonials', len(tt))
