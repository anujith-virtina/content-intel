import re
b=open('build_vs_iwd.py',encoding='utf-8').read()
b=b.replace('virtina-vs-iwd-2026-11-09','hire-shopify-developers-refresh-2026-11-10').replace('vs_iwd_alts.json','hire_shopify_alts.json')
b=b.replace("<strong>Virtina</strong> is an eCommerce agency that builds, migrates and supports online stores for B2B and B2C merchants.","<strong>Virtina</strong> is an eCommerce agency that designs, builds and supports Shopify stores alongside WooCommerce, Magento and BigCommerce.")
b=b.replace("    if ln.startswith('[BODY IMAGE'):\n        blocks.append(('IMG', None)); continue",
"    mb = re.match(r'^\[BUTTON:\s*(.*?)\s*\|\s*(\S+?)\s*\]\s*$', ln)\n    if mb:\n        blocks.append(('BTN', (mb.group(1), mb.group(2)))); continue\n    if ln.startswith('[BODY IMAGE'):\n        blocks.append(('IMG', None)); continue")
b=b.replace("    elif kind == 'P':\n        out.append(para(pl, white=(sec_open == 'conc')))",
"    elif kind == 'BTN':\n        out.append('<p dir=\"ltr\" style=\"text-align:center;margin:22px 0;\"><a href=\"https://virtina.com%s\" style=\"display:inline-block;background:#1565e6;color:#ffffff;font-weight:700;font-size:17px;padding:14px 30px;border-radius:30px;text-decoration:none;\">%s</a></p>' % (pl[1], H.escape(pl[0])))\n    elif kind == 'P':\n        out.append(para(pl, white=(sec_open == 'conc')))")
open('build_hire_shopify.py','w',encoding='utf-8').write(b)
print('BTN' in b)
