"""Post 44254: replace generic images with section-specific ones (user rejected originals 2026-11-20).
Uploads final_*.jpg from images-elogic-v2, swaps body1-3 src/alt/data-id, sets featured_media. Sends only content + featured_media."""
import json,base64,subprocess,re,os
os.chdir(r'C:\content-intel')
env={l.split('=',1)[0]:l.split('=',1)[1].strip().strip('"') for l in open('.env',encoding='utf-8') if '=' in l and not l.startswith('#')}
A='Authorization: Basic '+base64.b64encode(f"{env['WP_USERNAME']}:{env['WP_APP_PASSWORD']}".encode()).decode()
B='https://virtina.com/wp-json/wp/v2/'
def c(args):
    return json.loads(subprocess.run(['curl','-s','-H',A,'-H','User-Agent: Mozilla/5.0']+args,capture_output=True,text=True,encoding='utf-8').stdout)
D='clients/virtina/output/images-elogic-v2/'
ALT={
'featured':'B2B store owner rubs her temple at a meeting table as two different agency teams pitch her from opposite sides',
'body1':'Frustrated store owner points at his live online store while an agency rep on a video call shrugs that they do not support it',
'body2':'Business owner holds an agency quote far over budget, hand on his forehead, as his partner grimaces beside a piggy bank',
'body3':'B2B buyer weighs agency proof, comparing a long column of client reviews on one monitor with a short list on the other'}
for k,v in ALT.items(): assert 80<=len(v)<=150,(k,len(v))
P=44254; st='clients/virtina/output/research/elogic_v2_media.json'
M=json.load(open(st)) if os.path.exists(st) else {}
for k in ALT:
    if k in M: continue
    m=c(['-X','POST','-H','Content-Type: image/jpeg','-H',f'Content-Disposition: attachment; filename="virtina-elogic-or-virtina-v2-{k}.jpg"','--data-binary','@'+D+f'final_{k}.jpg',B+'media'])
    c(['-X','POST','-H','Content-Type: application/json','--data',json.dumps({'alt_text':ALT[k],'post':P}),B+f"media/{m['id']}"])
    M[k]={'id':m['id'],'url':m['source_url']}; json.dump(M,open(st,'w'),indent=1); print(k,m['id'],m['source_url'])
live=c([B+f'posts/{P}?context=edit&_fields=content,status,featured_media'])
raw=live['content']['raw']; print('live status',live['status'],'featured',live['featured_media'])
OLD={k:f'virtina-elogic-commerce-or-virtina-{k}.jpg' for k in ['body1','body2','body3']}
for k,fn in OLD.items():
    pat=re.compile(r'<img alt="[^"]*" data-id="[^"]*"([^>]*?)src="https://virtina.com/wp-content/uploads/2026/11/'+re.escape(fn)+'"')
    assert len(pat.findall(raw))==1,k
    raw=pat.sub(lambda m:'<img alt="%s" data-id="%d"%ssrc="%s"'%(ALT[k],M[k]['id'],m.group(1),M[k]['url']),raw)
open(D+'payload.json','w',encoding='utf-8').write(json.dumps({'content':raw,'featured_media':M['featured']['id']},ensure_ascii=False))
r=c(['-X','POST','-H','Content-Type: application/json; charset=utf-8','--data-binary','@'+D+'payload.json',B+f'posts/{P}?_fields=id,status,featured_media,link'])
print(r)
chk=c([B+f'posts/{P}?context=edit&_fields=content'])['content']['raw']
print('new imgs',sum(M[k]['url'] in chk for k in OLD),'old left',sum(fn in chk for fn in OLD.values()),'vfaq',chk.count('class="vfaq"'),'FAQPage',chk.count('FAQPage'))
