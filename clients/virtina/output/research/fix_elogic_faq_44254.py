"""Post 44254: convert plain H3/P FAQ to the vfaq accordion used on 44243/44119 and add FAQPage JSON-LD.
Reads the live content.raw, writes only `content`. Backup: output/backups/44254-content-before-fix-2026-11-20.html"""
import re, json, html, subprocess, sys
env={}
for l in open(r'C:\content-intel\.env',encoding='utf-8'):
    if '=' in l and not l.startswith('#'):
        k,v=l.rstrip('\n').split('=',1); env[k.strip()]=v.strip().strip('"').strip("'")
AUTH=env['WP_USERNAME']+':'+env['WP_APP_PASSWORD']; URL='https://virtina.com/wp-json/wp/v2/posts/44254'
raw=json.loads(subprocess.run(['curl','-s','-u',AUTH,URL+'?context=edit&_fields=content'],capture_output=True,text=True,encoding='utf-8').stdout)['content']['raw']
SVG='<svg viewBox="0 0 24 24" width="17" height="17" style="fill:#50565f;flex-shrink:0;" xmlns="http://www.w3.org/2000/svg"><path d="M16,12A2,2 0 0,1 18,10A2,2 0 0,1 20,12A2,2 0 0,1 18,14A2,2 0 0,1 16,12M8,12A2,2 0 0,1 10,10A2,2 0 0,1 12,12A2,2 0 0,1 10,14A2,2 0 0,1 8,12M0,12A2,2 0 0,1 2,10A2,2 0 0,1 4,12A2,2 0 0,1 2,14A2,2 0 0,1 0,12Z"/></svg>'
a=raw.index('<h2 id="faq"'); d0=raw.index('<div>',a)
# find matching close of that div
depth=0; i=d0
for m in re.finditer(r'<div\b|</div>',raw[d0:]):
    depth += 1 if m.group(0)=='<div' else -1
    if depth==0: end=d0+m.end(); break
block=raw[d0:end]
if 'vfaq' in block: sys.exit('already converted')
pairs=re.findall(r'<h3[^>]*>(.*?)</h3>\s*((?:<p[^>]*>.*?</p>\s*)+)',block,re.S)
assert len(pairs)>=4, len(pairs)
items=[]; ld=[]
for q,ans in pairs:
    ps=re.findall(r'<p[^>]*>.*?</p>',ans,re.S)
    items.append('<details class="vfaq" style="background:transparent;margin-top:7px;"><summary style="cursor:pointer;padding:17px;list-style:none;display:flex;align-items:center;justify-content:space-between;gap:12px;background:rgba(245,245,245,0.5);"><span style="font-size:16px;font-weight:600;color:#43627f;line-height:2;flex:1;">'+q.strip()+'</span>'+SVG+'</summary><div class="vfaq-answer" style="padding:30px 22px;background:#fff;">'+''.join(ps)+'</div></details>')
    t=lambda s: html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>','',s))).strip()
    ld.append({"@type":"Question","name":t(q),"acceptedAnswer":{"@type":"Answer","text":' '.join(t(p) for p in ps)}})
schema='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":ld},ensure_ascii=False)+'</script>'
new=raw[:d0]+'<div>\n'+'\n'.join(items)+'\n</div>\n'+schema+raw[end:]
print('faq items',len(items))
open(sys.argv[1],'w',encoding='utf-8').write(json.dumps({'content':new},ensure_ascii=False))
