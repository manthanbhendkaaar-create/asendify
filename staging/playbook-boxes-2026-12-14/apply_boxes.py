#!/usr/bin/env python3
"""2026-12-14 playbook boxes (Manthan: "Add a playbook box to the top articles"). STAGED, nothing live until "ok live".

    python3 staging/playbook-boxes-2026-12-14/apply_boxes.py html          # edits the 5 hand-made pages in this branch
    python3 staging/playbook-boxes-2026-12-14/apply_boxes.py md rows.json  # prints new body_md for hub rows (JSON)

Placement (same on every page):
- top box right under the first answer paragraph,
- mid box right before the middle content H2 (FAQ / Sources headings not counted).
Hand-made pages: the top box replaces the old "Recommended resource" (ai-rec) aside, which said the same thing
without a button; an old template mid box (rbx-mid) is replaced by the new mid box, so boxes never stack.
Anime page: ASCEND box on top (replaces the old ASCEND quote), Retention playbook box in the middle, the Glow Up box
(RULE 188) kept unchanged but moved below Key takeaways so it no longer sits stacked under the ASCEND box.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import playbook_box as pb  # noqa: E402

DATA = json.load(open(os.path.join(HERE, 'boxes.json'), encoding='utf-8'))['pages']
PB_HEAD, PB_BTN = 'Get the Retention playbook', 'Get the Retention playbook'
NOT_COUNTED = re.compile(r'^(faqs?|frequently asked questions|sources?)\b', re.I)


def boxes_html(e):
    s = e['slug']
    if 'ascend_top' in e:
        top = pb.render('anime', s, 'top', 'Watch ASCEND free', e['ascend_top'], 'Free to watch', 'Watch ASCEND free')
    else:
        top = pb.render('playbook', s, 'top', PB_HEAD, e['top'], pb.PB_PRICE_LINE, PB_BTN)
    mid = pb.render('playbook', s, 'mid', PB_HEAD, e['mid'], pb.PB_PRICE_LINE, PB_BTN)
    return top, mid


def boxes_md(e):
    s = e['slug']
    if 'ascend_top' in e:
        top = pb.marker('anime', s, 'top', 'Watch ASCEND free', e['ascend_top'], 'Free to watch', 'Watch ASCEND free')
    else:
        top = pb.marker('playbook', s, 'top', PB_HEAD, e['top'], pb.PB_PRICE_LINE, PB_BTN)
    mid = pb.marker('playbook', s, 'mid', PB_HEAD, e['mid'], pb.PB_PRICE_LINE, PB_BTN)
    return top, mid


# ---------- hub articles: body_md ----------
def md_transform(body, e):
    top, mid = boxes_md(e)
    blocks = body.split('\n\n')
    if 'ascend_top' in e:
        # old ASCEND quote -> new box; Glow Up quote moved below Key takeaways
        i_asc = next(i for i, b in enumerate(blocks) if b.startswith('>') and 'anime.asendify.co' in b)
        blocks[i_asc] = top
        i_glow = next(i for i, b in enumerate(blocks) if b.startswith('>') and 'glowup.asendify.co' in b)
        glow = blocks.pop(i_glow)
        i_kt = next(i for i, b in enumerate(blocks) if re.match(r'^## Key takeaways', b, re.I))
        i_next = next(i for i in range(i_kt + 1, len(blocks)) if blocks[i].startswith('## '))
        blocks.insert(i_next, glow)
    else:
        assert not re.match(r'^[>#|\-*]', blocks[0]), 'first block is not an answer paragraph'
        blocks.insert(1, top)
    h2 = [i for i, b in enumerate(blocks) if b.startswith('## ') and not NOT_COUNTED.match(b[3:].strip())]
    blocks.insert(h2[len(h2) // 2], mid)
    return '\n\n'.join(blocks)


# ---------- hand-made pages (and the preview mock of hub pages): HTML ----------
def body_span(page):
    a = page.index('<div class="svc-copy post-body">') if '<div class="svc-copy post-body">' in page else page.index('post-body')
    a = page.index('>', a) + 1
    b = page.index('</article>', a)
    return a, b


def html_transform(page, e, hub=False):
    top, mid = boxes_html(e)
    a, b = body_span(page)
    body = page[a:b]
    # drop what the new boxes replace
    body = re.sub(r'\n?<aside class="ai-rec"[^>]*>.*?</aside>', '', body, count=1, flags=re.S)
    body = re.sub(r'\n?<aside class="rbx rbx-mid"[^>]*>.*?</aside>', '', body, count=1, flags=re.S)
    if hub:  # mock of the hub build: template top box is skipped when the page has the new boxes
        body = re.sub(r'\n?<aside class="rbx rbx-top"[^>]*>.*?</aside>', '', body, count=1, flags=re.S)
    if 'ascend_top' in e:
        asc = re.search(r'<blockquote><p>(?:(?!</blockquote>).)*anime\.asendify\.co(?:(?!</blockquote>).)*</blockquote>', body, re.S)
        body = body[:asc.start()] + top + body[asc.end():]
        glow = re.search(r'\n?<blockquote><p>(?:(?!</blockquote>).)*glowup\.asendify\.co(?:(?!</blockquote>).)*</blockquote>', body, re.S)
        g = glow.group(0).lstrip('\n')
        body = body[:glow.start()] + body[glow.end():]
        kt = re.search(r'<h2>Key takeaways</h2>', body, re.I)
        nx = body.index('<h2>', kt.end())
        body = body[:nx] + g + '\n' + body[nx:]
    else:
        # first answer paragraph = first <p> that is not the disclosure line
        for m in re.finditer(r'<p[ >].*?</p>', body, re.S):
            if 'hub-disclosure' in m.group(0) or 'post-meta' in m.group(0):
                continue
            body = body[:m.end()] + '\n' + top + body[m.end():]
            break
    cut = [x for x in (body.find('rbx rbx-end'), body.find('hub-author'), body.find('Want this done for your channel'))
           + tuple(m.start() for m in re.finditer(r'<h2[^>]*>\s*(?:FAQs?|Frequently asked questions|Sources?)\b', body, re.I)) if x >= 0]
    scope = body[:min(cut)] if cut else body
    h2 = [m for m in re.finditer(r'<h2[^>]*>(.*?)</h2>', scope, re.S)
          if not NOT_COUNTED.match(re.sub(r'<[^>]+>', '', m.group(1)).strip())]
    at = h2[len(h2) // 2].start()
    body = body[:at] + mid + '\n' + body[at:]
    page = page[:a] + body + page[b:]
    if 'pbx{' not in page:
        page = page.replace('</head>', f'    <style>{pb.PBX_CSS}</style>\n</head>', 1)
    return page


def main():
    mode = sys.argv[1]
    if mode == 'html':
        for e in DATA:
            if e['kind'] != 'html':
                continue
            p = os.path.join(ROOT, 'blog', e['slug'], 'index.html')
            src = open(p, encoding='utf-8').read()
            if 'class="pbx"' in src:
                print('already done', e['slug']); continue
            open(p, 'w', encoding='utf-8').write(html_transform(src, e))
            print('edited', e['slug'])
    elif mode == 'md':
        rows = {r['slug']: r for r in json.load(open(sys.argv[2], encoding='utf-8'))}
        out = []
        for e in DATA:
            if e['kind'] == 'hub' and e['slug'] in rows:
                out.append({'slug': e['slug'], 'article_id': e['article_id'],
                            'new_body_md': md_transform(rows[e['slug']]['body_md'], e)})
        json.dump(out, sys.stdout, ensure_ascii=False)


if __name__ == '__main__':
    main()
