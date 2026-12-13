# Backup and fallback for martinemde.net

The site is plain HTML in this repository. Anything that can serve static files can host it.

## Copies that exist
1. **This repository** (GitHub, `main` = what is live on GitHub Pages).
2. **Automatic zip** (`.github/workflows/backup.yml`): on every push to `main`, every Monday, and on demand.
   Latest: https://github.com/martinemdeiversen/martinemde.net/releases/tag/backup-latest
   Dated copies: Actions tab, "Website backup" run, Artifacts (90 days).
3. **Google Drive**, folder "2027 CROWN": manual snapshot `martinemde-net-backup-YYYY-MM-DD.zip`.
4. **Cloudflare Pages** (once Martin connects it): a second live copy, rebuilt on every push, at `<project>.pages.dev`.

## If GitHub Pages is down
1. Check https://www.githubstatus.com. If it's a short outage, wait.
2. If it lasts: point the domain to the Cloudflare Pages copy (Cloudflare dashboard, project, Custom domains, add `martinemde.net`; Cloudflare shows the DNS change to make at GoDaddy).
3. No Cloudflare copy? Unzip the latest backup and drag the folder into Cloudflare Pages ("Upload assets"), then step 2.
4. When GitHub is back, point GoDaddy DNS back to GitHub Pages: A records 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 and `www` CNAME `martinemdeiversen.github.io`.
