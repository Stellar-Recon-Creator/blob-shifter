#!/usr/bin/env python3
"""Wraps index.html (the Claude artifact page) into a full web page at docs/index.html for normal web hosting."""
import os

here = os.path.dirname(os.path.abspath(__file__))
body = open(os.path.join(here, "index.html"), encoding="utf-8").read()
head = (
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">'
    "<style>body{margin:0;font-size:14px}img{max-width:100%}[hidden]{display:none!important}</style>"
    "</head><body>"
)
os.makedirs(os.path.join(here, "docs"), exist_ok=True)
with open(os.path.join(here, "docs", "index.html"), "w", encoding="utf-8") as f:
    f.write(head + body + "</body></html>")
print("wrote docs/index.html")
