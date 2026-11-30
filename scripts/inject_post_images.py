"""Insert images into an already-published post WITHOUT touching its text.
Backs up the content first, uploads images (native pixels, crop only, never resized), puts each body image INSIDE the
section box that holds the named H2, sets the featured image, and checks the visible text is unchanged.

Usage: python scripts/inject_post_images.py <client> <post_id> <spec.json> [--dry]
spec.json: {"folder": "...", "alts": {"featured": "...", "body1": "...", ...},
            "slots": {"body1": "H2 text", ...}, "slug": "...", "featured_ratio": 2.617, "logo": true|false,
            "body_ratio": [860, 452], "img_style": "..."}
"""
import sys, os, io, re, json, base64, html, urllib.request, datetime
sys.path.insert(0, r'C:\content-intel\clients\chatsku\output\research')
import curlshim  # Cloudflare blocks Python TLS, curl passes
from PIL import Image, ImageDraw, ImageFilter

client, pid, spec_path = sys.argv[1], int(sys.argv[2]), sys.argv[3]
dry = '--dry' in sys.argv
spec = json.load(open(spec_path, encoding='utf-8'))
ENV = {}
for line in open(r'C:\content-intel\.env', encoding='utf-8'):
    line = line.strip()
    if line and not line.startswith('#') and '=' in line:
        k, v = line.split('=', 1); ENV[k.strip()] = v.strip().strip('"').strip("'")
CFG = {'chatsku': ('https://chatsku.com/wp-json/wp/v2', 'CHATSKU_WP_USERNAME', 'CHATSKU_WP_APP_PASSWORD'),
       'virtina': ('https://virtina.com/wp-json/wp/v2', 'WP_USERNAME', 'WP_APP_PASSWORD')}[client]
WP = CFG[0]
H = {'Authorization': 'Basic ' + base64.b64encode(f"{ENV[CFG[1]]}:{ENV[CFG[2]]}".encode()).decode(), 'User-Agent': 'Mozilla/5.0'}
def call(path, method='GET', data=None, raw=None, headers=None):
    hh = {**H, **(headers or {})}
    body = raw if raw is not None else (json.dumps(data).encode() if data is not None else None)
    if data is not None: hh['Content-Type'] = 'application/json'
    return json.load(urllib.request.urlopen(urllib.request.Request(WP + path, data=body, method=method, headers=hh), timeout=120))

live = call(f'/posts/{pid}?context=edit&_fields=id,status,slug,content,featured_media,meta,modified')
raw = live['content']['raw']
stamp = datetime.date.today().isoformat()
bk = os.path.join(r'C:\content-intel\clients', client, 'output', 'research', f'post-{pid}-before-images-{stamp}.json')
json.dump(live, open(bk, 'w', encoding='utf-8'))
print('backup:', bk, '| status', live['status'], '| featured', live['featured_media'], '| imgs now', raw.count('<img'))
assert live['status'] in ('publish', 'draft')   # draft allowed so images can go in before publishing

def plain(t): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()

def prep(slot):
    folder = spec['folder']
    im = Image.open(os.path.join(folder, f'{slot}-raw.png')).convert('RGB'); w, h = im.size
    if slot == 'featured':
        ratio = spec.get('featured_ratio', 2.617)
        if w / h > ratio:
            nw = round(h * ratio); l = (w - nw) // 2; im = im.crop((l, 0, l + nw, h))
        else:
            nh = round(w / ratio); t = (h - nh) // 2; im = im.crop((0, t, w, t + nh))
        if spec.get('logo'):
            w, h = im.size
            logo = Image.open(r'C:\content-intel\social\brand\virtina-logo.webp').convert('RGBA')
            pw = round(w * 0.1375); ph = round(w * 83 / 2000); lw = round(pw * 0.85); lh = round(logo.height * lw / logo.width)
            if lh > ph * 0.8: lh = round(ph * 0.8); lw = round(logo.width * lh / logo.height)
            logo = logo.resize((lw, lh), Image.LANCZOS)
            x = w - round(w * 0.016) - pw; y = h - round(h * 0.036) - ph
            sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x, y + 3, x + pw, y + ph + 3), radius=ph // 2, fill=(0, 0, 0, 70)); sh = sh.filter(ImageFilter.GaussianBlur(4))
            ov = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(ov).rounded_rectangle((x, y, x + pw, y + ph), radius=ph // 2, fill=(255, 255, 255, 237))
            base = im.convert('RGBA'); base.alpha_composite(sh); base.alpha_composite(ov); base.alpha_composite(logo, (x + (pw - lw) // 2, y + (ph - lh) // 2))
            im = base.convert('RGB')
        if spec.get('pad_to'):  # pad vertically with the scene's own edge colours so a hard-cropped hero copy never trims content
            import numpy as np
            w0, h0 = im.size; HH = round(w0 / spec['pad_to']); padv = max(0, (HH - h0) // 2); FADE = 56; strip = 36
            if padv:
                tf = im.crop((0, 0, w0, strip)).resize((w0, padv + FADE), Image.LANCZOS).filter(ImageFilter.GaussianBlur(18))
                bf = im.crop((0, h0 - strip, w0, h0)).resize((w0, padv + FADE), Image.LANCZOS).filter(ImageFilter.GaussianBlur(18))
                cv = Image.new('RGB', (w0, h0 + 2 * padv)); cv.paste(tf, (0, 0)); cv.paste(bf, (0, h0 + 2 * padv - padv - FADE))
                a = np.ones((h0, 1), dtype=np.float32); ramp = np.linspace(0, 1, FADE, dtype=np.float32) ** 1.2
                a[:FADE, 0] = ramp; a[h0 - FADE:, 0] = ramp[::-1]
                cv.paste(im, (0, padv), Image.fromarray((np.repeat(a, w0, axis=1) * 255).astype('uint8'), 'L')); im = cv
    else:
        br = spec.get('body_ratio', [860, 452]); ratio = br[0] / br[1]
        if w / h > ratio:
            nw = round(h * ratio); l = (w - nw) // 2; im = im.crop((l, 0, l + nw, h))
        else:
            nh = round(w / ratio); t = (h - nh) // 2; im = im.crop((0, t, w, t + nh))
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=94, subsampling=0, optimize=True)
    print(f'  {slot}: {im.size[0]}x{im.size[1]} {len(buf.getvalue())//1024} KB')
    return buf.getvalue()

def upload(slot, data):
    m = call('/media', 'POST', raw=data, headers={'Content-Type': 'image/jpeg', 'Content-Disposition': f'attachment; filename="{spec["slug"]}-{slot}.jpg"'})
    m = call(f"/media/{m['id']}", 'POST', data={'alt_text': spec['alts'][slot], 'title': f"{spec['slug']} {slot}"})
    return m['id'], m['source_url']

def box_bounds(content, h2_text):
    """Return (start, end_of_inner) of the section box (div) containing the H2 whose text equals h2_text."""
    for m in re.finditer(r'<h2[^>]*>(.*?)</h2>', content, re.S):
        if plain(m.group(1)) == h2_text:
            # walk back to the opening <div of the enclosing box
            depth = 0; i = m.start(); pos = None
            for mm in reversed(list(re.finditer(r'</?div\b', content[:m.start()]))):
                if mm.group(0) == '</div': depth += 1
                else:
                    if depth == 0: pos = mm.start(); break
                    depth -= 1
            assert pos is not None, 'no enclosing box'
            d = 0
            for mm in re.finditer(r'</?div\b', content[pos:]):
                d += 1 if mm.group(0) == '<div' else -1
                if d == 0: return pos, pos + mm.start()   # index of the closing </div
    raise SystemExit(f'H2 not found: {h2_text}')

slots = ([] if spec.get('no_featured') else ['featured']) + list(spec['slots'].keys())
datas = {s: prep(s) for s in slots}
if dry: print('dry run ok'); sys.exit(0)
media = {s: upload(s, datas[s]) for s in slots}
print('media:', {k: v[0] for k, v in media.items()})

new = raw
for slot, h2 in spec['slots'].items():
    mid, url = media[slot]
    _, close = box_bounds(new, h2)
    br = spec.get('body_ratio', [860, 452])
    tag = (f'<span style="display:block;margin:20px 0;"><img alt="{html.escape(spec["alts"][slot])}" data-id="{mid}" width="{br[0]}" height="{br[1]}" '
           f'loading="lazy" src="{url}" style="{spec.get("img_style", "width:100%;height:auto;border-radius:12px;display:block;")}"></span>')
    new = new[:close] + tag + new[close:]
assert plain(re.sub(r'<img[^>]*>', '', new)) == plain(raw), 'visible text changed!'
r = call(f'/posts/{pid}', 'POST', data=({'content': new} if spec.get('no_featured') else {'content': new, 'featured_media': media['featured'][0]}))
print('updated:', r['status'], r['link'], '| featured', r['featured_media'])
chk = call(f'/posts/{pid}?context=edit&_fields=content,featured_media')
assert plain(re.sub(r'<img[^>]*>', '', chk['content']['raw'])) == plain(raw)
print('text identical after save; imgs:', chk['content']['raw'].count('<img'))
