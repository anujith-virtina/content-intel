import sys, base64, json, urllib.request, re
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
for name, base, u, p in [('CHATSKU', 'https://chatsku.com/wp-json/wp/v2/', 'CHATSKU_WP_USERNAME', 'CHATSKU_WP_APP_PASSWORD'), ('VIRTINA', 'https://virtina.com/wp-json/wp/v2/', 'WP_USERNAME', 'WP_APP_PASSWORD')]:
    print('==', name)
    d = get(base, u, p, 'posts?context=edit&per_page=6&orderby=date&order=desc&status=any&_fields=id,date,modified,status,slug,title,featured_media,link,author,categories')
    for x in d:
        print(x['id'], x['status'], x['date'], 'mod', x['modified'], '| feat', x['featured_media'], '|', x['title']['raw'][:70], '|', x['link'])
