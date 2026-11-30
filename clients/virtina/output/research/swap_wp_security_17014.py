import sys,os,json
sys.argv=['x']
src=open('push_wp_security.py',encoding='utf-8').read()
head=src.split('# ---------- 0. MEDIA UPLOAD')[0]
exec(head)
new=api("posts/43900?context=edit&_fields=content,title,featured_media,meta")
old=api("posts/17014?context=edit&_fields=id,status,slug,author,categories,content,meta,modified")
print('old', old['status'], old['slug'], old['author'], old['categories'], old['modified'])
json.dump(old,open('wp-security-live-before-swap-2026-11-06.json','w',encoding='utf-8'))
payload={"title":TITLE,"content":new['content']['raw'],"author":9,"featured_media":new['featured_media'],
 "meta":{"_yoast_wpseo_title":YOAST_TITLE,"_yoast_wpseo_metadesc":YOAST_DESC}}
r=api("posts/17014","POST",payload)
print(r['status'],r['slug'],r['link'])
