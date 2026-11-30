"""wp.py SITE METHOD PATH [JSON_BODY_FILE]  -> prints response body (utf-8)"""
import sys, subprocess, base64, os
sys.stdout.reconfigure(encoding='utf-8')
ENV = {}
for line in open(r'C:\content-intel\.env', encoding='utf-8'):
    if '=' in line and not line.startswith('#'):
        k, v = line.strip().split('=', 1); ENV[k] = v.strip().strip('"').strip("'")
SITES = {'ecm': ('https://eldercarematters.com', 'ECM_WP'), 'virtina': ('https://virtina.com', 'WP'),
         'chatsku': ('https://chatsku.com', 'CHATSKU_WP'), 'impelhub': ('https://impelhub.com', 'IMPELHUB_WP'),
         'rainmaker': ('https://rainmaker.uno', 'RAINMAKER_WP')}
site, method, path = sys.argv[1:4]
base, pre = SITES[site]
auth = base64.b64encode(f"{ENV[pre+'_USERNAME']}:{ENV[pre+'_APP_PASSWORD']}".encode()).decode()
cmd = ['curl', '-s', '--max-time', '60', '-X', method, '-A',
       'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
       '-H', 'Authorization: Basic ' + auth, base + '/wp-json/' + path]
if len(sys.argv) > 4:
    cmd += ['-H', 'Content-Type: application/json', '--data-binary', '@' + sys.argv[4]]
r = subprocess.run(cmd, capture_output=True)
print(r.stdout.decode('utf-8', 'replace'))
