// Impact monitor collector. Paste into javascript_tool on any onsite.so page (signed in),
// after setting window.__mon = the JSON list printed by `python scripts/monitor.py due` (or one item of it):
//   {site, slug, items:[{id,url,scope,n,bfrom,bto,afrom,ato}]}
// Returns compact JSON for `python scripts/monitor.py record FILE`.
// Uses onsite's own same-origin JSON API (the session cookie does the auth):
//   /v1/sites                                  slug -> site id
//   /v1/sites/{id}/daily                       whole-site Google clicks/impressions by day
//   /v1/sites/{id}/breakdown/page?dim=page     per-page clicks/impressions/position for a window (max limit 100)
//   /v1/sites/{id}/ga4/organic                 Google sessions + key events (leads) by day
window.__collect = async (M) => {
  const sites = (await (await fetch('/v1/sites')).json()).sites;
  const site = sites.find(s => s.slug === M.slug);
  if (!site) return JSON.stringify({ site: M.site, error: 'onsite slug not found: ' + M.slug });
  const B = '/v1/sites/' + site.id + '/';
  const get = async p => { const r = await fetch(B + p); if (!r.ok) throw new Error(p.split('?')[0] + ' ' + r.status); return r.json(); };
  const norm = u => (u || '').replace(/^https?:\/\//, '').replace(/^www\./, '').replace(/[?#].*$/, '').replace(/\/$/, '').toLowerCase();

  const daily = (await get('daily')).days || [];
  const latest = daily.length ? daily[daily.length - 1].date : '';
  const sumSite = (f, t) => daily.filter(x => x.date >= f && x.date <= t)
    .reduce((a, x) => ({ clicks: a.clicks + (x.clicks || 0), impressions: a.impressions + (x.impressions || 0) }), { clicks: 0, impressions: 0 });

  const pageCache = {};
  async function pageWindow(url, f, t) {
    const key = f + '|' + t;
    if (!pageCache[key]) pageCache[key] = { rows: [], offset: 0, total: Infinity };
    const c = pageCache[key], want = norm(url);
    let hit = c.rows.find(r => norm(r.key) === want);
    while (!hit && c.offset < c.total && c.offset < 3000) {
      const j = await get(`breakdown/page?dim=page&mode=all&offset=${c.offset}&limit=100&from=${f}&to=${t}`);
      c.total = j.total; c.offset += 100; c.rows.push(...(j.rows || []));
      hit = (j.rows || []).find(r => norm(r.key) === want);
    }
    return hit ? { clicks: hit.clicks, impressions: hit.impressions, position: hit.position ? +hit.position.toFixed(1) : null, found: true }
               : { clicks: 0, impressions: 0, position: null, found: false };
  }

  let ga = null;
  try {
    const all = (await get(`ga4/organic?from=${M.items.reduce((a, i) => i.bfrom < a ? i.bfrom : a, '9999')}&to=${latest || '9999-12-31'}`)).report.days || [];
    ga = (f, t) => all.filter(x => x.date >= f && x.date <= t).reduce((a, x) => ({ sessions: a.sessions + (x.sessions || 0), leads: a.leads + (x.keyEvents || 0) }), { sessions: 0, leads: 0 });
  } catch (e) { ga = null; }

  const results = [];
  for (const i of M.items) {
    if (!latest || i.ato > latest) { results.push({ id: i.id, n: i.n, not_ready: true, latest }); continue; }
    const s = { before: sumSite(i.bfrom, i.bto), after: sumSite(i.afrom, i.ato) };
    let p, found = true;
    if (i.scope === 'site') p = s;
    else {
      const b = await pageWindow(i.url, i.bfrom, i.bto), a = await pageWindow(i.url, i.afrom, i.ato);
      found = b.found || a.found; delete b.found; delete a.found; p = { before: b, after: a };
    }
    results.push({ id: i.id, n: i.n, scope: i.scope, found, page: p, site: s,
                   ga4: ga ? { before: ga(i.bfrom, i.bto), after: ga(i.afrom, i.ato) } : null,
                   windows: [i.bfrom, i.bto, i.afrom, i.ato] });
  }
  return JSON.stringify({ site: M.site, latest, results });
};
// window.__mon may be one site object or the whole list printed by `monitor.py due`.
(async () => { const o = []; for (const m of [].concat(window.__mon || [])) o.push(JSON.parse(await window.__collect(m))); return JSON.stringify(o); })()
