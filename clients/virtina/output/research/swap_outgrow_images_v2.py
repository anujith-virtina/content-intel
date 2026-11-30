import json,base64,subprocess,re,os,sys
os.chdir(r'C:\content-intel')
env={l.split('=',1)[0]:l.split('=',1)[1].strip().strip('"') for l in open('.env',encoding='utf-8') if '=' in l and not l.startswith('#')}
A='Authorization: Basic '+base64.b64encode(f"{env['WP_USERNAME']}:{env['WP_APP_PASSWORD']}".encode()).decode()
B='https://virtina.com/wp-json/wp/v2/'
def c(args):
    out=subprocess.run(['curl','-s','-H',A,'-H','User-Agent: Mozilla/5.0']+args,capture_output=True,text=True,encoding='utf-8').stdout
    return json.loads(out)
D='clients/virtina/output/images-outgrow-platform-v2/'
ALT={
'featured':'Founder points at a wall screen comparing Shopify Plus, BigCommerce Enterprise and WooCommerce while his team weighs an outgrown laptop',
'body1':'Operations manager and developer frown at an order sync dashboard showing a Sync Delayed banner and rows of orders waiting',
'body2':'Founder and finance lead compare one platform plan sheet with separate hosting, extensions, developer and security bills',
'body3':'Ecommerce team checks a 301 redirect map of old and new URLs on screen and ticks a cutover checklist during a store migration'}
for k,v in ALT.items(): assert 80<=len(v)<=150,(k,len(v))
P=44243
st='clients/virtina/output/research/outgrow_v2_media.json'
M=json.load(open(st)) if os.path.exists(st) else {}
for k in ALT:
    if k in M: continue
    m=c(['-X','POST','-H','Content-Type: image/jpeg','-H',f'Content-Disposition: attachment; filename="virtina-outgrow-platform-v2-{k}.jpg"','--data-binary','@'+D+f'final_{k}.jpg',B+'media'])
    c(['-X','POST','-H','Content-Type: application/json','--data',json.dumps({'alt_text':ALT[k]}),B+f"media/{m['id']}"])
    M[k]={'id':m['id'],'url':m['source_url']}; json.dump(M,open(st,'w'),indent=1); print(k,m['id'],m['source_url'])
live=c([B+f'posts/{P}?context=edit&_fields=content,status,featured_media'])
raw=live['content']['raw']; print('live status',live['status'],'featured',live['featured_media'])
OLD={'body1':'virtina-outgrow-platform-which-limit-body1.jpg','body2':'virtina-outgrow-platform-which-limit-body2.jpg','body3':'virtina-outgrow-platform-which-limit-body3.jpg'}
for k,fn in OLD.items():
    pat=re.compile(r'<img alt="[^"]*"([^>]*?)src="https://virtina.com/wp-content/uploads/2026/11/'+re.escape(fn)+'"')
    assert len(pat.findall(raw))==1,k
    raw=pat.sub(lambda m:'<img alt="%s"%ssrc="%s"'%(ALT[k],m.group(1),M[k]['url']),raw)
open('clients/virtina/output/research/outgrow_v2_body.json','w').write(json.dumps({'content':raw,'featured_media':M['featured']['id']}))
r=c(['-X','POST','-H','Content-Type: application/json','--data-binary','@clients/virtina/output/research/outgrow_v2_body.json',B+f'posts/{P}?_fields=id,status,featured_media,link'])
print(r)
chk=c([B+f'posts/{P}?context=edit&_fields=content'])['content']['raw']
print('new imgs',sum(M[k]['url'] in chk for k in OLD),'old left',sum(fn in chk for fn in OLD.values()))
