# AI assistants double-down, 12 Dec 2026: what waits for Manthan's "ok live"

Already LIVE (no ok needed): tracking fix (script.js, commit e6b331a0 on main), channel_of() fixes, view ai_visit_product_clicks,
Glow Up product box on the 3 anime pages (RULE 188, shop_articles rows 692, 904, 787; built by the next Hub articles run).

Waiting for ok live:
1. 10 new buyer-prompt pages: pages/<slug>.md + .json here. Go live = insert into shop_articles
   (product 'hub', status 'published', published_at now(), slug/title/description/keyword from the .json, body_md from the .md),
   after re-running the token-Jaccard < 0.5 duplicate check against shop_articles titles. The Hub articles workflow then builds them,
   adds sitemap + llms lines and pings IndexNow.
2. 4 product boxes on existing hub pages: table staged_article_edits (status 'waiting-ok'). Go live =
   update shop_articles set body_md = e.new_body_md, updated_at = now() from staged_article_edits e where shop_articles.id = e.article_id and e.status='waiting-ok';
   update staged_article_edits set status='applied', applied_at=now() where status='waiting-ok';
3. This branch: merge into main (llms.txt quick-facts section + retention box on blog/youtube-retention-benchmarks-2026, a hand-made page).
4. playbook-page-answer-ready.md: change for repo asendify-shop (this run had no access to it).
