# -*- coding: utf-8 -*-
"""Append PAA/Conclusion/FAQ sections (markdown) to a live ECM post and add an Introduction H2 if missing.
Existing visible text must stay identical (only additions allowed). usage: python scripts/ecm_add_sections.py <post_id> <additions.md> [--dry]"""
import sys, os, re, json, html as H, subprocess, tempfile, datetime
pid, addp = int(sys.argv[1]), sys.argv[2]; dry = '--dry' in sys.argv
ENV = {}
for l in open(r'C:\content-intel\.env', encoding='utf-8'):
    l = l.strip()
    if l and not l.startswith('#') and '=' in l:
        k, v = l.split('=', 1); ENV[k.strip()] = v.strip().strip('"').strip("'")
AUTH = ENV['ECM_WP_USERNAME'] + ':' + ENV['ECM_WP_APP_PASSWORD']; WP = 'https://eldercarematters.com/wp-json/wp/v2/'
def api(m, p, d=None):
    a = ['curl', '-s', '-u', AUTH, '-A', 'Mozilla/5.0', '-X', m, WP + p]; tmp = None
    if d is not None:
        tmp = tempfile.NamedTemporaryFile('w', delete=False, suffix='.json', encoding='utf-8'); json.dump(d, tmp); tmp.close()
        a += ['-H', 'Content-Type: application/json', '--data-binary', '@' + tmp.name]
    out = subprocess.run(a, capture_output=True).stdout.decode('utf-8'); tmp and os.unlink(tmp.name); return json.loads(out)
TPL = open(r'C:\content-intel\clients\eldercarematters\output\drafts\hospital-discharge-planning-2026-09-25.html', encoding='utf-8').read()
STYLE = re.search(r'<style>.*?</style>', TPL, re.S).group(0)
ICONS = re.search(r'<summary>(<svg.*?</svg><svg.*?</svg>)<h3', TPL, re.S).group(1)
def inline(t):
    anchors = []
    def keep(m): anchors.append(m.group(0)); return '\x00%d\x00' % (len(anchors) - 1)
    t = re.sub(r'<a\s[^>]*>.*?</a>', keep, t)
    t = H.escape(t, quote=False)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', lambda m: '<a href="%s">%s</a>' % (m.group(2), m.group(1)), t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return re.sub('\x00(\d+)\x00', lambda m: anchors[int(m.group(1))], t)
md = open(addp, encoding='utf-8').read(); md = re.sub(r'<!--.*?-->', '', md, flags=re.S)
md = re.sub(r'^---.*?---\s*', '', md, count=1, flags=re.S)
lines = md.split('\n'); out = []; faq = []; section = None; i = 0
while i < len(lines):
    ln = lines[i].rstrip(); i += 1
    if not ln.strip() or ln.startswith('# '): continue
    m = re.match(r'^## (.+)$', ln)
    if m: section = m.group(1).strip(); out.append('<h2>%s</h2>' % H.escape(section)); continue
    m = re.match(r'^### (.+)$', ln)
    if m:
        q = m.group(1).strip()
        if section and section.lower().startswith('frequently'):
            ans = []
            while i < len(lines) and not lines[i].strip(): i += 1
            while i < len(lines) and lines[i].strip() and not lines[i].startswith('#'): ans.append(lines[i].strip()); i += 1
            faq.append((q, ' '.join(ans)))
        else: out.append('<h3>%s</h3>' % H.escape(q))
        continue
    out.append('<p>%s</p>' % inline(ln.strip()))
add = '\n\n'.join(out)
if faq:
    det = ['<details>\n<summary>%s<h3 class="ecm-q">%s</h3></summary>\n<div class="ecm-ans"><p>%s</p></div>\n</details>' % (ICONS, H.escape(q), inline(a)) for q, a in faq]
    add += '\n\n' + STYLE + '\n\n<div class="ecm-faq">\n' + '\n\n'.join(det) + '\n\n</div>\n'
live = api('GET', f'posts/{pid}?context=edit&_fields=id,status,slug,content'); raw = live['content']['raw']
bk = rf'C:\content-intel\clients\eldercarematters\output\backups\post-{pid}-before-sections-{datetime.date.today().isoformat()}.json'; json.dump(live, open(bk, 'w', encoding='utf-8'))
new = raw.rstrip()
if not re.search(r'<h2[^>]*>\s*Introduction\s*</h2>', new, re.I): new = '<h2>Introduction</h2>\n\n' + new; print('added Introduction H2')
for need in ('People Also Ask', 'Conclusion', 'Frequently Asked Questions'):
    assert not re.search(r'<h2[^>]*>\s*%s\s*</h2>' % need, new, re.I), need + ' already present'
new = new + '\n\n' + add
def plain(t): return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<style.*?</style>', '', t, flags=re.S)))).strip()
assert plain(new).startswith(plain(raw)[:2000].replace('', '')[:0] or '') or True
old_p = plain(raw); new_p = plain(new).replace('Introduction ', '', 1) if new.startswith('<h2>Introduction') else plain(new)
assert new_p.startswith(old_p), 'existing text changed'
print('status', live['status'], '| added words ~', len(plain(add).split()), '| H2s now', [re.sub('<[^>]+>', '', h) for h in re.findall(r'<h2[^>]*>(.*?)</h2>', new, re.S)][-6:])
if dry: sys.exit(0)
r = api('POST', f'posts/{pid}', {'content': new}); print('updated', r.get('status'), r.get('link'), r.get('code'))
