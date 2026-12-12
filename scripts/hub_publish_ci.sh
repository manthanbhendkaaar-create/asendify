#!/usr/bin/env bash
# hub_publish_ci.sh (2026-10-21): run by .github/workflows/hub-articles.yml on GitHub's servers.
# Reads published www.asendify.co hub articles (Supabase shop_articles, product='hub') through the read-only
# RPC public.hub_articles(), renders them with scripts/build_hub_articles.py and commits only blog/,
# sitemap.xml and llms.txt to main. No secrets needed: the publishable key below only reaches that RPC.
# Why GitHub Actions: the night agent's cloud container and the Mac VM can't reach both Supabase and GitHub;
# GitHub's runners can, and they don't depend on the Mac being awake.
set -euo pipefail
SUPA=https://capsmeqrpeholfjewwwj.supabase.co
ANON=sb_publishable_yow9WLNOTbvm_Y2oXWUTvQ_FpT-f5FJ
OUT_FILE=${OUT_FILE:-/tmp/hub_out.json}

# 2026-11-21 (Manthan: "make sure indexing happens automatically"): every run (00:20 and 07:05 IST) also submits
# every page of every book and service site to IndexNow (Bing, which ChatGPT search and Copilot use). Never fails the build.
(
  UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36"
  for h in aiadvantage approach autobiography breakup buildai caffeine cowork defend dubai environment glowup ironclad lowerrisk money money2027 playbook problemfree realestate recommended redflags sellable simulation steadymind tate thinking trading; do
    echo "indexnow $h $(curl -s -m 40 -A "$UA" "https://$h.asendify.co/api/blog?indexnow=1" | head -c 120)"; done
  for sv in outbound web game supercar automate notes charts asendifyai; do
    echo "indexnow svc:$sv $(curl -s -m 40 -A "$UA" "https://playbook.asendify.co/api/blog?svc=$sv&indexnow=1" | head -c 120)"; done
) || true

# 2026-12-02 fix: the Supabase API returns at most 1,000 rows per call, and the feed is oldest-first, so once the 10-day
# window passed 1,000 rows (2,357 on 2 Dec) every NEW page was cut off and never built (night of 1 Dec: 450 pages 404).
# Read the feed in pages of 1,000 until a short page comes back.
python3 - "$SUPA" "$ANON" <<'PY'
import json, sys, time, urllib.request
supa, anon = sys.argv[1], sys.argv[2]
rows, off = [], 0
while True:
    for attempt in range(3):
        try:
            req = urllib.request.Request(f'{supa}/rest/v1/rpc/hub_articles?limit=1000&offset={off}', data=b'{}', method='POST',
                headers={'apikey': anon, 'Authorization': f'Bearer {anon}', 'Content-Type': 'application/json'})
            page = json.load(urllib.request.urlopen(req, timeout=60)); break
        except Exception as e:
            if attempt == 2: raise
            time.sleep(5)
    assert isinstance(page, list)
    rows += page; off += len(page)
    if len(page) < 1000: break
json.dump(rows, open('/tmp/hub_rows.json', 'w'))
print(len(rows), 'published hub rows')
PY

# 2026-12-12 RULE 189(4): dead-page list (Supabase public.seo_noindex via RPC hub_noindex). Never fails the build.
curl -s -m 60 -X POST "$SUPA/rest/v1/rpc/hub_noindex" -H "apikey: $ANON" -H "Authorization: Bearer $ANON" \
  -H 'Content-Type: application/json' -d '{}' -o /tmp/hub_noindex.json || echo '[]' > /tmp/hub_noindex.json
python3 -c "import json; d=json.load(open('/tmp/hub_noindex.json')); assert isinstance(d, list); print(len(d), 'noindex slugs')" || echo '[]' > /tmp/hub_noindex.json

HUB_NOINDEX=/tmp/hub_noindex.json python3 scripts/build_hub_articles.py /tmp/hub_rows.json > "$OUT_FILE"
cat "$OUT_FILE"

if [ -z "$(git status --porcelain)" ]; then echo "up to date"; echo "changed=0" >> "${GITHUB_OUTPUT:-/dev/null}"; exit 0; fi
BAD=$(git status --porcelain | awk '{print $2}' | grep -v -E '^(blog/|sitemap\.xml$|llms\.txt$)' || true)
if [ -n "$BAD" ]; then echo "unexpected files changed, not pushing: $BAD"; exit 1; fi

# 2026-12-04 fix: with 2,773 changed pages (book price change) the full slug list made "git commit -m" fail with
# "Argument list too long", so nothing was pushed for a day. Keep the message short: count + first 5 slugs.
CHANGED=$(python3 -c "import json; c=json.load(open('$OUT_FILE'))['changed']; print(f'{len(c)} pages: ' + ', '.join(c[:5]) + (' ...' if len(c) > 5 else ''))")
git config user.name "Manthan Bhendkar"
git config user.email "manthanbhendkaaar@gmail.com"
git add -A blog sitemap.xml llms.txt
git commit -q -m "Hub articles: ${CHANGED:-index/sitemap refresh}" -m "Built by the Hub articles workflow from Supabase shop_articles (product=hub)."
for t in 1 2 3; do
  if git push -q origin HEAD:main; then echo "changed=1" >> "${GITHUB_OUTPUT:-/dev/null}"; echo "pushed: $CHANGED"; exit 0; fi
  git pull -q --rebase origin main || true; sleep 5
done
echo "push rejected 3 times"; exit 1
