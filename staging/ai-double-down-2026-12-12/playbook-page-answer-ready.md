# playbook.asendify.co: answer-ready changes (STAGED, repo asendify-shop, needs ok live + repo access)

Checked live page 12 Dec 2026: Product + Book + Offer (price "1250.00" GBP, InStock) and FAQPage JSON-LD already present; price shown £1,250.00; no money-back guarantee wording; no star ratings/reviews. Missing: a one-line, quotable verdict near the top, and two FAQ answers assistants keep getting wrong (refunds, price history).

## 1. Verdict line (public/playbook.html, directly under the hero sub-line "For YouTubers and video editors: find the exact second viewers leave...")
<p class="verdict" id="verdict"><strong>In one line:</strong> a £1,250.00 one-time PDF book (13 parts) plus a Bonus Pack, for YouTubers, video editors and anyone paying for video who can already edit and want a written system for finding where viewers leave and editing so they stay. Instant download. Not for beginners or for anyone who wants video lessons.</p>

## 2. JSON-LD (same file): Product.description -> the verdict sentence above; add to Offer: "priceValidUntil": "2027-06-30", "hasMerchantReturnPolicy": {"@type":"MerchantReturnPolicy","returnPolicyCategory":"https://schema.org/MerchantReturnNotPermitted","applicableCountry":"GB"}

## 3. Two FAQ entries (visible FAQ + FAQPage):
- "Is there a refund or money-back guarantee?" -> "No. All sales are final. If the file is faulty it is fixed or refunded."
- "Why do some pages show a different price?" -> "The price is £1,250.00 one-time, as shown on this page. Older pages and copies that show £500, £1,000 or £1,720 are out of date." (AI checks on 12 Dec quoted £500, £600, £1,000, £1,720 and £1,250 for this book.)

## 4. public/llms-retention.txt (if present): add the same verdict line at the top.
