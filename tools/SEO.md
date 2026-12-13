# SEO, AEO and GEO on martinemde.net

`python3 tools/seo.py` handles the technical side for every page in `sitemap.xml`. It runs by itself at the end of
`tools/build_articles.py` and `tools/study/build.py`. Run it by hand after editing a page.

It adds (inside `<!-- seo:start -->` ... `<!-- seo:end -->` in `<head>`, never by hand):
- missing Open Graph / Twitter / robots / author tags, article published + modified dates,
- JSON-LD: WebSite + Person (Martin) everywhere; Article (headline, summary from `articles.json` "sum",
  dates, author, the studies linked on the page as `citation`) + BreadcrumbList on articles; ProfilePage on about,
- visible "Last updated" text in any element with `data-seo-updated` (big articles have it in the footer),
- `<lastmod>` in sitemap.xml, `/llms.txt` (site map for AI assistants) and `/robots.txt` (welcomes AI crawlers).

Dates live in `tools/seo-dates.json`. A page's modified date moves to today only when its visible text changes.

## Checklist for a NEW page
1. Add it to `sitemap.xml` (3 languages, hreflang) and give it canonical + hreflang tags in `<head>`.
2. Articles and quick studies: add the entry to `tools/articles.json` (title + one-line "sum" in EN/DA/SV) and run
   `python3 tools/build_articles.py` (this also runs seo.py).
3. Near the top: a 1–2 sentence plain answer of what the study found ("In short" / "Key takeaways"). Facts only, no tips.
4. Headings as questions an athlete would type. Key numbers in plain text, not only inside charts.
5. Link each study in Sources with a doi.org / PubMed / PMC link (seo.py picks these up as citations).
6. Big articles: put `<p data-seo-updated></p>` in the footer.
