#!/usr/bin/env python3
"""Give every In brief its own page at /news/<slug>/.

Usage:
    python3 tools/briefs.py

Writes news/<slug>.md for each _news item marked snippet: true, copying the
title, description and date the page and its share card need. The page
itself is drawn by _layouts/brief.html from the _news item, so edit the
_news file, not the page. Pages for briefs that no longer exist are
removed. Unchanged pages are left alone. Needs PyYAML.
"""
import os, re, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = os.path.join(ROOT, "_news"), os.path.join(ROOT, "news")
HEAD = "# Made by tools/briefs.py from _news/{0}. Edit that file, not this one.\n"


def front_matter(path):
    m = re.match(r"---\n(.*?)\n---\n", open(path, encoding="utf-8").read(), re.S)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def slug(name):
    base = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(name)[0])
    return re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-")


def main():
    os.makedirs(OUT, exist_ok=True)
    wanted, changed = set(), 0
    for name in sorted(os.listdir(SRC)):
        if not name.endswith(".md"):
            continue
        fm = front_matter(os.path.join(SRC, name))
        if not fm.get("snippet"):
            continue
        s = slug(name)
        data = {"layout": "brief", "brief": s, "title": fm["title"],
                "description": fm.get("description", ""), "date": fm["date"],
                "permalink": f"/news/{s}/"}
        body = "---\n" + HEAD.format(name) + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=1000) + "---\n"
        path = os.path.join(OUT, s + ".md")
        wanted.add(s + ".md")
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != body:
            open(path, "w", encoding="utf-8").write(body)
            changed += 1
    for name in os.listdir(OUT):
        if name.endswith(".md") and name not in wanted:
            os.remove(os.path.join(OUT, name))
            changed += 1
    print(f"{len(wanted)} brief pages, {changed} updated")


if __name__ == "__main__":
    sys.exit(main())
