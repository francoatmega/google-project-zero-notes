#!/usr/bin/env python3
"""List Project Zero blog posts that are not yet in data/posts/.

Usage: python3 tools/check_new.py
Reads the Atom feed (most recent posts) and compares its URLs with the ones already indexed.
"""
import json
import pathlib
import re
import urllib.request

FEED = "https://projectzero.google/feed.xml"
DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "posts"


def norm(url):
    return re.sub(r"\.html$", "", url.strip().rstrip("/"))


def main():
    known = {norm(json.loads(p.read_text())["url"]) for p in DATA.glob("*.json")}
    req = urllib.request.Request(FEED, headers={"User-Agent": "pz-study-guide/1.0"})
    xml = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    entries = re.findall(r"<entry>(.*?)</entry>", xml, re.S)
    new = []
    for e in entries:
        link = re.search(r'<link[^>]*rel="alternate"[^>]*href="([^"]+)"|<link[^>]*href="([^"]+)"[^>]*rel="alternate"', e)
        url = (link.group(1) or link.group(2)) if link else re.search(r"<id>([^<]+)</id>", e).group(1)
        title = re.search(r"<title[^>]*>(.*?)</title>", e, re.S).group(1)
        date = re.search(r"<published>([^<]+)</published>", e).group(1)[:10]
        if norm(url) not in known:
            new.append((date, title.strip(), url))
    if not new:
        print(f"Up to date: all {len(entries)} posts in the feed are already indexed.")
    for date, title, url in sorted(new):
        print(f"NEW  {date}  {title}\n     {url}")


if __name__ == "__main__":
    main()
