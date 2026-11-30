import sys,os,json
sys.argv=['x']
src=open('push_hire_shopify.py',encoding='utf-8').read()
head=src.split('# ---------- 0. MEDIA UPLOAD')[0] if '# ---------- 0. MEDIA UPLOAD' in src else None
if head is None: raise SystemExit('marker missing')
exec(head)
new=api("posts/43981?context=edit&_fields=content,title,featured_media,meta")
old=api("posts/37177?context=edit&_fields=id,status,slug,author,categories,content,meta,modified,featured_media")
print('old', old['status'], old['slug'], old['author'], old['categories'], old['modified'])
json.dump(old,open('hire-shopify-live-before-swap-2026-11-10.json','w',encoding='utf-8'))
payload={"title":TITLE,"content":new['content']['raw'],"featured_media":new['featured_media'],
 "meta":{"_yoast_wpseo_title":YOAST_TITLE,"_yoast_wpseo_metadesc":YOAST_DESC}}
r=api("posts/37177","POST",payload)
print(r['status'],r['slug'],r['link'])
