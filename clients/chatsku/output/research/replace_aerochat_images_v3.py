import json, os, subprocess, tempfile, io, re, random, html
from PIL import Image

ENV = {}
for l in open(r'C:\content-intel\.env', encoding='utf-8'):
    l = l.strip()
    if l and not l.startswith('#') and '=' in l:
        k, v = l.split('=', 1); ENV[k.strip()] = v.strip().strip('"').strip("'")
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'
AUTH = ENV['CHATSKU_WP_USERNAME'] + ':' + ENV['CHATSKU_WP_APP_PASSWORD']
WP = 'https://chatsku.com/wp-json'
TMP = tempfile.gettempdir()
D = r'C:\content-intel\clients\chatsku\output\images-chatsku-vs-aerochat'
PID = 4326
DRY = '--dry' in os.sys.argv

def curl(args):
    r = subprocess.run(['curl', '-s', '-u', AUTH, '-A', UA] + args, capture_output=True, text=True, encoding='utf-8')
    try: return json.loads(r.stdout)
    except Exception: raise SystemExit('bad response: ' + r.stdout[:400])

def post_json(path, data):
    f = os.path.join(TMP, 'aero_push2.json'); json.dump(data, open(f, 'w', encoding='utf-8'))
    return curl(['-X', 'POST', '-H', 'Content-Type: application/json', '--data-binary', '@' + f, WP + path])

FEATURED_ALT = 'Two laptop screens: a support chat answering where is my order, and a catalog chat answering a stainless 300 psi question'
SLOTS = [
 ('AEZ-1', 'b0de1eb', 'A support inbox with order status, returns and shipping beside a catalog search card with part number, material and pressure fields', 'support-vs-catalog-screens'),
 ('AEZ-2', '54e5476', 'A connect your store screen with content pages beside an upload catalog screen with PDF and Excel file icons', 'setup-screens'),
 ('AEZ-3', 'af2cd76', 'A chat reply flagged as a wrong answer beside a product record with an edit product button and an answer fixed check', 'fix-answer-screens'),
 ('AEZ-4', '5836024', 'A retail price table beside a contractor price table showing lower prices for the same three brass fittings', 'price-list-screens'),
 ('AEZ-5', '60110f6', 'A buyer chat asking for 50 units with a request a quote button beside a team inbox new quote request with review and send', 'quote-screens'),
 ('AEZ-6', 'f30446f', 'A support screen listing orders and returns beside a catalog screen listing part numbers and specs, linked by amber arrows', 'choose-both-screens'),
]
for a in [FEATURED_ALT] + [s[2] for s in SLOTS]: assert 80 <= len(a) <= 150, (len(a), a)

live = curl([WP + '/wp/v2/posts/%d?context=edit&_fields=meta,content,featured_media,status' % PID])
assert live['status'] == 'publish'
bk = r'C:\content-intel\clients\chatsku\output\research\post-4326-before-replace-2026-11-17.json'
if not os.path.exists(bk): json.dump(live, open(bk, 'w', encoding='utf-8'))
ed = json.loads(live['meta']['_elementor_data'])

def col(n, cid):
    for e in n:
        if e.get('id') == cid: return e
        r = col(e.get('elements', []), cid)
        if r: return r

removed = 0
def strip_images(n):
    global removed
    for e in n:
        els = e.get('elements', [])
        keep = []
        for c in els:
            if c.get('widgetType') == 'image': removed += 1
            else: keep.append(c)
        e['elements'] = keep
        strip_images(keep)
strip_images(ed)
print('old image widgets removed:', removed)

def newid(): return ''.join(random.choice('0123456789abcdef') for _ in range(7))

def upload(fn, data, alt):
    f = os.path.join(TMP, fn); open(f, 'wb').write(data)
    m = curl(['-X', 'POST', '-H', 'Content-Type: image/jpeg', '-H', 'Content-Disposition: attachment; filename="%s"' % fn, '--data-binary', '@' + f, WP + '/wp/v2/media'])
    return post_json('/wp/v2/media/%d' % m['id'], {'alt_text': alt, 'title': fn[:-4]})

# featured: crop to 2.6:1 (theme crops the hero to about 2.4:1), native pixels
im = Image.open(os.path.join(D, 'AEZ-F.png')).convert('RGB'); w, h = im.size; ratio = 2.6
if w / h > ratio:
    nw = round(h * ratio); l = (w - nw) // 2; im = im.crop((l, 0, l + nw, h))
else:
    nh = round(w / ratio); t = (h - nh) // 2; im = im.crop((0, t, w, t + nh))
buf = io.BytesIO(); im.save(buf, 'JPEG', quality=94, subsampling=0, optimize=True)
print('featured', im.size, len(buf.getvalue()) // 1024, 'KB')
if DRY:
    for c, cid, alt, stem in SLOTS:
        x = Image.open(os.path.join(D, c + '.png')); print(c, x.size, col(ed, cid)['elements'][-1]['widgetType'])
    raise SystemExit('dry ok')
fm = upload('chatsku-vs-aerochat-featured-screens.jpg', buf.getvalue(), FEATURED_ALT)
print('featured media', fm['id'])

for c, cid, alt, stem in SLOTS:
    x = Image.open(os.path.join(D, c + '.png')).convert('RGB')
    b = io.BytesIO(); x.save(b, 'JPEG', quality=94, subsampling=0, optimize=True)
    m = upload('chatsku-vs-aerochat-%s.jpg' % stem, b.getvalue(), alt)
    print(c, x.size, len(b.getvalue()) // 1024, 'KB -> media', m['id'])
    column = col(ed, cid)
    assert column and column['elType'] == 'column', cid
    assert column['elements'][-1]['widgetType'] in ('text-editor',), 'image must follow a text-editor'
    column['elements'].append({'id': newid(), 'elType': 'widget', 'settings': {
        'image': {'url': m['source_url'], 'id': m['id']}, 'image_size': 'full', 'align': 'center',
        'image_border_radius': {'unit': 'px', 'top': '12', 'right': '12', 'bottom': '12', 'left': '12', 'isLinked': True}},
        'elements': [], 'widgetType': 'image'})

raw = live['content']['raw']
def plain(t): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()
clean = re.sub(r'<img[^>]*/?>', '', raw)
assert plain(clean) == plain(raw)
r = post_json('/wp/v2/posts/%d' % PID, {'meta': {'_elementor_data': json.dumps(ed, ensure_ascii=False)}, 'content': clean, 'featured_media': fm['id']})
print('saved:', r.get('status'), r.get('link'), 'featured', r.get('featured_media'), r.get('code'), r.get('message'))
c = subprocess.run(['curl', '-s', '-u', AUTH, '-A', UA, '-X', 'DELETE', WP + '/elementor/v1/cache'], capture_output=True, text=True).stdout
print('cache:', c[:120])
