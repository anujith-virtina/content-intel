"""Generic ChatSKU Elementor builder for drafts in the 2026-11-30 structure
(Quick answer, Key takeaways, question H2s, FAQ, Conclusion). Helpers cloned from build_why_customers_call_post.py.
Usage: python build_chatsku_post_v2.py CONFIG.json [dry|push|publish]
  push    = upload images (once), write Elementor + content + Yoast to the EXISTING post id (status unchanged)
  publish = same, then set status publish
"""
import datetime, base64, io, json, os, re, secrets, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import curlshim  # Cloudflare blocks Python TLS, curl passes
from PIL import Image

ENV_PATH = r"C:\content-intel\.env"
WP = "https://chatsku.com/wp-json/wp/v2"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0.0.0 Safari/537.36")
DEMO_URL = "https://chatsku.com/demo/"
CFG = json.load(open(sys.argv[1], encoding="utf-8"))
MODE = sys.argv[2] if len(sys.argv) > 2 else "dry"
SLUG = CFG["slug"]
IMAGES = {k: tuple(v) for k, v in CFG["images"].items()}
CAPTIONS = {}


def load_env():
    env = {}
    for line in open(ENV_PATH, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


ENV = load_env()
AUTH = base64.b64encode(f"{ENV['CHATSKU_WP_USERNAME']}:{ENV['CHATSKU_WP_APP_PASSWORD']}".encode()).decode()
H = {"Authorization": f"Basic {AUTH}", "User-Agent": UA}


def gid():
    return secrets.token_hex(4)


# ---------------------------------------------------------------- markdown -> html
def inline(s):
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)",
               lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener noreferrer nofollow">{m.group(1)}</a>'
               if m.group(2).startswith("https://chatsku.com") is False else
               f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    s = re.sub(r"\[([^\]]+)\]\((/[^)]+)\)", r'<a href="https://chatsku.com\2">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return s


def blocks(md):
    """Turn a markdown chunk into ('h3', text) | ('html', html) blocks, in order."""
    out, para, lst, lst_tag = [], [], [], None
    tbl = []

    def flush():
        nonlocal para, lst, lst_tag
        if para:
            out.append(("html", "<p>" + inline(" ".join(para)) + "</p>"))
            para = []
        if lst:
            out.append(("html", f"<{lst_tag}>" + "".join(f"<li>{inline(i)}</li>" for i in lst) + f"</{lst_tag}>"))
            lst, lst_tag = [], None

    for line in md.splitlines():
        t = line.strip()
        if not t:
            flush(); continue
        m3 = re.match(r"###\s+(.*)", t)
        if m3:
            flush(); out.append(("h3", m3.group(1).strip())); continue
        if t.startswith("|"):
            flush(); tbl.append(t); continue
        if tbl:
            out.append(("html", table_html(tbl))); tbl.clear()
        mu = re.match(r"-\s+(.*)", t)
        mo = re.match(r"\d+\.\s+(.*)", t)
        if mu or mo:
            tag = "ul" if mu else "ol"
            if lst and lst_tag != tag:
                flush()
            if para:
                flush()
            lst_tag = tag
            lst.append((mu or mo).group(1))
            continue
        if lst:
            flush()
        para.append(t)
    flush()
    if tbl:
        out.append(("html", table_html(tbl)))
    return out


def table_html(rows):
    rows = [r for r in rows if not re.match(r"^\|\s*-{3,}", r)]
    cells = [[inline(c.strip()) for c in r.strip().strip("|").split("|")] for r in rows]
    th = "padding:12px 14px;background:#1a1a2e;color:#ffffff;text-align:left;font-size:15px;"
    out = ['<div style="overflow-x:auto;-webkit-overflow-scrolling:touch;margin:16px 0;">'
           '<table style="border-collapse:collapse;width:100%;min-width:520px;font-size:15px;line-height:1.5;">']
    out.append("<thead><tr>" + "".join(f'<th style="{th}">{c}</th>' for c in cells[0]) + "</tr></thead><tbody>")
    for i, r in enumerate(cells[1:]):
        bg = "#f4f6fb" if i % 2 else "#ffffff"
        out.append("<tr>" + "".join(
            f'<td style="padding:12px 14px;background:{bg};border-bottom:1px solid #dfe3ee;vertical-align:top;">{c}</td>' for c in r) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def plain(html):
    return re.sub(r"<[^>]+>", "", html)


# ---------------------------------------------------------------- elementor widgets
def w_heading(text, level="h2", color="#1a1a2e", align="left"):
    s = {"title": text, "align": align, "title_color": color,
         "typography_typography": "custom",
         "typography_font_size": {"size": 28 if level == "h2" else 22, "unit": "px"}}
    if level != "h2":
        s["header_size"] = level
    return {"id": gid(), "elType": "widget", "widgetType": "heading", "elements": [], "settings": s}


def w_text(html, dark=False):
    if dark:   # matches post 4015: theme overrides #aaaacc, so force light text with !important
        html = re.sub(r"<p>", '<p style="color:#f8fafc !important;text-align:center !important;font-size:18px;line-height:1.6;max-width:720px;margin:0 auto 14px auto !important;">', html)
    return {"id": gid(), "elType": "widget", "widgetType": "text-editor", "elements": [],
            "settings": {"editor": html}}


def w_image(m):
    return {"id": gid(), "elType": "widget", "widgetType": "image", "elements": [],
            "settings": {"image": {"id": m["id"], "url": m["url"], "alt": m["alt"], "source": "library", "size": "full"}, "image_size": "full",
                         "align": "center", "width": {"size": 100, "unit": "%"},
                         "border_radius": {"top": "10", "right": "10", "bottom": "10", "left": "10", "unit": "px"}}}


def w_button(text, url):
    return {"id": gid(), "elType": "widget", "widgetType": "button", "elements": [],
            "settings": {"text": text, "link": {"url": url, "is_external": "", "nofollow": ""},
                         "align": "center", "background_color": "#e94560", "button_text_color": "#ffffff",
                         "border_radius": {"size": 6, "unit": "px"},
                         "_margin": {"unit": "px", "top": "20", "right": "0", "bottom": "0", "left": "0", "isLinked": False}}}


def w_accordion(pairs):
    tabs = [{"_id": gid(), "tab_title": q, "tab_content": a} for q, a in pairs]
    return {"id": gid(), "elType": "widget", "widgetType": "accordion", "elements": [], "settings": {"title_color": "#e94560", "tab_active_color": "#e94560", "icon_color": "#e94560", "icon_active_color": "#e94560", "tabs": tabs}}


def section(widgets, bg, conclusion=False):
    pad = ({"top": "20", "bottom": "30", "unit": "px"} if conclusion
           else {"top": "60", "bottom": "60", "unit": "px"})
    return {"id": gid(), "elType": "section", "isInner": False,
            "settings": {"background_background": "classic", "background_color": bg, "padding": pad},
            "elements": [{"id": gid(), "elType": "column", "isInner": False,
                          "settings": {"_column_size": 100, "width": "100",
                                       "padding": {"unit": "px", "top": "20", "right": "20", "bottom": "20", "left": "20", "isLinked": True}},
                          "elements": widgets}]}


def w_html(code):
    return {"id": gid(), "elType": "widget", "widgetType": "html", "elements": [], "settings": {"html": code}}


def upload_image(slot, path, alt):
    """Native-resolution export, never resized. Body: crop to the 860:452 display ratio. Featured: pad to ~2.04:1 with the
    scene's own edge colours (original pixels untouched) so WordPress's hard-cropped hero copy never trims content."""
    im = Image.open(path).convert("RGB")
    if slot == "featured":
        import numpy as np
        from PIL import ImageFilter
        w0, h0 = im.size
        HH = round(w0 / 2.04); padv = max(0, (HH - h0) // 2); FADE = 56; strip = 36
        top_fill = im.crop((0, 0, w0, strip)).resize((w0, padv + FADE), Image.LANCZOS).filter(ImageFilter.GaussianBlur(18))
        bot_fill = im.crop((0, h0 - strip, w0, h0)).resize((w0, padv + FADE), Image.LANCZOS).filter(ImageFilter.GaussianBlur(18))
        canvas = Image.new("RGB", (w0, h0 + 2 * padv))
        canvas.paste(top_fill, (0, 0)); canvas.paste(bot_fill, (0, h0 + 2 * padv - padv - FADE))
        a = np.ones((h0, 1), dtype=np.float32); ramp = np.linspace(0, 1, FADE, dtype=np.float32) ** 1.2
        a[:FADE, 0] = ramp; a[h0 - FADE:, 0] = ramp[::-1]
        canvas.paste(im, (0, padv), Image.fromarray((np.repeat(a, w0, axis=1) * 255).astype("uint8"), "L"))
        im = canvas
        assert im.width >= 1400, f"{slot} too small: {im.size}"
    else:
        ratio = 860 / 452
        w = min(im.width, round(im.height * ratio)); h = round(w / ratio)
        if h > im.height:
            h = im.height; w = round(h * ratio)
        l, t = (im.width - w) // 2, (im.height - h) // 2
        im = im.crop((l, t, l + w, t + h))
        assert im.width >= 1600, f"{slot} too small for 2x: {im.size}"
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=93, subsampling=0, optimize=True)
    data = buf.getvalue()
    print(f"  {slot}: {im.size[0]}x{im.size[1]} {len(data)//1024} KB")
    req = urllib.request.Request(f"{WP}/media", data=data, method="POST",
                                 headers={**H, "Content-Type": "image/jpeg",
                                          "Content-Disposition": f'attachment; filename="{SLUG}-{slot}.jpg"'})
    mid = json.load(urllib.request.urlopen(req, timeout=120))
    req2 = urllib.request.Request(f"{WP}/media/{mid['id']}", method="POST",
                                  data=json.dumps({"alt_text": alt, "title": f"{SLUG} {slot}", "caption": CAPTIONS.get(slot, "")}).encode(),
                                  headers={**H, "Content-Type": "application/json"})
    mid = json.load(urllib.request.urlopen(req2, timeout=60))
    return {"id": mid["id"], "url": mid["source_url"], "alt": alt}


def post_json(url, payload, method="POST"):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), method=method,
                                 headers={**H, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=90))




# ---------------------------------------------------------------- driver
raw = open(CFG["draft"], encoding="utf-8").read()
FM = raw.split("---", 2)[1]
body_md = raw.split("---", 2)[2].split("\n---\n")[0].strip()


def fm(k):
    return re.search(rf'^{k}:\s*"?(.*?)"?\s*$', FM, re.M).group(1)


TITLE = re.search(r"^#\s+(.*)$", body_md, re.M).group(1).strip()
YOAST_TITLE, YOAST_DESC, FOCUS = fm("yoast_title"), fm("yoast_metadesc"), fm("focus_keyphrase")
body_md = re.sub(r"^#\s+.*\n", "", body_md, count=1, flags=re.M)
m = re.match(r"\s*\*(.+?)\*\s*\n", body_md)
NOTE = m.group(1) if m else ""
if m:
    body_md = body_md[m.end():]

parsed = []
for p in [p for p in re.split(r"(?m)^## ", body_md) if p.strip()]:
    t, _, rest = p.partition("\n")
    t = t.strip()
    kind = {"quick answer": "qa", "key takeaways": "kt", "frequently asked questions": "faq",
            "conclusion": "concl"}.get(t.lower(), "body")
    parsed.append((kind, t, rest))
kinds = [k for k, _, _ in parsed]
for r in ("qa", "kt", "faq", "concl"):
    assert kinds.count(r) == 1, kinds
# ChatSKU house order: dark conclusion, then the FAQ accordion
fq = [x for x in parsed if x[0] == "faq"][0]
parsed = [x for x in parsed if x[0] != "faq"] + [fq]

BODY_COLORS = ["#f0f4ff", "#ffffff", "#f9f9fb", "#ffffff"]
sections, faq_pairs, bi = [], [], 0
_d = datetime.date.today()
_nd = _d.strftime("%B ") + str(_d.day) + _d.strftime(", %Y")
byline = w_html(
    f'<p class="post-byline" style="font-size:14px;color:#374151;margin:0 0 10px;">By ChatSKU Team &middot; Published '
    f'<time datetime="{_d.isoformat()}">{_nd}</time> &middot; Updated <time datetime="{_d.isoformat()}">{_nd}</time></p>'
    + (f'<p style="font-size:14px;color:#6b7280;font-style:italic;margin:0 0 18px;">{inline(NOTE)}</p>' if NOTE else ""))

for kind, title, md in parsed:
    bl = blocks(md)
    if kind == "qa":
        box = "".join(h for t, h in bl if t == "html")
        box = ('<div style="border-left:5px solid #e94560;background:#ffffff;padding:18px 22px;border-radius:8px;'
               'box-shadow:0 2px 10px rgba(26,26,46,.06);">' + box + '</div>')
        sections.append(section([byline, w_heading(title), w_text(box)], "#f9f9fb"))
    elif kind == "kt":
        sections.append(section([w_heading(title)] + [w_text(h) for t, h in bl if t == "html"], "#ffffff"))
    elif kind == "body":
        w = [w_heading(title)]
        for t, v in bl:
            w.append(w_heading(v, "h3") if t == "h3" else w_text(v))
        for slot, (_, _, after) in IMAGES.items():
            if after == title:
                w.append(("IMG", slot))
        sections.append(section(w, BODY_COLORS[bi % 4]))
        bi += 1
    elif kind == "concl":
        paras = "".join(h for t, h in bl if t == "html")
        paras = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', r'\2', paras)  # the CTA is the button
        sections.append(section([w_heading(f'<span style="color:#f8fafc">{title}</span>', color="#f8fafc", align="center"),
                                 w_text(paras, dark=True), w_button("See the live demo", DEMO_URL)],
                                "#1a1a2e", conclusion=True))
    elif kind == "faq":
        pairs, q, ans = [], None, []
        for t, v in bl:
            if t == "h3":
                if q:
                    pairs.append((q, "".join(ans)))
                q, ans = v, []
            else:
                ans.append(v)
        if q:
            pairs.append((q, "".join(ans)))
        faq_pairs = pairs
        sections.append(section([w_heading(title), w_accordion(pairs)], "#f9f9fb"))


def schema_block(pairs):
    now = datetime.date.today().isoformat()
    url = f"https://chatsku.com/{SLUG}/"
    objs = [{"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": YOAST_DESC,
             "datePublished": now, "dateModified": now,
             "author": {"@type": "Organization", "name": "ChatSKU Team", "url": "https://chatsku.com/"},
             "publisher": {"@type": "Organization", "name": "ChatSKU", "url": "https://chatsku.com/"},
             "mainEntityOfPage": url},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://chatsku.com/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://chatsku.com/blog/"},
                {"@type": "ListItem", "position": 3, "name": TITLE, "item": url}]},
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in pairs]}]
    return "".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>" for o in objs)


sections.append(section([w_html(schema_block(faq_pairs))], "#f9f9fb"))
placed = [w[1] for s in sections for w in s["elements"][0]["elements"] if isinstance(w, tuple)]
assert sorted(placed) == sorted(k for k in IMAGES if IMAGES[k][2]), placed


def resolve(secs, media):
    for s in secs:
        c = s["elements"][0]
        c["elements"] = [w_image(media[x[1]]) if isinstance(x, tuple) else x for x in c["elements"]]
    return secs


content = [f'<p><em>{inline(NOTE)}</em></p>'] if NOTE else []
for kind, title, md in parsed:
    content.append(f"<h2>{title}</h2>")
    for t, v in blocks(md):
        content.append(f"<h3>{v}</h3>" if t == "h3" else v)
CONTENT_HTML = "".join(content)
assert "—" not in CONTENT_HTML and "&mdash;" not in CONTENT_HTML


def post_json(url, payload):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST",
                                 headers={**H, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=120))


for slot, (path, alt, _) in IMAGES.items():
    assert 80 <= len(alt) <= 150, (slot, len(alt))
assert 120 <= len(YOAST_DESC) <= 160 and len(YOAST_TITLE) <= 60
print("sections:", [k for k, _, _ in parsed], "| words ~", len(re.sub("<[^>]+>", " ", CONTENT_HTML).split()),
      "| faq", len(faq_pairs))
if MODE == "dry":
    sys.exit(0)

pid = CFG["post_id"]
st_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"{SLUG}_push_state.json")
st = json.load(open(st_path)) if os.path.exists(st_path) else {}
if st.get("media") and not os.environ.get("NEW_IMAGES"):
    media = st["media"]
else:
    for slot, (path, alt, _) in IMAGES.items():
        assert os.path.exists(path), path
    media = {slot: upload_image(slot, path, alt) for slot, (path, alt, _) in IMAGES.items()}
    st["media"] = media
    json.dump(st, open(st_path, "w"), indent=2)
payload = {"title": TITLE, "content": CONTENT_HTML, "featured_media": media["featured"]["id"],
           "categories": CFG.get("categories", [22, 29]), "excerpt": YOAST_DESC,
           "meta": {"_elementor_edit_mode": "builder", "_elementor_template_type": "wp-post",
                    "_elementor_data": json.dumps(resolve(sections, media), ensure_ascii=False),
                    "_yoast_wpseo_title": YOAST_TITLE, "_yoast_wpseo_metadesc": YOAST_DESC,
                    "_yoast_wpseo_focuskw": FOCUS}}
if MODE == "publish":
    payload["status"] = "publish"
post = post_json(f"{WP}/posts/{pid}", payload)
print("post", pid, post["status"], post["link"])
st.update({"post_id": pid, "link": post["link"], "status": post["status"]})
json.dump(st, open(st_path, "w"), indent=2)
try:
    urllib.request.urlopen(urllib.request.Request("https://chatsku.com/wp-json/elementor/v1/cache", headers=H,
                                                  method="DELETE"), timeout=60)
    print("elementor cache cleared")
except Exception as e:
    print("cache clear:", e)
