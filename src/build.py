#!/usr/bin/env python3
"""Build the self-contained pages: inlines the images in src/ as data URIs.

template.html    -> index.html      (Portuguese)
template.en.html -> en/index.html   (English)
"""
import base64
import pathlib
import re

src = pathlib.Path(__file__).resolve().parent
root = src.parent


def inline(match):
    data = (src / match.group(1)).read_bytes()
    mime = "image/png" if match.group(1).endswith(".png") else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(data).decode()


for template, target in [("template.html", "index.html"), ("template.en.html", "en/index.html")]:
    html = (src / template).read_text(encoding="utf-8")
    out = root / target
    out.parent.mkdir(exist_ok=True)
    out.write_text(re.sub(r"\{\{([\w.-]+\.(?:jpg|png))\}\}", inline, html), encoding="utf-8")
    print(out, out.stat().st_size, "bytes")
