#!/usr/bin/env python3
"""Builds the news-style article lists /articles/, /da/artikler/, /sv/artiklar/ from tools/articles.json.
Run from the repo root: python3 tools/build_articles.py"""
import json, html, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "tools/articles.json").read_text())
TOPICS = DATA["topics"]

# Small inline SVG illustrations (viewBox 0 0 200 120). Colours on dark backgrounds.
ART = {
"gut": '''<path d="M40 30 C 40 10, 160 10, 160 36 C 160 60, 46 56, 46 80 C 46 104, 150 100, 150 110" fill="none" stroke="#7FD6D0" stroke-width="16" stroke-linecap="round"/><circle class="pulse" cx="72" cy="22" r="4" fill="#E4EDE7"/><circle cx="128" cy="44" r="4" fill="#E4EDE7"/><circle cx="80" cy="72" r="4" fill="#C5CEC9"/><circle cx="120" cy="96" r="4" fill="#E4EDE7"/><circle cx="176" cy="88" r="2" fill="#E4EDE7"/><circle cx="20" cy="96" r="1.5" fill="#C5CEC9"/>''',
"recovery": '''<path d="M10 40 H52 L60 26 L68 54 L76 40" fill="none" stroke="#C5CEC9" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><rect x="90" y="16" width="20" height="10" rx="3" fill="#7FDB9C"/><rect x="72" y="24" width="56" height="82" rx="10" fill="#7FDB9C"/><rect x="78" y="30" width="44" height="70" rx="6" fill="#1D2220"/><rect class="charge" x="78" y="30" width="44" height="70" rx="6" fill="#7FDB9C" opacity=".85"/><path d="M104 42 L88 70 H98 L94 90 L112 60 H101 Z" fill="#E4EDE7"/><circle cx="160" cy="30" r="2" fill="#E4EDE7"/><circle cx="172" cy="92" r="2" fill="#E4EDE7"/><circle cx="30" cy="96" r="1.5" fill="#C5CEC9"/>''',
"sleep": '''<circle class="pulse" cx="80" cy="62" r="34" fill="#A9B8E8"/><circle cx="96" cy="50" r="30" fill="#1C2236"/><text class="z" x="122" y="52" font-family="Archivo,sans-serif" font-weight="900" font-size="20" fill="#E4EDE7">z</text><text class="z z2" x="138" y="38" font-family="Archivo,sans-serif" font-weight="900" font-size="15" fill="#C5CEC9">z</text><text class="z z3" x="150" y="26" font-family="Archivo,sans-serif" font-weight="900" font-size="11" fill="#C5CEC9">z</text><circle cx="36" cy="28" r="2" fill="#E4EDE7"/><circle cx="160" cy="88" r="2" fill="#E4EDE7"/><circle cx="30" cy="96" r="1.5" fill="#C5CEC9"/>''',
"drop": '''<path class="pulse" d="M100 14 C 100 14, 66 56, 66 78 A34 34 0 0 0 134 78 C 134 56, 100 14, 100 14 Z" fill="#8CC8EE"/><path d="M84 80 a16 16 0 0 0 16 16" fill="none" stroke="#18283A" stroke-width="5" stroke-linecap="round"/><circle cx="40" cy="30" r="2" fill="#E4EDE7"/><circle cx="160" cy="90" r="2" fill="#E4EDE7"/>''',
"sun": '''<circle class="pulse" cx="100" cy="60" r="26" fill="#F2C14E"/><g stroke="#F2C14E" stroke-width="5" stroke-linecap="round"><path d="M100 14V24M100 96V106M54 60H64M136 60H146M67 27L74 34M126 86L133 93M67 93L74 86M126 34L133 27"/></g><circle cx="30" cy="96" r="2" fill="#E4EDE7"/><circle cx="170" cy="24" r="2" fill="#E4EDE7"/>''',
"bolt": '''<path class="pulse" d="M110 10 L70 66 H96 L88 110 L132 50 H106 Z" fill="#F0C27A"/><circle cx="40" cy="30" r="2" fill="#E4EDE7"/><circle cx="160" cy="90" r="2" fill="#E4EDE7"/>''',
"fish": '''<path class="pulse" d="M40 60 C 70 20 140 20 160 60 C 140 100 70 100 40 60 Z" fill="#D4A8EA"/><path d="M42 60 L 14 38 L 22 60 L 14 82 Z" fill="#B98AD6"/><circle cx="138" cy="54" r="5" fill="#241A2B"/><circle cx="176" cy="34" r="4" fill="none" stroke="#E4EDE7" stroke-width="2"/><circle cx="186" cy="18" r="2.5" fill="none" stroke="#C5CEC9" stroke-width="2"/><circle cx="30" cy="100" r="1.5" fill="#C5CEC9"/>''',
"people": '''<circle cx="70" cy="44" r="16" fill="#7FDB9C"/><circle cx="130" cy="44" r="16" fill="#C5CEC9"/><path d="M40 104 a30 30 0 0 1 60 0Z" fill="#7FDB9C"/><path d="M100 104 a30 30 0 0 1 60 0Z" fill="#C5CEC9"/><path class="pulse" d="M88 44 H112" stroke="#E4EDE7" stroke-width="4" stroke-dasharray="4 5"/>''',
}
DEFAULT_ART = {"recovery": "recovery", "gut": "gut", "sleep": "sleep", "hydration": "drop", "fuel": "bolt", "business": "people", "vitamins": "sun", "omega3": "fish"}

L = {
 "en": dict(path="/articles/", home="/", about="/about/", about_t="About me", msg_t="Message me", lang_label="Language",
   title="Articles | Martin Emde", desc="Articles on sleep, recovery, gut health and nutrition for athletes. What the studies actually found, and what's still guesswork. By Martin Emde.",
   ogdesc="Test-based sports nutrition for athletes. What the studies actually found, and what's still guesswork.",
   by="By Martin Emde", h1="The <em>articles.</em>", lead="One topic at a time. What the studies on athletes actually found, and what's still guesswork.",
   top="Top story", all_h="All articles", all="All", topics="Topics", latest="Latest", study="Quick study", article="Article",
   ask_h="Got a question?", ask_p="Send it to me. It might become the next article.", ask_b="Suggest a topic",
   empty="Nothing here yet. More is on the way.",
   final_h="Got a question? <em>Ask me.</em>", final_p="Send me a message on Instagram, Messenger, WhatsApp or email. I read every one and get back to you personally.",
   final_b="Send me a message", disc="Full transparency: I'm an independent partner with a nutrition company.", foot="Information only, not medical advice.",
   months=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"], datefmt="{d} {m} {y}"),
 "da": dict(path="/da/artikler/", home="/da/", about="/da/om-mig/", about_t="Om mig", msg_t="Skriv til mig", lang_label="Sprog",
   title="Artikler | Martin Emde", desc="Artikler om søvn, restitution, tarm og ernæring for atleter. Hvad studierne faktisk fandt, og hvad der stadig er gætværk. Af Martin Emde.",
   ogdesc="Testbaseret sportsernæring for atleter. Hvad studierne faktisk fandt, og hvad der stadig er gætværk.",
   by="Af Martin Emde", h1="Mine <em>artikler.</em>", lead="Ét emne ad gangen. Hvad studierne på atleter faktisk fandt, og hvad der stadig er gætværk.",
   top="Tophistorie", all_h="Alle artikler", all="Alle", topics="Emner", latest="Seneste", study="Kort studie", article="Artikel",
   ask_h="Har du et spørgsmål?", ask_p="Send det til mig. Måske bliver det den næste artikel.", ask_b="Foreslå et emne",
   empty="Intet her endnu. Der kommer mere.",
   final_h="Har du et spørgsmål? <em>Spørg mig.</em>", final_p="Send mig en besked på Instagram, Messenger, WhatsApp eller mail. Jeg læser dem alle og svarer dig personligt.",
   final_b="Send mig en besked", disc="Fuld åbenhed: Jeg er selvstændig partner i en ernæringsvirksomhed.", foot="Kun til information, ikke medicinsk rådgivning.",
   months=["jan.","feb.","mar.","apr.","maj","jun.","jul.","aug.","sep.","okt.","nov.","dec."], datefmt="{d}. {m} {y}"),
 "sv": dict(path="/sv/artiklar/", home="/sv/", about="/sv/om-mig/", about_t="Om mig", msg_t="Skriv till mig", lang_label="Språk",
   title="Artiklar | Martin Emde", desc="Artiklar om sömn, återhämtning, tarm och kost för idrottare. Vad studierna faktiskt visat, och vad som fortfarande är gissningar. Av Martin Emde.",
   ogdesc="Testbaserad idrottsnutrition för idrottare. Vad studierna faktiskt visat, och vad som fortfarande är gissningar.",
   by="Av Martin Emde", h1="Mina <em>artiklar.</em>", lead="Ett ämne i taget. Vad studierna på idrottare faktiskt visat, och vad som fortfarande är gissningar.",
   top="Toppnyhet", all_h="Alla artiklar", all="Alla", topics="Ämnen", latest="Senaste", study="Kort studie", article="Artikel",
   ask_h="Har du en fråga?", ask_p="Skicka den till mig. Den kanske blir nästa artikel.", ask_b="Föreslå ett ämne",
   empty="Inget här än. Mer är på väg.",
   final_h="Har du en fråga? <em>Fråga mig.</em>", final_p="Skicka ett meddelande till mig på Instagram, Messenger, WhatsApp eller mejl. Jag läser alla och svarar dig personligen.",
   final_b="Skicka ett meddelande", disc="Full öppenhet: Jag är oberoende partner i ett nutritionsföretag.", foot="Endast information, inte medicinsk rådgivning.",
   months=["jan.","feb.","mars","apr.","maj","juni","juli","aug.","sep.","okt.","nov.","dec."], datefmt="{d} {m} {y}"),
}
FLAGS = {
 "en": '<svg class="flag" viewBox="0 0 60 40" aria-hidden="true"><rect width="60" height="40" fill="#012169"/><path d="M0 0L60 40M60 0L0 40" stroke="#fff" stroke-width="8"/><path d="M0 0L60 40M60 0L0 40" stroke="#C8102E" stroke-width="3"/><path d="M30 0V40M0 20H60" stroke="#fff" stroke-width="12"/><path d="M30 0V40M0 20H60" stroke="#C8102E" stroke-width="7"/></svg>',
 "da": '<svg class="flag" viewBox="0 0 37 28" aria-hidden="true"><rect width="37" height="28" fill="#C8102E"/><path d="M12 0V28M0 14H37" stroke="#fff" stroke-width="4"/></svg>',
 "sv": '<svg class="flag" viewBox="0 0 16 10" aria-hidden="true"><rect width="16" height="10" fill="#006AA7"/><path d="M6 0V10M0 5H16" stroke="#FECC02" stroke-width="2"/></svg>',
}
e = html.escape

def fdate(iso, lang):
    y, m, d = iso.split("-"); t = L[lang]
    return t["datefmt"].format(d=int(d), m=t["months"][int(m)-1], y=y)

def art(it, cls, lang=None):
    t = TOPICS[it["topic"]]
    badge = f'<span class="qs">{L[lang]["study"]}</span>' if lang and it["type"] == "study" else ""
    ph = it.get("photo")
    if ph:
        lazy = ' loading="lazy"' if cls == "thumb" else ""
        return (f'<div class="{cls} has-photo" style="background:{t["bg"]}"><img src="{ph["src"]}" alt="" width="1200" height="800"'
                f' style="object-position:{ph.get("pos", "50% 50%")}"{lazy} decoding="async">{badge}</div>')
    key = it.get("art") or DEFAULT_ART.get(it["topic"], "people")
    return f'<div class="{cls}" style="background:{t["bg"]}" ><svg viewBox="0 0 200 120" aria-hidden="true">{ART[key]}</svg>{badge}</div>'

def meta(it, lang, dark=False):
    t = TOPICS[it["topic"]]; lab = L[lang]
    kind = ""
    kw = f'<span class="kw-pill">{e(it["keyword"][lang])}</span>' if it.get("keyword") else ""
    return (f'<p class="meta"><span class="topic-pill t-{it["topic"]}">{e(t[lang])}</span>{kw}{kind}'
            f'<time datetime="{it["date"]}">{fdate(it["date"], lang)}</time></p>')

CREDIT_L = {"en": "Photos from Unsplash:", "da": "Fotos fra Unsplash:", "sv": "Foton från Unsplash:"}

def credits(items, lang):
    seen, out = set(), []
    for it in items:
        ph = it.get("photo")
        if ph and ph["link"] not in seen:
            seen.add(ph["link"])
            out.append(f'<a href="{e(ph["link"])}" rel="noopener">{e(ph["credit"])}</a>')
    return f'<p class="credits">{CREDIT_L[lang]} {", ".join(out)}</p>' if out else ""

# Extra sidebar box per language (EN only for now: the Country Health Atlas moved off the home page).
EXTRA = {"en": """        <div class="box">
          <h2 class="sec-h">Country Health Atlas</h2>
          <p>Omega balance, sunshine, blood sugar, gut, plants and protein for 49 countries. Pick yours and compare.</p>
          <p><a href="/country-health-atlas/">Open the atlas &rarr;</a></p>
        </div>
"""}

def build(lang):
    lab = L[lang]
    items = sorted(DATA["items"], key=lambda x: x["date"], reverse=True)
    articles = [i for i in items if i["type"] == "article"]
    feat = articles[:3]
    used = [k for k in TOPICS if any(i["topic"] == k for i in items)]
    counts = {k: sum(1 for i in items if i["topic"] == k) for k in used}

    lang_sw = "".join(
        f'<a href="{L[c]["path"]}" hreflang="{c}" lang="{c}"{" aria-current=\"page\"" if c == lang else ""}>{FLAGS[c]}{c.upper()}</a>'
        for c in ("en", "da", "sv"))

    # Featured block: 1 big + up to 2 side cards
    fb = []
    for n, it in enumerate(feat):
        cls = "feat big" if n == 0 else "feat"
        label = f'<span class="flag-top">{lab["top"]}</span>' if n == 0 else ""
        cls += " photo" if it.get("photo") else ""
        fb.append(f'''<a class="{cls}" href="{it["url"][lang]}" data-topic="{it["topic"]}">{art(it, "feat-art")}{label}
        <div class="feat-text">{meta(it, lang)}<h2>{e(it["title"][lang])}</h2>{f'<p class="sum">{e(it["sum"][lang])}</p>' if n == 0 else ""}</div></a>''')

    rows = []
    for it in items:
        rows.append(f'''<li><a class="row" href="{it["url"][lang]}" data-topic="{it["topic"]}" data-type="{it["type"]}">{art(it, "thumb", lang)}
          <div class="row-text">{meta(it, lang)}<h3>{e(it["title"][lang])}</h3><p class="sum">{e(it["sum"][lang])}</p></div></a></li>''')

    chips = [f'<a class="chip" href="#all" data-filter="all" aria-current="true">{lab["all"]} <span>{len(items)}</span></a>']
    for k in used:
        chips.append(f'<a class="chip t-{k}" href="#{k}" data-filter="{k}"><i></i>{e(TOPICS[k][lang])} <span>{counts[k]}</span></a>')

    latest = "".join(
        f'<li><a href="{it["url"][lang]}"><span class="lt-tags"><span class="topic-pill t-{it["topic"]}">{e(TOPICS[it["topic"]][lang])}</span>{f'<span class="qs inline">{lab["study"]}</span>' if it["type"] == "study" else ""}</span><b>{e(it["title"][lang])}</b><time datetime="{it["date"]}">{fdate(it["date"], lang)}</time></a></li>'
        for it in items[:6])
    topic_list = "".join(
        f'<li><a class="t-{k}" href="#{k}" data-filter="{k}"><i></i>{e(TOPICS[k][lang])}<span>{counts[k]}</span></a></li>' for k in used)

    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": lab["title"], "inLanguage": lang,
          "url": "https://martinemde.net" + lab["path"],
          "mainEntity": {"@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": n+1, "url": "https://martinemde.net" + it["url"][lang], "name": it["title"][lang]}
              for n, it in enumerate(items)]}}

    tpl = (ROOT / "tools/articles-template.html").read_text()
    out = tpl
    rep = {
      "LANG": lang, "TITLE": e(lab["title"]), "DESC": e(lab["desc"]), "OGDESC": e(lab["ogdesc"]),
      "CANON": "https://martinemde.net" + lab["path"], "HOME": lab["home"], "ABOUT": lab["about"],
      "ABOUT_T": lab["about_t"], "MSG_T": lab["msg_t"], "LANG_LABEL": lab["lang_label"], "LANGSW": lang_sw,
      "BY": lab["by"], "H1": lab["h1"], "LEAD": lab["lead"], "FEATURED": "\n".join(fb), "CHIPS": "".join(chips),
      "ALL_H": lab["all_h"], "ROWS": "\n".join(rows), "EMPTY": lab["empty"], "LATEST_H": lab["latest"], "LATEST": latest,
      "TOPICS_H": lab["topics"], "TOPICLIST": topic_list, "ASK_H": lab["ask_h"], "ASK_P": lab["ask_p"], "ASK_B": lab["ask_b"],
      "FINAL_H": lab["final_h"], "FINAL_P": lab["final_p"], "FINAL_B": lab["final_b"], "DISC": lab["disc"], "FOOT": lab["foot"],
      "JSONLD": json.dumps(ld, ensure_ascii=False), "CREDITS": credits(items, lang),
      "EXTRA": EXTRA.get(lang, ""),
    }
    for k, v in rep.items():
        out = out.replace("{{" + k + "}}", v)
    assert "{{" not in out, re.findall(r"\{\{\w+\}\}", out)
    dest = ROOT / lab["path"].strip("/") / "index.html"
    dest.write_text(out)
    print("wrote", dest.relative_to(ROOT), len(items), "items")

css = ["/* GENERATED by tools/build_articles.py from tools/articles.json: one colour per topic, site-wide. */",
       ".topic-pill{display:inline-block;padding:.2rem .65rem;border-radius:999px;font-weight:700;font-size:.74rem;line-height:1.4;letter-spacing:.06em;text-transform:uppercase;text-decoration:none;color:#1D2220;background:var(--tp-soft,#EEF3EF);border:1.5px solid var(--tp,#1F8A4C)}"]
css.append(".kw-pill{display:inline-block;padding:.2rem .65rem;border-radius:999px;font-weight:600;font-size:.74rem;line-height:1.4;letter-spacing:.04em;text-transform:uppercase;text-decoration:none;color:#4A524E;background:#F0F1F0;border:1.5px solid #C9CDCA}")
for k, t in TOPICS.items():
    css.append(f".t-{k}{{--tp:{t['color']};--tp-soft:{t['soft']}}}")
(ROOT / "topics.css").write_text("\n".join(css) + "\n")
print("wrote topics.css")

for lg in ("en", "da", "sv"):
    build(lg)

# Visitor counter (GoatCounter) on every page, incl. the lists just written.
import sys; sys.path.insert(0, str(ROOT / "tools"))
import analytics; analytics.run()
