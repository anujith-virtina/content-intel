# -*- coding: utf-8 -*-
"""Build the SEO dashboard (HTML) for the Google Doc from seo/snapshots + seo/state.

Usage:  python scripts/seo_report.py [YYYY-MM-DD]      (default: newest snapshot folder)
Writes: seo/reports/report-YYYY-MM-DD.html
Then:   powershell -File scripts/seo_clip.ps1 seo/reports/report-YYYY-MM-DD.html   (copies as rich HTML)
        and paste into the Doc (Ctrl+A, Ctrl+V). See .claude/commands/seo-run.md.

Snapshot file  seo/snapshots/{date}/{site}.json   (written by the run, numbers read from onsite.so)
  {site, window:{current,previous}, totals:{clicks,clicks_prev,impressions,impressions_prev,ctr,ctr_prev,
   position,position_prev}, ga4:{sessions,engagement_rate,engagement_rate_prev} | null,
   pages:[{url,clicks,clicks_prev,impressions,impressions_prev,position,position_prev,sessions,engagement_rate}],
   keywords:[{query,page,clicks,impressions,position,position_prev}],
   ai:{ai_overview:[..],citations:[..],paa:[..]} | null, sources:{onsite:bool,ahrefs:bool}, notes:[str]}
State file     seo/state/{site}.json
  {keywords:[{keyword,source,kind,intent,target_url,status,baseline_position,history:[{date,position}],actions:[{date,what}]}],
   recoveries:[{keyword,page,detected,from_position,to_position,cause,fix,status,history:[{date,position}]}],
   content:[{date,action,title,url,wp_id,status}]}
"""
import os, sys, json, glob, html, datetime
PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEO = os.path.join(PROJ, 'seo')
CFG = json.load(open(os.path.join(SEO, 'config.json'), encoding='utf-8'))
T = CFG['thresholds']
E = html.escape

NAVY, INK, MUTE, LINE, BG = '#1F2A44', '#222222', '#6B7280', '#D9DEE7', '#F4F6FA'
GOOD, BAD, WARN = '#137333', '#B3261E', '#B06000'


def load(p, default):
    try:
        return json.load(open(p, encoding='utf-8'))
    except FileNotFoundError:
        return default


def num(v, d=0):
    if v is None or v == '':
        return '–'
    if isinstance(v, (int, float)):
        if abs(v) >= 1000 and d == 0:
            return '{:,.0f}'.format(v)
        return ('{:.%df}' % d).format(v)
    return E(str(v))


def pct_change(cur, prev):
    if cur is None or not prev:
        return None
    return (cur - prev) / prev * 100


def delta(cur, prev, lower_is_better=False, unit='%', d=1):
    """Coloured change text. For position the raw difference is shown (lower is better)."""
    if cur is None or prev is None:
        return '<span style="color:%s">–</span>' % MUTE
    if unit == 'pos':
        diff = prev - cur  # positive = moved up = good
        col = GOOD if diff > 0 else BAD if diff < 0 else MUTE
        arrow = '▲' if diff > 0 else '▼' if diff < 0 else '•'
        return '<span style="color:%s">%s %.1f</span>' % (col, arrow, abs(diff))
    if unit == 'pts':
        diff = cur - prev
        good = diff < 0 if lower_is_better else diff > 0
        col = GOOD if good else BAD if diff else MUTE
        return '<span style="color:%s">%+.1f pts</span>' % (col, diff)
    ch = pct_change(cur, prev)
    if ch is None:
        return '<span style="color:%s">new</span>' % MUTE
    good = ch < 0 if lower_is_better else ch > 0
    col = GOOD if good else BAD if ch else MUTE
    return '<span style="color:%s">%+.*f%%</span>' % (col, d, ch)


def table(headers, rows, widths=None):
    widths = widths or [None] * len(headers)
    th = ''.join('<th%s style="background:%s;color:#fff;text-align:left;padding:6px 8px;font-size:10pt;border:1px solid %s%s">%s</th>'
                 % ((' width="%d"' % w) if w else '', NAVY, NAVY, (';width:%dpx' % w) if w else '', h) for h, w in zip(headers, widths))
    if not rows:
        rows = [['<span style="color:%s">None this period.</span>' % MUTE] + [''] * (len(headers) - 1)]
    body = ''
    for i, r in enumerate(rows):
        bg = '#FFFFFF' if i % 2 == 0 else BG
        body += '<tr>' + ''.join('<td style="padding:6px 8px;font-size:10pt;color:%s;font-weight:normal;border:1px solid %s;background:%s;vertical-align:top">%s</td>'
                                 % (INK, LINE, bg, c) for c in r) + '</tr>'
    cols = ''
    if any(widths):
        tot = float(sum(w or 60 for w in widths))
        cols = '<colgroup>' + ''.join('<col width="%d%%" style="width:%d%%">' % (round((w or 60) / tot * 100), round((w or 60) / tot * 100)) for w in widths) + '</colgroup>'
    return '<table style="border-collapse:collapse;width:100%%;table-layout:fixed;margin:6px 0 14px 0">%s<tr>%s</tr>%s</table>' % (cols, th, body)


def h(level, text, color=NAVY, size=None):
    size = size or {1: 22, 2: 16, 3: 12}[level]
    return '<h%d style="font-family:Arial;color:%s;font-size:%dpt;margin:18px 0 6px 0">%s</h%d>' % (level, color, size, text, level)


def p(text, color=INK, size=10):
    return '<p style="font-family:Arial;color:%s;font-size:%dpt;margin:4px 0">%s</p>' % (color, size, text)


def link(url, text=None):
    if not url:
        return '–'
    if not text:
        path = url.split('://', 1)[-1].split('/', 1)[-1].rstrip('/') or 'home'
        text = path if len(path) <= 32 else path[:30] + '...'
    return '<a href="%s">%s</a>' % (E(url), E(text))


def needs_attention(site, snap, prev_snap):
    """Return rows [site, page, issue, suggested fix] for the top box."""
    out = []
    if not snap:
        return out
    name = site['domain']
    for pg in snap.get('pages', []):
        er, ses = pg.get('engagement_rate'), pg.get('sessions') or 0
        if er is not None and ses >= T['min_sessions_for_bounce_flag'] and 100 - er > T['bounce_rate_pct']:
            out.append([name, link(pg['url']), 'Bounce rate %.0f%% (%d sessions)' % (100 - er, ses),
                        pg.get('fix') or 'Check the answer is in the first screen, the intent matches the query, and add next-step links.'])
        c, cp = pg.get('clicks'), pg.get('clicks_prev')
        if c is not None and cp and cp >= T['min_base_clicks'] and pct_change(c, cp) <= -T['clicks_drop_pct']:
            out.append([name, link(pg['url']), 'Clicks %s → %s (%+.0f%%)' % (num(cp), num(c), pct_change(c, cp)),
                        pg.get('fix') or 'See Keyword drops below for cause and fix.'])
        i, ip = pg.get('impressions'), pg.get('impressions_prev')
        if i is not None and ip and ip >= T['min_base_impressions'] and pct_change(i, ip) <= -T['impressions_drop_pct']:
            out.append([name, link(pg['url']), 'Impressions %s → %s (%+.0f%%)' % (num(ip), num(i), pct_change(i, ip)),
                        pg.get('fix') or 'Check indexing and whether a newer page now competes for the same query.'])
        po, pp = pg.get('position'), pg.get('position_prev')
        if po is not None and pp is not None and po - pp >= T['position_drop']:
            out.append([name, link(pg['url']), 'Avg. position %.1f → %.1f' % (pp, po),
                        pg.get('fix') or 'See Keyword drops below for cause and fix.'])
    g = snap.get('ga4') or {}
    if g.get('engagement_rate') is not None and 100 - g['engagement_rate'] > T['bounce_rate_pct']:
        out.insert(0, [name, 'Whole site (GA4)', 'Bounce rate %.0f%% (engagement %.1f%%, %s sessions)'
                       % (100 - g['engagement_rate'], g['engagement_rate'], num(g.get('sessions'))),
                       g.get('fix') or 'Find the traffic source behind the jump in GA4 (Direct, landing pages). Filter bots and tag email links, then check the top landing pages answer the search intent in the first screen.'])
    tot = snap.get('totals') or {}
    c, cp = tot.get('clicks'), tot.get('clicks_prev')
    if c is not None and cp and cp >= T['min_base_clicks'] and pct_change(c, cp) <= -T['clicks_drop_pct']:
        out.insert(0, [name, 'Whole site', 'Site clicks %s → %s (%+.0f%%)' % (num(cp), num(c), pct_change(c, cp)),
                       'Check onsite Alerts and Indexing for this site, then the biggest losing pages.'])
    return out


def site_section(site, snap, state):
    s = h(2, '%s' % E(site['domain']))
    if site['mode'] == 'hold':
        return s + p('<b>On hold</b> until the WordPress login is received. No data is collected or worked on.', WARN)
    mode = 'Full: research, content and recovery' if site['mode'] == 'full' else 'Report only'
    s += p('<b>Mode:</b> %s' % mode, MUTE, 9)
    if not snap:
        return s + p('No data collected for this site in this run.', BAD)
    w = snap.get('window') or {}
    s += p('<b>Window:</b> %s vs %s. <b>Sources:</b> %s' % (E(w.get('current', '–')), E(w.get('previous', '–')),
           ', '.join(k for k, v in (snap.get('sources') or {}).items() if v) or '–'), MUTE, 9)
    t = snap.get('totals') or {}
    g = snap.get('ga4') or {}
    er, erp = g.get('engagement_rate'), g.get('engagement_rate_prev')
    kpi = [['Clicks', num(t.get('clicks')), delta(t.get('clicks'), t.get('clicks_prev'))],
           ['Impressions', num(t.get('impressions')), delta(t.get('impressions'), t.get('impressions_prev'))],
           ['CTR', num(t.get('ctr'), 2) + '%' if t.get('ctr') is not None else '–', delta(t.get('ctr'), t.get('ctr_prev'), unit='pts')],
           ['Avg. position', num(t.get('position'), 1), delta(t.get('position'), t.get('position_prev'), unit='pos')],
           ['Sessions (GA4)', num(g.get('sessions')), delta(g.get('sessions'), g.get('sessions_prev'))],
           ['Bounce rate (GA4)', ('%.1f%%' % (100 - er)) if er is not None else 'GA4 not connected',
            delta(100 - er, 100 - erp, lower_is_better=True, unit='pts') if er is not None and erp is not None else '–']]
    s += h(3, 'Performance')
    s += table(['Metric', 'Now', 'Change'], kpi)

    kws = state.get('keywords', [])
    rows = []
    for k in kws:
        hist = k.get('history') or []
        cur = hist[-1]['position'] if hist else None
        prev = hist[-2]['position'] if len(hist) > 1 else k.get('baseline_position')
        last = (k.get('actions') or [{}])[-1]
        rows.append([E(k['keyword']), E(k.get('kind', '')), E(k.get('source', '')), link(k.get('target_url'), ((k.get('target_url') or '').rstrip('/').split('/')[-1] or 'home')) if k.get('target_url') else 'to decide',
                     num(k.get('baseline_position'), 1), num(cur, 1), delta(cur, prev, unit='pos') if cur is not None and prev is not None else '–',
                     E(k.get('status', '')), E(last.get('what', '–'))])
    s += h(3, 'Keywords being worked on')
    s += table(['Keyword', 'Type', 'Source', 'Target page', 'Start pos.', 'Now', 'Change', 'Status', 'Latest action'], rows, [95, 40, 70, 80, 35, 35, 40, 50, 175])

    rec = state.get('recoveries', [])
    rrows = []
    for r in rec:
        hist = r.get('history') or []
        now = hist[-1]['position'] if hist else r.get('to_position')
        col = GOOD if r.get('status') == 'recovered' else WARN
        rrows.append([E(r['keyword']), link(r.get('page')), '%s → %s' % (num(r.get('from_position'), 1), num(r.get('to_position'), 1)),
                      num(now, 1), E(r.get('cause', '')), E(r.get('fix', '')),
                      '<span style="color:%s"><b>%s</b></span>' % (col, E(r.get('status', '')))])
    s += h(3, 'Keyword drops and recovery')
    s += table(['Keyword', 'Page', 'Drop (pos.)', 'Now', 'Cause', 'Fix', 'Status'], rrows, [90, 90, 45, 35, 140, 140, 55])

    con = state.get('content', [])
    crow = [[E(c.get('date', '')), E(c.get('action', '')), E(c.get('title', '')), link(c.get('url'), 'open'), E(c.get('status', ''))]
            for c in sorted(con, key=lambda c: c.get('date', ''), reverse=True)[:12]]
    s += h(3, 'Pages and blogs created or updated')
    s += table(['Date', 'Action', 'Title', 'Link', 'Status'], crow)

    ai = snap.get('ai')
    s += h(3, 'AI and SERP visibility (AI Overviews, AI citations, People Also Ask)')
    if ai:
        arows = [[E(x.get('query', '')), E(x.get('feature', '')), E(x.get('result', '')), E(x.get('checked', ''))]
                 for x in (ai.get('ai_overview', []) + ai.get('citations', []) + ai.get('paa', []))]
        s += table(['Query', 'Feature', 'Result', 'Checked'], arows)
    else:
        s += p('Not checked this run.', MUTE, 9)
    for n in snap.get('notes') or []:
        s += p('• ' + E(n), MUTE, 9)
    return s


def main():
    snaps = sorted(d for d in glob.glob(os.path.join(SEO, 'snapshots', '*')) if os.path.isdir(d))
    date = sys.argv[1] if len(sys.argv) > 1 else (os.path.basename(snaps[-1]) if snaps else datetime.date.today().isoformat())
    sd = os.path.join(SEO, 'snapshots', date)
    prev_dirs = [d for d in snaps if os.path.basename(d) < date]
    pdir = prev_dirs[-1] if prev_dirs else None

    attention, sections, summary, tasks = [], [], [], []
    COL = {'done': GOOD, 'not done': BAD, 'needs you': WARN, 'in progress': WARN}
    for site in CFG['sites']:
        if site['mode'] == 'hold':
            sections.append(site_section(site, None, {}))
            continue
        snap = load(os.path.join(sd, site['key'] + '.json'), None)
        prev = load(os.path.join(pdir, site['key'] + '.json'), None) if pdir else None
        state = load(os.path.join(SEO, 'state', site['key'] + '.json'), {})
        attention += needs_attention(site, snap, prev)
        for tk in state.get('tasks', []):
            if tk.get('date') == date:
                st = tk.get('status', '')
                tasks.append([E(site['domain']), E(tk.get('task', '')), link(tk.get('page')) if tk.get('page') else '&ndash;',
                              E(tk.get('result', '')), '<span style="color:%s"><b>%s</b></span>' % (COL.get(st, INK), E(st.upper()))])
        sections.append(site_section(site, snap, state))
        t = (snap or {}).get('totals') or {}
        open_rec = sum(1 for r in state.get('recoveries', []) if r.get('status') != 'recovered')
        summary.append([E(site['domain']), num(t.get('clicks')), delta(t.get('clicks'), t.get('clicks_prev')),
                        num(t.get('impressions')), delta(t.get('impressions'), t.get('impressions_prev')),
                        num(t.get('position'), 1), str(len(state.get('keywords', []))), str(open_rec)])

    nxt = (datetime.date.fromisoformat(date) + datetime.timedelta(days=CFG['cadence_days'])).isoformat()
    out = '<div style="font-family:Arial">'
    out += h(1, 'SEO, AEO, GEO and AI Visibility Report')
    out += p('Updated %s. Next update %s. Active sites: %s.' % (date, nxt, ', '.join(s['domain'] for s in CFG['sites'] if s['mode'] != 'hold')), MUTE, 9)
    out += p('Data: onsite.so (Search Console + GA4 + rank tracking). Bounce rate = 100% minus GA4 engagement rate. '
             'The agent applies on-page fixes to live pages itself (backed up first, in seo/backups/). New posts and pages are saved as drafts for approval.', MUTE, 9)
    out += h(2, 'Tasks: done or not done (%s)' % date)
    if tasks:
        out += table(['Site', 'Task', 'Page', 'Result', 'Status'], tasks, [70, 170, 90, 210, 70])
    else:
        out += p('No tasks recorded for this run.', MUTE, 9)
    out += h(2, '⚠ Needs Attention', BAD)
    if attention:
        out += table(['Site', 'Page', 'Issue', 'Suggested fix'], attention, [90, 150, 110, 270])
    else:
        out += p('Nothing over the limits this period (bounce > %d%%, clicks or impressions down %d%%+, position down %d+).'
                 % (T['bounce_rate_pct'], T['clicks_drop_pct'], T['position_drop']), GOOD)
    out += h(2, 'All sites at a glance')
    out += table(['Site', 'Clicks', '+/-', 'Impr.', '+/-', 'Pos.', 'Keywords', 'Drops open'], summary)
    out += ''.join(sections)
    out += '</div>'
    os.makedirs(os.path.join(SEO, 'reports'), exist_ok=True)
    path = os.path.join(SEO, 'reports', 'report-%s.html' % date)
    # ASCII-only with numeric entities: the Windows HTML clipboard mangles raw non-ASCII (⚠, •, –) into "?".
    page = ('<html><body>%s</body></html>' % out).encode('ascii', 'xmlcharrefreplace').decode('ascii')
    open(path, 'w', encoding='utf-8').write(page)
    print(path)
    print('needs_attention=%d' % len(attention))


if __name__ == '__main__':
    main()
