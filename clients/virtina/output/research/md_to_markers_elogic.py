# -*- coding: utf-8 -*-
"""Convert the creator's markdown draft into the IWD/Codeable marker format used by build_vs_*.py."""
import re, sys
src, out = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
t = t.split('<!-- BUILD NOTES')[0]
t = re.sub(r'^---.*?\n---\n', '', t, count=1, flags=re.S)
L = t.split('\n'); o = ['---', '---', '']
i = 0
while i < len(L):
    l = L[i].rstrip(); i += 1
    if l.startswith('# '): continue
    if l.startswith('[FEATURED IMAGE'): o.append('[FEATURED IMAGE]'); continue
    if l.startswith('[BODY IMAGE'): o.append('[BODY IMAGE]'); continue
    if l.startswith('[H2 id:'): continue
    if l.startswith('[TOC'): o.append('[TOC]'); continue
    if l == '### Table of Contents': continue
    if l == '## Quick Answer': o.append('[SUMMARY]'); continue
    if l == '## Introduction': o.append('[INTRODUCTION]'); continue
    if l in ('## FAQ', '## Frequently Asked Questions'): o.append('[H2: Frequently asked questions]'); continue
    m = re.match(r'^(##|###) (.+)$', l)
    if m: o.append('[%s: %s]' % ('H2' if m.group(1) == '##' else 'H3', m.group(2).strip())); continue
    if l.startswith('|') and (not o or not o[-1].startswith(('|', '[TABLE'))):
        while o and not o[-1].strip(): o.pop()
        o += ['', '[TABLE: Sources: each agency\'s website and Clutch profile, checked 2026-11-19.]']
    l = re.sub(r'\[([^\]]+)\]\(https://virtina\.com(/[^)]*)\)', r'[INTERNAL LINK: \1 | purpose: \2]', l)
    o.append(l)
o += ['', '[AUTHOR BIO]', '']
open(out, 'w', encoding='utf-8').write('\n'.join(o))
print('markers', out, sum(1 for x in o if x.startswith('[H2')), 'H2s')
