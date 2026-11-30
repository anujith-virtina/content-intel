import re,sys
from bs4 import BeautifulSoup
before,newf=sys.argv[1],sys.argv[2]
s=BeautifulSoup(open(before,encoding='utf-8',errors='ignore').read(),'html.parser')
ed=s.find(id='tve_editor') or s.find(class_='tve_flt')
new=BeautifulSoup(open(newf,encoding='utf-8').read(),'html.parser')
for x in new.find_all('style'): x.decompose()
norm=lambda t:re.sub(r'\s+',' ',t.replace('\xa0',' ').replace('’',"'").replace('“','"').replace('”','"')).strip().lower()
nt=norm(new.get_text(' '))
miss=[]
for t in ed.find_all(['h1','h2','h3','h4','p','li','td','th','span','a','strong','em']):
    if t.find_parent(['svg','style','script']): continue
    x=norm(t.get_text(' '))
    if len(x)<4 or x in('rating',): continue
    if x not in nt:
        # allow if it's only a wrapper whose children covered
        if t.name in('span','a','strong','em') : 
            miss.append((t.name,x[:80]))
        else: miss.append((t.name,x[:80]))
# dedupe
seen=set(); m2=[]
for a in miss:
    if a[1] not in seen: seen.add(a[1]); m2.append(a)
print('MISSING TEXT (%d):'%len(m2))
for a in m2[:40]: print(' ',a)
oh={a['href'] for a in ed.find_all('a',href=True) if a['href'] not in('#',)}
nh={a['href'] for a in new.find_all('a',href=True)}
print('MISSING LINKS:',oh-nh)
print('H2 before:',[norm(h.get_text()) [:40] for h in ed.find_all('h2')])
print('H2 after :',[norm(h.get_text())[:40] for h in new.find_all('h2')])
