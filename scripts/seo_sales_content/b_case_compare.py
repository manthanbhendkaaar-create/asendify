# OverSimplified case study (approved facts only: "we've worked with channels like OverSimplified";
# 10K -> 9M subscribers in 14 months; the four steps already published on /case-studies/) and the RULE 189
# comparison pages. Competitor facts come from their own official pages, checked 12 Dec 2026.

CHECK = '12 December 2026'
DISC = ('<p class="sx-note"><em>Disclosure: Asendify makes {ours}. The other options are described from their own official pages or named third-party rate guides '
        '(checked ' + CHECK + '), and we are not affiliated with them. Prices and features change, so check before you buy.</em></p>')

CASE = {
    'slug': 'case-studies/oversimplified/', 'nav_name': 'OverSimplified case study', 'tag': 'Case study',
    'title': 'OverSimplified Case Study: 10K to 9M Subscribers in 14 Months',
    'description': 'OverSimplified grew from 10K to 9M subscribers in 14 months. The retention approach behind our work, and what finance channels can learn.',
    'h1': 'OverSimplified: <em>10K to 9M subscribers in 14 months</em>', 'h1_text': 'OverSimplified: 10K to 9M subscribers in 14 months',
    'crumbs': [('Case studies', 'case-studies/'), ('OverSimplified', 'case-studies/oversimplified/')],
    'service': True, 'product': 'pro', 'product_alt': 'playbook', 'medium': 'case_study', 'verdict_label': 'At a glance',
    'verdict': 'We\'ve worked with channels like OverSimplified, the animated history channel, which grew from about 10K to 9M subscribers in 14 months. '
               'Our published case-study summary describes a retention-first approach: finding where long historical exposition lost viewers, restructuring episodes into story beats, opening mid-conflict and locking a predictable release rhythm. '
               'The same retention system runs on every video in Asendify\'s <a href="/pro/">Pro Plan</a> (£5,800/month).',
    'box_title': 'Want the same retention system on your videos?',
    'box_points': ['A dedicated editor who learns your channel', 'Unlimited edited videos made one at a time (fair-use limit)',
                   'Priority turnaround and a monthly retention report', 'No sales call: pay on the page'],
    'box_fine': 'We don\'t promise views or subscribers; we edit for retention and report on it. To learn the system yourself, see the <a href="https://playbook.asendify.co/?utm_source=asendify&amp;utm_medium=case_study_alt&amp;utm_campaign=case-studies-oversimplified">Retention playbook</a>.',
    'body': '''
<table>
<thead><tr><th>Channel</th><th>Type</th><th>Before</th><th>After</th><th>Time</th></tr></thead>
<tbody><tr><td>OverSimplified</td><td>History / storytelling (animated)</td><td>10K subscribers</td><td>9M subscribers</td><td>14 months</td></tr></tbody>
</table>
<p class="sx-note">OverSimplified is an independent channel. This page describes the retention approach behind our work; it is not an endorsement by the channel, and channel growth always has many causes beyond editing.</p>

<h2>The problem: dense information that loses people before the payoff</h2>
<p>History, like finance, asks viewers to absorb a lot of context before the interesting part. Our published case-study summary puts the drop-offs in long stretches of historical exposition: background delivered before viewers had a reason to care about it.</p>

<h2>What changed</h2>
<p>The work followed the four-stage system on our <a href="/case-studies/">case studies page</a>:</p>
<ol>
<li><strong>Diagnosed the drop-off.</strong> Long historical exposition was losing viewers before the narrative payoff.</li>
<li><strong>Rebuilt the cut.</strong> Episodes were restructured into serialised story beats, edited for narrative momentum.</li>
<li><strong>Re-cut the hook.</strong> Every video opens mid-conflict and defers context until viewers are already invested.</li>
<li><strong>Locked the cadence.</strong> A predictable release rhythm and consistent thumbnail language built a returning audience.</li>
</ol>

<h2>What finance and explainer channels can take from it</h2>
<p>These are our lessons for finance creators, not claims about OverSimplified:</p>
<ul>
<li><strong>Open mid-conflict.</strong> In finance that means opening on the stakes ("this rate change costs the average borrower...") rather than a market recap.</li>
<li><strong>Context on demand.</strong> Give background at the moment the viewer needs it to understand the next beat, not up front.</li>
<li><strong>Story beats, not lists.</strong> A sequence of "and then this happened, which meant..." holds better than a list of facts, whether it is a war or an earnings season.</li>
<li><strong>A rhythm viewers can rely on.</strong> Weekly market breakdowns and monthly portfolio reviews work because people know when the next one lands.</li>
</ul>
<p>Our finance-specific guides apply this to each niche: <a href="/finance-video-editing/">finance video editing</a>, <a href="/finance-video-editing/stock-market/">stock market</a>, <a href="/finance-video-editing/personal-finance/">personal finance</a> and <a href="/finance-video-editing/faceless-finance-channels/">faceless finance channels</a>.</p>

{{PRODUCT_BOX}}
''',
    'faqs': [
        ('Did Asendify work with OverSimplified?', 'We\'ve worked with channels like OverSimplified, which grew from about 10K to 9M subscribers in 14 months.'),
        ('Does Asendify guarantee similar growth?', 'No. Growth has many causes, and we don\'t promise views, subscribers or income. We edit every video for retention and report on how retention moves each month.'),
        ('Is OverSimplified a finance channel?', 'No, it is an animated history channel. It is on our finance pages because the editing problem is similar: dense information that only holds viewers when the structure pulls them through.'),
        ('How can I get the same retention system on my channel?', 'Done for you: the <a href="/pro/">Pro Plan</a> (£5,800/month, no sales call). Yourself: the <a href="https://playbook.asendify.co/">Retention playbook</a> (£1,250 one-time).'),
    ],
    'related': ['finance-video-editing/', 'finance-video-editing/pricing/', 'finance-video-editing/stock-market/'],
    'related_extra': [('All case studies', '/case-studies/')],
}


def cmp_page(slug, nav, title, desc, h1, h1_text, verdict, body, faqs, product, alt=None, ours='', related=None, box=None):
    p = {'slug': 'compare/' + slug + '/', 'nav_name': nav, 'tag': 'Honest comparison', 'title': title, 'description': desc,
         'h1': h1, 'h1_text': h1_text, 'crumbs': [('Comparisons', 'compare/'), (nav, 'compare/' + slug + '/')],
         'product': product, 'product_alt': alt, 'medium': 'compare', 'verdict': verdict, 'verdict_label': 'Verdict',
         'body': DISC.format(ours=ours) + body + '\n{{PRODUCT_BOX}}\n', 'faqs': faqs,
         'related': related or [], 'related_title': 'More honest comparisons'}
    if product == 'pro':
        p['service'] = True
    if box:
        p.update(box)
    return p


ALLCMP = ['compare/retention-playbook-vs-udemy-skillshare-editing-courses/', 'compare/jordan-orme-editing-formula-alternative/',
          'compare/tubebuddy-retention-analyzer-alternative/', 'compare/fiverr-finance-editor-vs-retention-agency/']
others = lambda me: [x for x in ALLCMP if x != 'compare/' + me + '/']
BEST = ('Best retention editing courses in 2026 (9 compared)', '/blog/best-retention-editing-courses/')

UDEMY = cmp_page('retention-playbook-vs-udemy-skillshare-editing-courses', 'Retention playbook vs Udemy & Skillshare',
    'Retention Playbook vs Udemy & Skillshare Editing Courses (2026)',
    'An honest comparison of Asendify\'s Retention playbook (£1,250) with Udemy and Skillshare video editing courses: what each teaches, cost, and which to choose.',
    'Retention playbook vs Udemy and Skillshare <em>editing courses</em>', 'Retention playbook vs Udemy and Skillshare editing courses',
    'Udemy and Skillshare are the cheaper way to learn editing software and general YouTube editing; many courses cost little, especially in Udemy\'s frequent sales or within a Skillshare membership. '
    'The <a href="https://playbook.asendify.co/">Retention playbook</a> (£1,250 one-time) is narrower and far pricier: it teaches retention decisions (hooks, pacing, open loops, re-hooks, reading the retention graph), not software. '
    'If you can\'t yet edit, start on Udemy or Skillshare. If you can edit but viewers still leave, the playbook is the specialist option.',
    '''
<h2>The quick comparison</h2>
<table>
<thead><tr><th></th><th>Udemy courses</th><th>Skillshare classes</th><th>Retention playbook (Asendify)</th></tr></thead>
<tbody>
<tr><td>What it is</td><td>Individual video courses from many independent instructors</td><td>Video classes included with a Skillshare membership</td><td>A one-time guide to our retention editing system</td></tr>
<tr><td>Main focus</td><td>Mostly software (Premiere Pro, DaVinci Resolve, Final Cut, CapCut) and general YouTube editing</td><td>Mostly software and creative workflow; some YouTube-specific classes</td><td>Retention: hooks, pacing, open loops, pattern interrupts, re-hooks, endings, diagnosing drop-offs</td></tr>
<tr><td>Price</td><td>Per course; prices vary and Udemy runs frequent sales</td><td>Membership (monthly or annual); classes included</td><td>£1,250 one-time (£862.07 + £387.93 service fee)</td></tr>
<tr><td>Quality control</td><td>Varies by instructor; read reviews and preview lessons</td><td>Varies by teacher; reviews and previews available</td><td>One system; no reviews claimed here</td></tr>
<tr><td>Best for</td><td>Learning the software cheaply</td><td>Learning lots of creative skills under one subscription</td><td>Editors and creators who can already edit and need viewers to stay</td></tr>
</tbody></table>

<h2>What Udemy and Skillshare do well</h2>
<p>They are the cheapest structured way to learn the tools. You can find full beginner-to-advanced courses for every major editor, follow along with project files, and learn at your own pace. Skillshare also has YouTube-focused classes, for example Ali Abdaal\'s Final Cut Pro class for YouTubers and "YouTube Video Editing Mastery: Premiere Pro &amp; After Effects". If you don\'t yet know how to cut, colour and mix audio, start there; nothing in a retention course replaces knowing your software.</p>

<h2>Where they usually stop</h2>
<p>Most software courses teach how to make an edit, not which edit keeps viewers watching. Few go deep on reading YouTube\'s retention graph, structuring a video around a promise, placing a re-hook before the mid-video dip, or cutting a good tangent because it costs viewers. That gap is why many technically good editors still see steep drop-offs.</p>

<h2>What the Retention playbook covers</h2>
<p>The playbook is our full retention system as a one-time guide: hooks that keep the promise of the title and thumbnail, pacing and pattern interrupts, open loops, re-hooks, endings that don\'t empty the room, and how to read a retention graph to find the exact second viewers leave. It assumes you can already edit in some software. It is expensive compared with a Udemy course, so it only makes sense if retention is the problem you are trying to solve.</p>

<h2>Which should you choose?</h2>
<ul>
<li><strong>You are new to editing:</strong> a Udemy course or Skillshare classes for your software first.</li>
<li><strong>You can edit, but retention is weak:</strong> the Retention playbook, or the free YouTube resources first if budget is tight.</li>
<li><strong>You want someone to check your own videos every week:</strong> <a href="/retention-doctor/">Retention Doctor</a> (£145/month) shows where viewers leave each video and the fix.</li>
<li><strong>You want it done for you:</strong> the <a href="/pro/">Pro Plan</a>.</li>
</ul>
''',
    [('Is a Udemy course enough to learn YouTube editing?', 'For software skills, often yes. For retention (keeping viewers watching), most software courses only scratch the surface, so many editors add a retention-specific resource once they can edit.'),
     ('Is the Retention playbook worth £1,250?', 'Only if you can already edit and retention is your bottleneck. If you are still learning software, a cheaper Udemy or Skillshare course is the better first purchase.'),
     ('Is Skillshare or Udemy better for video editing?', 'Udemy sells individual courses, often discounted; Skillshare is a membership with many classes included. Pick Udemy for one deep course on one tool, Skillshare if you want to sample many creative skills.')],
    'playbook', 'doctor', ours='the Retention playbook, Retention Doctor and the Pro Plan', related=others('retention-playbook-vs-udemy-skillshare-editing-courses'))
UDEMY['related_extra'] = [BEST]

ORME = cmp_page('jordan-orme-editing-formula-alternative', 'The Editing Formula alternative',
    'Jordan Orme\'s The Editing Formula Alternative: Honest Comparison',
    'Looking for an alternative to Jordan Orme\'s The Editing Formula? An honest comparison with Asendify\'s Retention playbook: what each teaches, price and who each suits.',
    'An honest alternative to <em>The Editing Formula</em>', 'An honest alternative to The Editing Formula',
    'The Editing Formula is Jordan Orme\'s broad editing course: story, project setup, the edit, colour and audio finishing, and the business of editing, with a Discord community and practice footage, listed at $997 one-time or a three-payment plan (checked ' + CHECK + '). '
    'Asendify\'s <a href="https://playbook.asendify.co/">Retention playbook</a> (£1,250 one-time) is narrower: only the retention decisions that keep YouTube viewers watching. '
    'Choose The Editing Formula for craft, career and community; choose the playbook if you already edit and your problem is viewers leaving.',
    '''
<h2>The quick comparison</h2>
<table>
<thead><tr><th></th><th>The Editing Formula (Jordan Orme)</th><th>Retention playbook (Asendify)</th></tr></thead>
<tbody>
<tr><td>Made by</td><td>Jordan Orme, a video editor whose page lists work for clients including Justin Bieber, MrBeast, Google, Nike and Facebook</td><td>Asendify, a YouTube retention-editing agency (we\'ve worked with channels like OverSimplified)</td></tr>
<tr><td>Format (per official page)</td><td>Video course: 6 modules plus bonus and new lessons, lifetime access and updates, a Discord community, raw practice footage, music and sound effects</td><td>A one-time guide (PDF) to our retention system</td></tr>
<tr><td>Topics</td><td>Story and editing mindset, project setup, pulling selects, the edit (storytelling, audio, effects), finishing (colour, audio mix, export), and the editing business (finding clients, pricing)</td><td>Hooks, pacing, pattern interrupts, open loops, re-hooks, endings, and reading the YouTube retention graph</td></tr>
<tr><td>Price</td><td>$997 one-time, or a three-payment plan, as listed on its page</td><td>£1,250 one-time (£862.07 + £387.93 service fee)</td></tr>
<tr><td>Community</td><td>Yes (Discord)</td><td>No community included</td></tr>
<tr><td>Best for</td><td>Editors building the full craft and a freelance business</td><td>Creators and editors who can edit but lose viewers</td></tr>
</tbody></table>

<h2>Why people look for an alternative</h2>
<p>Usually for one of three reasons: the price, the scope (they already know the craft and want something YouTube-retention specific), or the format (they want a guide they can apply to their own videos rather than a full course). Note that the Retention playbook (£1,250) costs more than The Editing Formula\'s listed one-time price, so price alone is not a reason to switch. If your reason is that you want to become a better all-round editor or start an editing business, The Editing Formula\'s breadth and community are the point, and an alternative may not serve you better.</p>

<h2>Where the Retention playbook is different</h2>
<p>The playbook doesn\'t teach colour grading, export settings or how to find clients. It is about one outcome: more viewers watching more of each YouTube video. It shows how to structure the opening so it keeps the title\'s promise, where retention typically dips and how to re-hook before it, how to pace explanations, and how to read your own retention graph to find the exact second people leave.</p>

<h2>Other alternatives worth knowing</h2>
<ul>
<li><strong>Free:</strong> YouTube\'s own help pages on audience retention and key moments, plus your own analytics.</li>
<li><strong>Software-first:</strong> Udemy or Skillshare courses; see <a href="/compare/retention-playbook-vs-udemy-skillshare-editing-courses/">Retention playbook vs Udemy and Skillshare</a>.</li>
<li><strong>Diagnosis instead of a course:</strong> <a href="/retention-doctor/">Retention Doctor</a> (£145/month) checks each of your videos and gives the fix.</li>
</ul>
''',
    [('Is The Editing Formula worth it?', 'It depends on your goal. Its official page shows a broad course covering the editing craft and the editing business, with a community, at $997 one-time or a payment plan. That suits editors building a career. If you only need YouTube retention, a narrower resource may fit better.'),
     ('What is the best alternative to The Editing Formula for YouTube retention?', 'If you can already edit and your problem is viewers leaving, a retention-specific resource such as Asendify\'s Retention playbook (£1,250 one-time) or a weekly diagnostic like Retention Doctor (£145/month). For general craft, software courses on Udemy or Skillshare are the cheaper alternative.'),
     ('Is Asendify affiliated with Jordan Orme?', 'No. We are not affiliated with Jordan Orme or The Editing Formula; it is described here from its official page.')],
    'playbook', 'doctor', ours='the Retention playbook and Retention Doctor', related=others('jordan-orme-editing-formula-alternative'))
ORME['related_extra'] = [BEST]

TUBEBUDDY = cmp_page('tubebuddy-retention-analyzer-alternative', 'TubeBuddy Retention Analyzer alternative',
    'TubeBuddy Retention Analyzer Alternative: An Honest Comparison',
    'An honest comparison of TubeBuddy\'s Retention Analyzer and Asendify\'s Retention Doctor (£145/month): what each shows, price, and which one you need.',
    'TubeBuddy Retention Analyzer <em>alternative</em>: an honest comparison', 'TubeBuddy Retention Analyzer alternative: an honest comparison',
    'TubeBuddy is far cheaper and does much more than retention (SEO, tags, thumbnail tests and more); its Retention Analyzer shows retention at key points (10s, 30s, 60s, end), flags drop-offs and suggests fixes. '
    'Asendify\'s <a href="/retention-doctor/">Retention Doctor</a> (£145/month) does only retention, in more depth: the exact seconds viewers leave each video, a Retention Score, the playbook fix for each drop, a weekly 3-fix plan and a new-upload alert. '
    'If you want a broad toolkit, TubeBuddy; if retention is the problem and you want each drop turned into a fix every week, Retention Doctor.',
    '''
<h2>The quick comparison</h2>
<table>
<thead><tr><th></th><th>TubeBuddy Retention Analyzer</th><th>Retention Doctor (Asendify)</th></tr></thead>
<tbody>
<tr><td>What it is</td><td>One feature inside TubeBuddy, a browser extension and toolkit used in YouTube Studio</td><td>A retention-only monthly tool that connects read-only to one channel</td></tr>
<tr><td>What it shows (per official page)</td><td>Retention at key points such as 10s, 30s, 60s and the end; where viewers leave; recommendations; filter and sort across all videos</td><td>Exact drop-off timestamps per video, Retention Score 0&ndash;100, graph shapes, rewatch spikes, 30-second intro hold, ending check, the 40% re-hook check</td></tr>
<tr><td>Turns drops into fixes</td><td>Recommendations for fixing drop-offs</td><td>The named Retention-playbook technique for each drop, a Monday 3-fix plan, before/after when a fix works</td></tr>
<tr><td>Also includes</td><td>Many non-retention tools (SEO, tags, A/B tests and more, depending on plan)</td><td>Pre-upload hook and title check, new-upload email alert, upload streak; nothing outside retention</td></tr>
<tr><td>Price</td><td>TubeBuddy paid plans start from a few dollars a month; its own page lists Retention Analyzer on paid tiers, so check which plan includes it</td><td>£145/month (£100 + 45% service fee), one channel, cancel any time; no free trial (a free one-video check is available)</td></tr>
</tbody></table>

<h2>When TubeBuddy is the better choice</h2>
<p>If you want one affordable toolkit for keyword research, tags, thumbnail tests and a retention overview, TubeBuddy is much cheaper per feature. Many creators will never need more than its retention view plus YouTube Studio\'s own retention report.</p>

<h2>When Retention Doctor is the better choice</h2>
<p>When retention is the specific problem and you want to know what to change in the next video. Retention Doctor reads each video\'s retention graph, marks the exact second viewers leave, explains the likely cause and gives the technique that fixes it, then tracks whether the fix worked on your next uploads. It is narrower and more expensive; that is the trade-off.</p>

<h2>Don\'t forget the free option</h2>
<p>YouTube Studio already shows each video\'s retention graph, key moments (intro, top moments, spikes, dips) and how it compares with your similar-length videos. Learn to read that first; any paid tool should save you time on top of it.</p>
''',
    [('What is the best alternative to TubeBuddy\'s Retention Analyzer?', 'For a deeper, retention-only view that turns each drop-off into a fix, Asendify\'s Retention Doctor (£145/month). For a free option, YouTube Studio\'s own retention report. For a broad toolkit at a lower price, TubeBuddy itself is hard to beat.'),
     ('Which TubeBuddy plan includes Retention Analyzer?', 'TubeBuddy\'s own page lists it on its paid plans, and its wording differs between sections, so check TubeBuddy\'s pricing page for the current tier before you buy.'),
     ('Can Retention Doctor change anything on my channel?', 'No. It uses read-only Google access (youtube.readonly and yt-analytics.readonly), so it can\'t upload, edit, delete or comment.')],
    'doctor', 'playbook', ours='Retention Doctor and the Retention playbook', related=others('tubebuddy-retention-analyzer-alternative'))

FIVERR = cmp_page('fiverr-finance-editor-vs-retention-agency', 'Fiverr finance editor vs retention agency',
    'Fiverr Finance Video Editor vs a Retention Editing Agency',
    'Fiverr editor or retention editing agency for a finance YouTube channel? An honest comparison of quality, risk, compliance and cost, with a test plan.',
    'Fiverr finance editor vs <em>a retention editing agency</em>', 'Fiverr finance editor vs a retention editing agency',
    'A Fiverr finance editor (often from $10&ndash;$35 for a short video) is right for testing a channel, simple faceless videos and tight budgets. '
    'A retention-focused agency is right when your channel already earns and each point of retention is worth money: you are paying for restructuring, custom graphics, turnaround and continuity. '
    'Asendify\'s <a href="/pro/">Pro Plan</a> is the agency option at £5,800/month (£4,000 + 45% fee) with no sales call. Many channels should start cheaper; the test plan below tells you when to switch.',
    '''
<h2>Side by side</h2>
<table>
<thead><tr><th></th><th>Fiverr finance editor</th><th>Retention editing agency</th></tr></thead>
<tbody>
<tr><td>Price</td><td>Starting packages often $10&ndash;$35 for a short video; more for longer videos and extras</td><td>Monthly; Asendify Pro Plan £5,800/month</td></tr>
<tr><td>Typical work</td><td>Assembles your script or footage: cuts, captions, stock clips, text</td><td>Restructures for retention: hook, pacing, re-hooks, custom charts and explainer graphics</td></tr>
<tr><td>Finance-specific care</td><td>Depends on the seller; date stamps, sources and disclosures are usually your job</td><td>Should flag risky claims, date-stamp figures, show sources and keep disclosures visible</td></tr>
<tr><td>Continuity</td><td>Seller may change or become unavailable</td><td>A dedicated editor (on the Pro Plan)</td></tr>
<tr><td>Measurement</td><td>Usually none</td><td>Should report retention (the Pro Plan includes a monthly retention report)</td></tr>
<tr><td>Best for</td><td>New channels, tests, simple formats</td><td>Established channels where watch time drives revenue</td></tr>
</tbody></table>

<h2>The real risks with cheap finance edits</h2>
<ul>
<li><strong>Templates over thinking.</strong> Some template-style "cash cow" edits reuse the same stock clips and transitions seen on many other channels, which can hurt trust and can run into YouTube\'s rules on mass-produced content.</li>
<li><strong>Charts that mislead by accident.</strong> Wrong date range, no date stamp, unlabelled axes.</li>
<li><strong>Claims nobody checked.</strong> An added caption like "guaranteed returns" can create a real problem for a finance creator.</li>
<li><strong>Licensing.</strong> Ask where stock footage and music come from.</li>
</ul>

<h2>The real risks with an agency</h2>
<ul>
<li><strong>Cost.</strong> At the top end, it must pay for itself in retention and revenue; for small channels it won\'t.</li>
<li><strong>Vague "unlimited".</strong> Ask what it means in practice. Ours: videos are made one at a time, under a fair-use limit.</li>
<li><strong>Promises.</strong> Be wary of anyone guaranteeing views or subscribers. We don\'t.</li>
</ul>

<h2>A simple test plan</h2>
<ol>
<li>Pick two comparable upcoming videos.</li>
<li>Write a one-page brief: audience, the one point of the video, required disclosures, chart sources.</li>
<li>Have the cheaper option edit one. Compare the 30-second hold and average percentage viewed with your last five similar videos in YouTube Studio.</li>
<li>If the cheap edit holds your normal retention and your channel is small, stay there and spend on scripts and thumbnails.</li>
<li>If retention is the bottleneck and your channel earns, try a retention-focused editor or agency for a month and compare the same numbers.</li>
</ol>
<p>Full price ranges by tier: <a href="/finance-video-editing/pricing/">finance video editing pricing</a>. Niche guides: <a href="/finance-video-editing/">finance video editing</a>.</p>
''',
    [('Is Fiverr good for finance YouTube editing?', 'For tests, simple faceless videos and tight budgets, it can be. Starting packages are cheap, but they usually cover short videos and assembly rather than restructuring, custom charts or claim-checking. Read reviews and run a paid test on one video.'),
     ('When should a finance channel hire an agency instead of Fiverr?', 'When the channel already earns, retention is the bottleneck, and better watch time would be worth more than the agency\'s monthly cost. Before that point, cheaper editors plus your own retention skills are usually the better spend.'),
     ('How much does Asendify charge for finance video editing?', 'The Pro Plan is £5,800 a month (£4,000 + 45% service fee) for a dedicated editor, unlimited videos made one at a time (fair use), priority turnaround and a monthly retention report. No sales call; pay on the <a href="/pro/">Pro Plan page</a>.'),
     ('Do agencies guarantee results?', 'Ours doesn\'t, and you should be careful with anyone who does. Retention can be measured and reported; views and income depend on many things outside the edit.')],
    'pro', 'playbook', ours='the Pro Plan and the Retention playbook',
    related=['finance-video-editing/', 'finance-video-editing/pricing/'] + others('fiverr-finance-editor-vs-retention-agency'),
    box={'box_title': 'The agency option: Asendify Pro Plan',
         'box_points': ['A dedicated editor for your finance channel', 'Unlimited edited videos made one at a time (fair-use limit)',
                        'Priority turnaround and a monthly retention report', 'No sales call: pay on the page'],
         'box_fine': 'Not there yet? Edit yourself with the <a href="https://playbook.asendify.co/?utm_source=asendify&amp;utm_medium=compare_alt&amp;utm_campaign=compare-fiverr-finance-editor-vs-retention-agency">Retention playbook</a> (£1,250 one-time).'})
FIVERR['related_extra'] = [('Freelance YouTube editor vs agency (all niches)', '/blog/youtube-video-editor-vs-agency/')]

INDEX = {
    'slug': 'compare/', 'nav_name': 'All comparisons', 'tag': 'Honest comparisons',
    'title': 'Honest Comparisons: Retention Editing Courses, Tools and Services',
    'description': 'Honest, side-by-side comparisons of retention editing courses, tools and editing services, including Asendify\'s own products, described from each option\'s official page.',
    'h1': 'Honest comparisons, <em>ours included</em>', 'h1_text': 'Honest comparisons, ours included',
    'crumbs': [('Comparisons', 'compare/')], 'noindex': True, 'product': 'playbook', 'product_alt': 'doctor', 'medium': 'compare_index',
    'verdict': 'Each comparison names real alternatives fairly, describes them from their own official pages, says when the other option is the better choice, and links to the matching Asendify product only where it fits.',
    'body': '''
<ul>
<li><a href="/compare/retention-playbook-vs-udemy-skillshare-editing-courses/">Retention playbook vs Udemy and Skillshare editing courses</a></li>
<li><a href="/compare/jordan-orme-editing-formula-alternative/">An honest alternative to Jordan Orme\'s The Editing Formula</a></li>
<li><a href="/compare/tubebuddy-retention-analyzer-alternative/">TubeBuddy Retention Analyzer alternative (Retention Doctor)</a></li>
<li><a href="/compare/fiverr-finance-editor-vs-retention-agency/">Fiverr finance editor vs a retention editing agency</a></li>
<li><a href="/blog/best-retention-editing-courses/">Best retention editing courses in 2026: 9 compared, from free</a></li>
</ul>
<p>Hiring rather than learning? See <a href="/finance-video-editing/">finance video editing</a> and <a href="/finance-video-editing/pricing/">what finance video editing costs</a>.</p>
{{PRODUCT_BOX}}
''',
    'faqs': [('Are Asendify\'s comparisons biased?', 'We make some of the options, so we disclose that on every page, describe every option from its own official page, and say plainly when another option is the better choice.')],
}

PAGES = [CASE, UDEMY, ORME, TUBEBUDDY, FIVERR, INDEX]
