#!/usr/bin/env python3
"""SEO-for-sales pages on www.asendify.co (2026-12-12, RULE 189, Manthan "yes do it" + "if finance editing is beatable
then make a system to beat it and sell our packages").

Builds hand-written pages from scripts/seo_sales_content/*.py into static HTML:
  /finance-video-editing/ (pillar) + 6 niche pages + /finance-video-editing/pricing/
  /case-studies/oversimplified/
  /compare/<slug>/ comparison pages (+ /compare/ index)
Each page: short verdict first, real content, FAQPage + Service/Article + BreadcrumbList JSON-LD, OG image
(<dir>/og.png, rendered by scripts/render_og.py), Meta pixel (PageView, same consent rule as /pro/), the site's
real-visit counter (assets/js/script.js), CTA to /pro/ (finance) or the matching product (comparisons).
Re-run after editing content:  python3 scripts/build_seo_sales_pages.py
It never touches blog/ (the Hub articles workflow owns that) and only appends its own URLs to sitemap.xml/llms.txt.
"""
import datetime, html, importlib.util, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.asendify.co'
CONTENT = os.path.join(ROOT, 'scripts', 'seo_sales_content')
ORG = {'@type': 'Organization', '@id': f'{SITE}/#organization', 'name': 'Asendify', 'url': f'{SITE}/',
       'logo': {'@type': 'ImageObject', 'url': f'{SITE}/assets/images/logo.png'}}
PERSON = {'@type': 'Person', '@id': f'{SITE}/founder/#person', 'name': 'Manthan Bhendkar', 'url': f'{SITE}/founder/',
          'jobTitle': 'Founder', 'worksFor': {'@id': f'{SITE}/#organization'}}
PRO_SERVICE = {
    '@type': 'Service', '@id': f'{SITE}/pro/#service', 'name': 'Asendify Pro Plan',
    'serviceType': 'Done-for-you YouTube retention video editing (finance channels included)',
    'provider': {'@id': f'{SITE}/#organization'}, 'areaServed': 'Worldwide', 'url': f'{SITE}/pro/',
    'description': 'Done-for-you retention editing: a dedicated editor, unlimited edited videos made one at a time '
                   '(fair-use limit), priority turnaround and a monthly retention report. No sales call: pay on the page.',
    'offers': {'@type': 'Offer', 'price': '5800.00', 'priceCurrency': 'GBP', 'availability': 'https://schema.org/InStock',
               'url': f'{SITE}/pro/', 'priceSpecification': {
                   '@type': 'UnitPriceSpecification', 'price': '5800.00', 'priceCurrency': 'GBP', 'billingDuration': 'P1M',
                   'unitText': 'month', 'description': '£4,000/month + 45% service fee (£5,800/month total)'}}}
PRODUCTS = {
    'pro': {'name': 'Asendify Pro Plan', 'url': '/pro/', 'price': '£5,800/month (£4,000 + 45% service fee)',
            'line': 'A dedicated editor, unlimited edited videos made one at a time (fair use), priority turnaround and a monthly retention report. No sales call: you pay on the page.',
            'btn': 'See the Pro Plan'},
    'playbook': {'name': 'The Retention Editing Playbook', 'url': 'https://playbook.asendify.co/', 'price': '£1,250 one-time (£862.07 + £387.93 service fee)',
                 'line': 'Our full retention system as a one-time guide: hooks, pacing, open loops, re-hooks and endings, with worked examples. For creators and editors who do the editing themselves.',
                 'btn': 'See the Retention playbook'},
    'doctor': {'name': 'Retention Doctor', 'url': '/retention-doctor/', 'price': '£145/month (£100 + 45% service fee)',
               'line': 'Connects read-only to one YouTube channel, shows the exact seconds viewers leave each video and the playbook fix for each drop. Cancel any time.',
               'btn': 'See Retention Doctor'},
}


def esc(s):
    return html.escape(str(s or ''), quote=True)


def load_layout():
    t = open(os.path.join(ROOT, 'pro', 'index.html'), encoding='utf-8').read()
    pre = t[:t.index('<title>')]
    nav = t[t.index('<body>') + len('<body>'):t.index('<main')]
    foot = t[t.index('<!-- ========== FOOTER ========== -->'):t.index('<script src="../assets/js/script.js')]
    # absolute paths so the same chrome works at any depth
    fix = lambda s: re.sub(r'(href|src)="\.\./', r'\1="/', s).replace('href=""', 'href="/"').replace('href="../"', 'href="/"')
    nav, foot = fix(nav), fix(foot)
    if 'finance-video-editing' not in nav:
        nav = nav.replace('<a href="/trading/" class="nav-dropdown-link">Trading</a>',
                          '<a href="/trading/" class="nav-dropdown-link">Trading</a>\n                                <a href="/finance-video-editing/" class="nav-dropdown-link">Finance Editing</a>', 1)
    clarity = re.search(r'<script type="text/javascript">\s*\(function\(c,l,a,r,i,t,y\).*?</script>', t, re.S).group(0)
    pixel = re.search(r'<script>\s*/\* 2026-11-20 \(RULE 122\).*?</script>', t, re.S).group(0)
    # content pages: PageView only (no ViewContent for a product they haven't opened)
    pixel = re.sub(r"\n\s*fbq\('track', 'ViewContent'[^\n]*", '', pixel)
    pixel = pixel.replace('/* 2026-11-20 (RULE 122): Meta pixel', '/* 2026-12-12 SEO-for-sales pages (copied from /pro/, PageView only). 2026-11-20 (RULE 122): Meta pixel')
    return pre, nav, foot, clarity, pixel


CSS = """
.sx{padding-top:40px}
.sx-verdict a,.sx-faq a{color:#e6c86a}
.sx .post-container{max-width:860px}
.sx-verdict{border:1px solid rgba(212,175,55,.45);background:rgba(212,175,55,.07);border-radius:16px;padding:18px 20px;margin:22px 0 26px}
.sx-verdict p{margin:0;line-height:1.65}.sx-verdict .k{display:block;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#e6c86a;font-weight:700;margin-bottom:6px}
.sx .post-body h2{margin-top:38px}.sx .post-body h3{margin-top:26px}
.sx .post-body table{width:100%;border-collapse:collapse;margin:18px 0;font-size:.95em;display:block;overflow-x:auto}
.sx .post-body th,.sx .post-body td{border:1px solid rgba(255,255,255,.15);padding:9px 11px;text-align:left;vertical-align:top}
.sx .post-body thead th{background:rgba(255,255,255,.05)}
.sx-box{border:1px solid rgba(255,255,255,.16);border-radius:18px;padding:22px 22px;margin:30px 0;background:rgba(255,255,255,.03)}
.sx-box h2,.sx-box h3{margin:0 0 8px}.sx-box .price{color:#e6c86a;font-weight:700;margin:4px 0 10px}
.sx-box ul{margin:8px 0 14px;padding-left:18px}.sx-box li{margin:0 0 6px}
.sx-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:12px}
.sx-btns a{display:inline-block;padding:12px 18px;border-radius:12px;font-weight:700;text-decoration:none}
.sx-btns .p{background:#d4af37;color:#111}.sx-btns .o{border:1px solid rgba(255,255,255,.3);color:#fff}
.sx-mini{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:10px 0 0}
.sx-mini>div{border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:14px 16px}
.sx-mini b{display:block;margin-bottom:4px}.sx-mini a{color:#e6c86a}
.sx-faq details{border-top:1px solid rgba(255,255,255,.14);padding:14px 0}
.sx-faq summary{cursor:pointer;font-weight:700;color:#fff}.sx-faq details p{margin:10px 0 0;line-height:1.65}
.sx-rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:12px 0 0;padding:0;list-style:none}
.sx-rel li a{display:block;border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:12px 14px;text-decoration:none;color:#e9e4da}
.sx-rel li a:hover{border-color:#d4af37}
.sx-note{font-size:.9em;opacity:.8}
.sx-author{border:1px solid rgba(255,255,255,.14);border-radius:16px;padding:16px 18px;margin:30px 0 8px;font-size:.95em;line-height:1.6}
.sx-author a{color:#e6c86a}
@media (max-width:759px){.sx{padding-top:24px}.sx-mini{grid-template-columns:1fr}.sx-box{padding:18px 16px}}
"""


def load_pages():
    pages = []
    for fn in sorted(os.listdir(CONTENT)):
        if not fn.endswith('.py') or fn.startswith('_'):
            continue
        spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(CONTENT, fn))
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        pages += m.PAGES
    return pages


def utm(url, campaign, medium):
    sep = '&amp;' if '?' in url else '?'
    return f'{url}{sep}utm_source=asendify&amp;utm_medium={medium}&amp;utm_campaign={campaign}'


def product_box(p, key, medium, secondary=None):
    P = PRODUCTS[key]
    camp = p['slug'].strip('/').replace('/', '-') or 'home'
    out = (f'<aside class="sx-box" id="product"><h2>{esc(p.get("box_title") or P["name"])}</h2>'
           f'<p class="price">{esc(P["price"])}</p><p>{esc(p.get("box_line") or P["line"])}</p>')
    if p.get('box_points'):
        out += '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in p['box_points']) + '</ul>'
    out += f'<div class="sx-btns"><a class="p" href="{utm(P["url"], camp, medium)}">{esc(P["btn"])} &rarr;</a>'
    if secondary:
        S = PRODUCTS[secondary]
        out += f'<a class="o" href="{utm(S["url"], camp, medium + "_alt")}">{esc(S["btn"])}</a>'
    out += '</div>'
    if p.get('box_fine'):
        out += f'<p class="sx-note" style="margin-top:12px">{p["box_fine"]}</p>'
    return out + '</aside>'


def faq_html(faqs):
    return ('<section class="sx-faq" id="faq"><h2>FAQ</h2>' +
            ''.join(f'<details><summary>{esc(q)}</summary><p>{a}</p></details>' for q, a in faqs) + '</section>')


def strip_tags(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s))


def build_page(p, all_pages, L):
    pre, nav, foot, clarity, pixel = L
    slug = p['slug']                                  # e.g. 'finance-video-editing/stock-market/'
    url = f'{SITE}/{slug}'
    title, desc = p['title'], p['description']
    og = f'{SITE}/{slug}og.png'
    upd = p.get('updated', '2026-12-12')
    upd_h = datetime.date.fromisoformat(upd).strftime('%-d %B %Y')
    crumbs = p['crumbs']                              # [(name, path), ...] without Home
    graph = []
    art = {'@type': 'Article', '@id': url + '#article', 'headline': p['h1_text'][:110], 'description': desc,
           'datePublished': p.get('published', '2026-12-12'), 'dateModified': upd, 'image': og, 'mainEntityOfPage': url,
           'author': PERSON, 'publisher': ORG, 'inLanguage': 'en'}
    graph.append(art)
    if p.get('service'):
        graph.append(PRO_SERVICE)
        art['about'] = {'@id': PRO_SERVICE['@id']}
    for extra in p.get('ld_extra', []):
        graph.append(extra)
    graph.append({'@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in p['faqs']]})
    items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': f'{SITE}/'}]
    for i, (n, path) in enumerate(crumbs, 2):
        items.append({'@type': 'ListItem', 'position': i, 'name': n, 'item': f'{SITE}/{path}'})
    graph.append({'@type': 'BreadcrumbList', 'itemListElement': items})
    ld = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/')

    t, d = esc(title), esc(desc)
    head = (pre + f'<title>{t}</title>\n    <meta name="description" content="{d}" />\n'
            f'    <link rel="canonical" href="{url}" />\n    <meta name="robots" content="{'noindex,follow' if p.get('noindex') else 'index,follow,max-image-preview:large'}" />\n'
            f'    <meta property="og:type" content="article" />\n    <meta property="og:site_name" content="Asendify" />\n'
            f'    <meta property="og:title" content="{t}" />\n    <meta property="og:description" content="{d}" />\n'
            f'    <meta property="og:url" content="{url}" />\n    <meta property="og:image" content="{og}" />\n'
            f'    <meta property="og:image:width" content="1200" />\n    <meta property="og:image:height" content="630" />\n'
            f'    <meta name="twitter:card" content="summary_large_image" />\n    <meta name="twitter:title" content="{t}" />\n'
            f'    <meta name="twitter:description" content="{d}" />\n    <meta name="twitter:image" content="{og}" />\n'
            '    <link rel="stylesheet" href="/assets/css/style.css?v=85" />\n    <link rel="stylesheet" href="/assets/css/ax-theme.css?v=1" />\n'
            '    <link rel="icon" type="image/png" href="/assets/images/logo1.jpeg">\n'
            '    <link rel="preconnect" href="https://fonts.googleapis.com" />\n    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n'
            '    <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,500;0,9..144,600;1,9..144,400;1,9..144,500&family=Manrope:wght@300;400;500;600;700&display=swap" rel="stylesheet" />\n'
            f'    {clarity}\n    {pixel}\n    <style>{CSS}</style>\n'
            f'    <script type="application/ld+json">{ld}</script>\n</head>\n\n<body>\n')
    crumb_html = '<a href="/">Home</a>' + ''.join(
        f' / <a href="/{path}">{esc(n)}</a>' if path != slug else f' / <span>{esc(n)}</span>' for n, path in crumbs)
    rel = [x for x in all_pages if x['slug'] in p.get('related', [])]
    rel_html = ''
    if rel:
        rel_html = ('<section id="related"><h2>' + esc(p.get('related_title', 'Related guides')) + '</h2><ul class="sx-rel">' +
                    ''.join(f'<li><a href="/{x["slug"]}">{esc(x["nav_name"])}</a></li>' for x in rel) +
                    ''.join(f'<li><a href="{h}">{esc(n)}</a></li>' for n, h in p.get('related_extra', [])) + '</ul></section>')
    body = p['body']
    body = body.replace('{{PRODUCT_BOX}}', product_box(p, p['product'], p.get('medium', 'seo_sales'), p.get('product_alt')))
    words = len(strip_tags(re.sub(r'<aside.*?</aside>', ' ', body, flags=re.S)).split())
    mins = max(3, round(words / 230))
    main = (f'<main class="sx" id="top">\n<article class="post-wrap"><div class="container post-container">\n'
            f'<nav class="post-crumbs" aria-label="Breadcrumb">{crumb_html}</nav>\n'
            f'<div class="section-tag">{esc(p["tag"])}</div>\n<h1 class="post-title">{p["h1"]}</h1>\n'
            f'<p class="post-meta">By the Asendify team, led by <a href="/founder/">Manthan Bhendkar</a> · {mins} min read · Last updated {upd_h}</p>\n'
            f'<div class="sx-verdict" id="verdict"><span class="k">{esc(p.get("verdict_label", "Short answer"))}</span><p>{p["verdict"]}</p></div>\n'
            f'<div class="svc-copy post-body">\n{body}\n{faq_html(p["faqs"])}\n{rel_html}\n'
            f'<aside class="sx-author"><b>Who wrote this.</b> The Asendify team, led by founder <a href="/founder/">Manthan Bhendkar</a>. '
            'Asendify is a YouTube retention-editing agency (we\'ve worked with channels like '
            '<a href="/case-studies/oversimplified/">OverSimplified</a>) and makes the Retention playbook and Retention Doctor. '
            'Prices on this page were checked on ' + upd_h + '; other companies\' prices change, so check their pages before you buy.</aside>\n'
            '</div></div></article>\n</main>\n')
    scripts = ('\n    <script src="/assets/js/script.js?v=92"></script>\n    <script src="/assets/js/blossom.js?v=5" defer></script>\n'
               '</body>\n\n</html>\n')
    return head + nav + main + foot + scripts, words


def update_sitemap(urls):
    p = os.path.join(ROOT, 'sitemap.xml')
    t = open(p, encoding='utf-8').read()
    today = datetime.date.today().isoformat()
    for u in urls:
        loc = f'<loc>{u}</loc>'
        if loc in t:
            t = re.sub(re.escape(loc) + r'\s*<lastmod>[^<]*</lastmod>', f'{loc}\n        <lastmod>{today}</lastmod>', t, count=1)
        else:
            t = t.replace('</urlset>', f'    <url>\n        {loc}\n        <lastmod>{today}</lastmod>\n        <priority>0.8</priority>\n    </url>\n</urlset>', 1)
    open(p, 'w', encoding='utf-8').write(t)


LLMS_HEAD = '## Finance video editing and honest comparisons (www.asendify.co)'


def update_llms(pages):
    p = os.path.join(ROOT, 'llms.txt')
    t = open(p, encoding='utf-8').read()
    lines = [f'- [{x["title"]}]({SITE}/{x["slug"]}): {x["description"]}' for x in pages]
    block = LLMS_HEAD + '\n' + '\n'.join(lines) + '\n'
    if LLMS_HEAD in t:
        t = re.sub(re.escape(LLMS_HEAD) + r'\n(?:- .*\n)*', block, t, count=1)
    else:
        # put it near the top, after the first blank line following the intro, so assistants see it early
        i = t.find('\n## ')
        t = (t[:i] + '\n' + block + t[i:]) if i > 0 else (t.rstrip('\n') + '\n\n' + block)
    open(p, 'w', encoding='utf-8').write(t)


def main():
    L = load_layout()
    pages = load_pages()
    out = []
    for p in pages:
        h, words = build_page(p, pages, L)
        path = os.path.join(ROOT, p['slug'], 'index.html')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(h)
        out.append({'url': f'{SITE}/{p["slug"]}', 'words': words})
    if '--no-index' not in sys.argv:
        update_sitemap([f'{SITE}/{p["slug"]}' for p in pages if not p.get('noindex')])
        update_llms([p for p in pages if not p.get('noindex')])
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
