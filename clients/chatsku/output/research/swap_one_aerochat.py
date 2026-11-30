import json, os, subprocess, tempfile, io, sys
from PIL import Image
code, match, stem, alt = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
assert 80 <= len(alt) <= 150, len(alt)
ENV = {}
for l in open(r'C:\content-intel\.env', encoding='utf-8'):
    l = l.strip()
    if l and not l.startswith('#') and '=' in l:
        k, v = l.split('=', 1); ENV[k.strip()] = v.strip().strip('"').strip("'")
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'
auth = ENV['CHATSKU_WP_USERNAME'] + ':' + ENV['CHATSKU_WP_APP_PASSWORD']; WP = 'https://chatsku.com/wp-json'; T = tempfile.gettempdir()
def curl(a): return json.loads(subprocess.run(['curl', '-s', '-u', auth, '-A', UA] + a, capture_output=True, text=True, encoding='utf-8').stdout)
def pj(path, d):
    f = os.path.join(T, 'swap1.json'); json.dump(d, open(f, 'w', encoding='utf-8'))
    return curl(['-X', 'POST', '-H', 'Content-Type: application/json', '--data-binary', '@' + f, WP + path])
live = curl([WP + '/wp/v2/posts/4326?context=edit&_fields=meta'])
json.dump(live, open(r'C:\content-intel\clients\chatsku\output\research\post-4326-before-swap-%s.json' % stem, 'w', encoding='utf-8'))
ed = json.loads(live['meta']['_elementor_data'])
im = Image.open(r'C:\content-intel\clients\chatsku\output\images-chatsku-vs-aerochat\%s.png' % code).convert('RGB')
b = io.BytesIO(); im.save(b, 'JPEG', quality=94, subsampling=0, optimize=True)
fn = 'chatsku-vs-aerochat-%s.jpg' % stem; f = os.path.join(T, fn); open(f, 'wb').write(b.getvalue())
m = curl(['-X', 'POST', '-H', 'Content-Type: image/jpeg', '-H', 'Content-Disposition: attachment; filename="%s"' % fn, '--data-binary', '@' + f, WP + '/wp/v2/media'])
m = pj('/wp/v2/media/%d' % m['id'], {'alt_text': alt, 'title': fn[:-4]})
n = 0
def walk(x):
    global n
    for e in x:
        if e.get('widgetType') == 'image' and match in e['settings']['image']['url']:
            e['settings']['image'] = {'url': m['source_url'], 'id': m['id']}; n += 1
        walk(e.get('elements', []))
walk(ed); assert n == 1, n
r = pj('/wp/v2/posts/4326', {'meta': {'_elementor_data': json.dumps(ed, ensure_ascii=False)}})
print('saved', r.get('status'), 'media', m['id'], im.size)
subprocess.run(['curl', '-s', '-u', auth, '-A', UA, '-X', 'DELETE', WP + '/elementor/v1/cache'], capture_output=True)
