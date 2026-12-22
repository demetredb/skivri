#!/usr/bin/env python3
"""Generate items/<id>.html share pages (with Open Graph tags) from items.json."""
import json, html, os, sys
BASE = "https://demetredb.github.io/skivri/"
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items = json.load(open(os.path.join(root, "items.json"), encoding="utf-8"))
os.makedirs(os.path.join(root, "items"), exist_ok=True)
for it in items:
    e = lambda x: html.escape(str(x or ""), quote=True)
    img = BASE + (it["photos"][0] if it.get("photos") else "photo.jpg")
    desc = it.get("desc") or it.get("price") or "Skivri Vintage"
    page = f'''<!DOCTYPE html>
<html lang="ka"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(it["title"])} | Skivri Vintage</title>
<meta property="og:type" content="website">
<meta property="og:site_name" content="Skivri Vintage">
<meta property="og:title" content="{e(it["title"])}{(" · " + e(it["price"])) if it.get("price") else ""}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{e(img)}">
<meta property="og:url" content="{BASE}items/{e(it["id"])}.html">
<meta name="twitter:card" content="summary_large_image">
<script>location.replace("../index.html#item-{e(it["id"])}")</script>
</head><body><p><a href="../index.html#item-{e(it["id"])}">{e(it["title"])}</a></p></body></html>
'''
    open(os.path.join(root, "items", it["id"] + ".html"), "w", encoding="utf-8").write(page)
print("built", len(items), "item pages")
