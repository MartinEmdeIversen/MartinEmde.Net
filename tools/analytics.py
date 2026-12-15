#!/usr/bin/env python3
"""Add the GoatCounter visitor counter to every page on martinemde.net.

GoatCounter counts page views without cookies (no cookie banner needed).
Dashboard: https://martinemde.goatcounter.com

Run it from the repo root after adding or building pages:
    python3 tools/analytics.py
It is safe to run again and again: pages that already have the counter are left alone.
tools/build_articles.py and tools/study/build.py run it automatically.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNIPPET = ('<script data-goatcounter="https://martinemde.goatcounter.com/count" '
           'async src="//gc.zgo.at/count.js"></script>')
MARK = "gc.zgo.at/count.js"
# Folders that are not public pages.
SKIP_DIRS = {"tools", ".git", ".github", "node_modules"}


def is_redirect(html: str) -> bool:
    # Instant-redirect stubs are skipped: the visitor is counted on the page they land on.
    return 'http-equiv="refresh"' in html.lower()


def add_counter(path: Path) -> bool:
    html = path.read_text(encoding="utf-8")
    if MARK in html or is_redirect(html) or "</head>" not in html:
        return False
    path.write_text(html.replace("</head>", SNIPPET + "\n</head>", 1), encoding="utf-8")
    return True


def run(quiet: bool = False) -> int:
    changed = 0
    for p in sorted(ROOT.rglob("*.html")):
        if SKIP_DIRS & set(p.relative_to(ROOT).parts):
            continue
        if add_counter(p):
            changed += 1
            if not quiet:
                print("analytics: added counter to", p.relative_to(ROOT))
    return changed


if __name__ == "__main__":
    n = run()
    print(f"analytics: {n} page(s) updated")
