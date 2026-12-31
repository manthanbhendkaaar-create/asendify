/* ============================================
   ASENDIFY — PREMIUM AGENCY JAVASCRIPT
   ============================================ */

'use strict';


// ---- Scroll Dark Overlay: switched off 2026-10-17 (Manthan: "stop the fading").
// The page no longer dims as you scroll; the blossom petals turn blue instead (assets/js/blossom.js).
(function () {
    const overlay = document.querySelector('.scroll-dark-overlay');
    if (overlay) overlay.style.opacity = '0';
    document.documentElement.style.setProperty('--luminate', '0');
})();

// ---- Navbar scroll effect (throttled for performance) ----
const navbar = document.getElementById('navbar');
const hamburger = document.getElementById('hamburger');
const navLinks = document.getElementById('navLinks');
let lastScrollTime = 0;
const scrollThrottle = 100;

window.addEventListener('scroll', () => {
    const now = Date.now();
    if (now - lastScrollTime > scrollThrottle) {
        if (window.scrollY > 40) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
        lastScrollTime = now;
    }
}, { passive: true });

// ---- Mobile menu ----
let mobileMenuScrollY = 0;

function lockBodyScroll() {
    mobileMenuScrollY = window.scrollY;
    document.body.style.position = 'fixed';
    document.body.style.top = `-${mobileMenuScrollY}px`;
    document.body.style.left = '0';
    document.body.style.right = '0';
    document.body.style.width = '100%';
}

function unlockBodyScroll() {
    document.body.style.position = '';
    document.body.style.top = '';
    document.body.style.left = '';
    document.body.style.right = '';
    document.body.style.width = '';
    window.scrollTo(0, mobileMenuScrollY);
}

hamburger.addEventListener('click', () => {
    hamburger.classList.toggle('open');
    navLinks.classList.toggle('open');
    if (navLinks.classList.contains('open')) {
        lockBodyScroll();
    } else {
        unlockBodyScroll();
    }
});

navLinks.querySelectorAll('.nav-link:not(.nav-dropdown-toggle)').forEach(link => {
    link.addEventListener('click', () => {
        hamburger.classList.remove('open');
        navLinks.classList.remove('open');
        unlockBodyScroll();
    });
});

navLinks.querySelectorAll('.nav-dropdown-link').forEach(link => {
    link.addEventListener('click', () => {
        hamburger.classList.remove('open');
        navLinks.classList.remove('open');
        unlockBodyScroll();
    });
});

// Close menu on outside click
document.addEventListener('click', (e) => {
    if (navLinks.classList.contains('open') &&
        !navLinks.contains(e.target) &&
        !hamburger.contains(e.target)) {
        hamburger.classList.remove('open');
        navLinks.classList.remove('open');
        unlockBodyScroll();
    }
});

// ---- Services nav dropdown (works on every page) ----
(function () {
    const dropdowns = document.querySelectorAll('.nav-item-dropdown');
    dropdowns.forEach(function (dropdown) {
        const toggle = dropdown.querySelector('.nav-dropdown-toggle');
        if (!toggle) return;
        toggle.addEventListener('click', function (e) {
            e.preventDefault();
            e.stopPropagation();
            const isOpen = dropdown.classList.contains('open');
            dropdowns.forEach(function (d) { d.classList.remove('open'); });
            if (!isOpen) dropdown.classList.add('open');
        });
    });
    document.addEventListener('click', function () {
        dropdowns.forEach(function (d) { d.classList.remove('open'); });
    });
})();

// ---- Smooth scroll for anchor links ----
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', (e) => {
        const target = document.querySelector(anchor.getAttribute('href'));
        if (target) {
            e.preventDefault();
            const navH = parseInt(getComputedStyle(document.documentElement)
                .getPropertyValue('--nav-h')) || 80;
            const top = target.getBoundingClientRect().top + window.scrollY - navH;
            window.scrollTo({ top, behavior: 'smooth' });
        }
    });
});

// ---- Scroll Reveal ----
const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            revealObserver.unobserve(entry.target);
        }
    });
}, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));

// ---- Animated Counters ----
const counters = document.querySelectorAll('.stat-num');
let countersStarted = false;

const easeOutQuad = t => t * (2 - t);

function animateCounter(el, target, duration = 1800) {
    const start = performance.now();
    const update = (now) => {
        const elapsed = now - start;
        const progress = Math.min(elapsed / duration, 1);
        const eased = easeOutQuad(progress);
        const value = Math.round(eased * target);
        el.textContent = value.toLocaleString();
        if (progress < 1) requestAnimationFrame(update);
    };
    requestAnimationFrame(update);
}

const statsObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting && !countersStarted) {
            countersStarted = true;
            counters.forEach(counter => {
                const target = parseInt(counter.getAttribute('data-target'), 10);
                animateCounter(counter, target);
            });
        }
    });
}, { threshold: 0.3 });

const statsSection = document.querySelector('.stats-grid');
if (statsSection) statsObserver.observe(statsSection);

// ---- Testimonials Slider ----
const track = document.getElementById('testimonialTrack');
const cards = track ? track.querySelectorAll('.testimonial-card') : [];
const dotsContainer = document.getElementById('sliderDots');
const prevBtn = document.getElementById('prevBtn');
const nextBtn = document.getElementById('nextBtn');

let currentSlide = 0;
let autoSlideTimer = null;

function buildDots() {
    if (!dotsContainer || !cards.length) return;
    dotsContainer.innerHTML = '';
    cards.forEach((_, i) => {
        const dot = document.createElement('button');
        dot.className = 'slider-dot' + (i === 0 ? ' active' : '');
        dot.setAttribute('aria-label', `Go to slide ${i + 1}`);
        dot.addEventListener('click', () => goToSlide(i));
        dotsContainer.appendChild(dot);
    });
}

function goToSlide(index) {
    if (!track) return;
    currentSlide = (index + cards.length) % cards.length;
    track.style.transform = `translateX(-${currentSlide * 100}%)`;
    document.querySelectorAll('.slider-dot').forEach((dot, i) => {
        dot.classList.toggle('active', i === currentSlide);
    });
    resetAutoSlide();
}

function resetAutoSlide() {
    clearInterval(autoSlideTimer);
    autoSlideTimer = setInterval(() => goToSlide(currentSlide + 1), 5000);
}

if (prevBtn) prevBtn.addEventListener('click', () => goToSlide(currentSlide - 1));
if (nextBtn) nextBtn.addEventListener('click', () => goToSlide(currentSlide + 1));

// Touch/swipe support
if (track) {
    let startX = 0;
    let isDragging = false;

    track.addEventListener('touchstart', (e) => {
        startX = e.touches[0].clientX;
        isDragging = true;
    }, { passive: true });

    track.addEventListener('touchend', (e) => {
        if (!isDragging) return;
        const diff = startX - e.changedTouches[0].clientX;
        if (Math.abs(diff) > 50) {
            goToSlide(diff > 0 ? currentSlide + 1 : currentSlide - 1);
        }
        isDragging = false;
    }, { passive: true });
}

buildDots();
resetAutoSlide();

// ---- Form submission ----
const contactForm = document.getElementById('contactForm');
if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const btn = contactForm.querySelector('button[type="submit"]');
        const originalText = btn.textContent;
        btn.textContent = 'Sending...';
        btn.style.opacity = '0.7';
        btn.disabled = true;

        setTimeout(() => {
            btn.textContent = '✓ Message Sent!';
            btn.style.background = '#1a6e1a';
            btn.style.color = '#fff';
            setTimeout(() => {
                btn.textContent = originalText;
                btn.style.background = '';
                btn.style.color = '';
                btn.style.opacity = '';
                btn.disabled = false;
                contactForm.reset();
            }, 3000);
        }, 1200);
    });
}

// ---- Active nav link on scroll (throttled for performance) ----
const sections = document.querySelectorAll('section[id]');
const navLinkEls = document.querySelectorAll('.nav-link');
let lastUpdateTime = 0;
const updateThrottle = 150;

function updateActiveLink() {
    const now = Date.now();
    if (now - lastUpdateTime < updateThrottle) return;
    lastUpdateTime = now;

    const scrollY = window.scrollY;
    const navH = parseInt(getComputedStyle(document.documentElement)
        .getPropertyValue('--nav-h')) || 80;

    let current = '';
    sections.forEach(section => {
        const sectionTop = section.offsetTop - navH - 60;
        if (scrollY >= sectionTop) current = section.getAttribute('id');
    });

    navLinkEls.forEach(link => {
        link.classList.remove('active-link');
        if (link.getAttribute('href') === `#${current}`) {
            link.classList.add('active-link');
        }
    });
}

window.addEventListener('scroll', updateActiveLink, { passive: true });

// ---- Parallax glow on mouse move (Desktop only) ----
const glow1 = document.querySelector('.glow-1');
const glow2 = document.querySelector('.glow-2');
const isDesktop = window.innerWidth > 768;

if (glow1 && glow2 && isDesktop) {
    let ticking = false;
    document.addEventListener('mousemove', (e) => {
        if (!ticking) {
            requestAnimationFrame(() => {
                const x = (e.clientX / window.innerWidth - 0.5) * 40;
                const y = (e.clientY / window.innerHeight - 0.5) * 40;
                glow1.style.transform = `translate(${x * 0.4}px, ${y * 0.4}px)`;
                glow2.style.transform = `translate(${-x * 0.3}px, ${-y * 0.3}px)`;
                ticking = false;
            });
            ticking = true;
        }
    });
}

// ---- Hero heading stagger on load ----
window.addEventListener('load', () => {
    document.querySelectorAll('.reveal').forEach((el, i) => {
        const delay = parseFloat(
            getComputedStyle(el).transitionDelay || '0'
        );
        if (el.closest('.hero')) {
            setTimeout(() => {
                if (!el.classList.contains('visible')) {
                    el.classList.add('visible');
                }
            }, (delay + 0.2) * 1000);
        }
    });
});

// ---- Smooth Channels Carousel (Seamless Infinite Loop) ----
const channelsTrack = document.getElementById('channelsTrack');
if (channelsTrack) {
    const cards = channelsTrack.querySelectorAll('.channel-card');
    const cardArray = Array.from(cards);
    
    if (cardArray.length > 0) {
        // Clone all cards twice for seamless looping
        cardArray.forEach(card => {
            const clone = card.cloneNode(true);
            channelsTrack.appendChild(clone);
        });
        cardArray.forEach(card => {
            const clone = card.cloneNode(true);
            channelsTrack.appendChild(clone);
        });
    }
    
    let scrollPos = 0;
    let animationId = null;
    let isRunning = true;
    const scrollSpeed = 0.5; // pixels per frame
    
    function animate() {
        if (isRunning) {
            scrollPos += scrollSpeed;
            
            // Calculate the width of one set of original cards
            const trackWidth = channelsTrack.scrollWidth;
            const originalWidth = trackWidth / 3; // Since we cloned twice
            
            // Reset position when we've scrolled one full set
            if (scrollPos >= originalWidth) {
                scrollPos = 0;
            }
            
            channelsTrack.style.transform = `translateX(-${scrollPos}px)`;
        }
        animationId = requestAnimationFrame(animate);
    }
    
    // Pause on hover
    channelsTrack.addEventListener('mouseenter', () => {
        isRunning = false;
    });
    
    channelsTrack.addEventListener('mouseleave', () => {
        isRunning = true;
    });
    
    // Start animation
    animate();
}


// ---- Conversion tracking: booking / playbook clicks (Microsoft Clarity custom events) ----
document.addEventListener('click', function (e) {
    const a = e.target.closest && e.target.closest('a[href]');
    if (!a || typeof window.clarity !== 'function') return;
    const h = a.getAttribute('href') || '';
    if (/(^|\/)book\/?(#|\?|$)/.test(h)) window.clarity('event', 'book_click');
    else if (/(^|\/)playbook\/?(#|\?|$)/.test(h)) window.clarity('event', 'playbook_click');
    else if (/(^|\/)contact\/?(#|\?|$)/.test(h)) window.clarity('event', 'contact_click');
}, true);

// ---- Payment safety notice (site-wide; added 2026-10-02) ----
// Shown in every page footer and under each pricing grid, so clients know the only official ways to pay.
(function () {
    var MSG = '<strong>Payment safety:</strong> Asendify only takes payment through the PayPal checkout on our official websites or an invoice emailed from an <strong>@asendify.co</strong> address. Our only official WhatsApp is <a href="https://wa.me/919096082894" style="color:inherit;text-decoration:underline">+91 90960 82894</a>. We don’t take bank transfers, and no one from our team will ever ask you to pay a personal account, UPI ID, crypto wallet or gift card. If anyone does, don’t pay. Email <a href="mailto:ceo@asendify.co" style="color:inherit;text-decoration:underline">ceo@asendify.co</a>.';
    function box(extra) {
        var d = document.createElement('div');
        d.className = 'pay-safety';
        d.setAttribute('role', 'note');
        d.style.cssText = 'margin:22px auto 0;max-width:820px;padding:12px 16px;border:1px solid rgba(255,180,107,.35);background:rgba(255,180,107,.07);border-radius:12px;font-size:13.5px;line-height:1.55;text-align:left;' + (extra || '');
        d.innerHTML = '🔒 ' + MSG;
        return d;
    }
    function run() {
        var fb = document.querySelector('.footer-bottom');
        if (fb && !document.getElementById('pay-safety-footer')) {
            var f = box('margin:0 0 18px;max-width:none;');
            f.id = 'pay-safety-footer';
            fb.parentNode.insertBefore(f, fb);
        }
        var card = document.querySelector('.tier-card, .pricing-card');
        if (card && card.parentNode && !document.getElementById('pay-safety-pricing')) {
            var p = box();
            p.id = 'pay-safety-pricing';
            card.parentNode.parentNode.insertBefore(p, card.parentNode.nextSibling);
        }
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();

// ---- Double Money-Back Guarantee notice (site-wide; added 2026-10-02) ----
// Clients receive a signed guarantee contract; playbooks are covered too. Shown above the footer's payment-safety box on every page,
// and under each pricing grid that doesn't already mention it. Terms: /policies (Refund Policy).
(function () {
    var MSG = '<strong>🛡 Double Money-Back Guarantee:</strong> clients receive a signed Double Money-Back Guarantee contract, and our playbooks are covered too. If you don’t see results in your first month, you get double what you paid back.';
    function box(extra) {
        var d = document.createElement('div');
        d.className = 'dmbg-note';
        d.setAttribute('role', 'note');
        d.style.cssText = 'margin:22px auto 0;max-width:820px;padding:12px 16px;border:1px solid rgba(46,204,113,.35);background:rgba(46,204,113,.07);border-radius:12px;font-size:13.5px;line-height:1.55;text-align:left;' + (extra || '');
        d.innerHTML = MSG;
        return d;
    }
    function run() {
        return; // 2026-11-11 (Manthan): no money-back guarantee anywhere; notice disabled.
        var fb = document.getElementById('pay-safety-footer') || document.querySelector('.footer-bottom');
        if (fb && !document.getElementById('dmbg-footer')) {
            var f = box('margin:0 0 12px;max-width:none;');
            f.id = 'dmbg-footer';
            fb.parentNode.insertBefore(f, fb);
        }
        var card = document.querySelector('.tier-card, .pricing-card');
        if (card && card.parentNode && !document.getElementById('dmbg-pricing') && !/money-back/i.test(card.parentNode.parentNode.textContent || '')) {
            var p = box();
            p.id = 'dmbg-pricing';
            card.parentNode.parentNode.insertBefore(p, card.parentNode.nextSibling);
        }
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();


// ---- Traffic source hand-off (2026-10-11) ----
// Remembers where a visitor first came from (AI search like ChatGPT/Perplexity, utm tags or another site)
// for 30 days, and adds it to links into our shops/booking subdomains, so a sale is credited to the real
// source instead of "asendify.co". AI visits are tagged utm_source=ai, utm_medium=<assistant>.
(function () {
    const AI = [
        [/(^|\.)chatgpt\.com$|(^|\.)chat\.openai\.com$|(^|\.)openai\.com$/, 'chatgpt'],
        [/(^|\.)perplexity\.ai$/, 'perplexity'],
        [/(^|\.)gemini\.google\.com$|(^|\.)bard\.google\.com$/, 'gemini'],
        [/(^|\.)copilot\.microsoft\.com$/, 'copilot'],
        [/(^|\.)claude\.ai$/, 'claude'],
        [/(^|\.)you\.com$|(^|\.)phind\.com$|(^|\.)meta\.ai$|(^|\.)grok\.com$|(^|\.)deepseek\.com$/, 'other-ai']
    ];
    const clean = v => String(v || '').toLowerCase().replace(/[^a-z0-9._-]/g, '').slice(0, 60);
    const aiName = host => { host = clean(host).replace(/^www\./, ''); for (const [re, n] of AI) if (re.test(host)) return n; return ''; };
    const KEY = 'asd_src', TTL = 30 * 864e5;
    let src = null;
    try {
        const qs = new URLSearchParams(location.search);
        const us = qs.get('utm_source');
        let fresh = null;
        if (us) {
            const ai = aiName(us);
            fresh = ai ? { s: 'ai', m: ai, c: clean(qs.get('utm_campaign')) || 'via-asendify' }
                       : { s: clean(us), m: clean(qs.get('utm_medium')), c: clean(qs.get('utm_campaign')) };
        } else if (document.referrer) {
            const h = new URL(document.referrer).hostname.replace(/^www\./, '');
            if (h && !/(^|\.)asendify\.co$/.test(h)) {
                const ai = aiName(h);
                fresh = ai ? { s: 'ai', m: ai, c: 'via-asendify' } : { s: 'ref', m: clean(h), c: 'via-asendify' };
            }
        }
        if (fresh) localStorage.setItem(KEY, JSON.stringify({ ...fresh, t: Date.now() }));
        const saved = JSON.parse(localStorage.getItem(KEY) || 'null');
        if (saved && Date.now() - saved.t < TTL) src = saved;
    } catch (e) {}
    if (!src) return;
    document.addEventListener('click', function (ev) {
        const a = ev.target && ev.target.closest && ev.target.closest('a[href]');
        if (!a) return;
        try {
            const u = new URL(a.href, location.href);
            if (!/(^|\.)asendify\.co$/.test(u.hostname) || u.hostname === location.hostname || /^(www\.)?asendify\.co$/.test(u.hostname)) return;
            if (u.searchParams.has('utm_source')) return;
            u.searchParams.set('utm_source', src.s);
            if (src.m) u.searchParams.set('utm_medium', src.m);
            if (src.c) u.searchParams.set('utm_campaign', src.c);
            a.href = u.toString();
        } catch (e) {}
    }, true);
})();

// 2026-10-15: count real visits to asendify.co by source for the Asendify Channels dashboard (Manthan's OK).
// One visit per browser session for the whole site, recorded with the page it landed on: product 'books' when it
// landed on the library page (/books/), 'hub' for any other page. Same rules as the book shops: sent only after a
// scroll/tap/mouse/key or 12 s on screen; bots skipped. AI assistants show up via their utm tag or referrer.
(function () {
    try {
        if (sessionStorage.getItem('asd_sv') === '1') return;
        // Our own browsers are not counted: ?internal=1 on any asendify.co page marks this browser for every *.asendify.co site.
        var q0 = new URLSearchParams(location.search);
        if (q0.get('internal') === '1') document.cookie = 'asd_internal=1; domain=.asendify.co; path=/; max-age=63072000; SameSite=Lax; Secure';
        if (q0.get('internal') === '0') document.cookie = 'asd_internal=; domain=.asendify.co; path=/; max-age=0; SameSite=Lax; Secure';
        if (/(^|;\s*)asd_internal=1/.test(document.cookie)) return;
        if (navigator.webdriver || /bot\b|bot\/|crawl|spider|slurp|preview|headless|lighthouse|scanner|facebookexternalhit/i.test(navigator.userAgent)) return;
        var clean = function (v) { return String(v || '').toLowerCase().replace(/[^a-z0-9._-]/g, '').slice(0, 60); };
        var qs = new URLSearchParams(location.search), src = '';
        if (qs.get('utm_source')) src = [clean(qs.get('utm_source')), clean(qs.get('utm_medium')), clean(qs.get('utm_campaign'))].join('/');
        if (!src && document.referrer) {
            var h = new URL(document.referrer).hostname.replace(/^www\./, '');
            if (h && !/(^|\.)asendify\.co$/.test(h)) src = 'ref/' + clean(h);
        }
        if (!src) {
            var sv = JSON.parse(localStorage.getItem('asd_src') || 'null');
            if (sv && Date.now() - sv.t < 30 * 864e5) src = [sv.s, sv.m, sv.c].map(clean).join('/');
        }
        src = src || 'direct';
        var path = location.pathname.replace(/[^a-zA-Z0-9._\/-]/g, '').slice(0, 120) || '/';
        // 2026-10-20: visits that land on the Accelerator page get their own product key ('accelerator') so the page shows
        // on the Channels dashboard; same landing-page rule as 'books', so a session is still counted once.
        var product = /^\/books(\/|$)/.test(path) ? 'books' : /^\/accelerator(\/|$)/.test(path) ? 'accelerator' : /^\/retention-doctor(\/|$)/.test(path) ? 'doctor' : 'hub'; // 2026-11-16: Retention Doctor landing (www.asendify.co/retention-doctor/) counts as product 'doctor'
        var acts = ['scroll', 'pointerdown', 'touchstart', 'keydown', 'mousemove', 'wheel'], sent = false, shown = 0, tick;
        var vid = Math.random().toString(36).slice(2, 10) + Date.now().toString(36); // 2026-11-25: per-visit id for follow-ups
        var send = function (how) {
            if (sent) return; sent = true; clearInterval(tick);
            acts.forEach(function (e) { removeEventListener(e, onAct, true); });
            try { sessionStorage.setItem('asd_sv', '1'); } catch (e) {}
            fetch('https://playbook.asendify.co/api/ref', { method: 'POST', mode: 'no-cors', keepalive: true, headers: { 'Content-Type': 'text/plain' },
                body: JSON.stringify({ visit: src, page: path, engaged: how, product: product, vid: vid }) }).catch(function () {});
        };
        var onAct = function () { send('interact'); };
        acts.forEach(function (e) { addEventListener(e, onAct, { capture: true, passive: true }); });
        tick = setInterval(function () { if (document.visibilityState === 'visible' && (shown += 1000) >= 12000) send('time'); }, 1000);
        // 2026-11-25 (Manthan "ok www tracker"): once the visit is counted, keep updating the SAME row (vid): how far down the
        // page they scrolled, seconds on screen, and clicks on the playbook boxes (free Hook Checker / worked example / buy).
        var up = function (o) { if (!sent) return; try { o.vupd = vid; fetch('https://playbook.asendify.co/api/ref', { method: 'POST', mode: 'no-cors', keepalive: true, headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify(o) }).catch(function () {}); } catch (e) {} };
        var depth = 0, secs = 0, last = '';
        var onScroll = function () { var d = document.documentElement; var p = Math.min(100, Math.round(((window.scrollY || d.scrollTop) + window.innerHeight) / Math.max(1, d.scrollHeight) * 100)); if (p > depth) depth = p; };
        addEventListener('scroll', onScroll, { passive: true });
        var flush = function () { onScroll(); var k = depth + '/' + secs; if (secs > 0 && k !== last) { last = k; up({ depth: depth, secs: secs }); } };
        setInterval(function () { if (document.visibilityState !== 'visible') return; secs += 1; if (secs % 15 === 0) flush(); }, 1000);
        addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') flush(); });
        addEventListener('pagehide', flush);
        document.addEventListener('click', function (e) { try { var a = e.target && e.target.closest ? e.target.closest('a[href*="playbook.asendify.co"]') : null; if (a) { flush(); up({ pay: /hook-checker/.test(a.href) ? 'tool' : 'playbook' }); } } catch (x) {} }, true);
        // 2026-12-02 (Manthan "yes 6"): every click on a product/tool link we placed (top bar, floating button, slide-in,
        // in-text link, article boxes, tool results) is logged with WHICH element sent it (cta = utm_medium-utm_content)
        // and which product, so the dashboard can compare the box vs the button vs the slide-in.
        document.addEventListener('click', function (e) { try {
          var a = e.target && e.target.closest ? e.target.closest('a[href]') : null; if (!a) return;
          var u = new URL(a.href, location.href); if (!/(^|\.)asendify\.co$/.test(u.hostname)) return;
          // 2026-12-12 (Manthan "fix the box tracking"): the AI-page product boxes use utm_source=ai-page / ai (not asendify),
          // so their clicks were never saved; any of our own utm sources (asendify*, ai, ai-page) now counts.
          // 2026-12-14 (Manthan "playbook box on the top articles"): the new article boxes use utm_source=article&utm_medium=box
          // &utm_content=top|mid, saved as cta 'box-top' / 'box-mid' with page = the article path.
          var med = u.searchParams.get('utm_medium'); if (!med || !/^(asendify|ai|article)([._-]|$)/.test(u.searchParams.get('utm_source') || '')) return;
          var sub = u.hostname.split('.')[0], pth = u.pathname;
          var prod = sub !== 'www' ? (/hook-checker/.test(pth) ? 'hook-checker' : sub) : (/^\/pro(\/|$)/.test(pth) ? 'pro' : /^\/retention-doctor(\/|$)/.test(pth) ? 'doctor' : /^\/youtube-starter/.test(pth) ? 'starter' : /^\/roast/.test(pth) ? 'roast' : /^\/books/.test(pth) ? 'books' : /^\/tools/.test(pth) ? 'tools' : '');
          // 2026-12-12 (RULE 189 SEO for sales): clicks to the Pro Plan (/pro/) and Retention Doctor (/retention-doctor/) from www pages count too.
          if (!prod) return;
          var cta = (med + (u.searchParams.get('utm_content') ? '-' + u.searchParams.get('utm_content') : '')).toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 30);
          var o = { cta: cta, prod: prod, page: path };
          if (sub !== 'playbook' && !/^(roast|books|tools|hook-checker)$/.test(prod)) o.pay = 'product';
          flush(); up(o);
        } catch (x) {} }, true);
    } catch (e) {}
})();

/* 2026-10-15 (Manthan: "books page visible everywhere, keep the bar as people scroll"):
   a bar fixed at the top of every page linking to the Asendify Books library.
   2026-10-25 (Manthan: "make this short banner in shining red colour everywhere"): red gradient + moving shine
   (none with reduced motion); BOOKS_COUNT is the number of books on www.asendify.co/books/ (update it with a new book). Fixed/sticky headers are
   moved down by the bar's height and the page gets matching top padding, so nothing is covered. */
(function () {
  try {
    if (window.__asdBooksBar) return; window.__asdBooksBar = 1;
    if (/^\/youtube-starter(\/|$)/.test(location.pathname)) return;
    var s = null;
    var src = (s && s.getAttribute('data-src')) || 'asendify';
    var BOOKS_COUNT = 25;
    // 2026-12-01 (Manthan: "put the 100 pound book everywhere where people land so they can reach it"): the bar sells the GBP 100
    // YouTube Starter Playbook; the Books library stays in the site nav.
    var text = (s && s.getAttribute('data-text')) || 'New: Your first 1,000 YouTube subscribers, step by step · the £100 YouTube Starter Playbook →';
    var href = '/youtube-starter/?utm_source=asendify&utm_medium=topbar&utm_campaign=starter';
    var shortText = 'New: first 1,000 YouTube subs · £100 \u2192';
    // 2026-12-31 (Manthan: homepage keeps only the Retention Editing Playbook): the homepage bar sells that book; other pages keep the Starter bar.
    if (/^\/(index\.html)?$/.test(location.pathname)) {
      text = 'The Retention Editing Playbook: see why viewers leave, and fix it \u2192'; shortText = 'The Retention Editing Playbook \u2192';
      href = 'https://playbook.asendify.co/?utm_source=asendify&utm_medium=topbar&utm_campaign=home';
    }
    function build() {
      if (document.getElementById('asd-booksbar')) return;
      var bar = document.createElement('a');
      bar.id = 'asd-booksbar'; bar.href = href; bar.textContent = innerWidth < 520 ? shortText : text;
      bar.setAttribute('style', 'position:fixed;top:0;left:0;right:0;z-index:2147483000;display:block;text-align:center;padding:8px 12px;' +
        'font:700 13px/1.35 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;letter-spacing:.1px;' +
        'text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis');
      if (!document.getElementById('asd-booksbar-css')) {
        var css = document.createElement('style'); css.id = 'asd-booksbar-css';
        css.textContent = '#asd-booksbar{background:#c40c0c!important;background:linear-gradient(90deg,#b30000 0%,#e01b1b 50%,#b30000 100%)!important;' +
          'color:#fff!important;text-shadow:0 1px 1px rgba(0,0,0,.35);box-shadow:0 1px 0 rgba(0,0,0,.3),0 6px 16px -8px rgba(179,0,0,.85),inset 0 1px 0 rgba(255,255,255,.22)}' +
          '#asd-booksbar::after{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;pointer-events:none;' +
          'background:linear-gradient(110deg,transparent,rgba(255,255,255,.42),transparent);transform:skewX(-20deg);animation:asdbbshine 3.8s ease-in-out infinite}' +
          '@keyframes asdbbshine{0%,62%{left:-60%}100%{left:130%}}' +
          '#asd-booksbar:hover{filter:brightness(1.08)}#asd-booksbar:focus-visible{outline:2px solid #fff;outline-offset:-4px}' +
          '@media (prefers-reduced-motion:reduce){#asd-booksbar::after{animation:none;display:none}}';
        (document.head || document.documentElement).appendChild(css);
      }
      document.body.insertBefore(bar, document.body.firstChild);
      var basePad = parseFloat(getComputedStyle(document.body).paddingTop) || 0, moved = [];
      function topEls() {
        var out = [];
        document.querySelectorAll('header, nav, #navbar, [class*="navbar"], [class*="header"], [class*="topbar"]').forEach(function (el) {
          if (el === bar || el.closest('#asd-booksbar') || moved.indexOf(el) >= 0) return;
          var cs = getComputedStyle(el);
          if ((cs.position === 'fixed' || cs.position === 'sticky') && Math.abs(parseFloat(cs.top) || 0) < 2) out.push(el);
        });
        return out;
      }
      function apply() {
        var h = bar.offsetHeight;
        document.body.style.paddingTop = (basePad + h) + 'px';
        moved = moved.concat(topEls());
        moved.forEach(function (el) { el.style.setProperty('top', h + 'px', 'important'); });
      }
      apply(); setTimeout(apply, 600); setTimeout(apply, 2000);
      addEventListener('resize', apply);
      addEventListener('scroll', function () { if (topEls().length) apply(); }, { passive: true });
    }
    if (document.body) build(); else document.addEventListener('DOMContentLoaded', build);
  } catch (e) {}
})();

/* 2026-12-02 (Manthan: "a button visible on every page we publish which leads the person to the product"):
   a floating button at the bottom of every www page, linking to the playbook that matches the page's topic
   (beginner YouTube -> GBP 100 Starter; editing/retention/video ads -> Retention Playbook; trading, caffeine, glow-up,
   stress/sleep, Claude Cowork, building with AI, automation, real estate -> that book; anything else -> the Books library).
   Replaces the old mobile-only "free hook check" bar so there is only one bottom bar. Closable for the visit. */
(function () {
  try {
    if (window.__asdFloatBtn) return; window.__asdFloatBtn = 1;
    var path = location.pathname.toLowerCase();
    if (/^\/(youtube-starter|pay|checkout|thank|pro(\/|$))/.test(path)) return; // /pro: nothing may pull a reader away from the Pay button
    var t = path.replace(/[-_\/]+/g, ' ') + ' ' + ((document.querySelector('h1') || {}).textContent || '').toLowerCase();
    var P = [
      [/^(?=.*\b(edit|edits|editing|editors?)\b)(?=.*\b(hire|hiring|outsourc\w*|agency|agencies|done for you|full service|editing service|editing services|subscription)\b)(?!.*\b(playbooks?|books?|courses?|software|apps?|templates?|capcut|premiere|davinci)\b)/, '/pro/', 'Want it done for you? We edit your videos for retention', 'Pro Plan'],
      [/\b(caffeine|coffee|energy drinks?)\b/, 'https://caffeine.asendify.co/', 'Use caffeine on purpose: the Caffeine Playbook', 'Caffeine Playbook'],
      [/\b(retention|edit|editing|editor|hooks?|cuts?|pacing|b roll|watch time|drop ?off|keep(ing)? viewers|percentage viewed|viewers? (leave|leaving)|hold(ing)? attention|view duration|thruplay|hold rate|ads?|ugc|explainer|webinar|swipe|skipping)\b/, 'https://playbook.asendify.co/', 'Keep viewers watching: the Retention Playbook', 'Retention Playbook'],
      [/\b(trad(e|es|ing|er|ers)|forex|binary options?|signal groups?|stocks|stock market|shares|crypto|candlestick|technical analysis|finfluencers?)\b/, 'https://trading.asendify.co/', 'Read charts like a pro: the Trading Playbook', 'Trading Playbook'],
      [/\b(anime|manga)\b/, 'https://glowup.asendify.co/', 'Look your best: the Glow Up Playbook for men', 'Glow Up Playbook'],
      [/\b(youtube|channel|subscribers?|shorts|creators?|vlogs?|thumbnails?)\b/, '/youtube-starter/', 'Your first 1,000 YouTube subscribers: the £100 Starter Playbook', '£100 YouTube Starter Playbook'],
      [/\b(glow ?up|skincare|posture|grooming|anime|manga|self confidence|confidence|self improvement|workout|discipline)\b/, 'https://glowup.asendify.co/', 'Look your best: the Glow Up Playbook for men', 'Glow Up Playbook'],
      [/\b(stress|sleep|anxiety|burnout|resilience|focus)\b/, 'https://steadymind.asendify.co/', 'Stress, sleep and focus: the Steady Mind Playbook', 'Steady Mind Playbook'],
      [/\b(claude|cowork)\b/, 'https://cowork.asendify.co/', 'Run a business with Claude Cowork: the course', 'Cowork course'],
      [/\b(ai agents?|vibe cod\w*|no code|build\w* (an )?(app|software))\b/, 'https://buildai.asendify.co/', 'Build software with AI: the step-by-step method', 'Build With AI Playbook'],
      [/\b(automat\w*)\b/, 'https://automate.asendify.co/', 'Turn any process into an automation plan', 'Automation Blueprint'],
      [/\b(real estate|property|properties|mortgage|landlords?|renting|rent out|house buying|buy a house)\b/, 'https://realestate.asendify.co/', 'Buy, sell, rent out and invest on numbers: Real Estate Secrets', 'Real Estate Playbook'],
      [/\b(videos?|reels?|tiktok|instagram|linkedin|facebook|podcasts?|x twitter)\b/, 'https://playbook.asendify.co/', 'Keep viewers watching: the Retention Playbook', 'Retention Playbook']
    ];
    var hit = null;
    for (var i = 0; i < P.length; i++) { if (P[i][0].test(t)) { hit = P[i]; break; } }
    if (/^\/(index\.html)?$/.test(path)) hit = [null, 'https://playbook.asendify.co/', 'Keep viewers watching: the Retention Playbook', 'Retention Playbook']; // 2026-12-31 homepage = Retention only
    if (!hit) hit = [null, '/books/', 'See every Asendify playbook, each with what is inside', 'All playbooks'];
    var href = hit[1] + (hit[1].indexOf('?') < 0 ? '?' : '&') + 'utm_source=asendify&utm_medium=float&utm_campaign=' + encodeURIComponent((path.replace(/^\/|\/$/g, '').split('/').pop() || 'home').slice(0, 60));
    // 2026-12-02 (Manthan "yes 3"): a slide-in card with the matching product, shown once per visit when the reader has
    // scrolled past ~60% of the page (or, on desktop, moves to leave the tab after 8 s). Honest copy, no timers or fake urgency.
    var DESC = {
      '£100 YouTube Starter Playbook': 'The step-by-step plan from zero to your first 1,000 subscribers: niche, ideas, titles and thumbnails, hooks, Shorts and a 30-day plan. £100, instant PDF.',
      'Retention Playbook': 'The editing moves that keep viewers watching, written down step by step, with a workbook, cheat sheet and retention tracker.',
      'Glow Up Playbook': 'A clear plan for looking your best as a man: routines, a 90-day plan and a tracker.',
      'Trading Playbook': 'Chart reading, technical analysis and trading strategies, explained step by step.',
      'Caffeine Playbook': 'How to use caffeine on purpose for focus and energy, step by step.',
      'Steady Mind Playbook': 'A practical playbook for stress, sleep, focus and resilience.',
      'Cowork course': 'How to run a business with Claude Cowork, step by step.',
      'Build With AI Playbook': 'A step-by-step method for non-engineers to build software with AI.',
      'Automation Blueprint': 'Turn any business process into a buildable automation plan.',
      'Real Estate Playbook': 'Buy, sell, rent out and invest in property on the numbers.',
      'Pro Plan': 'Our team edits your videos for retention: a dedicated editor, unlimited videos made one at a time, and a monthly retention report.',
      'All playbooks': 'Practical playbooks on YouTube growth, trading, real estate, health and more, each with a page that lists exactly what is inside.'
    };
    // 2026-12-22 (Manthan "do this"): on phones the button says what the reader gets, not just the product name
    var SHORT = {"Caffeine Playbook": "Use caffeine for better focus", "Retention Playbook": "See where viewers leave, and fix it", "Trading Playbook": "Learn to read charts", "Glow Up Playbook": "Get the glow-up plan for men", "£100 YouTube Starter Playbook": "Get your first 1,000 subscribers", "Steady Mind Playbook": "Sleep, stress and focus plan", "Cowork course": "Run a business with Claude", "Build With AI Playbook": "Build software with AI", "Automation Blueprint": "Plan your automation", "Real Estate Playbook": "Buy and rent on the numbers", "Pro Plan": "We edit your videos for you", "All playbooks": "See every playbook"};
    function slideIn() {
      try { if (sessionStorage.getItem('asd-si')) return; sessionStorage.setItem('asd-si', '1'); } catch (e) {}
      if (document.getElementById('asd-si')) return;
      var css = document.createElement('style');
      css.textContent = '#asd-si{position:fixed;right:16px;bottom:calc(84px + env(safe-area-inset-bottom));z-index:2147482001;width:340px;max-width:calc(100% - 24px);box-sizing:border-box;' +
        'background:#141210;color:#efe9dc;border:1px solid rgba(212,175,55,.5);border-radius:16px;padding:18px 18px 16px;box-shadow:0 18px 50px -10px rgba(0,0,0,.7);' +
        'font:400 14.5px/1.5 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;animation:asdsi .35s ease-out}' +
        '@keyframes asdsi{from{transform:translateY(24px);opacity:0}to{transform:none;opacity:1}}@media (prefers-reduced-motion:reduce){#asd-si{animation:none}}' +
        '#asd-si .k{font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:#e6c86a;margin:0 0 6px}#asd-si h3{margin:0 0 8px;font-size:17px;color:#fff;line-height:1.3}' +
        '#asd-si p{margin:0 0 14px}#asd-si a{display:inline-block;background:#f3eee4;color:#0b0b0d!important;font-weight:700;text-decoration:none;border-radius:999px;padding:10px 18px}' +
        '#asd-si button{position:absolute;top:6px;right:8px;background:none;border:0;color:#bdb6a6;font-size:22px;line-height:1;padding:6px;cursor:pointer}' +
        '@media (max-width:600px){#asd-si{left:12px;right:12px;width:auto;max-width:none;bottom:calc(76px + env(safe-area-inset-bottom))}}';
      (document.head || document.documentElement).appendChild(css);
      var c = document.createElement('div'); c.id = 'asd-si'; c.setAttribute('role', 'dialog'); c.setAttribute('aria-label', hit[3]);
      var k = document.createElement('div'); k.className = 'k'; k.textContent = 'Want the full step-by-step?';
      var h = document.createElement('h3'); h.textContent = hit[3];
      var d = document.createElement('p'); d.textContent = DESC[hit[3]] || '';
      var a = document.createElement('a'); a.href = href.replace('utm_medium=float', 'utm_medium=slidein'); a.textContent = 'See what is inside \u2192';
      var x = document.createElement('button'); x.type = 'button'; x.setAttribute('aria-label', 'Close'); x.textContent = '\u00d7';
      var close = function () { c.remove(); removeEventListener('keydown', onKey); };
      var onKey = function (ev) { if (ev.key === 'Escape') close(); };
      x.onclick = close; addEventListener('keydown', onKey);
      c.appendChild(x); c.appendChild(k); c.appendChild(h); c.appendChild(d); c.appendChild(a); document.body.appendChild(c);
    }
    (function () {
      var t0 = Date.now(), fired = false;
      var fire = function () { if (fired) return; fired = true; removeEventListener('scroll', onSc); document.removeEventListener('mouseout', onOut); slideIn(); };
      var onSc = function () { var de = document.documentElement; var p = ((window.scrollY || de.scrollTop) + innerHeight) / Math.max(1, de.scrollHeight); if (p >= 0.6 && de.scrollHeight > innerHeight * 1.5) fire(); };
      var onOut = function (ev) { if (!ev.relatedTarget && ev.clientY <= 0 && Date.now() - t0 > 8000 && innerWidth > 900) fire(); };
      addEventListener('scroll', onSc, { passive: true }); document.addEventListener('mouseout', onOut);
    })();
    try { if (sessionStorage.getItem('asd-fb-x')) return; } catch (e) {}
    function build() {
      if (document.getElementById('asd-float')) return;
      var old = document.getElementById('rbx-sticky'); if (old) { old.hidden = true; old.style.display = 'none'; document.body.classList.remove('rbx-pad'); }
      var css = document.createElement('style'); css.id = 'asd-float-css';
      css.textContent = '#asd-float{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(14px + env(safe-area-inset-bottom));z-index:2147482000;display:flex;align-items:center;gap:4px;max-width:calc(100% - 24px);' +
        'background:linear-gradient(90deg,#b30000,#e01b1b 50%,#b30000);border-radius:999px;box-shadow:0 10px 30px -6px rgba(0,0,0,.6),0 0 0 3px rgba(255,255,255,.12);font:700 15px/1.3 Inter,system-ui,-apple-system,"Segoe UI",sans-serif}' +
        '#asd-float a{color:#fff!important;text-decoration:none;padding:13px 6px 13px 22px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-shadow:0 1px 1px rgba(0,0,0,.3)}' +
        '#asd-float a:hover{text-decoration:underline}#asd-float button{background:none;border:0;color:rgba(255,255,255,.85);font-size:20px;line-height:1;padding:8px 14px 8px 6px;cursor:pointer}' +
        'body.asd-float-pad{padding-bottom:calc(84px + env(safe-area-inset-bottom))!important}' +
        '@media (max-width:600px){#asd-float{left:12px;right:12px;transform:none;max-width:none;font-size:14px}#asd-float a{flex:1;padding-left:16px}}';
      (document.head || document.documentElement).appendChild(css);
      var box = document.createElement('div'); box.id = 'asd-float'; box.setAttribute('role', 'complementary'); box.setAttribute('aria-label', hit[3]);
      var a = document.createElement('a'); a.href = href; a.textContent = (innerWidth < 600 ? (SHORT[hit[3]] || hit[3]) : hit[2]) + ' →';
      var x = document.createElement('button'); x.type = 'button'; x.setAttribute('aria-label', 'Close'); x.textContent = '×';
      x.onclick = function () { box.remove(); document.body.classList.remove('asd-float-pad'); try { sessionStorage.setItem('asd-fb-x', '1'); } catch (e) {} };
      box.appendChild(a); box.appendChild(x); document.body.appendChild(box); document.body.classList.add('asd-float-pad');
    }
    if (document.body) build(); else document.addEventListener('DOMContentLoaded', build);
  } catch (e) {}
})();
