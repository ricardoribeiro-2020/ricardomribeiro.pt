#!/usr/bin/env python3
"""Build a single self-contained index.html: inlines the images in src/ as data URIs."""
import base64
import pathlib
import re

src = pathlib.Path(__file__).resolve().parent
html = (src / "template.html").read_text(encoding="utf-8")


def inline(match):
    data = (src / match.group(1)).read_bytes()
    mime = "image/png" if match.group(1).endswith(".png") else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(data).decode()


out = src.parent / "index.html"
out.write_text(re.sub(r"\{\{([\w.-]+\.(?:jpg|png))\}\}", inline, html), encoding="utf-8")
print(out, out.stat().st_size, "bytes")
