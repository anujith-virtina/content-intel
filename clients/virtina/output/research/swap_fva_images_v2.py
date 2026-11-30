import json, os, io, re, subprocess, tempfile, html
from PIL import Image, ImageDraw, ImageFilter

ENV = {}
for l in open(r'C:\content-intel\.env', encoding='utf-8'):
    l = l.strip()
    if l and not l.startswith('#') and '=' in l:
        k, v = l.split('=', 1); ENV[k.strip()] = v.strip().strip('"').strip("'")
AUTH = ENV['WP_USERNAME'] + ':' + ENV['WP_APP_PASSWORD']
WP = 'https://virtina.com/wp-json/wp/v2'; PID = 44163; T = tempfile.gettempdir()
D = r'C:\content-intel\clients\virtina\output\images-freelancer-vs-agency-v2'

def curl(a):
    r = subprocess.run(['curl', '-s', '-u', AUTH, '-A', 'Mozilla/5.0'] + a, capture_output=True, text=True, encoding='utf-8').stdout
    return json.loads(r)
def pj(path, d):
    f = os.path.join(T, 'fva2.json'); json.dump(d, open(f, 'w', encoding='utf-8'))
    return curl(['-X', 'POST', '-H', 'Content-Type: application/json', '--data-binary', '@' + f, WP + path])

ALTS = {
 'featured': 'A shop owner at her counter compares a thin one-page proposal with a thick stapled proposal booklet beside her laptop',
 'body1': 'Three web specialists work side by side at one long table, each on a different screen with code, a shop mockup and test results',
 'body2': "A store owner's hand rests on an hourly timesheet beside a calculator and a second project scope checklist on a desk",
 'body3': 'A shop owner on the phone at closing time worries over a laptop with a red error banner and an empty stool beside it',
}
for k, a in ALTS.items(): assert 80 <= len(a) <= 150, (k, len(a))

live = curl([WP + '/posts/%d?context=edit&_fields=content,featured_media,status' % PID])
assert live['status'] == 'publish'
json.dump(live, open(r'C:\content-intel\clients\virtina\output\research\post-44163-before-v2-images.json', 'w', encoding='utf-8'))
raw = live['content']['raw']

def plain(t): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()

def jpeg(im):
    b = io.BytesIO(); im.save(b, 'JPEG', quality=94, subsampling=0, optimize=True); return b.getvalue()

def upload(fn, data, alt):
    f = os.path.join(T, fn); open(f, 'wb').write(data)
    m = curl(['-X', 'POST', '-H', 'Content-Type: image/jpeg', '-H', 'Content-Disposition: attachment; filename="%s"' % fn, '--data-binary', '@' + f, WP + '/media'])
    return pj('/media/%d' % m['id'], {'alt_text': alt, 'title': fn[:-4]})

# featured: crop to 2.617:1 (native pixels), Virtina logo pill bottom-right
im = Image.open(os.path.join(D, 'VNS-F.png')).convert('RGB'); w, h = im.size; ratio = 2.617
if w / h > ratio:
    nw = round(h * ratio); l = (w - nw) // 2; im = im.crop((l, 0, l + nw, h))
else:
    nh = round(w / ratio); t = (h - nh) // 2; im = im.crop((0, t, w, t + nh))
w, h = im.size
logo = Image.open(r'C:\content-intel\social\brand\virtina-logo.webp').convert('RGBA')
pw = round(w * 0.1375); ph = round(w * 83 / 2000); lw = round(pw * 0.85); lh = round(logo.height * lw / logo.width)
if lh > ph * 0.8: lh = round(ph * 0.8); lw = round(logo.width * lh / logo.height)
logo = logo.resize((lw, lh), Image.LANCZOS)
x = w - round(w * 0.016) - pw; y = h - round(h * 0.036) - ph
sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x, y + 3, x + pw, y + ph + 3), radius=ph // 2, fill=(0, 0, 0, 70)); sh = sh.filter(ImageFilter.GaussianBlur(4))
ov = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(ov).rounded_rectangle((x, y, x + pw, y + ph), radius=ph // 2, fill=(255, 255, 255, 237))
base = im.convert('RGBA'); base.alpha_composite(sh); base.alpha_composite(ov); base.alpha_composite(logo, (x + (pw - lw) // 2, y + (ph - lh) // 2))
feat = base.convert('RGB'); print('featured', feat.size)
fm = upload('freelancer-vs-agency-woocommerce-featured-v2.jpg', jpeg(feat), ALTS['featured'])

new = raw
for slot, code in (('body1', 'VNS-1'), ('body2', 'VNS-2'), ('body3', 'VNS-3')):
    x0 = Image.open(os.path.join(D, code + '.png')).convert('RGB')
    w0, h0 = x0.size; r0 = 860 / 452
    if w0 / h0 > r0:
        nw = round(h0 * r0); l = (w0 - nw) // 2; x0 = x0.crop((l, 0, l + nw, h0))
    else:
        nh = round(w0 / r0); t = (h0 - nh) // 2; x0 = x0.crop((0, t, w0, t + nh))
    m = upload('freelancer-vs-agency-woocommerce-%s-v2.jpg' % slot, jpeg(x0), ALTS[slot])
    print(slot, x0.size, '-> media', m['id'])
    pat = re.compile(r'<img\b[^>]*woocommerce-%s\.jpg[^>]*>' % slot)
    mm = pat.findall(new); assert len(mm) == 1, (slot, len(mm))
    tag = ('<img alt="%s" data-id="%d" width="860" height="452" loading="lazy" src="%s" style="width:100%%;height:auto;border-radius:12px;display:block;">'
           % (html.escape(ALTS[slot]), m['id'], m['source_url']))
    new = new.replace(mm[0], tag)
assert plain(re.sub(r'<img[^>]*>', '', new)) == plain(re.sub(r'<img[^>]*>', '', raw)), 'visible text changed'
r = pj('/posts/%d' % PID, {'content': new, 'featured_media': fm['id']})
print('saved:', r.get('status'), r.get('link'), 'featured', r.get('featured_media'), r.get('code'), r.get('message'))
