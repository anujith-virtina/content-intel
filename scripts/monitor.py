"""monitor.py: the impact monitor. Tracks what each finished SEO task changed afterwards.

For every task marked done in seo/state/*.json that changed something on a page (new blog,
title/meta, H1, links, section, schema...), it measures the page in onsite.so data at
+7, +14 and +28 days after the change, against the same number of days just before it:
  - Google clicks, impressions and average position for that page (Search Console via onsite)
  - the whole site's clicks over the same windows, so a site-wide rise or fall (season,
    core update) is not credited to the task ("lift" = page change minus site change)
  - Google (organic) sessions and leads (GA4 key events, e.g. form submits) for the site.
    onsite does not split leads by page, so leads are reported for the site, never
    credited to one page.

Subcommands
  sync               add new done tasks to seo/monitor/watchlist.json
  due [--today D]    print the checks that are due, grouped per onsite site, as JSON for
                     scripts/monitor_collect.js (window.__mon = <one site's object>)
  add URL DATE SITE SCOPE TASK   watch something done outside the state files (scope page|new|site)
  record FILE        merge the JSON that monitor_collect.js returned (one site or a list)
  report [--today D] write seo/monitor/impact-{D}.md and print dashboard updates as JSON
"""
import json, os, re, sys, glob, datetime as dt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
STATE = os.path.join(ROOT, 'seo', 'state')
MON = os.path.join(ROOT, 'seo', 'monitor')
WATCH = os.path.join(MON, 'watchlist.json')
CHECKPOINTS = [7, 14, 28]
LAG_DAYS = 2          # onsite Search Console data was 1 day behind on 2026-11-30; 2 is safe
NAMES = {'virtina': 'Virtina', 'chatsku': 'ChatSKU', 'ecm': 'ECM', 'rainmaker': 'Rainmaker',
         'eldercareguild': 'Elder Care Guild', 'tribelistings': 'Tribe Listings'}

CHANGED = re.compile(r'title|meta|h1|heading|link|section|schema|faq|refresh|rewrite|publish|new blog|'
                     r'new page|new tab|image|canonical|redirect|content|description|internal', re.I)
NOT_A_CHANGE = re.compile(r'^(diagnose|check|find the cause|investigate|add [a-z.]+ to the agent)', re.I)


def d(s):
    return dt.date.fromisoformat(s)


def load(p, default):
    try:
        return json.load(open(p, encoding='utf-8'))
    except FileNotFoundError:
        return default


def save(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(obj, open(p, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)


def config():
    return json.load(open(os.path.join(ROOT, 'seo', 'config.json'), encoding='utf-8'))


def is_change(t):
    if 'monitor' in t:                      # explicit override in the state task
        return bool(t['monitor'])
    if t.get('status') != 'done' or t.get('manual') and not t.get('page'):
        return False
    text = t.get('task', '')
    if NOT_A_CHANGE.search(text.replace('Manual #', '')):
        return False
    return bool(CHANGED.search(text + ' ' + t.get('type', '') + ' ' + t.get('result', '')))


def sync():
    w = load(WATCH, {'items': []})
    have = {i['id'] for i in w['items']}
    added = 0
    for f in sorted(glob.glob(os.path.join(STATE, '*.json'))):
        site = os.path.basename(f)[:-5]
        for n, t in enumerate(load(f, {}).get('tasks', [])):
            if not is_change(t):
                continue
            url = t.get('page') or ''
            tid = f"{site}:{t.get('date')}:{re.sub(r'[^a-z0-9]+', '-', (t.get('task') or '').lower())[:60]}"
            if tid in have:
                continue
            scope = 'page' if url and not url.rstrip('/').endswith('/blog') and url.count('/') > 3 else 'site'
            if scope == 'page' and (t.get('type') in ('New blog', 'New page') or (t.get('task') or '').lower().startswith('new blog')):
                scope = 'new'   # a new URL has no 'before', so it is judged on its own growth
            w['items'].append({'id': tid, 'site': site, 'url': url, 'scope': scope,
                               'task': t.get('task', ''), 'changed': t.get('changed') or t.get('date'),
                               'dash_note': (t.get('task', '') + '. ' + t.get('result', '')).strip(),
                               'checks': {}})
            have.add(tid)
            added += 1
    save(WATCH, w)
    print(f'watchlist: {len(w["items"])} items, {added} new')


def due(today):
    w = load(WATCH, {'items': []})
    slugs = {s['key']: s['onsite_slug'] for s in config()['sites']}
    out = {}
    for i in w['items']:
        ch = d(i['changed'])
        for n in CHECKPOINTS:
            if str(n) in i['checks']:
                continue
            if ch + dt.timedelta(days=n + LAG_DAYS) > today:
                continue
            # change day itself is left out of both windows
            item = {'id': i['id'], 'url': i['url'], 'scope': i['scope'], 'n': n,
                    'bfrom': str(ch - dt.timedelta(days=n)), 'bto': str(ch - dt.timedelta(days=1)),
                    'afrom': str(ch + dt.timedelta(days=1)), 'ato': str(ch + dt.timedelta(days=n))}
            out.setdefault(i['site'], {'site': i['site'], 'slug': slugs.get(i['site']), 'items': []})['items'].append(item)
    print(json.dumps(list(out.values()), ensure_ascii=False))


def pct(a, b):
    if not b:
        return None if not a else 100.0
    return round((a - b) / b * 100, 1)


def verdict_new(r):
    a = r['page']['after']
    if not r.get('found') or (a['impressions'] == 0 and a['clicks'] == 0):
        return 'Not showing in Google yet'
    if a['clicks'] == 0:
        return f"Showing in Google (position {a.get('position')}), no clicks yet"
    return f"Getting traffic: {a['clicks']} clicks"


def verdict(r):
    if r.get('scope') == 'new':
        return verdict_new(r)
    p, s = r['page'], r['site']
    cb, ca = p['before']['clicks'], p['after']['clicks']
    ib, ia = p['before']['impressions'], p['after']['impressions']
    if not r.get('found') and r['scope'] == 'page':
        return 'No search data for this page yet'
    if cb + ca < 6 and ib + ia < 100:
        return 'Too little data to judge'
    page_c, site_c = pct(ca, cb), pct(s['after']['clicks'], s['before']['clicks'])
    lift = None if page_c is None or site_c is None else round(page_c - site_c, 1)
    pos_b, pos_a = p['before'].get('position'), p['after'].get('position')
    pos_gain = None if not pos_b or not pos_a else round(pos_b - pos_a, 1)   # positive = moved up
    r['lift_pct'], r['pos_gain'] = lift, pos_gain
    up = (lift is not None and lift >= 20 and ca - cb >= 3) or (pos_gain is not None and pos_gain >= 1 and ia >= 50)
    down = (lift is not None and lift <= -20 and cb - ca >= 3) or (pos_gain is not None and pos_gain <= -1 and ia >= 50)
    if up and not down:
        return 'Improved'
    if down and not up:
        return 'Worse'
    if up and down:
        return 'Mixed'
    return 'No clear change yet'


def record(path):
    data = json.load(open(path, encoding='utf-8'))
    data = data if isinstance(data, list) else [data]
    w = load(WATCH, {'items': []})
    by = {i['id']: i for i in w['items']}
    n = 0
    for site in data:
        for r in site.get('results', []):
            i = by.get(r['id'])
            if not i:
                continue
            if r.get('not_ready'):
                continue
            r['verdict'] = verdict(r)
            r['measured'] = str(dt.date.today())
            i['checks'][str(r['n'])] = r
            n += 1
    save(WATCH, w)
    print(f'recorded {n} checks')


def next_step(r):
    v = r['verdict']
    if v.startswith('Not showing') and r['n'] >= 7:
        return 'Not in Google after a week: check onsite Indexing for the URL, the sitemap and internal links to it, then request indexing.'
    if v.startswith('Showing in Google') and r['n'] >= 14:
        return 'Shows but gets no clicks: rewrite the title and meta for the queries it shows for.'
    if v == 'Worse':
        return 'Did worse than the site after the change: re-check the change (the backup in seo/backups/ can restore it).'
    return ''


def fmt(x, nd=0):
    if x is None:
        return 'n/a'
    return f'{x:.{nd}f}' if nd else f'{x:,.0f}'


def line(i, r):
    p, s, g = r['page'], r['site'], r.get('ga4') or {}
    if r.get('scope') == 'new':
        a = p['after']
        pos = f", position {fmt(a['position'], 1)}" if a.get('position') else ''
        return f"+{r['n']}d: {r['verdict']}. First {r['n']} days: {fmt(a['clicks'])} clicks, {fmt(a['impressions'])} impressions{pos}"

    bits = [f"clicks {fmt(p['before']['clicks'])} to {fmt(p['after']['clicks'])}",
            f"impressions {fmt(p['before']['impressions'])} to {fmt(p['after']['impressions'])}"]
    if p['before'].get('position') and p['after'].get('position'):
        bits.append(f"position {fmt(p['before']['position'], 1)} to {fmt(p['after']['position'], 1)}")
    site = f"whole site clicks {pct(s['after']['clicks'], s['before']['clicks'])}%"
    leads = ''
    if g:
        leads = (f"; site Google sessions {fmt(g['before']['sessions'])} to {fmt(g['after']['sessions'])}, "
                 f"site leads {fmt(g['before']['leads'])} to {fmt(g['after']['leads'])}")
    return f"+{r['n']}d: {r['verdict']}. " + ', '.join(bits) + f" ({site}{leads})"


def report(today):
    w = load(WATCH, {'items': []})
    actions, impact_tasks = [], {}
    rows, md = [], [f'# Impact monitor, {today}', '',
                    'Each finished task is measured at +7, +14 and +28 days against the same number of days before it. '
                    '"Lift" is the page change minus the whole-site change, so a site-wide rise or fall is not credited to the task. '
                    'Leads are GA4 key events for the whole site (onsite has no per-page leads).', '']
    for site in sorted({i['site'] for i in w['items']}):
        md.append(f'## {NAMES.get(site, site)}')
        for i in [x for x in w['items'] if x['site'] == site]:
            md.append(f"- **{i['task']}** ({i['url'] or 'whole site'}), changed {i['changed']}")
            if not i['checks']:
                nxt = d(i['changed']) + dt.timedelta(days=CHECKPOINTS[0] + LAG_DAYS)
                md.append(f'  - Waiting: first check on {nxt}.')
                continue
            for n in sorted(i['checks'], key=int):
                md.append('  - ' + line(i, i['checks'][n]))
            last = i['checks'][max(i['checks'], key=int)]
            act = next_step(last)
            if act:
                md.append('  - **Next step:** ' + act)
                actions.append(f"{NAMES.get(site, site)}: {i['task']}: {act}")
            for n, r in i['checks'].items():
                impact_tasks.setdefault(site, []).append({
                    'date': r.get('measured') or str(today), 'monitor': False, 'impact_of': i['id'],
                    'type': 'New blog' if i['scope'] == 'new' else 'Keyword recovery',
                    'task': f"Impact +{n}d: {i['task']}", 'page': i['url'],
                    'status': 'needs you' if next_step(r) else ('done' if r['verdict'].startswith(('Improved', 'Getting traffic')) else 'in progress'),
                    'result': line(i, r).split(': ', 1)[1] + ('. Next step: ' + next_step(r) if next_step(r) else ''),
                    'pos_before': r['page']['before'].get('position') if i['scope'] != 'new' else '',
                    'pos_after': r['page']['after'].get('position')})
        md.append('')
    if actions:
        md += ['## Needs action', ''] + ['- ' + a for a in actions] + ['']
    p = os.path.join(MON, f'impact-{today}.md')
    open(p, 'w', encoding='utf-8').write('\n'.join(md))
    # Impact results become tasks in the state files, so the dashboard shows them and re-syncs them after a wipe.
    added = 0
    for site, its in impact_tasks.items():
        f = os.path.join(STATE, site + '.json')
        st = load(f, {})
        tasks = st.setdefault('tasks', [])
        have = {t.get('task') for t in tasks}
        for t in its:
            if t['task'] not in have:
                tasks.append(t)
                added += 1
        save(f, st)
    print(json.dumps({'report': p, 'impact_tasks_added': added, 'needs_action': actions}, ensure_ascii=False))


if __name__ == '__main__':
    a = sys.argv[1:]
    today = dt.date.today()
    if '--today' in a:
        today = d(a[a.index('--today') + 1])
    cmd = a[0] if a else 'sync'
    if cmd == 'sync':
        sync()
    elif cmd == 'add':   # add URL CHANGED_DATE SITE SCOPE TASK...
        w = load(WATCH, {'items': []})
        url, ch, site, scope, task = a[1], a[2], a[3], a[4], ' '.join(a[5:])
        tid = f"{site}:{ch}:{re.sub(r'[^a-z0-9]+', '-', task.lower())[:60]}"
        if tid not in {i['id'] for i in w['items']}:
            w['items'].append({'id': tid, 'site': site, 'url': url, 'scope': scope, 'task': task, 'changed': ch,
                               'dash_note': '', 'checks': {}})
            save(WATCH, w)
        print('ok', tid)
    elif cmd == 'due':
        due(today)
    elif cmd == 'record':
        record(a[1])
    elif cmd == 'report':
        report(today)
    else:
        print(__doc__)
