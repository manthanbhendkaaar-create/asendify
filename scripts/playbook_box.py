"""Product box for articles (2026-12-14, Manthan: "put a clear 'get the Retention playbook' box at the top and
middle of the retention articles that get Google visits"; goal: article -> product clicks from 6 to 30+ a week).

ONE component, used everywhere so every page looks the same:
- scripts/build_hub_articles.py renders it for hub articles (from a one-line marker in body_md, see MARKER_RE),
- hand-made blog pages carry the same HTML + CSS (made with render() below).

Plain HTML + a small inline <style>: no images, no JS, no web fonts of its own, so it is fast and it is in the
first paint (no layout shift). Mobile first: full-width 48px button on phones.

Click tracking: every link is https://<product>.asendify.co/?utm_source=article&utm_medium=box
&utm_campaign=<slug>-top|-mid&utm_content=top|mid. The www click logger (assets/js/script.js) saves it in cta_clicks
as cta 'box-top' / 'box-mid' with page = the article path, so view ai_visit_product_clicks shows clicks per page and box.

Rules: no fake urgency, no reviews, no money-back promise (all sales are final). Price is the live checkout price.
"""
import html
import re

PB_PRICE_LINE = '£1,250 one-time (₹1,74,999 in India), 13-part PDF + Bonus Pack, instant download'

KICKERS = {
    'playbook': 'Retention Editing Playbook · made by Asendify, the publisher of this page',
    'anime': 'Free original anime · made by Asendify, the publisher of this page',
}

PBX_CSS = (
    '.pbx{display:block;border:2px solid #d4af37;border-radius:14px;background:#15120c;color:#efe9dc;'
    'padding:16px;margin:22px 0;contain:layout}'
    '.pbx-k{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#e6c86a;margin:0 0 6px;line-height:1.4}'
    '.post-body .pbx-h,.pbx-h{font-size:1.2em;font-weight:800;color:#fff;margin:0 0 6px;line-height:1.3}'
    '.post-body .pbx p,.pbx p{margin:0 0 10px;line-height:1.55}'
    '.pbx-p{font-size:.93em;color:#d9d4cb}'
    '.post-body a.pbx-btn,a.pbx-btn{display:flex;align-items:center;justify-content:center;min-height:48px;width:100%;'
    'box-sizing:border-box;background:#d4af37;color:#0b0b0d!important;font-weight:800;text-decoration:none!important;'
    'border-radius:10px;padding:12px 18px;text-align:center;font-size:1.02em}'
    'a.pbx-btn:hover,a.pbx-btn:focus-visible{background:#f0cd57;outline:2px solid #fff;outline-offset:2px}'
    '@media (min-width:760px){.pbx{padding:20px 22px}a.pbx-btn,.post-body a.pbx-btn{display:inline-flex;width:auto;padding:12px 26px}}'
)

# body_md marker (one blockquote line), e.g.
# > **Get the Retention playbook** · £1,250 one-time (...) · <sentence> [Get the Retention playbook](https://playbook.asendify.co/?utm_source=article&utm_medium=box&utm_campaign=<slug>-top&utm_content=top)
# Without the template change it still renders as an ordinary quote with a working link.
MARKER_RE = re.compile(
    r'^>\s*\*\*(?P<h>[^*]+)\*\*\s*·\s*(?P<price>[^·]+?)\s*·\s*(?P<t>.+?)\s*'
    r'\[(?P<btn>[^\]]+)\]\((?P<url>https://(?P<sub>[a-z0-9-]+)\.asendify\.co/\?[^)\s]*utm_source=article&utm_medium=box[^)\s]*)\)\s*$')


def esc(s):
    return html.escape(str(s or ''), quote=True)


def link(sub, slug, where):
    return (f'https://{sub}.asendify.co/?utm_source=article&utm_medium=box'
            f'&utm_campaign={slug}-{where}&utm_content={where}')


def render(sub, slug, where, heading, text, price_line, button):
    """The box. sub = product subdomain (playbook | anime), where = top | mid."""
    url = esc(link(sub, slug, where))
    kicker = KICKERS.get(sub, 'Made by Asendify, the publisher of this page')
    return (f'<aside class="pbx" data-box="{esc(where)}" data-p="{esc(sub)}" aria-label="{esc(heading)}">'
            f'<p class="pbx-k">{esc(kicker)}</p>'
            f'<p class="pbx-h">{esc(heading)}</p>'
            f'<p>{esc(text)}</p>'
            f'<p class="pbx-p">{esc(price_line)}</p>'
            f'<a class="pbx-btn" href="{url}">{esc(button)} &rarr;</a></aside>')


def marker(sub, slug, where, heading, text, price_line, button):
    """The body_md line that the hub build turns into render(...)."""
    return f'> **{heading}** · {price_line} · {text} [{button}]({link(sub, slug, where)})'


def from_marker_line(line, slug):
    m = MARKER_RE.match(line.strip())
    if not m:
        return None
    where = 'mid' if 'utm_content=mid' in m.group('url') else 'top'
    return render(m.group('sub'), slug, where, m.group('h').strip(), m.group('t').strip(),
                  m.group('price').strip(), m.group('btn').strip())


def swap_markers(body_md, slug):
    """Replace marker lines with placeholders before markdown -> HTML; returns (md, {placeholder: html})."""
    out, boxes = [], {}
    for ln in body_md.split('\n'):
        h = from_marker_line(ln, slug)
        if h:
            key = f'PBXSLOT{len(boxes)}X'
            boxes[key] = h
            out.append('')
            out.append(key)
            out.append('')
        else:
            out.append(ln)
    return '\n'.join(out), boxes


def fill(body_html, boxes):
    for key, h in boxes.items():
        body_html = body_html.replace(f'<p>{key}</p>', h)
    return body_html
