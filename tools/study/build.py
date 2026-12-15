#!/usr/bin/env python3
"""Build a 'quick study' post in EN/DA/SV from tools/study/posts/<name>.json.

Usage: python3 tools/study/build.py tools/study/posts/<name>.json
Writes /study/<slug>/, /da/studie/<slug>/, /sv/studie/<slug>/ and adds them to sitemap.xml.
"""
import json, sys, html, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = "https://martinemde.net"
DIRS = {"en": "study", "da": "da/studie", "sv": "sv/studie"}
FLAGS = {
 "en": '<svg class="flag" viewBox="0 0 60 40" aria-hidden="true"><rect width="60" height="40" fill="#012169"/><path d="M0 0L60 40M60 0L0 40" stroke="#fff" stroke-width="8"/><path d="M0 0L60 40M60 0L0 40" stroke="#C8102E" stroke-width="3"/><path d="M30 0V40M0 20H60" stroke="#fff" stroke-width="12"/><path d="M30 0V40M0 20H60" stroke="#C8102E" stroke-width="7"/></svg>',
 "da": '<svg class="flag" viewBox="0 0 37 28" aria-hidden="true"><rect width="37" height="28" fill="#C8102E"/><path d="M12 0V28M0 14H37" stroke="#fff" stroke-width="4"/></svg>',
 "sv": '<svg class="flag" viewBox="0 0 16 10" aria-hidden="true"><rect width="16" height="10" fill="#006AA7"/><path d="M6 0V10M0 5H16" stroke="#FECC02" stroke-width="2"/></svg>',
}

def e(s): return html.escape(s, quote=True)

def url(post, lg): return f"/{DIRS[lg]}/{post[lg]['slug']}/"

def num(v, lg): return f"{v:.2f}".rstrip("0").rstrip(".") if lg == "en" else f"{v:.2f}".rstrip("0").rstrip(".").replace(".", ",")

def chart(post, lg):
    t = post[lg]; bars = post["bars"]
    kind = post.get("chart_kind")
    pct = kind in ("percent", "change")  # percent: shares of 100 %; change: % change, scaled to the largest bar. No 1.0 line.
    vmax = (100 if kind == "percent" else max(b["value"] for b in bars) * 1.35) * 1.18 if pct else max(2.0, max(b["value"] for b in bars)) * 1.18
    x0, w, rowh = 4, 392, 74
    h = 40 + rowh * len(bars) + 30
    sx = lambda v: x0 + w * v / vmax
    out = [f'<svg class="chart" viewBox="0 0 420 {h}" role="img" aria-labelledby="ct"><title id="ct">{e(t["chart_title"])}</title>']
    for i, b in enumerate(bars):
        y = 40 + i * rowh
        out.append(f'<text x="{x0}" y="{y}" class="bl">{e(t["bar_labels"][b["key"]])}</text>')
        out.append(f'<rect x="{x0}" y="{y+10}" width="{w}" height="30" rx="8" fill="#EEF3EF"/>')
        out.append(f'<rect class="grow" style="animation-delay:{i*0.15:.2f}s" x="{x0}" y="{y+10}" width="{sx(b["value"])-x0:.1f}" height="30" rx="8" fill="var(--accent)"/>')
        if pct:
            out.append(f'<text x="{sx(b["value"])+10:.1f}" y="{y+31}" class="bv">{num(b["value"], lg)}{t["times"]}</text>')
        else:
            out.append(f'<line x1="{sx(1):.1f}" y1="{y+4}" x2="{sx(1):.1f}" y2="{y+46}" stroke="#1D2220" stroke-width="2" stroke-dasharray="4 4"/><text x="{sx(b["value"])+10:.1f}" y="{y+31}" class="bv">{num(b["value"], lg)}{t["times"]}</text>')
    yb = 40 + rowh * len(bars)
    if not pct:
        out.append(f'<text x="{sx(1):.1f}" y="{yb+20}" text-anchor="middle" class="bn">{"1.0" if lg=="en" else "1,0"}</text>')
    out.append('</svg>')
    return "".join(out)

CSS = """
:root{--dark:#1D2220;--dark-2:#2A302D;--neon:#7FDB9C;--pale:#EEF3EF;--bg:#F8F7F3;--cta:#8EE89B;--cta-hover:#A6EFB0;--ink:#2A3D35;--ink-soft:#55675E;--on-dark:#E4EDE7;--on-dark-soft:#C5CEC9;--display:"Archivo","Helvetica Neue",Arial,sans-serif;--body:"Inter",system-ui,-apple-system,"Segoe UI",sans-serif}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body);font-size:1.0625rem;line-height:1.6}
img{display:block;max-width:100%}
.wrap{max-width:1120px;margin:0 auto;padding:0 18px}
h1,h2,h3{font-family:var(--display);line-height:1.05;margin:0;text-wrap:balance}
p{margin:0}
a{color:var(--ink)}
.top{background:var(--dark);color:var(--on-dark);position:sticky;top:0;z-index:20}
.top .wrap{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:space-between;align-items:center;padding-top:1rem;padding-bottom:1rem}
.logo{font-family:var(--display);font-weight:900;font-size:1.15rem;letter-spacing:.04em;color:var(--on-dark);text-decoration:none}
.logo span{color:var(--neon)}
.right{display:flex;align-items:center;gap:1.2rem}
.right>a{color:var(--on-dark-soft);text-decoration:none;font-weight:600;font-size:.95rem}
.right>a:hover{color:var(--neon)}
.lang{display:inline-flex;border:1.5px solid var(--on-dark-soft);border-radius:999px;overflow:hidden;font-family:var(--display);font-weight:800;font-size:.85rem;letter-spacing:.04em}
.lang a{display:inline-flex;align-items:center;gap:.4rem;min-height:36px;padding:.35rem .75rem;color:var(--on-dark-soft);text-decoration:none}
.lang a:hover{color:var(--neon)}
.lang a[aria-current]{background:var(--neon);color:var(--dark)}
.flag{width:20px;height:14px;border-radius:3px;flex:none}
@media(max-width:560px){.lang a{font-size:0;padding:.35rem .5rem;gap:0}.lang .flag{width:22px;height:15px}}
.post{padding:2.4rem 0 3rem}
.post .wrap{display:grid;gap:2.2rem}
.meta{display:flex;flex-wrap:wrap;align-items:center;gap:.6rem;font-size:.9rem;color:var(--ink-soft)}
.pill{padding:.25rem .8rem;border-radius:999px;font-weight:700;font-size:.78rem;letter-spacing:.06em;text-transform:uppercase}
.pill.type{background:var(--dark);color:var(--neon)}
.kw-pill{display:inline-block;padding:.25rem .8rem;border-radius:999px;font-weight:700;font-size:.78rem;letter-spacing:.04em;text-transform:uppercase;background:#F0F1F0;color:#4A524E;border:1.5px solid #C9CDCA}
.pill.topic{background:var(--accent-soft);color:var(--dark);border:1.5px solid var(--accent)}
.head{display:grid;gap:1rem;max-width:760px}
.head h1{font-size:clamp(2.6rem,9vw,4.6rem);font-weight:900;letter-spacing:-.03em;text-transform:uppercase}
.dek{font-size:1.25rem;color:var(--ink-soft);max-width:46ch}
.by{display:flex;align-items:center;gap:.7rem;font-weight:600}
.by img{width:44px;height:44px;border-radius:50%;object-fit:cover}
.body{display:grid;gap:2rem}
.stat{background:var(--dark);color:var(--on-dark);border-radius:28px;padding:1.6rem 1.6rem 1.8rem;display:grid;gap:.4rem;align-content:start}
.stat b{font-family:var(--display);font-weight:900;font-size:clamp(4rem,14vw,6rem);line-height:1;color:var(--accent)}
.stat span{color:var(--on-dark-soft);font-size:1.05rem;max-width:26ch}
.card{background:#fff;border:2px solid var(--dark);border-radius:28px;padding:1.6rem}
.card h2{font-size:1.35rem;font-weight:800;margin-bottom:.4rem}
.text{display:grid;gap:1.3rem}
.text h2{font-size:1.15rem;font-weight:800;text-transform:uppercase;letter-spacing:.04em;margin-bottom:.3rem}
.keep{background:var(--accent-soft);border-left:5px solid var(--accent);border-radius:0 14px 14px 0;padding:.9rem 1.1rem}
.keep b{font-family:var(--display)}
.chart{width:100%;height:auto;max-width:560px}
.chart .bl{font:600 15px var(--body);fill:var(--ink)}
.chart .bv{font:900 18px var(--display);fill:var(--dark)}
.chart .bn{font:700 14px var(--body);fill:var(--ink-soft)}
.note{font-size:.85rem;color:var(--ink-soft);margin-top:.6rem}
.grow{transform-box:fill-box;transform-origin:left;animation:grow 1s ease-out both}
@keyframes grow{from{transform:scaleX(0)}}
.loop{font-family:var(--display);font-weight:800;font-size:clamp(1.5rem,4.5vw,2.2rem);line-height:1.15;max-width:30ch}
.cta{background:var(--dark);color:var(--on-dark);padding:3.5rem 0}
.cta .wrap{display:grid;gap:1.1rem;justify-items:start}
.cta h2{font-size:clamp(2.2rem,8vw,3.6rem);font-weight:900;text-transform:uppercase;letter-spacing:-.03em}
.cta p{color:var(--on-dark-soft);font-size:1.15rem}
.cta small{color:var(--on-dark-soft)}
.btn{display:inline-flex;align-items:center;min-height:56px;padding:0 1.9rem;border-radius:999px;background:var(--cta);color:var(--dark);border:2px solid var(--dark);font-family:var(--display);font-weight:800;font-size:1.05rem;text-decoration:none;transition:transform .15s ease,background .15s ease}
.btn:hover{transform:translateY(-2px);background:var(--cta-hover)}
.src{padding:2.4rem 0;font-size:.92rem;color:var(--ink-soft)}
.src .wrap{display:grid;gap:.6rem}
.src h2{font-size:1rem;text-transform:uppercase;letter-spacing:.05em;color:var(--ink)}
.src a{word-break:break-word}
footer{background:var(--dark);color:var(--on-dark-soft);padding:1.6rem 0;font-size:.9rem}
footer .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.6rem}
footer a{color:var(--neon)}
@media(min-width:860px){
  .body{grid-template-columns:1fr 1.15fr;gap:2.6rem;align-items:start}
  .side{display:grid;gap:1.4rem;position:sticky;top:6rem}
}
@media(max-width:859px){.side{display:grid;gap:1.4rem;order:-1}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

def page(post, lg):
    t = post[lg]
    canon = BASE + url(post, lg)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{url(post, l)}">\n' for l in ("en", "da", "sv"))
    alts += f'<link rel="alternate" hreflang="x-default" href="{BASE}{url(post, "en")}">\n'
    langs = "".join(
        f'<a href="{url(post, l)}" hreflang="{l}" lang="{l}"{" aria-current=\"page\"" if l == lg else ""}>{FLAGS[l]}{l.upper()}</a>'
        for l in ("en", "da", "sv"))
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": t["hook"],
        "description": t["meta"], "datePublished": post["date"], "inLanguage": lg,
        "author": {"@type": "Person", "name": "Martin Emde", "url": BASE + "/"},
        "mainEntityOfPage": canon, "citation": post["source"]["url"]}, ensure_ascii=False)
    kw = post["keyword"]
    return f"""<!doctype html>
<html lang="{lg}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["seo_title"])}</title>
<meta name="description" content="{e(t["meta"])}">
<meta name="keywords" content="{e(t["keywords"])}">
<link rel="canonical" href="{canon}">
{alts}<meta property="og:type" content="article">
<meta property="og:title" content="{e(t["seo_title"])}">
<meta property="og:description" content="{e(t["meta"])}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/img/martin-portrait-green.jpg">
<meta property="article:published_time" content="{post["date"]}">
<link rel="icon" href="/img/martin-portrait-green.jpg">
<script type="application/ld+json">{ld}</script>
<link rel="stylesheet" href="/topics.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800;900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>:root{{--accent:{post["accent"]};--accent-soft:{post["accent_soft"]}}}{CSS}</style>
</head>
<body data-study-date="{post["date"]}" data-study-topic="{post["topic"]}">
<header class="top"><div class="wrap">
  <a class="logo" href="{t["home"]}">MARTIN <span>EMDE</span></a>
  <div class="right"><a href="{t["articles_url"]}">{e(t["nav_articles"])}</a><div class="lang" role="group" aria-label="Language">{langs}</div></div>
</div></header>

<main>
<article class="post"><div class="wrap">
  <div class="head">
    <div class="meta"><span class="pill type">{e(t["type"])}</span><span class="pill topic topic-pill t-{post["topic"]}">{e(t["topic"])}</span>{f'<span class="kw-pill">{e(t["measure"])}</span>' if t.get("measure") else ""}<time datetime="{post["date"]}">{e(t["date_fmt"])}</time></div>
    <h1>{e(t["hook"])}</h1>
    <p class="dek">{e(t["dek"])}</p>
    <div class="by"><img src="/img/martin-portrait-green.jpg" alt="Martin Emde" width="44" height="44">{e(t["by"])}</div>
  </div>

  <div class="body">
    <div class="text">
      <section><h2>{e(t["did_h"])}</h2><p>{e(t["did"])}</p></section>
      <section><h2>{e(t["found_h"])}</h2><p>{e(t["found"])}</p></section>
      <p class="keep"><b>{e(t["keep_h"])}:</b> {e(t["keep"])}</p>
      <p class="loop">{e(t["loop"])}</p>
    </div>
    <div class="side">
      <div class="stat"><b>{e(post["stat"])}</b><span>{e(t["stat_label"])}</span></div>
      <figure class="card" style="margin:0">
        <h2>{e(t["chart_title"])}</h2>
        {chart(post, lg)}
        <figcaption class="note">{e(t["chart_note"])}</figcaption>
      </figure>
    </div>
  </div>
</div></article>

<section class="cta"><div class="wrap">
  <h2>{e(t["cta_h"])}</h2>
  <p>{e(t["cta_p"])}</p>
  <a class="btn" href="https://ig.me/m/martin.emde" data-contact="{kw}">{e(t["cta_btn"])}</a>
  <small>{e(t["transparency"])}</small>
</div></section>

<section class="src"><div class="wrap">
  <h2>{e(t["source_h"])}</h2>
  <p>{e(post["source"]["cite"])} <a href="{post["source"]["url"]}" rel="noopener" target="_blank">{post["source"]["url"]}</a></p>
  <p>{e(t["chart_credit"])} {e(t["disclaimer"])}</p>
  <p><a href="{t["articles_url"]}">{e(t["more"])} &rarr;</a></p>
</div></section>
</main>

<footer><div class="wrap"><span>&copy; Martin Emde &middot; <a href="{t["home"]}">martinemde.net</a></span><span>{e(t["disclaimer"])}</span></div></footer>
<script src="/contact.js" defer></script>
</body>
</html>
"""

def sitemap(post):
    p = ROOT / "sitemap.xml"; s = p.read_text()
    links = "".join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{BASE}{url(post, l)}"/>\n' for l in ("en", "da", "sv"))
    links += f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{url(post, "en")}"/>\n'
    add = ""
    for lg in ("en", "da", "sv"):
        loc = BASE + url(post, lg)
        if f"<loc>{loc}</loc>" in s: continue
        add += f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{post['date']}</lastmod>\n{links}  </url>\n"
    if add:
        p.write_text(s.replace("</urlset>", add + "</urlset>"))

def topic_colors(post):
    """One colour per topic site-wide: tools/articles.json "topics" wins over the post's own accent."""
    a = ROOT / "tools" / "articles.json"
    if a.exists():
        t = json.loads(a.read_text()).get("topics", {}).get(post["topic"])
        if t:
            post["accent"], post["accent_soft"] = t["color"], t.get("soft", post.get("accent_soft"))

def main(path):
    post = json.loads(pathlib.Path(path).read_text())
    topic_colors(post)
    for lg in ("en", "da", "sv"):
        d = ROOT / url(post, lg).strip("/"); d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(post, lg))
        print("wrote", url(post, lg))
    sitemap(post)
    # Visitor counter (GoatCounter) on the new pages.
    sys.path.insert(0, str(ROOT / "tools"))
    import analytics; analytics.run()

if __name__ == "__main__":
    main(sys.argv[1])
