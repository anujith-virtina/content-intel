"""dashboard_rows.py [DATE] -> prints a JSON list of task rows for the SEO Task Dashboard,
built from seo/state/*.json `tasks` (the source of truth). The Render free instance
wipes its data on restart, so every run re-posts any rows that are missing.
Paste the output into javascript_tool on https://seo-dashboard-e8hw.onrender.com/ with the
`sync` snippet in .claude/commands/seo-run.md (step 6b)."""
import json, sys, glob, os

ROOT = os.path.join(os.path.dirname(__file__), '..', 'seo', 'state')
NAMES = {'virtina': 'Virtina', 'chatsku': 'ChatSKU', 'ecm': 'ECM', 'rainmaker': 'Rainmaker',
         'eldercareguild': 'Elder Care Guild', 'tribelistings': 'Tribe Listings'}
STATUS = {'done': 'Done', 'not done': 'Planned', 'in progress': 'In progress', 'needs you': 'Open',
          'draft ready': 'Draft ready', 'planned': 'Planned'}


def kind(t):
    if t.get('type'):
        return t['type']
    s = (t.get('task') or '').lower()
    if s.startswith('new blog'):
        return 'New blog'
    if 'bounce' in s or 'traffic in ga4' in s:
        return 'Bounce fix'
    if t.get('status') == 'needs you':
        return 'Alert'
    if any(w in s for w in ('section', 'link', 'refresh')):
        return 'Supporting content'
    return 'Keyword recovery'


date = sys.argv[1] if len(sys.argv) > 1 else None
rows = []
for f in sorted(glob.glob(os.path.join(ROOT, '*.json'))):
    key = os.path.basename(f)[:-5]
    st = json.load(open(f, encoding='utf-8'))
    if not isinstance(st, dict):
        continue
    for t in st.get('tasks', []):
        if date and t.get('date') != date:
            continue
        _u = t.get('page') or ''
        _n = (t.get('task', '') + '. ' + t.get('result', '')).strip()
        if _u and 'http' not in _n:
            _n += ' Link: ' + _u
        rows.append({'site': NAMES.get(key, key), 'type': kind(t), 'keyword': t.get('keyword', ''),
                     'url': t.get('page') or '', 'status': STATUS.get(t.get('status'), 'Planned'),
                     'note': _n,
                     'pos_before': str(t.get('pos_before', '') or ''), 'pos_after': str(t.get('pos_after', '') or ''),
                     **({'owner': t['owner']} if t.get('owner') else {})})
print(json.dumps(rows, ensure_ascii=True))
