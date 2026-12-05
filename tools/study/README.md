# Quick study

Short posts: one athlete study, one chart, what they did / found / keep in mind, open question, DM CTA.
Topic colour comes from the "topics" block in tools/articles.json (one colour per topic site-wide; add new topics there first). Pages link /topics.css and use `topic-pill t-<key>`.
Max two tags: topic pill + ONE grey `kw-pill` naming what the study MEASURED ("measure" per language, e.g. Vitamin D), never an outcome.
The build also writes a short contact page /<code>/ (e.g. /vd56/, noindex, not in sitemap) for YouTube viewers: photo + code + 4 contact buttons with the code prefilled.
Each post has its OWN short DM code in "keyword" (e.g. VD56 = vitamin D, 56%: topic letters + the key number), so Martin knows which post a message comes from. Use it in cta_p and cta_btn in all 3 languages. Never reuse a code.
No tips, no health claims, no product or company names, only numbers checked in the source.

1. Copy `posts/half-the-team-is-low.json`, fill in EN/DA/SV text, study numbers and source.
2. `python3 tools/study/build.py tools/study/posts/<file>.json` writes
   `/study/<slug>/`, `/da/studie/<slug>/`, `/sv/studie/<slug>/` and adds them to `sitemap.xml`.
3. Open a pull request. Martin approves; merging to main is what makes it live.
