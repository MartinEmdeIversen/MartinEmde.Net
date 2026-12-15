# Quick study

Short posts: one athlete study, one chart, what they did / found / keep in mind, open question, DM CTA.
Topic colour comes from the "topics" block in tools/articles.json (one colour per topic site-wide; add new topics there first). Pages link /topics.css and use `topic-pill t-<key>`.
Max two tags: topic pill + ONE grey `kw-pill` naming what the study MEASURED ("measure" per language, e.g. Vitamin D), never an outcome.
YouTube viewers go to ONE shared contact page: martinemde.net/message/ (noindex, 4 contact buttons, they type the code themselves). Do not make per-post pages.
Each post has its OWN short DM code in "keyword" (e.g. VD56 = vitamin D, 56%: topic letters + the key number), so Martin knows which post a message comes from. Use it in cta_p and cta_btn in all 3 languages. Never reuse a code.
No tips, no health claims, no product or company names, only numbers checked in the source.

1. Copy `posts/half-the-team-is-low.json`, fill in EN/DA/SV text, study numbers and source.
2. `python3 tools/study/build.py tools/study/posts/<file>.json` writes
   `/study/<slug>/`, `/da/studie/<slug>/`, `/sv/studie/<slug>/` and adds them to `sitemap.xml`.
3. Open a pull request. Martin approves; merging to main is what makes it live.

## Visitor counter

Every page gets the GoatCounter visitor counter (no cookies). `build.py` and `tools/build_articles.py` add it automatically.
For a hand-made page, run `python3 tools/analytics.py` from the repo root before committing. Stats: https://martinemde.goatcounter.com
