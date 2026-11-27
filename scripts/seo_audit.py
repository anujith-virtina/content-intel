import json, re, subprocess, sys, html
from urllib.parse import urlparse

ENV = {}
for line in open(r'C:\content-intel\.env', encoding='utf-8'):
    if '=' in line and not line.startswith('#'):
        k, v = line.strip().split('=', 1)
        ENV[k] = v.strip().strip('"').strip("'")

SITES = {
    'ecm': ('https://eldercarematters.com', 'ECM_WP', 284775),
    'virtina': ('https://virtina.com', 'WP', 44291),
    'chatsku': ('https://chatsku.com', 'CHATSKU_WP', 4515),
    'impelhub': ('https://impelhub.com', 'IMPELHUB_WP', 12561),
}

def curl(url, auth=None, head=False):
    cmd = ['curl', '-s', '-A', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36', '--max-time', '40']
    if auth:
        import base64
        cmd += ['-H', 'Authorization: Basic ' + base64.b64encode(auth.encode()).decode()]
    if head:
        cmd += ['-o', '/dev/null', '-w', '%{http_code}', '-L', '--max-redirs', '0', url]
        cmd = [c for c in cmd if c not in ('-L', '--max-redirs', '0')]
        return subprocess.run(cmd, capture_output=True, text=True).stdout
    cmd.append(url)
    return subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8').stdout

def text(h):
    return html.unescape(re.sub(r'<[^>]+>', ' ', h))

out = {}
for key in (sys.argv[1:] or SITES):
    base, pre, pid = SITES[key]
    auth = ENV[pre + '_USERNAME'] + ':' + ENV[pre + '_APP_PASSWORD']
    p = json.loads(curl(f'{base}/wp-json/wp/v2/posts/{pid}?context=edit', auth))
    c = p['content']['rendered']
    meta = p.get('meta', {}) or {}
    yh = p.get('yoast_head_json') or {}
    body = re.sub(r'<script.*?</script>|<style.*?</style>', '', c, flags=re.S)
    words = len(text(body).split())
    h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    h2 = [text(x).strip() for x in re.findall(r'<h2[^>]*>(.*?)</h2>', body, re.S)]
    h3 = re.findall(r'<h3[^>]*>', body)
    imgs = re.findall(r'<img[^>]*>', body)
    noalt = [i for i in imgs if not re.search(r'alt="[^"]{10,}"', i)]
    links = re.findall(r'<a[^>]+href="([^"#]+)"', body)
    host = urlparse(base).netloc.replace('www.', '')
    internal = sorted({l for l in links if host in l})
    external = sorted({l for l in links if l.startswith('http') and host not in l})
    first_p = text((re.findall(r'<p[^>]*>(.*?)</p>', body, re.S) or [''])[0])[:200]
    ld = re.findall(r'application/ld\+json', c)
    bad = []
    for l in internal + external:
        code = curl(l, head=True)
        if code != '200': bad.append((code, l))
    feat = p.get('featured_media')
    falt = ''
    if feat:
        m = json.loads(curl(f'{base}/wp-json/wp/v2/media/{feat}?context=edit', auth))
        falt = m.get('alt_text', '')
    out[key] = dict(
        id=pid, status=p['status'], title=p['title']['raw'], title_len=len(p['title']['raw']),
        slug=p['slug'], excerpt=len(p['excerpt']['raw']), cats=p['categories'], author=p['author'],
        yoast_title=meta.get('_yoast_wpseo_title') or yh.get('title'),
        yoast_desc=meta.get('_yoast_wpseo_metadesc') or yh.get('description'),
        focuskw=meta.get('_yoast_wpseo_focuskw'),
        words=words, h1_in_body=len(h1), h2=h2, h3=len(h3),
        images=len(imgs), images_missing_alt=len(noalt), featured=feat, featured_alt_len=len(falt),
        internal=len(internal), external=len(external), bad_links=bad,
        first_para=first_p, jsonld_blocks=len(ld), has_table='<table' in body,
        has_faq=any('faq' in x.lower() or 'question' in x.lower() for x in h2),
    )
print(json.dumps(out, indent=1, ensure_ascii=False))
