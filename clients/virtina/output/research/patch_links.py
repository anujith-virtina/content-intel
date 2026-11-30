p='build_vs_iwd.py'
s=open(p,encoding='utf-8').read()
marker="    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)\n"
assert marker in s, 'marker missing'
add=("    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', lambda m: '<a href=\"%s\" target=\"_blank\" rel=\"noopener noreferrer nofollow\">%s</a>' % (m.group(2), m.group(1)), t)\n")
open(p,'w',encoding='utf-8').write(s.replace(marker,add+marker,1))
print('patched')
