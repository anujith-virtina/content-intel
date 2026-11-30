import re,html,sys
s=open(sys.argv[1],encoding='utf-8',errors='ignore').read()
g=lambda p:(re.search(p,s,re.I|re.S) or [None,''])[1]
t=html.unescape(g(r'<title[^>]*>(.*?)</title>')).strip()
can=g(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)')
rob=g(r'<meta[^>]+name=["\']robots["\'][^>]+content=["\']([^"\']+)')
h1=re.sub('<[^>]+>','',g(r'<h1[^>]*>(.*?)</h1>')).strip()[:80]
mod=g(r'article:modified_time["\'][^>]+content=["\']([^"\']+)') or g(r'"dateModified":"([^"]+)')
desc=g(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']+)')[:120]
body=re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S|re.I)
wc=len(re.sub('<[^>]+>',' ',body).split())
h2=[re.sub('<[^>]+>','',x).strip()[:60] for x in re.findall(r'<h2[^>]*>(.*?)</h2>',s,re.S|re.I)][:12]
print(f"  title={t[:95]}\n  canon={can} robots={rob}\n  h1={h1} | mod={mod} | words~{wc}\n  desc={desc}\n  h2={h2}")
