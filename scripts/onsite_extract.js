// onsite.so page extractor. Paste into javascript_tool on an onsite.so site page, after setting
// window.__want = ['Pages','Lost rankings'] (section headings to return; [] = KPIs only) and window.__max = 3000.
// Returns JSON: {url, window, kpis:[aria-label strings], events:[core updates etc.], sections:{heading:text}}.
// KPI tiles use animated digit columns, so their innerText is garbage; their aria-labels hold the clean values
// (for example "Clicks 574 −1.7% vs 584"). Section rows are plain text, joined with " | ".
(() => {
  const want = window.__want || [];
  const max = window.__max || 3000;
  const labels = [...document.querySelectorAll('[aria-label]')].map(e => e.getAttribute('aria-label'));
  const kpis = labels.filter(s => /^(Clicks|Impressions|CTR|Avg\. position|Sessions|Users|Views|Engagement rate|Engagement time|Key events|Bounce rate) [0-9]/.test(s));
  const win = labels.find(s => /^Last \d+ days/.test(s)) || '';
  const events = labels.filter(s => /update|outage|note/i.test(s) && /20\d\d/.test(s));
  const odo = /(?:\n[0-9.,KM%s+−-]{1,2}){8,}/g;
  const sections = {};
  for (const hd of document.querySelectorAll('h2,h3')) {
    const name = hd.innerText.split('\n')[0].trim();
    if (want.length && !want.includes(name)) continue;
    if (!want.length) { sections[name] = hd.innerText.replace(/\n+/g, ' '); continue; }
    let box = hd;
    for (let i = 0; i < 6 && box.parentElement; i++) { box = box.parentElement; if (box.innerText.length > 300) break; }
    sections[name] = box.innerText.replace(odo, '\n').replace(/\n+/g, ' | ').slice(0, max);
  }
  return JSON.stringify({ url: location.pathname, window: win, kpis, events, sections });
})()
