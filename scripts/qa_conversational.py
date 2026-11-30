# -*- coding: utf-8 -*-
"""Conversational-voice gate for any draft (.md or .html). See reference/conversational-voice.md.
Usage: python scripts/qa_conversational.py <draft> [<draft> ...]   Exit 1 if any FAIL."""
import re, sys, html

BANNED = [r"in today's (fast-paced|digital|ever)", r'ever-evolving', r'\blandscape\b', r'\bdelve', r'\brealm\b', r'\btapestry\b',
          r'\bleverag', r'\brobust\b', r'\bseamless', r'\bunlock', r'\belevate', r'\bempower', r'game[- ]changer', r'\bcrucial\b',
          r'\bpivotal\b', r'\bfurthermore\b', r'\bmoreover\b', r'^additionally\b', r"it'?s important to note", r"it'?s worth noting",
          r'\bin conclusion\b', r'\bultimately\b', r'at the end of the day', r'when it comes to', r'have you ever wondered',
          r'\bnavigat(e|ing) (the|this|these|your) (complex|world|maze|challenges)', r'\butiliz', r'\bfacilitat']
CONTR = re.compile(r"\b\w+(n't|'re|'s|'ll|'ve|'d|'m)\b", re.I)


def plain(raw):
    raw = re.sub(r'^---.*?---', '', raw, count=1, flags=re.S)
    raw = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', raw, flags=re.S | re.I)
    raw = re.sub(r'<[^>]+>', '\n', raw)
    raw = re.sub(r'\]\([^)]*\)', ']', raw)          # md links
    raw = re.sub(r'https?://\S+', ' ', raw)
    return html.unescape(raw).replace('’', "'")


def check(path):
    t = plain(open(path, encoding='utf-8').read())
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    body = ' '.join(lines)
    words = re.findall(r"[A-Za-z']+", body); n = max(1, len(words))
    sents = [s for s in re.split(r'(?<=[.!?])\s+', body) if len(s.split()) > 2]
    res = []
    hits = []
    for pat in BANNED:
        for l in lines:
            for m in re.finditer(pat, l, re.I | re.M):
                hits.append('%s  <- "%s"' % (m.group(0), l[:90]))
    res.append(('FAIL' if hits else 'PASS', 'AI-tell words: %d' % len(hits), hits[:15]))
    em = body.count('—')
    res.append(('FAIL' if em else 'PASS', 'em dashes: %d' % em, []))
    you = len(re.findall(r'\byou(r|rs|rself|\'re|\'ll|\'ve|\'d)?\b', body, re.I)) * 1000 / n
    res.append(('PASS' if you >= 15 else 'FAIL', '"you" per 1000 words: %.0f (min 15)' % you, []))
    con = len(CONTR.findall(body)) * 1000 / n
    res.append(('PASS' if con >= 8 else 'FAIL', 'contractions per 1000 words: %.0f (min 8)' % con, []))
    q = sum(1 for s in sents if s.endswith('?'))
    res.append(('PASS' if q >= 4 else 'WARN', 'questions asked: %d (aim 4+)' % q, []))
    lens = [len(s.split()) for s in sents]
    avg = sum(lens) / max(1, len(lens)); var = (sum((x - avg) ** 2 for x in lens) / max(1, len(lens))) ** .5
    res.append(('PASS' if avg <= 18 else 'WARN', 'avg sentence length: %.1f words' % avg, []))
    res.append(('PASS' if var >= 5 else 'WARN', 'sentence length spread (sd): %.1f (flat rhythm < 5)' % var, []))
    print('== %s  (%d words)' % (path, n))
    for st, msg, det in res:
        print('  %-4s %s' % (st, msg))
        for d in det: print('         ' + d)
    return any(r[0] == 'FAIL' for r in res)


if __name__ == '__main__':
    bad = [check(p) for p in sys.argv[1:]]
    sys.exit(1 if any(bad) else 0)
