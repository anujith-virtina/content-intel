import json, os, subprocess, tempfile, io, re, copy, random, string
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

def curl(args):
    r = subprocess.run(['curl', '-s', '-u', AUTH, '-A', UA] + args, capture_output=True, text=True, encoding='utf-8')
    try: return json.loads(r.stdout)
    except Exception: raise SystemExit('bad response: ' + r.stdout[:400])

def post_json(path, data):
    f = os.path.join(TMP, 'aero_push.json'); json.dump(data, open(f, 'w', encoding='utf-8'))
    return curl(['-X', 'POST', '-H', 'Content-Type: application/json', '--data-binary', '@' + f, WP + path])

SLOTS = [
 ('AER-1', '343158a', 'af2cd76', 'A warehouse operations manager corrects a row in a product spreadsheet beside an open parts catalog binder, smiling'),
 ('AER-2', 'c33079c', '5836024', 'A sales manager on the phone with a customer compares two different price lists on her desk in a parts warehouse office'),
 ('AER-3', '8a6848f', 'f30446f', 'A support lead and a catalog manager talk through a decision at a table with two laptops in a warehouse office'),
]
for _, _, _, alt in SLOTS: assert 80 <= len(alt) <= 150, (len(alt), alt)

live = curl([WP + '/wp/v2/posts/%d?context=edit&_fields=meta,content,featured_media,status' % PID])
assert live['status'] == 'publish'
json.dump(live, open(r'C:\content-intel\clients\chatsku\output\research\post-4326-before-images-2026-11-17.json', 'w', encoding='utf-8'))
ed = json.loads(live['meta']['_elementor_data'])
assert 'AER-' not in json.dumps(ed) and 'aerochat-warehouse' not in json.dumps(ed)

def col(n, cid):
    for e in n:
        if e.get('id') == cid: return e
        r = col(e.get('elements', []), cid)
        if r: return r

def newid(): return ''.join(random.choice('0123456789abcdef') for _ in range(7))

names = {'AER-1': 'aerochat-fix-wrong-answer', 'AER-2': 'aerochat-buyer-price-lists', 'AER-3': 'aerochat-choose-or-both'}
for code, sec, cid, alt in SLOTS:
    im = Image.open(os.path.join(D, code + '.png')).convert('RGB')
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=94, subsampling=0, optimize=True)
    fn = 'chatsku-vs-aerochat-%s.jpg' % names[code]
    f = os.path.join(TMP, fn); open(f, 'wb').write(buf.getvalue())
    m = curl(['-X', 'POST', '-H', 'Content-Type: image/jpeg', '-H', 'Content-Disposition: attachment; filename="%s"' % fn, '--data-binary', '@' + f, WP + '/wp/v2/media'])
    m = post_json('/wp/v2/media/%d' % m['id'], {'alt_text': alt, 'title': fn[:-4]})
    print(code, im.size, len(buf.getvalue()) // 1024, 'KB -> media', m['id'])
    column = col(ed, cid)
    assert column and column['elType'] == 'column', cid
    assert column['elements'][-1]['widgetType'] == 'text-editor', 'image must follow a text-editor'
    column['elements'].append({'id': newid(), 'elType': 'widget', 'settings': {
        'image': {'url': m['source_url'], 'id': m['id']}, 'image_size': 'full', 'align': 'center',
        'image_border_radius': {'unit': 'px', 'top': '12', 'right': '12', 'bottom': '12', 'left': '12', 'isLinked': True}},
        'elements': [], 'widgetType': 'image'})

r = post_json('/wp/v2/posts/%d' % PID, {'meta': {'_elementor_data': json.dumps(ed, ensure_ascii=False)}})
print('saved:', r.get('status'), r.get('link'), r.get('code'), r.get('message'))
c = subprocess.run(['curl', '-s', '-u', AUTH, '-A', UA, '-X', 'DELETE', WP + '/elementor/v1/cache'], capture_output=True, text=True).stdout
print('cache:', c[:120])
