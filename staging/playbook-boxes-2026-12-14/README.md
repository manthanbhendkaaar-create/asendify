# Playbook boxes, 14 Dec 2026: what waits for Manthan's "ok live"

Ask (Manthan, 14 Dec 13:47 IST): a clear "Get the Retention playbook" box at the top and in the middle of the 10 retention
articles that get Google visits, plus ASCEND + playbook boxes on the anime page ChatGPT sends people to. Goal: article ->
product clicks from 6 to 30+ a week. Preview first; nothing is live.

Pages (real people, shop_visits_human + site_visits_human merged without double counting, 7 days to 14 Dec 08:25 UTC;
ties broken by all visits this week, then Google visits over 30 days): see boxes.json.

Price checked on the live playbook.asendify.co page 14 Dec: £1,250.00 (schema.org offer 1250.00 GBP), India button data-inr 174999
(₹1,74,999). No money-back offer (all sales final).

## What is staged

1. This branch (playbook-boxes-2026-12-14):
   - scripts/playbook_box.py: the one shared box component (HTML + CSS, no JS, no images).
   - scripts/build_hub_articles.py: turns the one-line markers in body_md into the box; pages with the box skip the
     template's own top and mid boxes (end box, in-text link and sticky bar stay).
   - assets/js/script.js: the click logger also accepts utm_source=article, so clicks are saved as cta box-top / box-mid
     with the page path (view ai_visit_product_clicks).
   - 5 hand-made pages edited directly (open-loops-video-editing, short-form-retention-editing,
     how-to-make-youtube-videos-more-engaging, best-retention-editing-courses, how-to-read-youtube-retention-graph):
     top box replaces the "Recommended resource" (ai-rec) note; mid box replaces the starter rbx-mid on the engaging page.
   - apply_boxes.py: makes the edits (html mode) and the body_md (md mode); boxes.json: wording per page.
2. Supabase staged_article_edits ids 5-10 (status 'waiting-ok'): new body_md for hub articles 8744, 3677, 9295, 3988, 2397, 787.

## Go live (in this order)

1. Merge this branch into main (without the staging folder, as on 12 Dec): the build learns the box and the logger counts
   the clicks before any page shows a box.
2. Apply the staged text:
   update shop_articles set body_md = e.new_body_md, updated_at = now() from staged_article_edits e
     where shop_articles.id = e.article_id and e.id between 5 and 10 and e.status = 'waiting-ok';
   update staged_article_edits set status = 'applied', applied_at = now() where id between 5 and 10 and status = 'waiting-ok';
   The next Hub articles run rebuilds the 6 pages (updated_at puts them back in hub_articles()) and pings IndexNow.
3. Check the 11 URLs live at phone width, click one box per page with utm_source=claude/test and relabel those test rows.

If step 2 ever runs before step 1, the markers still show as ordinary quotes with a working link.
