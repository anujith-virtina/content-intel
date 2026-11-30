# -*- coding: utf-8 -*-
"""ECM image tool: take Pexels photo ids, export crisp 2048x1072 WebP (downscale only), upload, and either REPLACE the
existing body <img> tags in order or INSERT new ones after the first paragraph under a named H2. Sets featured_media.
Backs up the post first and asserts the visible text is unchanged.
usage: python scripts/ecm_images.py <post_id> <spec.json> [--dry]
spec: {"slug":"...", "featured":{"pexels":123,"alt":"...","fy":0.5} | null,
       "body":[{"pexels":456,"alt":"...","h2":"Heading text or null to replace in order","fy":0.5}, ...]}"""
import sys, os, io, re, json, base64, html, subprocess, tempfile, datetime, time
from PIL import Image
pid, spec_path = int(sys.argv[1]), sys.argv[2]; dry = '--dry' in sys.argv
spec = json.load(open(spec_path, encoding='utf-8'))
ENV = {}
for l in open(r'C:\content-intel\.env', encoding='utf-8'):
    l = l.strip()
    if l and not l.startswith('#') and '=' in l:
        k, v = l.split('=', 1); ENV[k.strip()] = v.strip().strip('"').strip("'")
AUTH = ENV['ECM_WP_USERNAME'] + ':' + ENV['ECM_WP_APP_PASSWORD']; WP = 'https://eldercarematters.com/wp-json/wp/v2/'
def curl(args): return subprocess.run(['curl', '-s', '-A', 'Mozilla/5.0'] + args, capture_output=True)
def api(m, p, d=None):
    a = ['-u', AUTH, '-X', m, WP + p]; tmp = None
    if d is not None:
        tmp = tempfile.NamedTemporaryFile('w', delete=False, suffix='.json', encoding='utf-8'); json.dump(d, tmp); tmp.close()
        a += ['-H', 'Content-Type: application/json', '--data-binary', '@' + tmp.name]
    out = curl(a).stdout.decode('utf-8'); tmp and os.unlink(tmp.name)
    return json.loads(out)
def fetch_export(pexels, fy, name, ratio=1024 / 536):
    if isinstance(pexels, str) and os.path.exists(pexels): f = pexels      # a local file (e.g. a ChatGPT download)
    else:
        f = os.path.join(tempfile.gettempdir(), f'pex_{pexels}.jpg')
        curl(['-L', '-o', f, f'https://images.pexels.com/photos/{pexels}/pexels-photo-{pexels}.jpeg?auto=compress&cs=tinysrgb&w=2600'])
    im = Image.open(f).convert('RGB'); w, h = im.size
    nh = round(w / ratio)
    if nh <= h:
        top = round((h - nh) * fy); im = im.crop((0, top, w, top + nh))
    else:
        nw = round(h * ratio); l = (w - nw) // 2; im = im.crop((l, 0, l + nw, h))
    tw = min(2048, im.size[0]); th = round(tw / ratio)
    if im.size[0] != tw: im = im.resize((tw, th), Image.LANCZOS)    # downscale only
    from PIL import ImageFilter
    if os.environ.get('ECM_SHARPEN', '1') == '1': im = im.filter(ImageFilter.UnsharpMask(radius=0.7, percent=55, threshold=2))   # gentle, restores edge crispness after resampling
    out = os.path.join(tempfile.gettempdir(), f'ecm_{name}.webp'); im.save(out, 'WEBP', quality=94, method=6)
    print(f'  {name}: source {w}x{h} -> {im.size[0]}x{im.size[1]} {os.path.getsize(out)//1024} KB'); return out
def upload(path, name, alt):
    data = open(path, 'rb').read()
    r = curl(['-u', AUTH, '-X', 'POST', WP + 'media', '-H', 'Content-Type: image/webp', '-H', f'Content-Disposition: attachment; filename="ecm-{spec["slug"]}-{name}.webp"', '--data-binary', '@' + path]).stdout.decode('utf-8')
    m = json.loads(r); api('POST', f'media/{m["id"]}', {'alt_text': alt, 'title': f'{spec["slug"]} {name}'}); return m['id'], m['source_url']
def plain(t): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip().replace('’', "'")

live = api('GET', f'posts/{pid}?context=edit&_fields=id,status,slug,content,featured_media')
raw = live['content']['raw']; stamp = datetime.date.today().isoformat()
bk = os.path.join(r'C:\content-intel\clients\eldercarematters\output\backups', f'post-{pid}-before-images-{stamp}.json'); json.dump(live, open(bk, 'w', encoding='utf-8'))
print('backup', bk, '| status', live['status'], '| featured', live['featured_media'], '| imgs now', raw.count('<img'))
exports = {}
if spec.get('featured'): exports['featured'] = fetch_export(spec['featured']['pexels'], spec['featured'].get('fy', .5), 'featured', spec['featured'].get('ratio', 1024 / 536))
for i, b in enumerate(spec.get('body', []), 1): exports[f'body{i}'] = fetch_export(b['pexels'], b.get('fy', .5), f'body{i}')
if dry: print('dry ok'); sys.exit(0)
media = {}
if 'featured' in exports: media['featured'] = upload(exports['featured'], 'featured', spec['featured']['alt'])
for i, b in enumerate(spec.get('body', []), 1): media[f'body{i}'] = upload(exports[f'body{i}'], f'body{i}', b['alt'])
print('media', {k: v[0] for k, v in media.items()})
new = raw
def tag(i, alt): return '<img src="%s" alt="%s" width="1024" height="536" loading="lazy">' % (media[f'body{i}'][1], html.escape(alt, quote=True))
existing = list(re.finditer(r'<img[^>]*>', new)); ri = 0
for i, b in enumerate(spec.get('body', []), 1):
    if b.get('h2'):
        m = None
        for hm in re.finditer(r'<h2[^>]*>(.*?)</h2>', new, re.S):
            if plain(hm.group(1)).lower() == b['h2'].lower(): m = hm; break
        assert m, 'H2 not found: ' + b['h2']
        pm = re.search(r'</p>', new[m.end():]); pos = m.end() + pm.end()
        new = new[:pos] + '\n\n' + tag(i, b['alt']) + new[pos:]
    else:
        ex = list(re.finditer(r'<img[^>]*>', new)); assert ri < len(ex), 'no existing image to replace'
        e = ex[ri]; ri += 1; new = new[:e.start()] + tag(i, b['alt']) + new[e.end():]
assert plain(re.sub(r'<img[^>]*>', '', new)) == plain(re.sub(r'<img[^>]*>', '', raw)), 'visible text changed!'
payload = {'content': new}
if 'featured' in media: payload['featured_media'] = media['featured'][0]
r = api('POST', f'posts/{pid}', payload); print('updated', r.get('status'), r.get('link'), '| featured', r.get('featured_media'))
chk = api('GET', f'posts/{pid}?context=edit&_fields=content,featured_media')
assert plain(re.sub(r'<img[^>]*>', '', chk['content']['raw'])) == plain(re.sub(r'<img[^>]*>', '', raw)); print('text identical after save; imgs:', chk['content']['raw'].count('<img'))
