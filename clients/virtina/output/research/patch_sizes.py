import re
# 1) prep script: crop to 860:452 from native pixels, NO resize (keeps full clarity), q94 4:4:4
p=open('prep_virtina_images.py',encoding='utf-8').read()
p=p.replace("ratio = 1340 / 704","ratio = 860 / 452")
p=p.replace("    im.resize((1340, 704), Image.LANCZOS).save(os.path.join(folder, 'final_%s.jpg' % slot), quality=93, subsampling=0)",
"    # crop only, never resize: native pixels stay untouched (reference page serves 1720x904 for an 860x452 slot)\n    print(slot, 'final size', im.size, 'density vs 860 slot: %.2fx' % (im.size[0]/860))\n    im.save(os.path.join(folder, 'final_%s.jpg' % slot), quality=95, subsampling=0, optimize=True)")
p=p.replace('bodies 1340x704','bodies cropped to 860:452 at native resolution (no resize)')
open('prep_virtina_images.py','w',encoding='utf-8').write(p)
# 2) builders: 860x452 slots
for f in ('build_hire_shopify.py','build_vs_iwd.py','build_sb_wholesale.py'):
    b=open(f,encoding='utf-8').read()
    b=b.replace('width="670" data-init-width="670" height="352" data-init-height="352"','width="860" data-init-width="860" height="452" data-init-height="452"')
    b=b.replace('data-width="670" data-height="352" style="aspect-ratio: auto 670 / 352;max-width:100%%;"','data-width="860" data-height="452" style="aspect-ratio: auto 860 / 452;max-width:100%%;"')
    open(f,'w',encoding='utf-8').write(b)
    print(f, '860' in b and '670' not in re.sub(r'#\w+','',b.split('img alt')[1][:400]) if 'img alt' in b else 'no img')
