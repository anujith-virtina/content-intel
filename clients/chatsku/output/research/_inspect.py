import sys, base64, json, urllib.request, re, html
sys.path.insert(0, '.')
import curlshim
ENV = {}
for line in open(r'C:\content-intel\.env', encoding='utf-8'):
    line = line.strip()
    if line and not line.startswith('#') and '=' in line:
        k, v = line.split('=', 1); ENV[k.strip()] = v.strip().strip('"').strip("'")
def get(base, user, pw, path):
    A = base64.b64encode(f"{ENV[user]}:{ENV[pw]}".encode()).decode()
    r = urllib.request.Request(base + path, headers={'Authorization': 'Basic ' + A, 'User-Agent': 'Mozilla/5.0'})
    return json.load(urllib.request.urlopen(r, timeout=90))
for name, base, u, p, pid in [('CHATSKU', 'https://chatsku.com/wp-json/wp/v2/', 'CHATSKU_WP_USERNAME', 'CHATSKU_WP_APP_PASSWORD', 4251), ('VIRTINA', 'https://virtina.com/wp-json/wp/v2/', 'WP_USERNAME', 'WP_APP_PASSWORD', 44098)]:
    d = get(base, u, p, f'posts/{pid}?context=edit')
    c = d['content']['raw']; m = d['meta']
    print('==', name, pid, d['status'], d['slug'], 'cats', d['categories'], 'author', d['author'])
    print('title:', d['title']['raw'])
    print('words ~', len(re.sub(r'<[^>]+>', ' ', c).split()), '| imgs in content:', len(re.findall(r'<img', c)), '| placeholders:', re.findall(r'\[\[?[A-Z ]*IMG[^\]]*\]\]?|\[(?:FEATURED|BODY) IMAGE[^\]]*\]', c)[:5])
    print('meta keys:', [k for k in m if any(t in k for t in ('elementor', 'tve', 'yoast', 'thrive'))][:12])
    print('yoast title:', m.get('_yoast_wpseo_title'), '| desc:', (m.get('_yoast_wpseo_metadesc') or '')[:90], '| focus:', m.get('_yoast_wpseo_focuskw'))
    el = m.get('_elementor_data') or ''
    print('elementor chars', len(el), 'image widgets', len(re.findall(r'"widgetType": ?"image"', el)), 'tve_updated_post', bool(m.get('tve_updated_post')))
    print('H2:', [html.unescape(re.sub(r'<[^>]+>', '', x))[:70] for x in re.findall(r'<h2[^>]*>(.*?)</h2>', c, re.S)])
    print('H3 count', len(re.findall(r'<h3', c)), '| tables', c.count('<table'), '| details', c.count('<details'))
print('\n#### RAW STARTS')
for name, base, u, p, pid in [('CHATSKU', 'https://chatsku.com/wp-json/wp/v2/', 'CHATSKU_WP_USERNAME', 'CHATSKU_WP_APP_PASSWORD', 4251), ('VIRTINA', 'https://virtina.com/wp-json/wp/v2/', 'WP_USERNAME', 'WP_APP_PASSWORD', 44098)]:
    d = get(base, u, p, f'posts/{pid}?context=edit')
    c = d['content']['raw']
    print('==', name, 'raw len', len(c)); print(c[:700].replace('\n', ' ')); print('...styled divs:', len(re.findall(r'<div style', c)), 'inline h2 styles:', len(re.findall(r'<h2 style', c)), 'tve classes:', c.count('thrv_'))
    print('rendered len', len(d['content']['rendered']))
print('\n#### SECTIONS')
for name, base, u, p, pid in [('CHATSKU', 'https://chatsku.com/wp-json/wp/v2/', 'CHATSKU_WP_USERNAME', 'CHATSKU_WP_APP_PASSWORD', 4251), ('VIRTINA', 'https://virtina.com/wp-json/wp/v2/', 'WP_USERNAME', 'WP_APP_PASSWORD', 44098)]:
    d = get(base, u, p, f'posts/{pid}?context=edit')
    c = d['content']['raw']
    parts = re.split(r'(<h2[^>]*>.*?</h2>)', c, flags=re.S)
    print('==', name)
    for i in range(1, len(parts), 2):
        h = html.unescape(re.sub(r'<[^>]+>', '', parts[i]))
        body = html.unescape(re.sub(r'<[^>]+>', ' ', parts[i+1])); body = re.sub(r'\s+', ' ', body).strip()
        print('-', h, '|', body[:260])
print('\n#### FULL')
want = {4251: ['What does each one need from you to start?', 'What does a real buyer question look like in each one?', 'What happens when a buyer asks for a quote?'], 44098: ['What are the signs you have outgrown Wix?', 'What does each platform really cost over 12 months?', 'What breaks when you migrate off Wix?']}
for name, base, u, p, pid in [('CHATSKU', 'https://chatsku.com/wp-json/wp/v2/', 'CHATSKU_WP_USERNAME', 'CHATSKU_WP_APP_PASSWORD', 4251), ('VIRTINA', 'https://virtina.com/wp-json/wp/v2/', 'WP_USERNAME', 'WP_APP_PASSWORD', 44098)]:
    d = get(base, u, p, f'posts/{pid}?context=edit')
    c = d['content']['raw']
    parts = re.split(r'(<h2[^>]*>.*?</h2>)', c, flags=re.S)
    for i in range(1, len(parts), 2):
        h = html.unescape(re.sub(r'<[^>]+>', '', parts[i]))
        if h in want[pid]:
            body = html.unescape(re.sub(r'<[^>]+>', ' ', parts[i+1])); body = re.sub(r'\s+', ' ', body).strip()
            print('##', name, '|', h); print(body[:1500]); print()
