import sys, json, base64, subprocess
sys.path.insert(0, r'C:\content-intel\clients\chatsku\output\research')
ENV = {}
for line in open(r'C:\content-intel\.env', encoding='utf-8'):
    line = line.strip()
    if line and not line.startswith('#') and '=' in line:
        k, v = line.split('=', 1); ENV[k.strip()] = v.strip().strip('"').strip("'")
auth = ENV['WP_USERNAME'] + ':' + ENV['WP_APP_PASSWORD']
def curl(method, url, data=None):
    cmd = ['curl', '-s', '-w', '\n%{http_code}', '-u', auth, '-A', 'Mozilla/5.0', '-X', method, url]
    if data is not None: cmd += ['-H', 'Content-Type: application/json', '--data-binary', json.dumps(data)]
    out = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8').stdout
    body, code = out.rsplit('\n', 1); return code, body
base = 'https://virtina.com/wp-json/wp/v2/pages/'
for pid in (43604, 10748):
    c, b = curl('GET', base + f'{pid}?context=edit&_fields=id,slug,modified,meta')
    print(pid, 'GET', c, b[:300])
print('---- current yoast')
for pid in (43604, 10748):
    c, b = curl('GET', base + f'{pid}?context=edit&_fields=meta')
    m = json.loads(b)['meta']
    print(pid, {k: m.get(k) for k in ('_yoast_wpseo_title','_yoast_wpseo_metadesc','_yoast_wpseo_focuskw')})
NEW = {
 43604: ('WooCommerce Development Company | B2B and Custom | Virtina',
         'WooCommerce development company for custom builds, B2B features, plugin development, migrations and ongoing support. Get a free store review.'),
 10748: ('Hire WooCommerce Developers | Dedicated Experts | Virtina',
         'Hire WooCommerce developers for one project or a dedicated team: custom builds, fixes, B2B features and migrations. Talk to an expert for a free store review.'),
}
if '--push' in sys.argv:
    for pid, (t, d) in NEW.items():
        assert len(t) <= 60 and len(d) <= 160, (len(t), len(d))
        c, b = curl('POST', base + str(pid), {'meta': {'_yoast_wpseo_title': t, '_yoast_wpseo_metadesc': d}})
        print(pid, 'POST', c, b[:150])
        c, b = curl('GET', base + f'{pid}?context=edit&_fields=meta')
        m = json.loads(b)['meta']; print('  verify', m.get('_yoast_wpseo_title') == t, m.get('_yoast_wpseo_metadesc') == d)
