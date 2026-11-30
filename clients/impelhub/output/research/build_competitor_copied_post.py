"""
Build + QA + push ImpelHub draft "competitor-copied-your-feature" (2026-11-26).

Widget settings are cloned from post 12478 AFTER the user's manual repair
(boxed 860 containers, arrow TL;DR + arrow TOC in lavender box, css_id anchors,
blog-title-h2 class, nested-accordion). Reference JSON is fetched live.

  python build_competitor_copied_post.py          # QA + build, write artifacts, no push
  python build_competitor_copied_post.py --push   # also create the WP draft (once)
"""
import re, io, json, base64, copy, hashlib, html, sys, os, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content_competitor_copied as C

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "C:/content-intel/clients/impelhub/output"
STATE = os.path.join(HERE, "competitor_copied_push_state.json")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
ARROW = '<span style="color: #5736fd;">\u2192</span>'


def creds():
    env = dict(re.findall(r'^([A-Z_]+)=(.*)$',
                          io.open("C:/content-intel/.env", encoding="utf-8").read(), re.M))
    return env["IMPELHUB_WP_USERNAME"].strip(), env["IMPELHUB_WP_APP_PASSWORD"].strip()


def api(path, data=None, method="GET"):
    u, p = creds()
    tok = base64.b64encode(f"{u}:{p}".encode()).decode()
    body = json.dumps(data, ensure_ascii=False).encode("utf-8") if data is not None else None
    req = urllib.request.Request(
        f"https://impelhub.com/wp-json/wp/v2/{path}", data=body, method=method,
        headers={"Authorization": f"Basic {tok}", "User-Agent": UA,
                 "Content-Type": "application/json; charset=utf-8"})
    return json.load(urllib.request.urlopen(req, timeout=120))


# ---------------------------------------------------------------- templates
ref = api("posts/12478?context=edit")
REF = json.loads(ref["meta"]["_elementor_data"])


def find(pred):
    for c in REF:
        for w in c["elements"]:
            if pred(w):
                return w
    raise SystemExit("template not found")


T_CON = {k: v for k, v in REF[3]["settings"].items() if k != "_element_id"}
T_H2 = {k: v for k, v in find(lambda w: w.get("widgetType") == "heading" and "css_id" in w["settings"])["settings"].items()
        if k not in ("title", "css_id")}
T_H3 = {k: v for k, v in find(lambda w: w.get("widgetType") == "heading" and w["settings"].get("header_size") == "h3")["settings"].items()
        if k != "title"}
T_TXT = {k: v for k, v in find(lambda w: w.get("widgetType") == "text-editor")["settings"].items() if k != "editor"}
_acc = find(lambda w: w.get("widgetType") == "nested-accordion")
T_ACC = {k: v for k, v in _acc["settings"].items() if k != "items"}
T_PANE = dict(_acc["elements"][0]["settings"])
T_PANE_TXT = {k: v for k, v in _acc["elements"][0]["elements"][0]["settings"].items() if k != "editor"}

assert "content_width" not in T_CON or T_CON["content_width"] == "boxed", T_CON
assert T_CON["boxed_width"]["size"] == 860
assert T_H2["_css_classes"] == "blog-title-h2"

_n = [0]


def eid():
    _n[0] += 1
    return hashlib.md5(f"{C.SLUG}-{_n[0]}".encode()).hexdigest()[:7]


def con(children, anchor=None):
    s = copy.deepcopy(T_CON)
    if anchor:
        s["_element_id"] = anchor
    return {"id": eid(), "elType": "container", "settings": s, "elements": children, "isInner": False}


def h2(text, anchor):
    s = copy.deepcopy(T_H2); s.update({"title": text, "css_id": anchor})
    return {"id": eid(), "elType": "widget", "settings": s, "elements": [], "widgetType": "heading"}


def h3(text):
    s = copy.deepcopy(T_H3); s["title"] = text
    return {"id": eid(), "elType": "widget", "settings": s, "elements": [], "widgetType": "heading"}


def txt(htm, pane=False):
    s = copy.deepcopy(T_PANE_TXT if pane else T_TXT); s["editor"] = htm
    return {"id": eid(), "elType": "widget", "settings": s, "elements": [], "widgetType": "text-editor"}


# ---------------------------------------------------------------- build
FAQ_H = "Frequently Asked Questions"
_MF = os.path.join(HERE, "competitor_copied_media.json")
MEDIA = json.load(open(_MF)) if os.path.exists(_MF) else {}


def toc_html():
    items = [(a, t) for a, t, _ in C.SECTIONS] + [("conclusion", "Conclusion"), ("faq", FAQ_H)]
    inner = "".join(f'<p>{ARROW} <a href="#{a}">{html.escape(t, quote=False)}</a></p>' for a, t in items)
    return ('<div style="background: #FBE9FF; border-radius: 8px; padding: 18px 24px;">'
            '<div style="font-weight: bold; color: #0d0b1e; font-size: 18px; margin-bottom: 8px;">'
            'Table of Contents</div>' + inner + '</div>')


def build():
    els, semantic = [], []
    # TL;DR
    tl = "".join(f"<p>{ARROW} {t}</p>" for t in C.TLDR)
    els.append(con([h2("TL;DR: Key takeaways", "tldr"), txt(tl)]))
    semantic.append(f'<h2 id="tldr">TL;DR: Key takeaways</h2>\n{tl}')
    # TOC
    els.append(con([txt(toc_html())])); semantic.append(toc_html())
    # Intro
    intro = "".join(f"<p>{p}</p>" for p in C.INTRO)
    els.append(con([txt(intro)])); semantic.append(intro)
    # Body
    for anchor, title, blocks in C.SECTIONS:
        kids, buf, sem = [h2(title, anchor)], [], [f'<h2 id="{anchor}">{title}</h2>']

        def flush():
            if buf:
                kids.append(txt("".join(buf))); sem.append("".join(buf)); buf.clear()
        for kind, val in blocks:
            if kind == "p":
                buf.append(f"<p>{val}</p>")
            elif kind == "html":
                buf.append(val)
            elif kind == "h3":
                flush(); kids.append(h3(val)); sem.append(f"<h3>{val}</h3>")
            elif kind == "img" and val in MEDIA:
                # 12478 pattern: inline <img> inside its own text-editor widget, displayed 860x452
                m = MEDIA[val]
                flush()
                tag = (f'<p><img class="alignnone wp-image-{m["id"]} size-full" src="{m["url"]}" '
                       f'alt="{html.escape(m["alt"])}" width="860" height="452" /></p>')
                kids.append(txt(tag)); sem.append(tag)
        flush()
        els.append(con(kids, anchor)); semantic.append("\n".join(sem))
    # Conclusion
    concl = "".join(f"<p>{p}</p>" for p in C.CONCLUSION)
    els.append(con([h2("Conclusion", "conclusion"), txt(concl)], "conclusion"))
    semantic.append(f'<h2 id="conclusion">Conclusion</h2>\n{concl}')
    # FAQ
    items, panes, sem_faq = [], [], []
    for q, ans in C.FAQ:
        i = eid()
        items.append({"item_title": q, "element_id": i, "item_title_id": i, "_id": i})
        body = "".join(f"<p>{p}</p>" for p in ans)
        panes.append({"id": eid(), "elType": "container", "settings": copy.deepcopy(T_PANE),
                      "elements": [txt(body, pane=True)], "isInner": True})
        sem_faq.append(f"<h4>{q}</h4>{body}")
    acc = {"id": eid(), "elType": "widget", "settings": dict(copy.deepcopy(T_ACC), items=items),
           "elements": panes, "widgetType": "nested-accordion"}
    # FAQPage JSON-LD mirrors the visible FAQ exactly (master manual: schema matches content)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": html.unescape(re.sub(r"<[^>]+>", "", q)),
         "acceptedAnswer": {"@type": "Answer", "text": " ".join(
             html.unescape(re.sub(r"<[^>]+>", "", p)) for p in ans)}} for q, ans in C.FAQ]}
    ld_w = {"id": eid(), "elType": "widget", "widgetType": "html", "elements": [],
            "settings": {"html": '<script type="application/ld+json">'
                         + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"}}
    els.append(con([h2(FAQ_H, "faq"), acc, ld_w], "faq"))
    semantic.append(f'<h2 id="faq">{FAQ_H}</h2>\n' + "\n".join(sem_faq))
    # CTA
    els.append(con([txt(C.CTA)])); semantic.append(C.CTA)
    return els, "\n\n".join(semantic)


# ---------------------------------------------------------------- QA
BANNED = ["delve", "landscape", "realm", "tapestry", "leverage", "robust", "seamless", "unlock",
          "elevate", "empower", "game-changer", "game changer", "game-changing", "crucial", "pivotal",
          "furthermore", "moreover", "it's important to note", "it's worth noting", "in conclusion",
          "ultimately", "at the end of the day", "when it comes to", "have you ever wondered",
          "fast-paced", "ever-evolving", "ecosystem", "synergize", "best-in-class", "cutting-edge",
          "revolutionary", "transform your", "transformative", "innovative solutions", "world-class",
          "industry-leading", "utilize", "facilitate", "enable", "solutions"]
BANNED_RE = [r"\bnavigat", r"^additionally", r"\bAdditionally,"]


def text_units():
    """Every human-readable paragraph, with its location."""
    out = [("tldr", t) for t in C.TLDR] + [("intro", p) for p in C.INTRO]
    for a, t, blocks in C.SECTIONS:
        out.append((a + ":h2", t))
        for k, v in blocks:
            if k in ("p", "h3"):
                out.append((a, v))
            elif k == "html":
                for li in re.findall(r"<(?:li|td)[^>]*>(.*?)</(?:li|td)>", v, re.S):
                    out.append((a + ":item", li))
    out += [("conclusion", p) for p in C.CONCLUSION]
    for q, ans in C.FAQ:
        out.append(("faq:q", q)); out += [("faq", p) for p in ans]
    return [(loc, html.unescape(re.sub("<[^>]+>", "", s))) for loc, s in out]


def sentences(t):
    t = t.replace("U.S.C.", "USC").replace("\u00a7", "s")
    return [s for s in re.split(r'(?<=[.?!])["\u201d]?\s+', t.strip()) if s]


def qa(els, semantic):
    problems = []
    blob = json.dumps(els, ensure_ascii=False) + semantic
    for d in ["\u2014", "&mdash;", "&#8212;", "&#x2014;"]:
        if d in blob:
            problems.append(f"em dash form {d!r} present")
    if "<!--" in blob:
        problems.append("HTML comment present")
    units = text_units()
    low = " ".join(t for _, t in units).lower()
    for w in BANNED:
        if re.search(r"\b" + re.escape(w) + r"\b", low):
            problems.append(f"banned word: {w}")
    for r in BANNED_RE:
        if re.search(r, " ".join(t for _, t in units), re.I | re.M):
            problems.append(f"banned pattern: {r}")
    words_total = 0
    for loc, t in units:
        ss = sentences(t)
        words_total += len(t.split())
        if len(ss) > 3 and not loc.endswith(":item"):
            problems.append(f"{loc}: {len(ss)} sentences: {t[:70]}")
        for s in ss:
            n = len(s.split())
            if n > 20:
                problems.append(f"{loc}: {n}-word sentence: {s[:80]}")
    links = re.findall(r'href="(https?://[^"]+)"', semantic)
    internal = [l for l in links if "impelhub.com" in l]
    external = [l for l in links if "impelhub.com" not in l]
    print(f"words (visible units): {words_total} | internal links {len(internal)} | external {len(external)}")
    if not 2 <= len(internal) <= 8:
        problems.append(f"internal link count {len(internal)}")
    if len(external) > 2:
        problems.append(f"external link count {len(external)}")
    if len(set(internal)) != len(internal):
        problems.append("duplicate internal link")
    # every TOC anchor has a target css_id
    ids = {w["settings"].get("css_id") for c in els for w in c["elements"] if w.get("widgetType") == "heading"}
    for a in re.findall(r'href="#([^"]+)"', toc_html()):
        if a not in ids:
            problems.append(f"TOC anchor #{a} has no css_id target")
    for c in els:
        if c["settings"].get("content_width", "boxed") != "boxed" or c["settings"]["boxed_width"]["size"] != 860:
            problems.append("container not boxed 860")
    print("Yoast title", len(C.YOAST_TITLE), "| desc", len(C.YOAST_DESC))
    if len(C.YOAST_TITLE) > 60 or not C.YOAST_TITLE.endswith("| ImpelHub"):
        problems.append("yoast title")
    if not 150 <= len(C.YOAST_DESC) <= 160:
        problems.append(f"yoast desc length {len(C.YOAST_DESC)}")
    return problems


def phrase_overlap(semantic):
    """No 8+ word sequence shared with any live post."""
    def toks(s):
        s = html.unescape(re.sub("<[^>]+>", " ", s)).lower().replace("\u2019", "'")
        return re.findall(r"[a-z0-9']+", s)
    mine = toks(semantic)
    grams = {" ".join(mine[i:i + 8]) for i in range(len(mine) - 7)}
    hits = []
    posts, pg = [], 1
    while True:   # small pages: per_page=100 with rendered content 502s on this host
        batch = api(f"posts?per_page=10&page={pg}&status=publish&_fields=id,content")
        posts += batch
        if len(batch) < 10: break
        pg += 1
    for p in posts:
        t = toks(p["content"]["rendered"])
        g = {" ".join(t[i:i + 8]) for i in range(len(t) - 7)}
        for x in grams & g:
            hits.append((p["id"], x))
    return hits


def main():
    els, semantic = build()
    data = json.dumps(els, ensure_ascii=False, separators=(",", ":"))
    json.loads(data)
    problems = qa(els, semantic)
    overlap = phrase_overlap(semantic)
    for h in overlap:
        problems.append(f"8-word overlap with post {h[0]}: {h[1]}")
    n_h2 = sum(1 for c in els for w in c["elements"] if w.get("widgetType") == "heading" and "css_id" in w["settings"])
    n_h3 = sum(1 for c in els for w in c["elements"] if w["settings"].get("header_size") == "h3")
    print(f"containers {len(els)} | h2 {n_h2} | h3 {n_h3} | faq {len(C.FAQ)} | _elementor_data bytes {len(data)}")
    io.open(os.path.join(HERE, "competitor_copied_elementor.json"), "w", encoding="utf-8").write(data)
    io.open(os.path.join(HERE, "competitor_copied_content.html"), "w", encoding="utf-8").write(semantic)
    # draft markdown for the record
    md = ["---", f"title: {C.TITLE}", "client: impelhub", "date: 2026-11-26",
          "topic: How a B2B founder should respond when a competitor copies their feature",
          "audience: B2B founders, CEOs, growth leaders", "stage: draft", f"slug: {C.SLUG}", "---", "",
          f"# {C.TITLE}", "", f"Yoast title: {C.YOAST_TITLE}", f"Yoast description: {C.YOAST_DESC}", "",
          html.unescape(re.sub(r"<(?!/?(h2|h3|h4|li|tr)\b)[^>]+>", "", semantic.replace("</p>", "\n\n")))]
    io.open(f"{ROOT}/drafts/{C.SLUG}-2026-11-26.md", "w", encoding="utf-8").write("\n".join(md))
    if problems:
        print("QA PROBLEMS:"); [print("  -", p) for p in problems]
        if "--push" in sys.argv:
            raise SystemExit("refusing to push with QA problems")
        return
    print("QA: all checks PASS")
    if "--update" in sys.argv:
        pid = json.load(open(STATE))["id"]
        live = api(f"posts/{pid}?context=edit")
        assert live["status"] == "draft", f"post {pid} is {live['status']}, refusing to touch"
        body = {"content": semantic, "meta": {"_elementor_data": data,
                "_elementor_edit_mode": "builder", "_elementor_template_type": "wp-post"}}
        if "featured" in MEDIA:
            body["featured_media"] = MEDIA["featured"]["id"]
        api(f"posts/{pid}", body, method="POST")
        v = api(f"posts/{pid}?context=edit")
        saved = v["meta"].get("_elementor_data") or ""
        imgs = [m for m in re.findall(r'wp-image-(\d+)', saved)]
        print("status:", v["status"], "| featured_media:", v["featured_media"])
        print("_elementor_data identical:", saved == data, "| list:", isinstance(json.loads(saved), list),
              "| image ids in data:", imgs)
        print("content.raw identical:", v["content"]["raw"] == semantic)
        return
    if "--push" not in sys.argv:
        return
    if os.path.exists(STATE):
        raise SystemExit(f"state file exists ({STATE}); post already created. Update in place instead.")
    payload = {
        "title": C.TITLE, "slug": C.SLUG, "status": "draft", "content": semantic,
        "excerpt": C.EXCERPT, "categories": [2, 78],
        "meta": {"_elementor_edit_mode": "builder", "_elementor_template_type": "wp-post",
                 "_elementor_data": data,
                 "_yoast_wpseo_title": C.YOAST_TITLE, "_yoast_wpseo_metadesc": C.YOAST_DESC},
    }
    r = api("posts", payload, method="POST")
    pid = r["id"]
    json.dump({"id": pid, "created": r.get("date")}, open(STATE, "w"))
    print("CREATED draft", pid, "status", r["status"])
    v = api(f"posts/{pid}?context=edit")
    saved = v["meta"].get("_elementor_data") or ""
    print("status:", v["status"], "| slug:", v["slug"], "| categories:", v["categories"])
    print("_elementor_data identical:", saved == data, "| parses as list:", isinstance(json.loads(saved or '[]'), list),
          "| len", len(saved))
    print("edit_mode:", v["meta"].get("_elementor_edit_mode"), "| template_type:", v["meta"].get("_elementor_template_type"))
    print("content.raw identical:", v["content"]["raw"] == semantic, len(v["content"]["raw"]), len(semantic))
    print("yoast meta keys present:", [k for k in v["meta"] if "yoast" in k])
    print("yoast_head_json title:", (v.get("yoast_head_json") or {}).get("title"))
    print("yoast_head_json desc:", (v.get("yoast_head_json") or {}).get("description"))
    print("featured_media:", v["featured_media"])
    print("edit:", f"https://impelhub.com/wp-admin/post.php?post={pid}&action=elementor")
    print("preview:", f"https://impelhub.com/?p={pid}&preview=true")


if __name__ == "__main__":
    main()
