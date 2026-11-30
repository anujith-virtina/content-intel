import sys,os,json
sys.argv=['x']
src=open('push_magento_checkout.py',encoding='utf-8').read()
head=src.split('# ---------- 0. MEDIA UPLOAD')[0]
exec(head)
new=api("posts/43893?context=edit&_fields=content,title,featured_media,meta")
old=api("posts/31492?context=edit&_fields=id,status,slug,author,categories,content,meta,modified")
print('old', old['status'], old['slug'], old['author'], old['categories'], old['modified'])
json.dump(old,open('magento2-onestep-live-before-swap-2026-11-05.json','w',encoding='utf-8'))
payload={"title":TITLE,"content":new['content']['raw'],"author":9,"featured_media":new['featured_media'],
 "meta":{"_yoast_wpseo_title":YOAST_TITLE,"_yoast_wpseo_metadesc":YOAST_DESC}}
r=api("posts/31492","POST",payload)
print(r['status'],r['slug'],r['link'])
