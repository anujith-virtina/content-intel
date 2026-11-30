# -*- coding: utf-8 -*-
"""Push an ECM draft (already built to HTML by build_ecm_generic.py) to WordPress as a DRAFT.
Text only: images are added afterwards with scripts/ecm_images.py.

usage: python push_ecm_generic.py <draft-basename> <cat,cat,...> [--dry-run] [--skip-links]
Reads title, slug, meta_title, meta_description from the markdown frontmatter.
Steps: QA gate (qa_ecm_draft.py) -> strip comments -> live link check -> create or update draft -> Yoast read-back.
"""
import os, sys, json, re, html, base64, time, urllib.request, urllib.error, subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.abspath(os.path.join(ROOT, '..', '..', '..', '..'))
D = os.path.join(PROJ, 'clients', 'eldercarematters', 'output', 'drafts')
base = sys.argv[1]; CATS = [int(x) for x in sys.argv[2].split(',')]
MD = os.path.join(D, base + '.md'); DRAFT = os.path.join(D, base + '.html')
STATE = os.path.join(ROOT, base + '_push_state.json')

fm = open(MD, encoding='utf-8').read().split('\n---\n', 1)[0]
def field(k):
    m = re.search(r'^%s:\s*(.*)$' % k, fm, re.M)
    return m.group(1).strip().strip('"') if m else ''
TITLE, SLUG, YT, YD = field('title'), field('slug'), field('meta_title'), field('meta_description')
assert TITLE and SLUG and YT and YD, 'frontmatter incomplete'
assert 120 <= len(YD) <= 160, 'meta description %d chars' % len(YD)

env = {}
for line in open(os.path.join(PROJ, '.env'), encoding='utf-8'):
    line = line.strip()
    if '=' in line and not line.startswith('#'):
        k, v = line.split('=', 1); env[k] = v.strip().strip('"')
AUTH = base64.b64encode(f"{env['ECM_WP_USERNAME']}:{env['ECM_WP_APP_PASSWORD']}".encode()).decode()
BASE = "https://eldercarematters.com/wp-json/wp/v2/"

def api(path, method="GET", payload=None, tries=5):
    data = json.dumps(payload).encode() if payload is not None else None
    delay = 10
    for n in range(1, tries + 1):
        r = urllib.request.Request(BASE + path, data=data, method=method, headers={
            'Authorization': 'Basic ' + AUTH, 'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0'})
        try:
            with urllib.request.urlopen(r, timeout=90) as f:
                return json.loads(f.read().decode())
        except urllib.error.HTTPError as e:
            if e.code in (429, 403, 503) and n < tries:
                print(f"    {e.code} from Wordfence, backing off {delay}s ({n}/{tries})"); time.sleep(delay); delay *= 2; continue
            raise

print('[1] QA gate for', base)
q = subprocess.run([sys.executable, os.path.join(PROJ, 'qa_ecm_draft.py'), DRAFT], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(q.stdout[-3500:] if q.stdout else '(no output)')
if q.returncode != 0:
    print('ABORT: QA failed.'); sys.exit(1)

content = open(DRAFT, encoding='utf-8').read()
content = re.sub(r'<!-- FEATURED IMAGE:.*?-->\s*', '', content, flags=re.S)
content = re.sub(r'<!--.*?-->', '', content, flags=re.S).strip()
content = re.sub('\n{3,}', '\n\n', content)
if re.search(r'/wp/v2/|context=edit', content):
    print('ABORT: REST path in body (Wordfence).'); sys.exit(1)

print('[2] link check')
links = [] if '--skip-links' in sys.argv else re.findall(r'<a\s[^>]*href=["\'](https?://[^"\']+)["\']', content)
bad = []
for u in sorted(set(links)):
    try:
        rq = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        with urllib.request.urlopen(rq, timeout=45) as f:
            final, code = f.geturl(), f.status
            t = re.search(r'<title[^>]*>(.*?)</title>', f.read().decode('utf-8', 'replace'), re.S | re.I)
        title = html.unescape(re.sub(r'\s+', ' ', t.group(1))).strip() if t else '?'
        home = final.rstrip('/') == 'https://eldercarematters.com'
        flag = 'DEAD->home' if home else ('REDIRECT' if final.rstrip('/') != u.rstrip('/') else 'ok')
        if home: bad.append((u, 'redirects to homepage'))
        print(f'    {flag:11} {code} {u}\n                -> {title[:70]}')
    except Exception as e:
        bad.append((u, str(e))); print(f'    ERROR       {u} :: {e}')
    time.sleep(5)
if bad:
    print('ABORT: link failures:'); [print('   ', u, r) for u, r in bad]; sys.exit(1)
if '--dry-run' in sys.argv:
    print('DRY RUN ok. Nothing pushed.'); sys.exit(0)

if links: time.sleep(15)
st = json.load(open(STATE)) if os.path.exists(STATE) else {}
pid = st.get('post_id')
payload = {"title": TITLE, "slug": SLUG, "content": content, "status": "draft", "author": 6068, "categories": CATS,
           "meta": {"_yoast_wpseo_title": YT, "_yoast_wpseo_metadesc": YD}}
if pid:
    live = api(f"posts/{pid}?context=edit&_fields=id,status")
    if live['status'] != 'draft': payload.pop('status')
    post = api(f"posts/{pid}", 'POST', payload)
else:
    post = api("posts", 'POST', payload)
pid = post['id']
st.update({'post_id': pid, 'status': post['status'], 'slug': post['slug'], 'link': post['link']})
json.dump(st, open(STATE, 'w'), indent=1)
print(f"[3] post {pid} status={post['status']} slug={post['slug']}")
print(f"    EDIT: https://eldercarematters.com/wp-admin/post.php?post={pid}&action=edit")
chk = api(f"posts/{pid}?context=edit&_fields=id,meta")
m = chk.get('meta', {}) or {}
print('[4] yoast title persisted =', m.get('_yoast_wpseo_title') == YT, '| desc persisted =', m.get('_yoast_wpseo_metadesc') == YD)
if not (m.get('_yoast_wpseo_title') == YT and m.get('_yoast_wpseo_metadesc') == YD):
    print('    -> Yoast needs manual entry:'); print('       title:', YT); print('       desc :', YD)
print('DONE (draft).')
