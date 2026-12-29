#!/usr/bin/env python3
"""Builds the new jaxcashbuyers.com pages (same URLs as Carrot) as standalone HTML.
Each page = <head> SEO block (title, meta, canonical, schema) + body sections.
In GHL: page settings get title/meta; body goes in a Custom Code element.
{{FORM_EMBED}} is swapped for the GHL lead form embed once the form exists."""
import re, json, os, html

PHONE = "(904) 750-3565"
TEL = "+19047503565"
EMAIL = "sales@jaxcashbuyers.com"
ADDR = {"street": "4600 Touchton Rd E, Suite 1150", "city": "Jacksonville", "zip": "32246"}
SITE = "https://www.jaxcashbuyers.com"
OUT = os.path.join(os.path.dirname(__file__), "pages")

AREAS = ["Jacksonville", "Jacksonville Beach", "Atlantic Beach", "Neptune Beach", "Ponte Vedra Beach",
         "St. Augustine", "St. Augustine Beach", "Orange Park", "Green Cove Springs", "Middleburg",
         "Fleming Island", "Fernandina Beach", "Yulee"]

BUSINESS_SCHEMA = {
    "@context": "https://schema.org", "@type": "LocalBusiness", "@id": SITE + "/#business",
    "name": "Jax Cash Buyers", "url": SITE + "/", "telephone": TEL, "logo": SITE + "/img/logo-icon-512.png",
    "image": SITE + "/img/og-jax-cash-buyers.jpg",
    "priceRange": "$$",
    "address": {"@type": "PostalAddress", "streetAddress": ADDR["street"], "addressLocality": ADDR["city"],
                "addressRegion": "FL", "postalCode": ADDR["zip"], "addressCountry": "US"},
    "areaServed": [{"@type": "City", "name": a + ", FL"} for a in AREAS],
    "foundingDate": "2016",
    "sameAs": ["https://www.facebook.com/JaxCashBuyers/", "https://www.instagram.com/jaxcashbuyers/",
               "https://www.linkedin.com/company/american-equity-group-llc/", "https://www.twitter.com/JaxCashBuyers/"],
}

CSS = """
:root{--navy:#0f2a47;--green:#1f8a4c;--green-d:#176d3b;--ink:#1d2733;--mute:#5b6775;--line:#e3e8ee;--bg:#f6f8fa}
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);line-height:1.6;background:#fff}
a{color:var(--green-d)}.wrap{max-width:1120px;margin:0 auto;padding:0 16px}
.top{background:var(--navy);color:#fff}.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 16px;flex-wrap:wrap}
.logo{color:#fff;text-decoration:none;font-weight:800;font-size:20px;letter-spacing:.3px;display:flex;align-items:center;gap:10px}.logo img{height:48px;width:auto;background:#fff;border-radius:10px;padding:3px 5px}.logo span{color:#7fd6a1}
.nav{display:flex;gap:18px;flex-wrap:wrap}.nav a{color:#dbe6f2;text-decoration:none;font-size:15px}.nav a:hover{color:#fff}
.call{background:var(--green);color:#fff;text-decoration:none;font-weight:700;padding:10px 16px;border-radius:8px;white-space:nowrap}
.hero{background:linear-gradient(135deg,rgba(15,42,71,.88) 0%,rgba(23,61,102,.78) 100%),url(/img/jax-skyline-hero.webp) center 60%/cover no-repeat #0f2a47;color:#fff;padding:48px 0}.hero.plain{background:linear-gradient(135deg,#0f2a47 0%,#173d66 100%)}
.hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:36px;align-items:start}
.hero h1{font-size:40px;line-height:1.15;margin:0 0 14px}.hero p.lead{font-size:19px;color:#dbe6f2;margin:0 0 18px}
.checks{list-style:none;padding:0;margin:0 0 20px}.checks li{padding-left:28px;position:relative;margin:6px 0}
.checks li:before{content:"✓";position:absolute;left:0;color:#7fd6a1;font-weight:800}
.card{background:#fff;color:var(--ink);border-radius:12px;padding:22px;box-shadow:0 10px 30px rgba(0,0,0,.18)}
.card h2{margin:0 0 6px;font-size:22px}.card .sub{color:var(--mute);margin:0 0 12px;font-size:15px}
section{padding:52px 0}section.alt{background:var(--bg)}h2{font-size:30px;line-height:1.2;margin:0 0 14px}h3{font-size:20px;margin:24px 0 8px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.box{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px}.box h3{margin-top:0}
.step{font-weight:800;color:var(--green);font-size:14px;letter-spacing:1px;text-transform:uppercase}
table.cmp{width:100%;border-collapse:collapse;background:#fff;border-radius:12px;overflow:hidden}
table.cmp th,table.cmp td{padding:12px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
table.cmp th{background:var(--navy);color:#fff}table.cmp td:last-child{font-weight:700;color:var(--green-d)}
.quote{background:#fff;border-left:4px solid var(--green);padding:16px 18px;border-radius:8px}.quote b{display:flex;align-items:center;gap:10px;margin-top:12px;color:var(--mute);font-weight:600}.q-faces{display:inline-flex;flex-shrink:0}.q-faces img{width:56px;height:56px;border-radius:50%;object-fit:cover;border:3px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.18)}.q-faces img+img{margin-left:-16px}
.cta{background:var(--green);color:#fff;text-align:center;padding:44px 0}.cta h2{color:#fff}.cta a.btn{display:inline-block;background:#fff;color:var(--green-d);font-weight:800;padding:14px 22px;border-radius:10px;text-decoration:none;margin:6px}
.areas{display:flex;flex-wrap:wrap;gap:10px;padding:0;list-style:none}.areas a{display:block;background:#fff;border:1px solid var(--line);padding:8px 12px;border-radius:999px;text-decoration:none;color:var(--ink)}
details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:10px 0}summary{font-weight:700;cursor:pointer}
footer{background:#0b1f35;color:#b9c6d4;padding:36px 0;font-size:15px}footer a{color:#dbe6f2}footer .cols{display:grid;grid-template-columns:2fr 1fr 1fr;gap:24px}
.formslot{min-height:420px}.legal{max-width:820px}
.eyebrow{color:var(--green);font-weight:800;font-size:13px;letter-spacing:1.5px;text-transform:uppercase;margin:0 0 6px}.intro{color:var(--mute);font-size:18px;max-width:680px;margin:0 0 28px}
.stats{background:var(--navy);color:#fff;padding:22px 0}.stats .wrap{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;text-align:center}.stats b{display:block;font-size:30px;line-height:1.1;color:#7fd6a1}.stats span{font-size:14px;color:#dbe6f2}
.hsteps{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:22px;counter-reset:s}
.hs{background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px;position:relative;box-shadow:0 4px 16px rgba(15,42,71,.06)}.hs h3{margin:4px 0 8px}.hs p{margin:0 0 12px;color:var(--mute)}
.hs-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}.hs-n{font-size:44px;font-weight:800;line-height:1;color:var(--line)}
.hs-ic{display:inline-flex;width:52px;height:52px;border-radius:12px;background:#e8f5ed;color:var(--green-d);align-items:center;justify-content:center}
.checks.dark{margin:0;font-size:15px}.checks.dark li{margin:4px 0}.checks.dark li:before{color:var(--green)}
.box.ic .hs-ic{margin-bottom:10px}
.cw{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;grid-auto-flow:dense}.cw-t:nth-child(1),.cw-t:nth-child(12),.cw-t:nth-child(24){grid-column:span 2;grid-row:span 2}.happy{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:10px;-webkit-overflow-scrolling:touch}.happy img{flex:none;height:300px;width:auto;border-radius:12px;scroll-snap-align:start;box-shadow:0 4px 14px rgba(0,0,0,.12)}@media(max-width:860px){.happy img{height:220px}}.cw-t{display:block;border-radius:10px;overflow:hidden;box-shadow:0 2px 8px rgba(0,0,0,.08)}.cw-t img{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:cover;transition:transform .25s}.cw-t:hover img{transform:scale(1.05)}
.lb{display:none;position:fixed;inset:0;background:rgba(5,15,28,.88);z-index:100;align-items:center;justify-content:center;padding:16px;cursor:zoom-out}.lb:target{display:flex}.lb img{max-width:min(92vw,700px);max-height:88vh;border-radius:12px}
@media(max-width:860px){.cw{grid-template-columns:repeat(2,1fr);gap:6px}}
.hs-pic{display:block;width:calc(100% + 44px);margin:-22px -22px 16px;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:14px 14px 0 0}
.meet{display:grid;grid-template-columns:240px 1fr;gap:36px;align-items:center}.meet img{width:240px;height:240px;object-fit:cover;border-radius:16px;box-shadow:0 10px 30px rgba(0,0,0,.15)}
@media(max-width:860px){.hsteps,.meet{grid-template-columns:1fr}.stats .wrap{grid-template-columns:1fr 1fr}.meet img{width:180px;height:180px}}
.stickycall,.menubtn{display:none}
@media(max-width:860px){.hero .wrap,.grid3,.grid2,footer .cols{grid-template-columns:1fr}.hero h1{font-size:31px}h2{font-size:25px}
 .menubtn{display:inline-flex;align-items:center;gap:8px;background:transparent;color:#fff;border:1px solid rgba(255,255,255,.55);border-radius:8px;padding:0 14px;min-height:44px;font:700 16px Inter,system-ui,sans-serif;cursor:pointer}
 .logo{font-size:17px;gap:7px}.logo img{height:40px}.top .wrap{gap:8px}@media(max-width:350px){.logo{font-size:15px;gap:5px}.logo img{height:34px}.menubtn{padding:0 9px;font-size:15px}}
 .top .call{display:none}.nav{display:none;order:3;width:100%;flex-direction:column;gap:0}.nav.open{display:flex}.nav a{padding:13px 4px;font-size:17px;border-top:1px solid rgba(255,255,255,.15)}
 .stickycall{display:block;position:fixed;left:0;right:0;bottom:0;background:var(--green);color:#fff;text-align:center;font-weight:800;padding:14px;text-decoration:none;z-index:50}body{padding-bottom:52px}}
"""

NAV = [("/how-we-buy-houses/", "How It Works"), ("/avoiding-foreclosure/", "Avoiding Foreclosure"), ("/compare/", "Compare"), ("/testimonials/", "Reviews"),
       ("/faq/", "FAQ"), ("/our-company/", "About"), ("/blog/", "Blog"), ("/contact-us/", "Contact")]

CITY_PAGES = {
    "atlantic-beach": ("Atlantic Beach", "Duval", ["Neptune Beach", "Mayport", "Jacksonville Beach"]),
    "fernandina-beach": ("Fernandina Beach", "Nassau", ["Amelia Island", "Yulee", "O'Neil"]),
    "green-cove-springs": ("Green Cove Springs", "Clay", ["Fleming Island", "Middleburg", "Penney Farms"]),
    "jacksonville-beach": ("Jacksonville Beach", "Duval", ["Neptune Beach", "Ponte Vedra Beach", "Atlantic Beach"]),
    "neptune-beach": ("Neptune Beach", "Duval", ["Atlantic Beach", "Jacksonville Beach", "Mayport"]),
    "orange-park": ("Orange Park", "Clay", ["Fleming Island", "Oakleaf", "Middleburg"]),
    "ponte-vedra-beach": ("Ponte Vedra Beach", "St. Johns", ["Nocatee", "Jacksonville Beach", "Palm Valley"]),
    "saint-augustine": ("St. Augustine", "St. Johns", ["St. Augustine Beach", "World Golf Village", "Hastings"]),
    "saint-augustine-beach": ("St. Augustine Beach", "St. Johns", ["Anastasia Island", "Butler Beach", "St. Augustine"]),
    "yulee": ("Yulee", "Nassau", ["Fernandina Beach", "Callahan", "Hilliard"]),
}


def esc(s):
    return html.escape(s, quote=True)


def form_card(title="Get Your Fair Cash Offer", sub="Tell us about the house. We'll call within 24 hours. No obligation."):
    return f"""<div class="card" id="offer"><h2>{title}</h2><p class="sub">{sub}</p>
<div class="formslot">{{{{FORM_EMBED}}}}</div>
<p class="sub" style="margin-top:10px">Prefer to talk? Call <a href="tel:{TEL}"><b>{PHONE}</b></a></p></div>"""


def hero(h1, lead, bullets, form=True, photo=True):
    li = "".join(f"<li>{b}</li>" for b in bullets)
    right = form_card() if form else ""
    cls = "hero" if photo else "hero plain"
    return f"""<section class="{cls}"><div class="wrap"><div><h1>{h1}</h1><p class="lead">{lead}</p>
<ul class="checks">{li}</ul><a class="call" href="tel:{TEL}">Call {PHONE}</a></div>{right}</div></section>"""


def cta(text="Get a fair cash offer on your house this week."):
    return f"""<section class="cta"><div class="wrap"><h2>{text}</h2><p>No repairs. No commissions. You pick the closing date.</p>
<a class="btn" href="/get-a-cash-offer-today/">Get My Cash Offer</a><a class="btn" href="tel:{TEL}">Call {PHONE}</a></div></section>"""


HIW_GRAPHIC = ('<img class="hiw-graphic" src="/img/how-it-works-infographic.webp" width="1408" height="768" loading="lazy" '
               'style="display:block;width:100%;height:auto;margin:24px 0 0;border-radius:14px;box-shadow:0 6px 20px rgba(15,42,71,.10)" '
               'alt="Jax Cash Buyers 3-step process: 1. Fill out the form or call us in 2 minutes. '
               '2. Get a written all-cash offer within 24 hours. 3. Close at a trusted title company in as little as 7 days. '
               'Call (904) 750-3565.">')


def steps(graphic=False):
    pic = HIW_GRAPHIC if graphic else ""
    return f"""<section><div class="wrap"><h2>How it works</h2><div class="grid3">
<div class="box"><div class="step">Step 1</div><h3>Tell us about the house</h3><p>Fill out the short form or call us. It takes about two minutes.</p></div>
<div class="box"><div class="step">Step 2</div><h3>Get a fair cash offer</h3><p>We look at the house, the repairs and recent sales nearby, then give you a written all-cash offer, usually within 24 hours.</p></div>
<div class="box"><div class="step">Step 3</div><h3>Close on your date</h3><p>We close at a local title company. Close in as little as 7 days, or whenever works for you.</p></div>
</div>{pic}<p style="margin-top:18px"><a href="/how-we-buy-houses/">See our full process &rarr;</a></p></div></section>"""


def situations():
    return """<section class="alt"><div class="wrap"><h2>We buy houses in any situation</h2><div class="grid3">
<div class="box"><h3><a href="/avoiding-foreclosure/">Facing foreclosure</a></h3><p>Behind on payments or got a notice? Selling fast can protect your credit and stop the clock.</p></div>
<div class="box"><h3><a href="/selling-inherited-home/">Inherited a house</a></h3><p>Out of state, full of belongings, or not worth fixing? We buy it as-is.</p></div>
<div class="box"><h3><a href="/selling-house-during-probate/">Probate property</a></h3><p>We work with personal representatives and probate attorneys every month.</p></div>
<div class="box"><h3><a href="/selling-home-during-divorce/">Divorce</a></h3><p>A quick, clean sale so both sides can move on.</p></div>
<div class="box"><h3>Bad tenants or vacant</h3><p>Tired of being a landlord? We buy rentals with tenants in place.</p></div>
<div class="box"><h3>Major repairs</h3><p>Roof, foundation, fire damage, code violations. Leave it to us.</p></div>
</div></div></section>"""


def testimonials(n=4):
    q = [
        ("James walked us through the entire process and made it easy. We closed within 5 business days and were extremely satisfied.", "Tony Stacey"),
        ("Our house sat with two different realtors for over 13 months. We were tired of paying two mortgages. My husband called James and we closed in less than 2 weeks.", "Alexis Heath"),
        ("They made me a fair offer when others wanted to pay less than 50 cents on the dollar. Closing took only 4 days and they did exactly what they promised.", "Kevin M."),
        ("I was moving 6 hours away for a job and needed to close fast. James explained everything, made a reasonable offer and closed in less than a week.", "Hoyt Osborn"),
        ("Very honest and professional. He bought my property on the date I picked.", "Rodrick E."),
        ("They were thorough through the whole process and made it as smooth as possible. Dependable, honest and trustworthy.", "Renee Shavers"),
        ("Everything you said would happen happened exactly the way you said it would.", "Molly Lewis"),
        ("Fast and simple. They handled all the paperwork. For me, they're the number one cash buyer in St. Augustine.", "Ashley Q."),
        ("Honest and transparent. I highly recommend James and his team.", "Wagner Roberts"),
        ("The whole experience was a pleasure and barely touched my busy schedule. Great communication while I was out of town.", "Walter Hinson"),
    ][:n]
    def face(who):
        slug = "".join(c if c.isalnum() else "-" for c in who.lower()).strip("-").replace("--", "-")
        imgs = [f for f in (slug, slug + "-2") if os.path.exists(os.path.join(os.path.dirname(__file__) or ".", "img", "sellers", f + ".webp"))]
        return '<span class="q-faces">' + "".join(
            f'<img src="/img/sellers/{f}.webp" alt="{who} at closing" width="56" height="56" loading="lazy">' for f in imgs) + '</span>' if imgs else ''
    cells = "".join(f'<div class="quote">{t}<b>{face(who)}— {who}</b></div>' for t, who in q)
    return f'<section><div class="wrap"><h2>What sellers say</h2><div class="grid2">{cells}</div><p style="margin-top:16px"><a href="/testimonials/">Read more reviews &rarr;</a></p></div></section>'


def areas_block():
    links = [("Jacksonville", "/sell-your-house-fast-jacksonville/")] + [
        (v[0], f"/sell-my-house-fast-{k}/") for k, v in CITY_PAGES.items()]
    li = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in links)
    return f'<section class="alt"><div class="wrap"><h2>Where we buy houses</h2><p>We buy in Duval, St. Johns, Clay and Nassau counties.</p><ul class="areas">{li}</ul></div></section>'


def compare_table():
    rows = [("Commissions / fees", "About 5–6% paid by you", "None"),
            ("Closing costs", "Often 1–2% paid by you", "We pay them"),
            ("Repairs", "Negotiated after inspection", "None. We buy as-is"),
            ("Inspection & financing contingencies", "Yes. Deals can fall through", "No bank financing needed"),
            ("Appraisal", "Usually required", "Not needed"),
            ("Showings", "Many", "One visit"),
            ("Time to close", "30–60+ days after an accepted offer", "As little as 7 days, or your date")]
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return f'<table class="cmp"><tr><th></th><th>Listing with an agent</th><th>Selling to Jax Cash Buyers</th></tr>{tr}</table>'


def shell(slug, title, desc, body, extra_schema=None, robots="index,follow"):
    url = SITE + slug
    schemas = [BUSINESS_SCHEMA] + (extra_schema or [])
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s)}</script>' for s in schemas)
    nav = "".join(f'<a href="{u}">{t}</a>' for u, t in NAV)
    head = f"""<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:site_name" content="Jax Cash Buyers">
<meta property="og:image" content="{BUSINESS_SCHEMA['image']}">
<meta name="google-site-verification" content="DkeoZj04wAXq-HNiT0Lk4BTZlPpk8qzqZa5IVGTnujg">
<meta name="msvalidate.01" content="3C94BA8566B5E48C0E3BF4FB275CA0AA">
{ld}"""
    body_html = f"""<style>{CSS}</style>
<header class="top"><div class="wrap"><a class="logo" href="/"><img src="/img/logo-mark.png?v=2" alt="" width="50" height="40">Jax <span>Cash</span> Buyers</a><button class="menubtn" type="button" aria-expanded="false" aria-controls="sitenav" onclick="var o=document.getElementById('sitenav').classList.toggle('open');this.setAttribute('aria-expanded',o)"><span aria-hidden="true">&#9776;</span> Menu</button><nav class="nav" id="sitenav">{nav}</nav>
<a class="call" href="tel:{TEL}">{PHONE}</a></div></header>
{body}
<footer><div class="wrap cols"><div><b style="color:#fff">Jax Cash Buyers</b><br>{ADDR['street']}<br>{ADDR['city']}, FL {ADDR['zip']}<br>
<a href="tel:{TEL}">{PHONE}</a><p>Local, veteran-owned home buyers helping North Florida homeowners since 2016.</p></div>
<div><b style="color:#fff">Sell your house</b><br><a href="/get-a-cash-offer-today/">Get a cash offer</a><br><a href="/how-we-buy-houses/">How it works</a><br><a href="/avoiding-foreclosure/">Foreclosure</a><br><a href="/selling-inherited-home/">Inherited house</a><br><a href="/selling-house-during-probate/">Probate</a><br><a href="/selling-home-during-divorce/">Divorce</a></div>
<div><b style="color:#fff">Company</b><br><a href="/our-company/">About</a><br><a href="/testimonials/">Reviews</a><br><a href="/faq/">FAQ</a><br><a href="/blog/">Blog</a><br><a href="/contact-us/">Contact</a><br><a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms-and-conditions/">Terms of Use</a></div></div>
<div class="wrap" style="margin-top:18px;font-size:13px"><p style="margin:0 0 10px">Jax Cash Buyers is not a licensed real estate broker. For properties marketed under contract, we are selling our contractual or equitable interest in the property, not the property itself, and we may assign that interest for a fee. All information is believed accurate but not guaranteed. Buyers should do their own due diligence. Equal Housing Opportunity.</p><p style="margin:0 0 10px"><a href="/privacy-policy/">Privacy Policy</a> | <a href="/terms-and-conditions/">Terms of Use</a> | <a href="https://www.hud.gov/program_offices/fair_housing_equal_opp" target="_blank" rel="noopener" title="Equal Housing Opportunity"><svg viewBox="0 0 40 40" width="28" height="28" aria-hidden="true" style="vertical-align:middle;margin-right:6px"><path d="M20 3 2 15v4h4v18h28V19h4v-4z" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/><rect x="12" y="20" width="16" height="3.5" fill="currentColor"/><rect x="12" y="27" width="16" height="3.5" fill="currentColor"/></svg>Equal Housing Opportunity</a></p>© 2026 Jax Cash Buyers. We are home buyers, not real estate agents.</div></footer>
<a class="stickycall" href="tel:{TEL}">Call {PHONE}</a>"""
    return head, body_html


PAGES = {}


def page(slug, title, desc, body, schema=None, robots="index,follow"):
    assert len(title) <= 65, (slug, len(title))
    assert len(desc) <= 160, (slug, len(desc))
    PAGES[slug] = (title, desc, body, schema, robots)


# ---------- HOME ----------
page("/", "We Buy Houses Jacksonville FL | Cash Offer in 24 Hours",
     "We buy houses in Jacksonville, FL for cash, in any condition. Fair offer in 24 hours, no repairs, no commissions. Call (904) 750-3565.",
     hero("We Buy Houses in Jacksonville for Cash",
          "Get a fair, as-is cash offer in 24 hours. Skip the agents, repairs and months of waiting.",
          ["No repairs or cleaning", "No commissions or fees. We pay closing costs", "Close in as little as 7 days, or on your date", "Local and veteran-owned since 2016"])
     + steps(graphic=True)
     + """<section><div class="wrap grid2"><div><h2>Local Jacksonville home buyers you can trust</h2>
<p>Jax Cash Buyers is a local real estate company owned by James Stallworth, a Navy veteran. Since 2016 we've bought houses all over North Florida, from the Beaches to Middleburg and from Yulee to St. Augustine, and we've been part of more than 475 transactions.</p>
<p>We're not agents and we don't list your house. We buy it ourselves, with our own cash, as-is. That means no showings, no repair requests, no waiting on a buyer's loan and no commission coming out of your check.</p>
<p>Behind on payments, inherited a house, dealing with tenants, divorce, code violations or a house that needs more work than it's worth? We've seen it all, and we can usually make an offer on any house in any condition.</p></div>
<div><h2>What you get</h2><ul class="checks" style="color:var(--ink)"><li>A written cash offer, usually within 24 hours</li><li>No obligation. Take it or leave it</li><li>A closing date you choose</li><li>A local, neutral title company handles closing</li><li>Take what you want and leave the rest behind</li></ul>
<p><a class="call" href="/get-a-cash-offer-today/" style="display:inline-block">Get My Cash Offer</a></p></div></div></section>"""
     + situations() + testimonials() + areas_block() + cta())

# ---------- CASH OFFER ----------
page("/get-a-cash-offer-today/", "Get a Cash Offer for Your House | Jacksonville & St. Augustine",
     "Get a free, no-obligation cash offer for your Jacksonville or St. Augustine house. Any condition. Close on your timeline. Call (904) 750-3565.",
     hero("Get Your Fair Cash Offer Today",
          "Fill out the form and we'll call you within 24 hours to go over your house and your options.",
          ["Any condition, any situation", "No fees, no commissions", "You choose the closing date", "Zero obligation"])
     + """<section><div class="wrap"><h2>What happens after you submit</h2><div class="grid3">
<div class="box"><h3>We call you</h3><p>A quick call to learn about the house and what you need: timing, condition, and any loans or liens.</p></div>
<div class="box"><h3>We see the house</h3><p>One short visit. No cleaning or staging needed.</p></div>
<div class="box"><h3>You get a written offer</h3><p>A clear all-cash number. If it works for you, we close at a local title company on your date.</p></div></div></div></section>"""
     + testimonials(2) + cta("Questions first? Call us anytime."))

# ---------- SELL FAST JAX ----------
page("/sell-your-house-fast-jacksonville/", "Sell My House Fast Jacksonville | Cash Offer, Close in 7 Days",
     "Need to sell my house fast in Jacksonville? Get a cash offer in 24 hours. As-is, no fees, close in as little as 7 days. Call (904) 750-3565.",
     hero("Sell My House Fast in Jacksonville",
          "Find out in 24 hours what we can pay for your Jacksonville house. No repairs, no agents, no waiting.",
          ["Behind on payments or facing foreclosure", "Inherited or vacant house", "Tenants you can't get out", "Repairs you can't afford"])
     + """<section><div class="wrap"><h2>How to sell your house fast in Jacksonville</h2>
<p>Listing a house in Jacksonville can mean months of showings, inspection repairs, appraisal problems and buyers whose loans fall through. All the while you keep paying the mortgage, taxes, insurance and utilities.</p>
<p>When you sell to Jax Cash Buyers, we buy the house ourselves with cash. We don't need a bank, an appraisal or a list of repairs. You get one fair offer, one visit, and a closing date that fits your life.</p>
<h3>Why Jacksonville homeowners sell to us</h3>
<ul><li><b>As-is:</b> roof leaks, old HVAC, fire damage, junk left behind, all fine.</li><li><b>No fees:</b> no commission and we pay normal closing costs.</li><li><b>Fast or flexible:</b> close in as little as 7 days, or give yourself a few months.</li><li><b>Local:</b> we're based on Touchton Road and buy houses every week across Duval County.</li></ul>
<p>Not sure if selling to us beats listing? <a href="/compare/">See the side-by-side comparison</a>.</p></div></section>"""
     + steps() + situations() + testimonials(2) + cta())

# ---------- WE BUY HOUSES JAX ----------
page("/we-buy-houses-jacksonville-florida/", "We Buy Houses Jacksonville Florida | Jax Cash Buyers",
     "We buy houses in Jacksonville, Florida for cash, in any condition. Fair offer in 24 hours and no fees. Call Jax Cash Buyers at (904) 750-3565.",
     hero("We Buy Houses in Jacksonville, Florida",
          "Cash for houses in any condition, anywhere in Duval County and the surrounding areas.",
          ["Single-family, duplexes, mobile homes and land", "Occupied, vacant or tenant-occupied", "Liens, back taxes or code violations", "No repairs and no fees"])
     + """<section><div class="wrap"><h2>Houses we buy</h2><p>We buy all kinds of property around Jacksonville: older homes that need updating, rentals with tenants, inherited houses, houses with fire or water damage, small multifamily, mobile homes and vacant lots. If you own it and want it gone, ask us.</p>
<p>Every offer is based on the location, condition, needed repairs and recent sales of similar homes nearby. We'll walk you through how we got our number.</p></div></section>"""
     + steps() + areas_block() + cta())

# ---------- HOW IT WORKS ----------
def icon(path):
    return f'<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'


IC = {
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "house": '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>',
    "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8M8 17h5"/>',
    "key": '<circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 9.3-9.3M17 6l3 3M15 8l2 2"/>',
    "chart": '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
    "tool": '<path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 8-8-1.3-1.3a4 4 0 0 0-5-5L13 5z"/><path d="M3 21l6-6"/>',
    "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
}

HIW_STEPS = [
    ("phone", "Today · 2 minutes", "Tell us about the house",
     f"Fill out the short form or call {PHONE}. A real person from our local team calls you back.",
     ["The address and rough condition", "Your timeline and why you're selling", "Any mortgage, liens or back taxes"]),
    ("house", "At a time that works for you", "One short walkthrough",
     "We come out once, at a time that works for you. Don't clean, paint or stage anything. We've seen it all.",
     ["Just one visit, no showings", "No cleaning or repairs first", "Tenants or belongings inside are fine"]),
    ("doc", "Usually within 24 hours", "Get a written cash offer",
     "We send you a written all-cash offer and walk you through exactly how we got the number. No pressure, no obligation.",
     ["Based on repairs, location and nearby sales", "Compare it to listing if you want", "Take your time deciding"]),
    ("key", "As soon as 7 days", "Close on your date and get paid",
     "If you say yes, a local, neutral title company handles payoffs, liens and paperwork. You sign and get paid at closing.",
     ["You pick the closing date", "We pay normal closing costs", "Take what you want, leave the rest"]),
]
HIW_FAQS = [
    ("How long does the whole process take?", "Most sellers get a written offer within 24 hours of the walkthrough. Closing can be as little as 7 days once title is clear, or on whatever date works for you."),
    ("Do I have to clean or fix anything first?", "No. We buy as-is. Take what you want and leave the rest behind."),
    ("Who handles the paperwork and payoffs?", "A local, neutral title company. They pay off your mortgage and any liens at closing and send you the rest."),
    ("What if I still owe on the house or I'm behind on payments?", "That's common. The mortgage and any liens are paid off at closing from the sale. Call us and we'll talk through your numbers."),
    ("Am I locked in once I ask for an offer?", "No. The offer is free and there's no obligation until you sign a purchase agreement."),
]


def hiw_steps():
    cards = ""
    for i, (ic, when, t, d, pts) in enumerate(HIW_STEPS, 1):
        li = "".join(f"<li>{p}</li>" for p in pts)
        pic = ""
        for ext in ("webp", "jpg", "png"):
            if os.path.exists(os.path.join(os.path.dirname(__file__) or ".", "img", f"hiw-step{i}.{ext}")):
                pic = f'<img class="hs-pic" src="/img/hiw-step{i}.{ext}" alt="Step {i}: {esc(t)}" width="600" height="400" loading="lazy">'
                break
        cards += (f'<li class="hs">{pic}<div class="hs-top"><span class="hs-n">{i}</span><span class="hs-ic">{icon(IC[ic])}</span></div>'
                  f'<div class="step">{when}</div><h3>{t}</h3><p>{d}</p><ul class="checks dark">{li}</ul></li>')
    return (f'<section><div class="wrap"><p class="eyebrow">The process</p><h2>Four steps from first call to cash at closing</h2>'
            f'<p class="intro">No agents, no showings, no surprises. Here\'s exactly what happens and when.</p><ol class="hsteps">{cards}</ol>'
            f'<p style="text-align:center;margin-top:26px"><a class="call" href="#offer">Start Step 1 Now</a></p></div></section>')


def hiw_stats():
    s = [("2016", "Buying houses since"), ("475+", "Transactions"), ("24 hrs", "Typical offer time"), ("7 days", "Fastest closing")]
    cells = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in s)
    return f'<div class="stats"><div class="wrap">{cells}</div></div>'


def hiw_offer():
    f = [("chart", "Recent sales nearby", "What similar houses close by have actually sold for, not list prices or online estimates."),
         ("tool", "Repairs it needs", "Roof, HVAC, kitchens, baths, foundation. We price the work so you don't have to do it."),
         ("pin", "Location and costs", "The neighborhood, plus the costs of buying, holding and reselling the house.")]
    cards = "".join(f'<div class="box ic"><span class="hs-ic">{icon(IC[k])}</span><h3>{t}</h3><p>{d}</p></div>' for k, t, d in f)
    return (f'<section class="alt"><div class="wrap"><p class="eyebrow">Your offer</p><h2>How we figure your offer</h2>'
            f'<p class="intro">No mystery numbers. We\'ll show you the sales we used and the repairs we priced, so you can check our math.</p>'
            f'<div class="grid3">{cards}</div></div></section>')


def hiw_james():
    return f"""<section><div class="wrap meet"><img src="/img/james-stallworth.jpg" alt="James Stallworth, owner of Jax Cash Buyers, holding a SOLD sign" width="240" height="240" loading="lazy">
<div><p class="eyebrow">Who you'll work with</p><h2>Local, veteran-owned, and accountable</h2>
<p>Jax Cash Buyers is owned by James Stallworth, a Navy veteran. We've been buying houses across North Florida since 2016, from the Beaches to Middleburg and from Yulee to St. Augustine.</p>
<p>We're not a national call center. Our office is on Touchton Road, and when we tell you a date and a number, that's what happens.</p>
<p><a class="call" href="tel:{TEL}">Call {PHONE}</a></p></div></div></section>"""


hiw_faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in HIW_FAQS)
hiw_schema = [
    {"@context": "https://schema.org", "@type": "HowTo", "name": "How to sell your house to Jax Cash Buyers",
     "totalTime": "P7D",
     "step": [{"@type": "HowToStep", "position": i, "name": t, "text": d} for i, (_, _, t, d, _) in enumerate(HIW_STEPS, 1)]},
    {"@context": "https://schema.org", "@type": "FAQPage",
     "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HIW_FAQS]},
]
page("/how-we-buy-houses/", "How We Buy Houses in Jacksonville | Cash Offer in 24 Hours",
     "See how Jax Cash Buyers buys houses in Jacksonville: tell us about the house, get a cash offer in 24 hours, and close on your date. No fees.",
     hero("How Selling Your House to Us Works",
          "One call, one walkthrough, one written cash offer. You pick the closing date.",
          ["Written offer usually within 24 hours", "Close in as little as 7 days, or on your date", "Local, neutral title company closing", "No fees, no commissions, no repairs"])
     + hiw_stats() + hiw_steps() + hiw_offer() + hiw_james()
     + """<section class="alt"><div class="wrap"><p class="eyebrow">Skip the hassle</p><h2>What you don't have to do</h2><div class="grid3">
<div class="box"><h3>Repairs and clean-out</h3><p>No painting, fixing or hauling. We buy as-is, and you leave behind what you don't want.</p></div>
<div class="box"><h3>Showings</h3><p>No open houses, lockboxes or strangers walking through. Just one short visit.</p></div>
<div class="box"><h3>Commissions and fees</h3><p>No agent commission, and we pay normal closing costs.</p></div>
<div class="box"><h3>Waiting on a bank</h3><p>We buy with cash, so there's no buyer loan, appraisal or financing to fall through.</p></div>
<div class="box"><h3>Months of holding costs</h3><p>No more mortgage, taxes, insurance and utilities while a listed house sits.</p></div>
<div class="box"><h3>Wondering if it'll close</h3><p>No financing contingency. When we sign, we're ready to buy.</p></div>
</div></div></section>"""
     + f"""<section><div class="wrap"><p class="eyebrow">Compare</p><h2>Our process vs. listing with an agent</h2>{compare_table()}
<p style="color:var(--mute);font-size:14px;margin-top:10px">Agent figures are typical ranges and vary by sale. <a href="/compare/">See the full comparison &rarr;</a></p></div></section>"""
     + testimonials(4)
     + f'<section class="alt"><div class="wrap" style="max-width:860px"><p class="eyebrow">Questions</p><h2>Questions about the process</h2>{hiw_faq_html}<p style="margin-top:14px"><a href="/faq/">More answers &rarr;</a></p></div></section>'
     + cta(), schema=hiw_schema)

# ---------- COMPARE ----------
page("/compare/", "Sell to an Investor vs. List With an Agent | Jacksonville FL",
     "Compare selling your Jacksonville house to a cash buyer vs. listing with an agent: fees, repairs, closing costs and time to close.",
     hero("Selling to Jax Cash Buyers vs. Listing With an Agent",
          "Listing can get a higher top-line price. Selling to us can mean less hassle, no costs and a sure close. Here's how they compare.",
          ["See the real costs side by side", "Factor in holding costs while you wait", "Pick the option that fits your goals"], form=False)
     + f"""<section><div class="wrap">{compare_table()}<p style="color:var(--mute);font-size:14px;margin-top:10px">Agent figures are typical ranges and vary by sale.</p></div></section>
<section class="alt"><div class="wrap grid2"><div><h2>Work the numbers</h2><p>We won't pay full retail. We buy as-is and take on the repairs and the risk. But when you subtract commission, closing costs, repairs, and months of mortgage, taxes, insurance and utilities while a listed house sits, the gap is often much smaller than people expect.</p></div>
<div><h2>When listing makes more sense</h2><p>If your house is updated, you have time, and you don't mind showings, listing with a good local agent may net you more. We'll tell you that honestly. If speed, certainty or condition matter more, a cash sale is usually the better fit.</p></div></div></section>"""
     + cta("See what we'd offer, then decide."))

# ---------- FAQ ----------
faqs = [
    ("Are you agents? Will you list my house?", "No. We're home buyers, not agents. We buy houses ourselves with cash, then repair and resell or rent them."),
    ("How do you decide what to offer?", "We look at the location, the condition, the repairs needed and what similar homes nearby have recently sold for. We'll walk you through how we got our number."),
    ("Do you pay fair prices?", "We buy below retail because we pay for repairs, carry the risk and close fast with cash. Many sellers find the speed, certainty and lack of costs worth it. Our offer is no-obligation, so you can compare."),
    ("Are there any fees or commissions?", "No. There are no commissions or fees, and we pay normal closing costs. The offer we agree on is what you get, minus any mortgage payoff or liens."),
    ("How fast can you close?", "In as little as 7 days once title is clear, or on whatever date works for you."),
    ("Do I need to make repairs or clean out the house?", "No. We buy as-is. Take what you want and leave the rest."),
    ("Can you buy a house with tenants, liens or back taxes?", "Yes. We buy tenant-occupied homes and can often work through liens, back taxes and code violations at closing."),
    ("Is there any obligation if I ask for an offer?", "None. You get a fair offer and decide what's right for you. No pressure."),
    ("What areas do you buy in?", "Jacksonville and the surrounding area, including Duval, St. Johns, Clay and Nassau counties."),
]
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
faq_schema = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
page("/faq/", "FAQ | Selling Your House for Cash in Jacksonville",
     "Answers to common questions about selling your Jacksonville house for cash: offers, fees, closing time, repairs, tenants and liens.",
     hero("Frequently Asked Questions", "Straight answers about selling your house to Jax Cash Buyers.",
          ["No fees or commissions", "As-is, any condition", "You pick the closing date"], form=False)
     + f'<section><div class="wrap" style="max-width:860px">{faq_html}</div></section>' + cta(),
     schema=[faq_schema])

# ---------- TESTIMONIALS ----------
page("/testimonials/", "Reviews | What Sellers Say About Jax Cash Buyers",
     "Read reviews from Jacksonville and St. Augustine homeowners who sold their houses fast for cash to Jax Cash Buyers.",
     hero("What Our Sellers Say", "We're not happy unless you are. Here's what homeowners we've worked with have shared.",
          ["Real local sellers", "Fast, honest closings", "475+ transactions"], form=False)
     + testimonials(10)
     + '<section class="alt"><div class="wrap"><p>Sold to us? <a href="/contact-us/">Tell us about your experience.</a></p></div></section>' + cta())

# ---------- ABOUT ----------
CLOSINGS = sorted(f for f in os.listdir(os.path.join(os.path.dirname(__file__) or ".", "img", "closings")) if f.endswith(".webp"))


def closings_wall():
    tiles = "".join(
        f'<a class="cw-t" href="#c{i}"><img src="/img/closings/{f}" alt="Jax Cash Buyers closing with a happy seller" width="700" height="700" loading="lazy"></a>'
        for i, f in enumerate(CLOSINGS, 1))
    boxes = "".join(
        f'<a class="lb" id="c{i}" href="#wall" aria-label="Close photo"><img src="/img/closings/{f}" alt="Jax Cash Buyers closing" loading="lazy"></a>'
        for i, f in enumerate(CLOSINGS, 1))
    return (f'<section class="alt" id="wall"><div class="wrap"><p class="eyebrow">Real closings</p><h2>Our wall of closings</h2>'
            f'<p class="intro">Real North Florida homeowners on closing day, at local title companies. No stock photos. These are the people we\'ve worked with.</p>'
            f'<div class="cw">{tiles}</div></div>{boxes}</section>')


HAPPY = sorted(f for f in os.listdir(os.path.join(os.path.dirname(__file__) or ".", "img", "happy")) if f.endswith(".webp"))


def happy_strip():
    from PIL import Image
    imgs = ""
    for f in HAPPY:
        w, h = Image.open(os.path.join(os.path.dirname(__file__) or ".", "img", "happy", f)).size
        imgs += f'<img src="/img/happy/{f}" alt="Another happy seller with James Stallworth" width="{w}" height="{h}" loading="lazy">'
    return (f'<section><div class="wrap"><p class="eyebrow">Another happy seller</p><h2>Sellers we\'ve helped</h2>'
            f'<p class="intro">Swipe through a few of our favorite closing-day moments.</p><div class="happy">{imgs}</div></div></section>')


ABOUT_VALUES = [("house", "We care", "We always do the right thing, even when it costs us."),
                ("phone", "Honest, open communication", "You'll always know where things stand and what comes next."),
                ("doc", "Accountability", "When we tell you a date and a number, that's what happens."),
                ("key", "A great experience", "From the first call to the keys, we make it simple."),
                ("pin", "Our community", "We restore houses and help revitalize North Florida neighborhoods."),
                ("chart", "Veteran-owned", "Navy discipline, local roots. Go Navy!")]

page("/our-company/", "About Jax Cash Buyers | Local, Veteran-Owned Home Buyers",
     "Jax Cash Buyers is a local, veteran-owned Jacksonville home buying company. Since 2016 we've helped homeowners sell fast for a fair price.",
     hero("About Jax Cash Buyers", "Local, veteran-owned home buyers helping North Florida homeowners since 2016.",
          ["Owned by James Stallworth, Navy veteran", "475+ transactions", "Based in Jacksonville"], form=False)
     + hiw_stats()
     + f"""<section><div class="wrap meet"><img src="/img/james-stallworth.jpg" alt="James Stallworth, owner of Jax Cash Buyers, holding a SOLD sign" width="240" height="240">
<div><p class="eyebrow">Who we are</p><h2>Meet James Stallworth</h2>
<p>Jax Cash Buyers buys houses directly from homeowners who need a fast, simple sale. That could be because of foreclosure, an inherited or probate property, a divorce, tired-landlord problems, or a house that needs more work than it's worth.</p>
<p>When we commit to buying your house, the whole team is accountable for doing what we said. Whether that means working with a lender, the city on code violations, or the title company, we push until the job is done and you have your money.</p>
<p><a class="call" href="tel:{TEL}">Call James's team: {PHONE}</a></p></div></div></section>"""
     + happy_strip()
     + closings_wall()
     + '<section><div class="wrap"><p class="eyebrow">Our values</p><h2>What we stand for</h2><div class="grid3">'
     + "".join(f'<div class="box ic"><span class="hs-ic">{icon(IC[k])}</span><h3>{t}</h3><p>{d}</p></div>' for k, t, d in ABOUT_VALUES)
     + "</div></div></section>"
     + testimonials(4) + cta())

# ---------- CONTACT ----------
page("/contact-us/", "Contact Jax Cash Buyers | (904) 750-3565",
     "Contact Jax Cash Buyers in Jacksonville. Call (904) 750-3565 or send us a message about selling your house fast for cash.",
     hero("Let's Talk", "Questions about our process, foreclosure, an inherited house, or anything else? Call or send us a message.",
          [f"Call or text {PHONE}", "We reply quickly. Calls are fastest"])
     + f"""<section><div class="wrap grid2"><div><h2>Contact info</h2><p><b>Jax Cash Buyers</b><br>{ADDR['street']}<br>{ADDR['city']}, FL {ADDR['zip']}</p>
<p>Phone: <a href="tel:{TEL}">{PHONE}</a></p></div>
<div><h2>Good to know</h2><div style="display:flex;gap:18px;align-items:center;flex-wrap:wrap;margin-bottom:12px"><img src="/img/james-stallworth.jpg" alt="James Stallworth, owner of Jax Cash Buyers, holding a SOLD sign" width="200" height="200" loading="lazy" style="width:200px;height:200px;object-fit:cover;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.15)">
<p style="margin:0"><b>James Stallworth</b><br>Owner, Jax Cash Buyers<br>Local and veteran-owned</p></div>
<p>We'll never pressure you. Ask us anything, even just to make sure we're real people.</p></div></div></section>""")

# ---------- SITUATIONS ----------
from foreclosure_pages import FC_JAX_FAQS, FC_PAGES
def situation(slug, title, desc, h1, lead, bullets, body, extra="", schema=None, photo=True, cta_text=None):
    page(slug, title, desc, hero(h1, lead, bullets, photo=photo) + f'<section><div class="wrap" style="max-width:900px">{body}</div></section>'
         + extra + steps() + testimonials(2) + (cta(cta_text) if cta_text else cta()), schema=schema)


# County facts below come from each clerk's own website (checked 12/28/2026).
FC_COUNTY = {
    "Duval": ("the Duval County Courthouse, 501 W. Adams Street, in downtown Jacksonville", "duval.realforeclose.com", "https://www.duval.realforeclose.com", "Your notice of sale lists the exact date and time."),
    "Clay": ("the Clay County Courthouse, 825 N. Orange Avenue in Green Cove Springs", "clay.realforeclose.com", "https://www.clay.realforeclose.com", "Your notice of sale lists the exact date and time."),
    "Nassau": ("the Nassau County Clerk's office, 76347 Veterans Way in Yulee", "nassauclerk.realforeclose.com", "https://www.nassauclerk.realforeclose.com", "Your notice of sale lists the exact date and time."),
    "St. Johns": ("the Richard O. Watson Judicial Center, 4010 Lewis Speedway in St. Augustine", "saintjohns.realforeclose.com", "https://www.saintjohns.realforeclose.com", "The clerk holds sales on certain Thursdays at noon. Your notice of sale lists your date."),
}


def fc_timeline(county):
    court, site, url, when = FC_COUNTY[county]
    rows = [
        ("First missed payment", "Call your lender", "Late fees start and the calls and letters begin. This is when you have the most choices."),
        ("Days 1 to 120", "The window before a lawsuit", "Federal rules make most loan servicers wait until you're more than 120 days behind before starting a foreclosure. Ask for help in writing during this time."),
        ("After day 120", "The lawsuit", f"The lender files a case in {county} County and you're served with court papers. You generally have 20 days to answer. Don't ignore them."),
        ("Months later", "The judgment", "If the case isn't settled, a judge can sign a final judgment and set a sale date, generally 20 to 35 days out."),
        ("Sale day", "The online auction", f'{county} County foreclosure sales are held online at <a href="{url}" rel="noopener" target="_blank">{site}</a>. {when}'),
    ]
    cards = "".join(f'<li class="hs"><div class="step">{a}</div><h3>{b}</h3><p>{c}</p></li>' for a, b, c in rows)
    return (f'<section class="alt"><div class="wrap"><p class="eyebrow">Florida foreclosure timeline</p><h2>From first missed payment to auction in {county} County</h2>'
            f'<p class="intro">Every case moves at its own speed. The earlier you act, the more options you keep.</p><ol class="hsteps">{cards}</ol>'
            f'<p style="margin-top:20px">You can usually sell the house at any point before the auction, as long as the sale pays off what\'s owed or the lender agrees to take less.</p></div></section>')


def fc_faq(place, faqs):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    return (f'<section><div class="wrap" style="max-width:860px"><h2>Common questions about foreclosure in {place}</h2>{items}'
            f'<p style="color:var(--mute);font-size:15px">We\'re home buyers, not attorneys or credit counselors. This page is general information, not legal advice. Talk to a Florida attorney or a HUD-approved housing counselor about your case.</p></div></section>')


def fc_schema(faqs):
    strip = lambda a: re.sub(r"<[^>]+>", "", a)
    return [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}]


def fc_links(skip=None):
    li = "".join(f'<li><a href="/avoiding-foreclosure-{k}/">{v[0]}</a></li>' for k, v in FC_PAGES.items() if k != skip)
    if skip:
        li = '<li><a href="/avoiding-foreclosure/">Jacksonville</a></li>' + li
    return f'<section class="alt"><div class="wrap"><h2>Foreclosure help near you</h2><ul class="areas">{li}</ul></div></section>'''.rstrip("'")


situation("/avoiding-foreclosure/", "Stop Foreclosure in Jacksonville FL | Sell Before the Auction",
          "Facing foreclosure in Jacksonville? Learn your options and how a fast cash sale can protect your credit. Free, confidential help: (904) 750-3565.",
          "Facing Foreclosure in Jacksonville?", "You have more options than you think, and less time than you'd like. Let's look at them together.",
          ["Free, confidential review of your options", "We can often close before the sale date", "No fees. We pay closing costs"],
          """<h2>Your options when you're behind on payments</h2>
<p>Foreclosure can happen to anyone: a job loss, medical bills, a divorce or a rate change. What matters is acting early. In Florida, foreclosure goes through the courts, which takes time, but every month you wait means more fees and fewer options.</p>
<h3>1. Talk to your lender now</h3><p>Lenders would rather be paid than take a house. Ask about reinstatement, a repayment plan, forbearance or a loan modification.</p>
<h3>2. Get free housing counseling</h3><p>HUD-approved counselors can help for free. Be wary of anyone charging up-front fees to "save" your house.</p>
<h3>3. List the house, if you have time</h3><p>If you have equity and several months, listing may put more in your pocket.</p>
<h3>4. Sell fast for cash</h3><p>If time is short or the house needs work, we can make a cash offer and often close before the auction date. The sale pays off the loan, which can protect your credit from a completed foreclosure.</p>
<p>Every situation is different. Call us and we'll walk through it honestly, even if selling to us isn't the right answer.</p>""",
          extra=fc_timeline("Duval") + fc_faq("Jacksonville", FC_JAX_FAQS) + fc_links(), schema=fc_schema(FC_JAX_FAQS))

# One page per town. Each has its own local copy; don't clone one town's text to another (Google treats copies as doorway pages).
for key, (place, county, desc, lead, body, faqs) in FC_PAGES.items():
    court = FC_COUNTY[county][0]
    situation(f"/avoiding-foreclosure-{key}/", f"Avoiding Foreclosure in {place}, FL | Jax Cash Buyers"[:65], desc,
              f"Avoiding Foreclosure in {place}", lead,
              ["Free, confidential review of your options", "We buy as-is, with no repairs", "No fees. We pay closing costs"],
              body.replace("{COURT}", court), extra=fc_timeline(county) + fc_faq(place, faqs) + fc_links(key),
              schema=fc_schema(faqs), photo=(county == "Duval"), cta_text=f"Behind on payments in {place}? Let's talk.")

situation("/selling-inherited-home/", "Sell an Inherited House Fast in Jacksonville | As-Is Cash",
          "Inherited a house in Jacksonville? Sell it as-is for cash. No cleanout, no repairs, no fees. We work with heirs and estates. Call (904) 750-3565.",
          "Sell Your Inherited House in Jacksonville", "Skip the cleanout, repairs and months of carrying costs. We buy inherited houses as-is.",
          ["Leave the belongings behind", "Out-of-state heirs welcome", "We work with your attorney and title company"],
          """<h2>A simple way to settle an inherited house</h2>
<p>Inheriting a house often comes during a hard time, along with taxes, insurance, utilities and repairs, and sometimes several heirs to agree with. Many families don't have the time or money to fix it up and list it.</p>
<p>We buy inherited homes in any condition, full or empty. You don't need to clean out decades of belongings or fix anything. We coordinate with the estate's attorney and a local title company, and we can close quickly or wait until the estate is ready.</p>
<h3>Is probate required?</h3><p>Often, yes, before the house can be sold. See our <a href="/selling-house-during-probate/">probate page</a>. We can make an offer while probate is in progress and close when the court allows.</p>""")

situation("/selling-house-during-probate/", "Sell a House During Probate in Jacksonville FL | Cash Buyers",
          "Selling a probate house in Jacksonville? We buy probate properties as-is and work with personal representatives and attorneys. (904) 750-3565.",
          "Selling a House During Probate", "We help personal representatives sell estate property quickly and cleanly, in any condition.",
          ["Offer during probate, close when cleared", "As-is, no cleanout", "We work with your probate attorney"],
          """<h2>How a probate sale works with us</h2>
<p>In Florida, the personal representative usually needs authority from the court (Letters of Administration) before selling estate property. Some sales also need court approval. Your probate attorney will guide that part. We make it easy on the buying side.</p>
<ul><li>We can make a written offer early, so the estate knows its options.</li><li>We buy as-is, so the estate doesn't spend money on repairs or carrying costs.</li><li>We close through a local title company that handles probate sales regularly.</li></ul>
<p>We're not attorneys and don't give legal advice. Always check with the estate's lawyer.</p>""")

situation("/selling-home-during-divorce/", "Selling a House During Divorce in Jacksonville FL",
          "Need to sell your house during a divorce in Jacksonville? Get a fast, fair cash offer and a clean, simple sale so both sides can move on.",
          "Selling Your House During a Divorce", "A fast, neutral cash sale can make one of the hardest parts of a divorce simpler.",
          ["One offer, split as you agree", "No showings or repairs", "Close on a date that works for both"],
          """<h2>Why a cash sale helps</h2>
<p>Listing during a divorce means agreeing on an agent, a price, repairs, showings and every buyer's offer, sometimes for months. A direct cash sale cuts that down to one decision.</p>
<p>We give both owners the same clear written offer. If you both agree, a local title company handles closing and pays out the proceeds the way your agreement or court order says.</p>
<p>We're not attorneys. Check with your family law attorney about your situation.</p>""")

# ---------- CITY PAGES ----------
FC_CITY = {k: k.replace("saint-", "st-") for k in CITY_PAGES if k.replace("saint-", "st-") in FC_PAGES}
for key, (city, county, near) in CITY_PAGES.items():
    slug = f"/sell-my-house-fast-{key}/"
    page(slug, f"Sell My House Fast {city} FL | Jax Cash Buyers"[:65],
         f"Sell your {city}, FL house fast for cash. Fair as-is offer in 24 hours, no fees, close in as little as 7 days. Call (904) 750-3565.",
         hero(f"Sell Your House Fast in {city}, FL",
              f"We buy houses in {city} and across {county} County for cash, in any condition.",
              ["No repairs or cleaning", "No commissions or fees", "Close in as little as 7 days", f"Local buyers serving {county} County"], photo=(county == "Duval"))
         + f"""<section><div class="wrap" style="max-width:900px"><h2>We buy houses in {city}</h2>
<p>Need to sell a house in {city} without the hassle of listing? Jax Cash Buyers buys homes in {city}, {near[0]}, {near[1]}, {near[2]} and the rest of {county} County, as-is and for cash.</p>
<p>We help homeowners who are behind on payments, have inherited a house, are going through probate or divorce, are tired of being a landlord, or own a house that needs more repairs than they want to take on. Whatever the reason, you get one fair offer and a closing date you choose.</p>
<h3>Why {city} homeowners sell to us</h3>
<ul><li><b>Speed:</b> a written offer usually within 24 hours, and close in as little as 7 days.</li>
<li><b>As-is:</b> no repairs, no cleaning, no showings.</li><li><b>No costs:</b> no commissions, and we pay normal closing costs.</li>
<li><b>Certainty:</b> no buyer financing to fall through.</li></ul>
<p>Comparing options? See <a href="/compare/">selling to us vs. listing with an agent</a>.</p></div></section>"""
         + (f'<section><div class="wrap" style="max-width:900px"><h2>Behind on payments in {city}?</h2><p>See your options and the {county} County timeline on our page about <a href="/avoiding-foreclosure-{FC_CITY[key]}/">avoiding foreclosure in {city}</a>.</p></div></section>' if key in FC_CITY else "")
         + steps() + testimonials(2) + areas_block() + cta(f"Get a fair cash offer on your {city} house."))

# ---------- BLOG INDEX (GHL blog replaces this; kept for redirects/SEO) ----------
# GHL's blog element renders /blog/ itself; no page built here.

# ---------- THANK YOU ----------
page("/thank-you/", "Thank You | Jax Cash Buyers",
     "Thanks for reaching out to Jax Cash Buyers. We'll call you within 24 hours to go over your house.",
     f"""<section class="hero"><div class="wrap" style="display:block"><h1>Thanks! Here's what happens next</h1>
<p class="lead">We got your info. Someone from our team will call you within 24 hours to get a few more details so we can make you a fair cash offer.</p>
<a class="call" href="tel:{TEL}">Call us now: {PHONE}</a></div></section>
<section><div class="wrap" style="max-width:860px"><h2>Quick answers</h2>{faq_html}</div></section>""",
     robots="noindex,follow")

# ---------- STEP 2 (shown after the main form; motivated sellers fill this out) ----------
page("/step-2/", "One More Step | Jax Cash Buyers",
     "Tell us a little more about your house so we can make you a stronger cash offer, faster.",
     f"""<section class="hero"><div class="wrap" style="display:block;max-width:760px"><h1>Almost done! One more step</h1>
<p class="lead">We got your info. Answer a few quick questions about the house and we can get you a stronger, faster cash offer. It takes about 60 seconds.</p></div></section>
<section><div class="wrap" style="max-width:760px"><div class="card" id="offer"><h2>Tell Us About the House</h2>
<p class="sub">Everything stays confidential. No obligation.</p>
<div class="formslot">{{{{STEP2_EMBED}}}}</div>
<p class="sub" style="margin-top:10px">Rather talk it through? Call <a href="tel:{TEL}"><b>{PHONE}</b></a></p></div></div></section>""",
     robots="noindex,follow")

# ---------- LEGAL ----------
page("/privacy-policy/", "Privacy Policy | Jax Cash Buyers",
     "How Jax Cash Buyers collects, uses and protects your information on jaxcashbuyers.com, including text message consent and opt-out.",
     f"""<section><div class="wrap legal"><h1>Privacy Policy</h1><p><i>Effective date: November 11, 2026</i></p>
<p>Jax Cash Buyers ("we," "us," "our") operates jaxcashbuyers.com. This policy explains how we collect, use, and protect your information.</p>
<h3>Information We Collect</h3><p>When you fill out a form, call, text, or email us, we may collect your name, phone number, email address, property address, and any details you choose to share about a property. We may also collect basic website data such as browser type, pages visited, and IP address through cookies and analytics tools.</p>
<h3>How We Use Your Information</h3><p>We use your information to respond to your inquiries, evaluate your property and make you an offer, schedule appointments, send updates you have requested, and improve our website and services.</p>
<h3>Text Messaging</h3><p>If you provide your phone number and consent, we may send you text messages about your property, appointments, and your inquiry. Message frequency varies. Message and data rates may apply. Reply STOP to opt out at any time, or HELP for help. <b>Mobile phone numbers and SMS consent are never shared with or sold to third parties or affiliates for marketing purposes.</b></p>
<h3>Sharing Your Information</h3><p>We do not sell your personal information. We may share it only with service providers that help us run our business (such as our CRM, email, and website hosting providers), when required by law, or with your permission.</p>
<h3>Data Security</h3><p>We use reasonable measures to protect your information, but no method of transmission over the internet is 100% secure.</p>
<h3>Your Choices</h3><p>You may opt out of texts by replying STOP and out of emails by using the unsubscribe link. You may request that we update or delete your information by contacting us.</p>
<h3>Children's Privacy</h3><p>Our website is not intended for anyone under 18, and we do not knowingly collect information from children.</p>
<h3>Changes to This Policy</h3><p>We may update this policy from time to time. Changes will be posted on this page with a new effective date.</p>
<h3>Contact Us</h3><p>Jax Cash Buyers<br>{ADDR['street']}, {ADDR['city']}, FL {ADDR['zip']}<br><a href="tel:{TEL}">{PHONE}</a></p></div></section>""")

page("/terms-and-conditions/", "Terms and Conditions | Jax Cash Buyers",
     "Terms and conditions for using jaxcashbuyers.com and receiving communications from Jax Cash Buyers.",
     f"""<section><div class="wrap legal"><h1>Terms and Conditions</h1><p><i>Last updated: November 10, 2026</i></p>
<p>By using jaxcashbuyers.com you agree to these terms.</p>
<h3>No offer or advice</h3><p>Content on this site is general information, not legal, tax or financial advice. Any offer to buy your property is made only in a written agreement signed by both parties.</p>
<h3>We are buyers, not agents</h3><p>Jax Cash Buyers buys property directly and does not act as your real estate agent or broker.</p>
<h3>Communications</h3><p>By submitting your information you agree that we may contact you by phone, text and email about your property.</p>
<h3>Text messaging terms</h3><p>If you check the SMS consent box on our form, Jax Cash Buyers may text you at the number you provide about your property inquiry, offers and appointments. Message frequency varies. Message and data rates may apply. Reply STOP to opt out at any time; you will get one message confirming you are unsubscribed. Reply HELP for help, or call {PHONE}. Carriers are not liable for delayed or undelivered messages. Consent to receive texts is not a condition of any purchase. See our <a href="/privacy-policy/">Privacy Policy</a> for how we handle your information; mobile numbers and SMS consent are never shared with third parties or affiliates for marketing purposes.</p>
<h3>Limitation of liability</h3><p>This site is provided "as is." We are not liable for damages arising from its use.</p>
<h3>Contact</h3><p>Jax Cash Buyers<br>{ADDR['street']}, {ADDR['city']}, FL {ADDR['zip']}<br>{PHONE}</p></div></section>""")

# ---------- RESOURCES ----------
page("/resource-page/", "Home Seller Resources | Jacksonville Foreclosure & Selling Help",
     "Free resources for Jacksonville homeowners: foreclosure help, selling options, and guides to selling your house fast.",
     hero("Resources for Jacksonville Homeowners", "Helpful links and guides whether you're selling, behind on payments, or just weighing your options.",
          ["Foreclosure help", "Selling options compared", "Free, no obligation"], form=False)
     + """<section><div class="wrap" style="max-width:900px"><h2>Foreclosure help</h2>
<ul><li><a href="https://www.consumerfinance.gov/housing/" rel="noopener" target="_blank">CFPB: help for homeowners</a>, including how to find a HUD-approved housing counselor</li>
<li><a href="https://www.hud.gov/topics/avoiding_foreclosure" rel="noopener" target="_blank">HUD: avoiding foreclosure</a></li>
<li><a href="/avoiding-foreclosure/">Our guide to your foreclosure options</a></li></ul>
<h2>Selling your house</h2><ul><li><a href="/compare/">Selling to a cash buyer vs. listing with an agent</a></li><li><a href="/how-we-buy-houses/">How our process works</a></li>
<li><a href="/selling-inherited-home/">Selling an inherited house</a></li><li><a href="/selling-house-during-probate/">Selling during probate</a></li><li><a href="/blog/">Our blog</a></li></ul></div></section>""" + cta())


def main():
    os.makedirs(OUT, exist_ok=True)
    index = []
    for slug, (title, desc, body, schema, robots) in PAGES.items():
        head, body_html = shell(slug, title, desc, body, schema, robots)
        name = "home" if slug == "/" else slug.strip("/").replace("/", "_")
        with open(os.path.join(OUT, name + ".html"), "w") as f:
            f.write(f"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>\n{head}\n</head><body>\n{body_html}\n</body></html>")
        # GHL parts: head code + body custom code
        with open(os.path.join(OUT, name + ".ghl-body.html"), "w") as f:
            f.write(body_html)
        index.append({"slug": slug, "file": name, "title": title, "desc": desc, "robots": robots,
                      "schema": [BUSINESS_SCHEMA] + (schema or [])})
    with open(os.path.join(OUT, "index.json"), "w") as f:
        json.dump(index, f, indent=1)
    print(len(PAGES), "pages")


if __name__ == "__main__":
    main()
