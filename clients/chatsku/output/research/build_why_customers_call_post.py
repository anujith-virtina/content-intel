"""Build + push ChatSKU post: buyer chat questions -> catalog fixes (Format D), WordPress DRAFT. Master manual v1.1.

Usage:
  python build_best_b2b_platforms_post.py            # dry run
  python build_best_b2b_platforms_post.py publish    # uploads 3 images, creates the WP DRAFT, sets Yoast, clears Elementor cache

Cloned from build_inquiry_count_post.py. Status is DRAFT (standing rule). Images exported at native resolution,
cropped to the 860:452 display ratio, JPEG q93 4:4:4 (image quality floor, not the old 200 KB cap).
Create-only: refuses to run if its state file exists.
"""
import datetime, base64, io, json, os, re, secrets, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import curlshim  # Cloudflare blocks Python TLS, curl passes
from PIL import Image

DRAFT = r"C:\content-intel\clients\chatsku\output\drafts\why-b2b-customers-still-call-2026-11-26.md"
DL = os.path.expanduser("~/Downloads")
ENV_PATH = r"C:\content-intel\.env"
STATE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "why_customers_call_push_state.json")

WP = "https://chatsku.com/wp-json/wp/v2"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0.0.0 Safari/537.36")
SLUG = "why-b2b-customers-still-call"
CATEGORIES = [22, 29]   # B2B Commerce / Chatbot. NEVER 25 (DFW Local).
DEMO_URL = "https://chatsku.com/demo/"

IMG_DIR = os.environ.get("IMG_DIR_OVERRIDE", r"C:\content-intel\clients\chatsku\output\images-why-customers-call")
IMAGES = {
    "featured": (os.path.join(IMG_DIR, "featured-raw.png"),
                 'Inside sales rep on a phone call at a distributor desk with a product catalog open and a notepad of tally marks',
                 None),
    "body1": (os.path.join(IMG_DIR, "body1-raw.png"),
              "Account manager on the phone with a customer at a manufacturer's office, going over a printed spec sheet for a custom job",
              'Is a phone call always a sign your website failed?'),
    "body2": (os.path.join(IMG_DIR, "body2-raw.png"),
              'Sales ops lead and inside sales rep sorting printed call notes into three piles at a conference table in a distributor office',
              'How do you sort your calls into keep, move or fix?'),
    "body3": (os.path.join(IMG_DIR, "body3-raw.png"),
              'Order desk clerk at a wholesale distributor comparing a long emailed purchase order printout with an inventory screen',
              "Which calls can a catalog assistant take, and which can't it touch?"),
}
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


# ---------------------------------------------------------------- source parse
raw = open(DRAFT, encoding="utf-8").read()
body_md = re.sub(r"^---.*?---\s*", "", raw, count=1, flags=re.S)
body_md = body_md.split("<!-- BUILD NOTES")[0].split("<!-- LEDGERS")[0]                       # build notes never ship
body_md = re.sub(r"\n-{3,}\s*$", "", body_md.rstrip())               # trailing horizontal rule
TITLE = re.search(r"^#\s+(.*)$", body_md, flags=re.M).group(1).strip()
FM = raw.split("---")[1]
YOAST_TITLE = re.search(r"^meta_title:\s*(.*)$", FM, re.M).group(1).strip()
YOAST_DESC = re.search(r"^meta_description:\s*(.*)$", FM, re.M).group(1).strip()
body_md = re.sub(r"^#\s+.*\n", "", body_md, count=1, flags=re.M)     # H1 is the WP title
body_md = re.sub(r"\*\*Meta (title|description):\*\*.*\n?", "", body_md)
body_md = re.sub(r"^\[\[IMG\d\]\]\s*$", "", body_md, flags=re.M)
body_md = re.sub(r"\[(?:FEATURED|BODY) IMAGE:.*?\]\s*", "", body_md, flags=re.S)
assert "[[" not in body_md

parts = [p for p in re.split(r"(?m)^## ", body_md) if p.strip()]
parsed = []
for p in parts:
    title, _, rest = p.partition("\n")
    title = title.strip()
    label = title.lower()
    if label == "executive summary": kind = "exec"
    elif label.startswith("introduction"): kind = "intro"
    elif label == "people also ask": kind = "paa"
    elif label.startswith("conclusion"): kind = "concl"
    elif label == "frequently asked questions": kind = "faq"
    else: kind = "body"
    parsed.append((kind, title, rest))

kinds = [k for k, _, _ in parsed]
for req in ("exec", "intro", "paa", "concl", "faq"):
    if kinds.count(req) != 1:
        sys.exit(f"BLOCKING: expected exactly one '{req}' section, got {kinds}")
if kinds.index("faq") < kinds.index("concl"):
    sys.exit("BLOCKING: FAQ must come after Conclusion")

# Conclusion: the rules forbid inline CTA links in the body text; the CTA is the button widget.
CONCL_TEXT = None
CONCL_BUTTON = ("See the live demo", DEMO_URL)


def concl_paras(bl):
    """Draft conclusion paragraphs minus any link paragraph (CTA is the button widget)."""
    paras = [h for t, h in bl if t == "html" and "<a " not in h]
    return paras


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
            "settings": {"image": {"id": m["id"], "url": m["url"], "alt": m["alt"], "source": "library", "size": ""},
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


BODY_COLORS = ["#f0f4ff", "#ffffff", "#f9f9fb", "#ffffff"]
faq_pairs = []
sections = []
body_i = 0
for kind, title, md in parsed:
    bl = blocks(md)
    if kind == "exec":
        _d = datetime.date.today(); _nd = _d.strftime("%B ") + str(_d.day) + _d.strftime(", %Y")
        w = [w_html(f'<p class="post-byline" style="font-size:14px;color:#374151;margin:0 0 18px;">By ChatSKU Team &middot; Published <time datetime="{_d.isoformat()}">{_nd}</time> &middot; Updated <time datetime="{_d.isoformat()}">{_nd}</time></p>'), w_heading(title)] + [w_text(h) for t, h in bl if t == "html"]
        sections.append(section(w, "#f9f9fb"))
    elif kind == "intro":
        w = [w_heading(title)] + [w_text(h) for t, h in bl if t == "html"]
        sections.append(section(w, "#ffffff"))
    elif kind == "body":
        w = [w_heading(title)]
        for t, v in bl:
            w.append(w_heading(v, "h3") if t == "h3" else w_text(v))
        for slot, (_, _, after) in IMAGES.items():
            if after == title:
                w.append(("IMG", slot))     # image widget appended after text, resolved below
        sections.append(section(w, BODY_COLORS[body_i % 4]))
        body_i += 1
    elif kind == "paa":
        w = [w_heading(title)]
        for t, v in bl:
            w.append(w_heading(v, "h3") if t == "h3" else w_text(v))
        sections.append(section(w, BODY_COLORS[body_i % 4]))
        body_i += 1
    elif kind == "concl":
        w = [w_heading(f'<span style="color:#f8fafc">{title}</span>', color="#f8fafc", align="center"), w_text("".join(concl_paras(bl)), dark=True),
             w_button(*CONCL_BUTTON)]
        sections.append(section(w, "#1a1a2e", conclusion=True))
    elif kind == "faq":
        pairs, q, ans = [], None, []
        for t, v in bl:
            if t == "h3":
                if q: pairs.append((q, "".join(ans)))
                q, ans = v, []
            else:
                ans.append(v)
        if q: pairs.append((q, "".join(ans)))
        faq_pairs = pairs
        sections.append(section([w_heading(title), w_accordion(pairs)], "#f9f9fb"))




def schema_block(pairs):
    now = datetime.date.today().isoformat()
    art = {"@context": "https://schema.org", "@type": "Article", "headline": TITLE,
           "description": YOAST_DESC, "datePublished": now, "dateModified": now,
           "author": {"@type": "Organization", "name": "ChatSKU Team", "url": "https://chatsku.com/"},
           "publisher": {"@type": "Organization", "name": "ChatSKU", "url": "https://chatsku.com/"},
           "mainEntityOfPage": f"https://chatsku.com/{SLUG}/"}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://chatsku.com/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://chatsku.com/blog/"},
        {"@type": "ListItem", "position": 3, "name": TITLE, "item": f"https://chatsku.com/{SLUG}/"}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in pairs]}
    return "".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>" for o in (art, bc, faq))


sections.append(section([w_html(schema_block(faq_pairs))], "#f9f9fb"))

# every image slot must have been placed exactly once
placed = [w[1] for sec in sections for w in sec["elements"][0]["elements"] if isinstance(w, tuple)]
assert sorted(placed) == sorted(k for k in IMAGES if IMAGES[k][2] is not None), f"image placement {placed}"


def resolve(sections_, media):
    out = []
    for sec in sections_:
        col = sec["elements"][0]
        col["elements"] = [w_image(media[x[1]]) if isinstance(x, tuple) else x for x in col["elements"]]
        out.append(sec)
    return out


# WP content field: plain semantic HTML, no <img>, no Elementor markup.
content_parts = []
for kind, title, md in parsed:
    if kind == "concl":
        content_parts.append(f"<h2>{title}</h2>" + "".join(concl_paras(blocks(md))))
        continue
    content_parts.append(f"<h2>{title}</h2>")
    for t, v in blocks(md):
        content_parts.append(f"<h3>{v}</h3>" if t == "h3" else v)
CONTENT_HTML = "".join(content_parts)
assert "<img" not in CONTENT_HTML and "\u2014" not in CONTENT_HTML and "&mdash;" not in CONTENT_HTML
concl_html = CONTENT_HTML.split("<h2>Conclusion")[1].split("<h2>")[0]
assert not re.search(r'<a href="https://chatsku\.com', concl_html), "conclusion must have no inline links"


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


def main():
    publish = len(sys.argv) > 1 and sys.argv[1].lower() == "publish"
    for slot, (path, alt, _) in IMAGES.items():
        assert 80 <= len(alt) <= 150, f"{slot} alt length {len(alt)}"
        assert os.path.exists(path), path
    assert 150 <= len(YOAST_DESC) <= 160, f"meta desc length {len(YOAST_DESC)}"
    assert len(YOAST_TITLE) <= 60, f"meta title length {len(YOAST_TITLE)}"

    if len(sys.argv) > 1 and sys.argv[1].lower() == "update":
        st = json.load(open(STATE_PATH, encoding="utf-8"))
        pid, media = st["post_id"], st["media"]
        live = json.load(urllib.request.urlopen(urllib.request.Request(f"{WP}/posts/{pid}?context=edit&_fields=id,status,featured_media", headers=H), timeout=60))
        elementor = json.dumps(resolve(sections, media), ensure_ascii=False)
        payload = {"title": TITLE, "content": CONTENT_HTML, "featured_media": live["featured_media"],
                   "meta": {"_elementor_edit_mode": "builder", "_elementor_template_type": "wp-post",
                            "_elementor_data": elementor,
                            "_yoast_wpseo_title": YOAST_TITLE, "_yoast_wpseo_metadesc": YOAST_DESC}}
        if os.environ.get("NEW_IMAGES"):
            media = {slot: upload_image(slot, path, alt) for slot, (path, alt, _) in IMAGES.items()}
            st["media"] = media; st["media_history"] = st.get("media_history", []) + [st["media"]]
            json.dump(st, open(STATE_PATH, "w", encoding="utf-8"), indent=2)
            elementor = json.dumps(resolve(sections, media), ensure_ascii=False)
            payload["featured_media"] = media["featured"]["id"]
            payload["meta"]["_elementor_data"] = elementor
            print("new media:", {k: v["id"] for k, v in media.items()})
        post = post_json(f"{WP}/posts/{pid}", payload)
        print("updated post", pid, "status stays:", post["status"], post["link"])
        try:
            urllib.request.urlopen(urllib.request.Request("https://chatsku.com/wp-json/elementor/v1/cache", headers=H, method="DELETE"), timeout=60); print("elementor cache cleared")
        except Exception as e:
            print("cache clear error:", e)
        return

    if not publish:
        print("DRY RUN ok")
        print(f"sections: {kinds}")
        print(f"meta title {len(YOAST_TITLE)} chars, meta desc {len(YOAST_DESC)} chars")
        print(f"content html chars: {len(CONTENT_HTML)}; words ~{len(plain(CONTENT_HTML).split())}")
        print("Run with 'publish' to upload images and create the WordPress draft.")
        return

    if os.path.exists(STATE_PATH):
        sys.exit("BLOCKING: state file exists, post was already created. Check live state before re-running.")
    media = {slot: upload_image(slot, path, alt) for slot, (path, alt, _) in IMAGES.items()}
    print("media:", {k: v["id"] for k, v in media.items()})
    final_sections = resolve(sections, media)
    elementor = json.dumps(final_sections, ensure_ascii=False)
    payload = {
        "title": TITLE, "slug": SLUG, "status": "draft", "content": CONTENT_HTML, "author": 1,
        "categories": CATEGORIES, "featured_media": media["featured"]["id"],
        "meta": {"_elementor_edit_mode": "builder", "_elementor_template_type": "wp-post",
                 "_elementor_data": elementor,
                 "_yoast_wpseo_title": YOAST_TITLE, "_yoast_wpseo_metadesc": YOAST_DESC},
    }
    post = post_json(f"{WP}/posts", payload)
    pid = post["id"]
    print("created draft post", pid, post["link"])
    json.dump({"post_id": pid, "link": post["link"], "media": media},
              open(STATE_PATH, "w", encoding="utf-8"), indent=2)
    chk = json.load(urllib.request.urlopen(urllib.request.Request(
        f"{WP}/posts/{pid}?context=edit", headers=H), timeout=60))
    print("status:", chk["status"], "| featured:", chk["featured_media"],
          "| yoast title:", chk["meta"].get("_yoast_wpseo_title"),
          "| yoast desc set:", bool(chk["meta"].get("_yoast_wpseo_metadesc")),
          "| elementor data chars:", len(chk["meta"].get("_elementor_data") or ""))
    req = urllib.request.Request("https://chatsku.com/wp-json/elementor/v1/cache", headers=H, method="DELETE")
    try:
        urllib.request.urlopen(req, timeout=60); print("elementor cache cleared")
    except Exception as e:
        print("cache clear error:", e)


if __name__ == "__main__":
    main()
