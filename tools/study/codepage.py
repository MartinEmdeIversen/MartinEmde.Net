"""Short contact page per post: /<code>/ (e.g. /vd56/). For YouTube viewers: one tap to message Martin with the code.
Not in the sitemap, noindex. Language follows the browser (EN/DA/SV)."""
import json

def codepage(post):
    code = post["keyword"]; c = code.lower()
    T = {lg: {"hook": post[lg]["hook"], "url": f'/{ {"en":"study","da":"da/studie","sv":"sv/studie"}[lg]}/{post[lg]["slug"]}/'} for lg in ("en","da","sv")}
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Message Martin: {code} | Martin Emde</title>
<link rel="icon" href="/img/martin-portrait-green.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@800;900&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}body{{margin:0;min-height:100vh;background:#1D2220;color:#E4EDE7;font-family:Inter,system-ui,sans-serif;display:grid;place-items:center;padding:28px 18px}}
.c{{width:100%;max-width:440px;display:grid;gap:18px;justify-items:center;text-align:center}}
.ph{{width:132px;height:132px;border-radius:50%;object-fit:cover;border:4px solid #7FDB9C}}
h1{{font-family:Archivo,Arial,sans-serif;font-weight:900;font-size:2rem;line-height:1.05;margin:0}}
p{{margin:0;color:#C5CEC9;font-size:1.05rem}}
.code{{font-family:Archivo,Arial,sans-serif;font-weight:900;font-size:3rem;letter-spacing:.04em;background:#8EE89B;color:#1D2220;border:2px solid #1D2220;border-radius:999px;padding:.2rem 1.6rem}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:12px;width:100%}}
.g a{{display:grid;justify-items:center;gap:8px;padding:18px 8px;border:2px solid #7FDB9C;border-radius:20px;background:#2A302D;color:#F8F7F3;text-decoration:none;font-family:Archivo,Arial,sans-serif;font-weight:800;font-size:1.05rem}}
.g a:hover,.g a:focus-visible{{background:#8EE89B;color:#1D2220;outline:none}}
.g svg{{width:34px;height:34px}}
small{{color:#C5CEC9;font-size:.85rem}}small a{{color:#7FDB9C}}
</style>
</head>
<body>
<main class="c">
  <img class="ph" src="/img/martin-headshot.jpg" alt="Martin Emde" width="132" height="132">
  <h1 id="h">Send me the code</h1>
  <div class="code">{code}</div>
  <p id="p">Pick where you want to write. I read every message and reply personally.</p>
  <div class="g">
    <a href="https://ig.me/m/martin.emde" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>Instagram</a>
    <a href="https://m.me/100025572150775" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3C7 3 3 6.7 3 11.3c0 2.6 1.3 4.9 3.3 6.4V21l3-1.7c.9.3 1.8.4 2.7.4 5 0 9-3.7 9-8.4S17 3 12 3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>Messenger</a>
    <a href="https://wa.me/4521993183?text={code}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>WhatsApp</a>
    <a href="mailto:martinemde@protonmail.com?subject={code}"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span id="em">Email</span></a>
  </div>
  <small id="s">Full transparency: I'm an independent partner with a nutrition company.<br><a id="lk" href="{T['en']['url']}">Read: {T['en']['hook']}</a></small>
</main>
<script>
(function(){{var l=(navigator.language||'en').slice(0,2).toLowerCase(),T={json.dumps({
 "da":{"h":"Send mig koden","p":"Vælg, hvor du vil skrive. Jeg læser alle beskeder og svarer selv.","em":"Mail","s":"Fuld åbenhed: Jeg er selvstændig partner i et ernæringsfirma.","r":"Læs: "},
 "sv":{"h":"Skicka koden till mig","p":"Välj var du vill skriva. Jag läser alla meddelanden och svarar själv.","em":"Mejl","s":"Full öppenhet: Jag är självständig partner i ett nutritionsföretag.","r":"Läs: "}},ensure_ascii=False)},U={json.dumps({lg:[T[lg]['url'],T[lg]['hook']] for lg in ('da','sv')},ensure_ascii=False)};
if(!T[l])return;document.documentElement.lang=l;var t=T[l];h.textContent=t.h;p.textContent=t.p;em.textContent=t.em;
s.firstChild.textContent=t.s;lk.href=U[l][0];lk.textContent=t.r+U[l][1];}})();
</script>
</body>
</html>
"""
