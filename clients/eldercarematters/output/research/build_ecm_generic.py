# -*- coding: utf-8 -*-
"""Convert the creator's markdown draft into ECM plain HTML (no page builder), using the FAQ accordion and
table styling copied from drafts/hospital-discharge-planning-2026-09-25.html."""
import os, re, html as H
ROOT = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(ROOT, '..', 'drafts')
import sys
SRC = os.path.join(D, sys.argv[1] + '.md')
OUT = os.path.join(D, sys.argv[1] + '.html')
TPL = open(os.path.join(D, 'hospital-discharge-planning-2026-09-25.html'), encoding='utf-8').read()
STYLE = re.search(r'<style>.*?</style>', TPL, re.S).group(0)
ICONS = re.search(r'<summary>(<svg.*?</svg><svg.*?</svg>)<h3', TPL, re.S).group(1)

raw = open(SRC, encoding='utf-8').read()
raw = re.sub(r'<!--.*?-->', '', raw, flags=re.S)
body = raw[raw.find('\n---\n', 4) + 5:]
lines = body.split('\n')

def inline(t):
    t = H.escape(t, quote=False)
    def link(m):
        a, u = m.group(1), m.group(2)
        ext = '' if u.startswith('https://eldercarematters.com') else ' target="_blank" rel="noopener noreferrer"'
        return '<a href="%s"%s>%s</a>' % (u, ext, a)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', link, t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return t

TH = 'background:#660000;color:#ffffff;text-align:left;padding:10px 12px;border:1px solid #d5d8dc;font-size:15px!important;font-weight:700;line-height:1.5'
TD = 'padding:10px 12px;border:1px solid #d5d8dc;font-size:15px!important;line-height:1.6;color:#2b2b2b;vertical-align:top'
def table(rows):
    hdr = [c.strip() for c in rows[0].strip('|').split('|')]
    data = [[c.strip() for c in r.strip('|').split('|')] for r in rows[2:]]
    o = ['<div style="overflow-x:auto;">', '<table style="width:100%;border-collapse:collapse;min-width:640px;margin:0">', '<thead>', '<tr>']
    o += ['<th style="%s">%s</th>' % (TH, inline(h)) for h in hdr]
    o += ['</tr>', '</thead>', '<tbody>']
    for r in data:
        o.append('<tr>')
        for i, c in enumerate(r):
            c = inline(c); c = '<strong>%s</strong>' % c if i == 0 else c
            o.append('<td style="%s">%s</td>' % (TD, c))
        o.append('</tr>')
    o += ['</tbody>', '</table>', '</div>']
    return '\n'.join(o)

out = []; i = 0; section = None; img_n = 0; faq = []
while i < len(lines):
    ln = lines[i].rstrip(); i += 1
    if not ln.strip() or ln.startswith('# '):
        continue
    if ln.startswith('[FEATURED IMAGE'):
        out.append('<!-- FEATURED IMAGE: ' + ln.strip('[]')[:80] + ' -->'); continue
    if ln.startswith('[BODY IMAGE'):
        img_n += 1; out.append('<!-- BODY IMAGE %d: placed here -->' % img_n); continue
    m = re.match(r'^## (.+)$', ln)
    if m:
        section = m.group(1).strip()
        out.append('<h2>%s</h2>' % H.escape(section)); continue
    m = re.match(r'^### (.+)$', ln)
    if m:
        q = m.group(1).strip()
        if section == 'Frequently Asked Questions':
            while i < len(lines) and not lines[i].strip(): i += 1
            ans = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith('#'):
                ans.append(lines[i].strip()); i += 1
            faq.append((q, ' '.join(ans)))
        else:
            out.append('<h3>%s</h3>' % H.escape(q))
        continue
    if ln.lstrip().startswith('|'):
        tb = [ln.strip()]
        while i < len(lines) and lines[i].lstrip().startswith('|'):
            tb.append(lines[i].strip()); i += 1
        out.append(table(tb)); continue
    if re.match(r'^\s*(- |\d+\. )', ln):
        ordered = bool(re.match(r'^\s*\d+\. ', ln)); items = []
        while i - 1 < len(lines) and re.match(r'^\s*(- |\d+\. )', lines[i - 1]):
            items.append(re.sub(r'^\s*(- |\d+\. )', '', lines[i - 1]).strip()); i += 1
            if i - 1 >= len(lines): break
        i -= 0
        tag = 'ol' if ordered else 'ul'
        out.append('<%s>' % tag + ''.join('<li>%s</li>' % inline(x) for x in items) + '</%s>' % tag); continue
    out.append('<p>%s</p>' % inline(ln.strip()))

html_out = '\n\n'.join(out)
if faq:
    det = []
    for q, a in faq:
        det.append('<details>\n<summary>%s<h3 class="ecm-q">%s</h3></summary>\n<div class="ecm-ans"><p>%s</p></div>\n</details>' % (ICONS, H.escape(q), inline(a)))
    html_out += '\n\n' + STYLE + '\n\n<div class="ecm-faq">\n' + '\n\n'.join(det) + '\n\n</div>\n'
    if os.environ.get('ECM_FAQ_SCHEMA', '1') == '1':   # AIO standard: FAQ mirrored in FAQPage JSON-LD
        import json as _j
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer",
             "text": H.unescape(re.sub(r'<[^>]+>', '', inline(a)))}} for q, a in faq]}
        html_out += '\n<script type="application/ld+json">' + _j.dumps(ld, ensure_ascii=False) + '</script>\n'
open(OUT, 'w', encoding='utf-8').write(html_out)
print('wrote', OUT, len(html_out), 'chars | images', img_n, '| faq', len(faq))
