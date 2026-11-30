import json,re,subprocess,sys,time
def curl(u):
    return subprocess.run(['curl','-sL','-A','Mozilla/5.0','--max-time','60',u],capture_output=True).stdout.decode('utf-8','replace')
posts=[]
sm=curl('https://chatsku.com/post-sitemap.xml')
for m in re.finditer(r'<loc>([^<]+)</loc>',sm):
    u=m.group(1)
    if u.rstrip('/')!='https://chatsku.com' and '/wp-content/' not in u:
        posts.append({'id':0,'slug':u.rstrip('/').split('/')[-1],'link':u,'date':''})
print('posts',len(posts))
def types(html):
    out=[]
    for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',html,re.S):
        try: j=json.loads(m.group(1))
        except Exception: continue
        def walk(x):
            if isinstance(x,dict):
                t=x.get('@type')
                if t: out.extend(t if isinstance(t,list) else [t])
                for v in x.values(): walk(v)
            elif isinstance(x,list):
                for v in x: walk(v)
        walk(j)
    return out
res=[]
for p in posts:
    h=curl(p['link']+'?x=%d'%int(time.time()))
    t=types(h)
    art=[x for x in t if x in('Article','BlogPosting','NewsArticle','TechArticle')]
    res.append({'id':p['id'],'slug':p['slug'],'link':p['link'],'date':p['date'],'types':sorted(set(t)),'article':bool(art),'len':len(h)})
    print(p['id'],p['slug'][:50],'ARTICLE' if art else 'MISSING',sorted(set(t)),flush=True)
json.dump(res,open('article_schema_scan_2026-11-06.json','w'),indent=1)
print('missing',sum(1 for r in res if not r['article']),'of',len(res))
