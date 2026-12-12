#!/usr/bin/env python3
"""Render 1200x630 OG images for the SEO-for-sales pages (2026-12-12). Reads each page's <title> and section tag
from the built HTML and writes <dir>/og.png next to it. Usage: python3 scripts/render_og.py <dir>/index.html ..."""
import base64, html, os, re, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = base64.b64encode(open(os.path.join(ROOT, 'assets/images/logo.png'), 'rb').read()).decode()

TPL = '''<!doctype html><html><head><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;background:#0b0b0e;color:#f4f1ea;font-family:"Helvetica Neue",Arial,sans-serif;position:relative;overflow:hidden}
.g{position:absolute;inset:0;background:radial-gradient(800px 420px at 85% 10%,rgba(212,175,55,.28),transparent 60%),radial-gradient(700px 400px at 0% 100%,rgba(212,175,55,.12),transparent 60%)}
.w{position:absolute;inset:64px 72px;display:flex;flex-direction:column}
.top{display:flex;align-items:center;gap:16px;font-weight:800;letter-spacing:.18em;font-size:22px;color:#e6c86a}
.top img{width:52px;height:52px;border-radius:12px}
.tag{margin-top:46px;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:#cfc8b8}
h1{margin-top:14px;font-size:{fs}px;line-height:1.08;font-weight:800;letter-spacing:-.02em;max-width:1050px}
.bot{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:24px;color:#cfc8b8}
.bot b{color:#e6c86a}
</style></head><body><div class="g"></div><div class="w">
<div class="top"><img src="data:image/png;base64,{logo}">ASENDIFY</div>
<div class="tag">{tag}</div><h1>{title}</h1>
<div class="bot"><span>{sub}</span><span><b>www.asendify.co</b></span></div></div></body></html>'''


def main(paths):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1200, 'height': 630}, device_scale_factor=1)
        for f in paths:
            t = open(f, encoding='utf-8').read()
            title = html.unescape(re.search(r'<h1 class="post-title">(.*?)</h1>', t, re.S).group(1))
            title = re.sub(r'<[^>]+>', '', title)
            tag = html.unescape(re.search(r'<div class="section-tag">(.*?)</div>', t).group(1))
            sub = 'Retention-first editing · no sales call' if 'finance' in f or 'case-studies' in f else 'Honest comparison · ours included'
            fs = 64 if len(title) < 48 else 56 if len(title) < 70 else 48
            doc = TPL.replace('{logo}', LOGO).replace('{tag}', html.escape(tag)).replace('{title}', html.escape(title)) \
                     .replace('{sub}', html.escape(sub)).replace('{fs}', str(fs))
            pg.set_content(doc)
            pg.screenshot(path=os.path.join(os.path.dirname(f), 'og.png'))
            print('og', f)
        b.close()


if __name__ == '__main__':
    main(sys.argv[1:])
