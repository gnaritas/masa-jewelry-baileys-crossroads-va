#!/usr/bin/env python3
"""Masa Jewelry (Bailey's Crossroads / Falls Church VA) — page generator, template v2, 2026-12-28 (card t_a3008add).

Facts sourced 2026-12-28 from: Annandale Today 2026-12-28 opening piece
(https://annandaletoday.com/jewelry-store-opens-in-baileys-crossroads/ — address,
Middle Eastern gold categories, Lebanon/Jordan/Turkey sourcing, former dry-cleaner
space, Dearborn Jewelry & Gold Factory offshoot tie, MI+TX stores, marketing
director Ahmed Suleiman), the shop's own Instagram @masajewelrydmv (bio: "Now open
in Falls church, VA / The largest middle eastern jewelry store in the DMV / By
Dearborn Jewelry & Gold Factory"; grand-opening post: Thursday Dec 24 2026 2pm,
5900-A Leesburg Pike, phone (703) 373-2362; 26 posts / 7,591 followers snapshot
2026-12-28), registry gp_card line 35219 (GBP pid ChIJ72b9B_Wzt4kRdHn1_8EaCko).
Unknown items omitted per rule 3: no hours, no prices, no owner names beyond the
press-named marketing director.
"""
import os, re

HOST = "https://masa-jewelry-baileys-crossroads-va.firstdayopen.com"
BIZ = "Masa Jewelry"
ADDR_LINE = "5900-A Leesburg Pike, Falls Church, VA 22041"
ADDR_FULL = "5900-A Leesburg Pike, Glen Forest Shopping Center, Falls Church (Bailey's Crossroads), VA 22041"
PHONE_DISPLAY = "(703) 373-2362"
_d = re.sub(r"\D", "", PHONE_DISPLAY)
assert len(_d) == 10, _d
PHONE_TEL = "+1" + _d
IG = "https://www.instagram.com/masajewelrydmv/"
MAP_EMBED = "https://google.com/maps?q=5900-A+Leesburg+Pike,+Falls+Church,+VA+22041&output=embed"
TODAY = "2026-12-28"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
os.makedirs(OUT, exist_ok=True)

NAV = """    <nav class="links" aria-label="Main">
      <a href="/">Home</a>
      <a href="/collections">Collections</a>
      <a href="/about">About</a>
      <a href="/contact">Visit</a>
    </nav>"""

MARK = """<svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><rect x="2" y="2" width="60" height="60" rx="14" fill="#181310"/><g transform="rotate(45 32 32)"><rect x="17" y="17" width="30" height="30" fill="#c9a227"/></g><rect x="17" y="17" width="30" height="30" fill="#c9a227"/><circle cx="32" cy="32" r="7" fill="#181310"/></svg>"""

FOOTER = """<footer class="site">
  <div class="wrap foot">
    <p class="fname"><b>Masa Jewelry</b> · Middle Eastern gold from Lebanon, Jordan and Turkey</p>
    <p class="fnap">5900-A Leesburg Pike, Falls Church, VA 22041 · <a href="tel:%s">%s</a> · <a href="%s">@masajewelrydmv</a></p>
    <p class="fnav"><a href="/collections">Collections</a> · <a href="/about">About</a> · <a href="/contact">Visit</a> · <a href="/privacy">Privacy</a></p>
  </div>
</footer>
</body></html>""" % (PHONE_TEL, PHONE_DISPLAY, IG)

HEAD_TMPL = """<!DOCTYPE html>
<!-- BUILT-{today} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="{desc}">
<link rel="canonical" href="{host}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{host}{path}">
<meta property="og:image" content="{host}/og.png">
<meta name="twitter:card" content="summary_large_image">
<title>{title}</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld}
</head><body>
<a class="skip" href="#top">Skip to content</a>
<header class="site" id="top">
  <div class="nav">
    <a class="brand" href="/">
      {mark}
      <span><b>Masa Jewelry</b><small>Bailey's Crossroads · Virginia</small></span>
    </a>
{nav}
  </div>
</header>
"""

def head(path, title, desc, ld_blocks):
    ld = "\n".join('<script type="application/ld+json">%s</script>' % b for b in ld_blocks)
    return HEAD_TMPL.format(today=TODAY, desc=desc, host=HOST, path=path,
                            title=title, ogtitle=title.replace("&amp;", "&"), ld=ld,
                            mark=MARK, nav=NAV)

def crumb(*items):
    els = [{"@type": "ListItem", "position": i + 1, "name": n, "item": HOST + p}
           for i, (n, p) in enumerate(items)]
    import json
    return json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList",
                       "itemListElement": els})

import json

CATS = [
    ("Necklaces", "Gold necklaces carried in the shop's Middle Eastern manner."),
    ("Chains", "Gold chains, from the same collections."),
    ("Rings", "Gold rings in the shop's Middle Eastern manner."),
    ("Bracelets", "Gold bracelets, from the same collections."),
    ("Earrings", "Gold earrings, from the same collections."),
    ("Pendants", "Gold pendants, from the same collections."),
]
CAT_GRID = "\n".join(
    '    <div class="card"><h3>%s</h3><p>%s</p></div>' % (n, d) for n, d in CATS)

# ---------------------------------------------------------------- index
IDX_DESC = ("Masa Jewelry is a Middle Eastern gold shop at 5900-A Leesburg Pike in "
            "Glen Forest Shopping Center, Falls Church (Bailey's Crossroads), VA — "
            "necklaces, rings, bracelets, earrings, pendants and chains from Lebanon, "
            "Jordan and Turkey. An offshoot of Dearborn Jewelry & Gold Factory.")
index_ld = [
    json.dumps({
        "@context": "https://schema.org", "@type": "JewelryStore",
        "name": "Masa Jewelry",
        "description": "Middle Eastern gold jewelry — necklaces, rings, bracelets, "
                       "earrings, pendants and chains from Lebanon, Jordan and Turkey. "
                       "An offshoot of Dearborn Jewelry & Gold Factory.",
        "address": {"@type": "PostalAddress", "streetAddress": "5900-A Leesburg Pike",
                    "addressLocality": "Falls Church", "addressRegion": "VA",
                    "postalCode": "22041", "addressCountry": "US"},
        "telephone": PHONE_TEL,
        "sameAs": [IG],
        "url": HOST + "/",
        "image": HOST + "/og.png"
    }),
    crumb(("Home", "/"))
]
index = head("/", "Middle Eastern Gold Jewelry — Masa Jewelry, Bailey's Crossroads VA", IDX_DESC, index_ld) + """
<section class="hero">
  <p class="kicker light">Glen Forest Shopping Center · Bailey's Crossroads, Virginia</p>
  <h1 class="wordmark">MASA<span>JEWELRY</span></h1>
  <p class="tagline">Middle Eastern gold — open in the DMV.</p>
  <p class="lede">Masa Jewelry opened on December 24, 2026 at 5900-A Leesburg Pike in the
  Glen Forest Shopping Center. The shop carries Middle Eastern gold — necklaces, rings,
  bracelets, earrings, pendants and chains — with pieces from Lebanon, Jordan and Turkey.
  It is an offshoot of Dearborn Jewelry &amp; Gold Factory.</p>
  <p class="btns">
    <a class="btn gold" href="/collections">Browse the collections</a>
    <a class="btn" href="/contact">Visit the shop</a>
  </p>
</section>

<section class="band first">
  <div class="wrap">
    <p class="kicker">Where the gold comes from</p>
    <h2>Lebanon · Jordan · Turkey</h2>
    <p class="lede bandlede">The shop's Middle Eastern gold draws on Lebanon, Jordan and Turkey —
    necklaces, chains, rings, bracelets, earrings and pendants, carried in one Falls Church store.</p>
""" + """
    <div class="grid">
""" + CAT_GRID + """
    </div>
    <p class="more">Current pieces ride on the shop's Instagram: <a href=""" + '"' + IG + '"' + """>@masajewelrydmv</a>.</p>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <p class="kicker">Part of the Dearborn family</p>
    <h2>An offshoot of Dearborn Jewelry &amp; Gold Factory</h2>
    <p class="lede bandlede">Masa Jewelry is an offshoot of Dearborn Jewelry &amp; Gold Factory, whose
    stores serve customers in Michigan and Texas. On Instagram the shop calls itself the largest
    Middle Eastern jewelry store in the DMV.</p>
    <p class="more"><a class="btn" href="/about">Read the story</a></p>
  </div>
</section>

<section class="band">
  <div class="wrap two">
    <div>
      <p class="kicker">Visit</p>
      <h2>Glen Forest Shopping Center</h2>
      <p>5900-A Leesburg Pike<br>Falls Church (Bailey's Crossroads), VA 22041<br>
      <a href="tel:%s">%s</a><br><a href="%s">@masajewelrydmv</a></p>
    </div>
    <div>
      <p class="kicker">Questions before you come?</p>
      <h2>Write to the shop</h2>
      <p>Ask about a piece, an occasion, or anything you want to see in the case.
      The note reaches the team watching this site.</p>
      <p class="more"><a class="btn gold" href="/contact">Open the contact page</a></p>
    </div>
  </div>
</section>
""" % (PHONE_TEL, PHONE_DISPLAY, IG) + FOOTER

# ---------------------------------------------------------------- collections
COLL_DESC = ("Gold collections at Masa Jewelry in Falls Church, VA: necklaces, chains, "
             "rings, bracelets, earrings and pendants in the shop's Middle Eastern manner, "
             "with gold from Lebanon, Jordan and Turkey.")
coll_ld = [
    json.dumps({"@context": "https://schema.org", "@type": "ItemList",
                "name": "Masa Jewelry gold collections",
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n}
                                    for i, (n, _) in enumerate(CATS)]}),
    crumb(("Home", "/"), ("Collections", "/collections"))
]
collections = head("/collections", "Gold Collections — Masa Jewelry, Bailey's Crossroads VA", COLL_DESC, coll_ld) + """
<section class="band first">
  <div class="wrap">
    <p class="kicker">What the shop carries</p>
    <h1 class="ptitle">Gold collections</h1>
    <p class="lede bandlede">Six lines of Middle Eastern gold, carried in the shop's manner and drawn
    from Lebanon, Jordan and Turkey. The shop's own words for its work on Instagram: Arabic gold,
    21K gold, bridal gold.</p>
    <div class="grid">
""" + CAT_GRID + """
    </div>
    <p class="more">
      <a class="btn gold" href="/necklaces-chains">Necklaces &amp; chains</a>
      <a class="btn" href="/rings-bracelets-earrings">Rings, bracelets &amp; earrings</a>
    </p>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <p class="kicker">See it in person</p>
    <h2>Everything lives at one address</h2>
    <p class="lede bandlede">5900-A Leesburg Pike, Glen Forest Shopping Center, Falls Church
    (Bailey's Crossroads), VA 22041. <a href="tel:%s">%s</a> or <a href="/contact">write to the shop</a>.</p>
  </div>
</section>
""" % (PHONE_TEL, PHONE_DISPLAY) + FOOTER

# ---------------------------------------------------------------- detail 1
D1_DESC = ("Gold necklaces and chains at Masa Jewelry in Falls Church, VA — Middle Eastern "
           "gold pieces from Lebanon, Jordan and Turkey, at 5900-A Leesburg Pike in Glen "
           "Forest Shopping Center.")
d1_ld = [
    json.dumps({"@context": "https://schema.org", "@type": "Service",
                "serviceType": "Gold necklaces and chains",
                "provider": {"@type": "JewelryStore", "name": "Masa Jewelry", "url": HOST + "/"},
                "areaServed": "Falls Church, VA"}),
    crumb(("Home", "/"), ("Collections", "/collections"), ("Necklaces & Chains", "/necklaces-chains"))
]
necklaces = head("/necklaces-chains", "Gold Necklaces & Chains — Masa Jewelry, Bailey's Crossroads VA", D1_DESC, d1_ld) + """
<section class="band first">
  <div class="wrap">
    <p class="kicker">Collections · Necklaces &amp; chains</p>
    <h1 class="ptitle">Gold necklaces &amp; chains</h1>
    <p class="lede bandlede">Necklaces and chains lead the shop's Middle Eastern manner — Arabic
    gold, one of the words the shop uses for its own work, drawn from Lebanon, Jordan and Turkey.
    The shop's Instagram feed carries reels of current work.</p>
    <p class="more"><a class="btn gold" href=""" + '"' + IG + '"' + """>@masajewelrydmv on Instagram</a></p>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <p class="kicker">Also in the case</p>
    <h2>Rings, bracelets, earrings, pendants</h2>
    <p class="lede bandlede">The same sourcing runs through the rest of the shop: rings, bracelets,
    earrings and pendants in gold. <a href="/rings-bracelets-earrings">See those lines</a>, or
    <a href="/contact">write to the shop</a> with what you're after.</p>
  </div>
</section>
""" + FOOTER

# ---------------------------------------------------------------- detail 2
D2_DESC = ("Gold rings, bracelets, earrings and pendants at Masa Jewelry in Falls Church, VA — "
           "Middle Eastern gold from Lebanon, Jordan and Turkey, at 5900-A Leesburg Pike.")
d2_ld = [
    json.dumps({"@context": "https://schema.org", "@type": "Service",
                "serviceType": "Gold rings, bracelets, earrings and pendants",
                "provider": {"@type": "JewelryStore", "name": "Masa Jewelry", "url": HOST + "/"},
                "areaServed": "Falls Church, VA"}),
    crumb(("Home", "/"), ("Collections", "/collections"), ("Rings, Bracelets & Earrings", "/rings-bracelets-earrings"))
]
rings = head("/rings-bracelets-earrings", "Rings, Bracelets & Earrings — Masa Jewelry, Falls Church VA", D2_DESC, d2_ld) + """
<section class="band first">
  <div class="wrap">
    <p class="kicker">Collections · Rings, bracelets &amp; earrings</p>
    <h1 class="ptitle">Rings, bracelets &amp; earrings</h1>
    <p class="lede bandlede">Beyond the necklaces: gold rings, bracelets, earrings and pendants,
    carried in the shop's Middle Eastern manner with gold from Lebanon, Jordan and Turkey.
    Bridal gold is one of the words the shop uses for its own work.</p>
    <p class="more"><a class="btn gold" href="/contact">Ask about a piece</a></p>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <p class="kicker">Also in the case</p>
    <h2>Necklaces &amp; chains first</h2>
    <p class="lede bandlede">Necklaces and chains lead the collections. <a href="/necklaces-chains">See that line</a>,
    or follow <a href=""" + '"' + IG + '"' + """>@masajewelrydmv</a> for current pieces.</p>
  </div>
</section>
""" + FOOTER

# ---------------------------------------------------------------- about
ABOUT_DESC = ("The story of Masa Jewelry: a Middle Eastern gold shop that opened December 24, 2026 "
              "at Glen Forest Shopping Center in Falls Church, VA — an offshoot of Dearborn Jewelry "
              "& Gold Factory of Michigan and Texas.")
faq = [
    ("What kind of jewelry does Masa Jewelry carry?",
     "Middle Eastern gold: necklaces, rings, bracelets, earrings, pendants and chains."),
    ("Where does the gold come from?",
     "Lebanon, Jordan and Turkey."),
    ("Is Masa Jewelry part of a larger group?",
     "Yes. It is an offshoot of Dearborn Jewelry & Gold Factory, which operates stores in "
     "Michigan and Texas."),
    ("Where is the shop?",
     "5900-A Leesburg Pike, Glen Forest Shopping Center, Falls Church (Bailey's Crossroads), "
     "VA 22041."),
]
about_ld = [
    json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q,
                                "acceptedAnswer": {"@type": "Answer", "text": a}}
                               for q, a in faq]}),
    crumb(("Home", "/"), ("About", "/about"))
]
faq_html = "\n".join('    <div class="card"><h3>%s</h3><p>%s</p></div>' % (q, a) for q, a in faq)
about = head("/about", "Our Story — Masa Jewelry, Bailey's Crossroads VA", ABOUT_DESC, about_ld) + """
<section class="band first">
  <div class="wrap">
    <p class="kicker">Our story</p>
    <h1 class="ptitle">From Dearborn's family to Bailey's Crossroads</h1>
    <p class="lede bandlede">Masa Jewelry opened on Thursday, December 24, 2026 at 5900-A Leesburg
    Pike in the Glen Forest Shopping Center — a space formerly occupied by a dry cleaner, per the
    opening coverage in Annandale Today. The shop is an offshoot of Dearborn Jewelry &amp; Gold
    Factory, which operates stores in Michigan and Texas.</p>
    <p class="lede bandlede">On Instagram the shop calls itself the largest Middle Eastern jewelry
    store in the DMV. As of December 28, 2026 its feed carried 26 posts and counted 7,591 followers.
    Ahmed Suleiman is the shop's marketing director, per the opening coverage.</p>
    <p class="more"><a class="btn gold" href=""" + '"' + IG + '"' + """>Follow @masajewelrydmv</a></p>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <p class="kicker">Quick answers</p>
    <h2>Questions the shop gets asked</h2>
    <div class="grid two">
""" + faq_html + """
    </div>
    <p class="more"><a class="btn" href="/contact">Write to the shop</a></p>
  </div>
</section>
""" + FOOTER

# ---------------------------------------------------------------- contact
CONTACT_DESC = ("Visit Masa Jewelry at 5900-A Leesburg Pike, Glen Forest Shopping Center, Falls "
                "Church (Bailey's Crossroads), VA 22041 — Middle Eastern gold from Lebanon, Jordan "
                "and Turkey. Call or write.")
contact_ld = [
    json.dumps({"@context": "https://schema.org", "@type": "ContactPage",
                "name": "Visit Masa Jewelry", "url": HOST + "/contact"}),
    crumb(("Home", "/"), ("Visit", "/contact"))
]
contact = head("/contact", "Visit Us — Masa Jewelry, Bailey's Crossroads VA", CONTACT_DESC, contact_ld) + ("""
<section class="band first">
  <div class="wrap">
    <p class="kicker">Visit · Write · Call</p>
    <h1 class="ptitle">Write to the shop</h1>
    <p class="lede bandlede">Question about a piece, an occasion, or something you want to see in
    the case? Send it over — a note lands with the team watching this site and gets to the shop.
    For anything urgent, call <a href="tel:%s">%s</a>.</p>
    <form class="cform" method="post" action="/contact">
      <label>Your name<input name="name" required maxlength="120" autocomplete="name"></label>
      <label>Phone (optional)<input name="phone" maxlength="60" autocomplete="tel"></label>
      <label>Email (optional)<input name="email" type="email" maxlength="120" autocomplete="email"></label>
      <label>What's this about?
        <select name="kind">
          <option value="question">A question</option>
          <option value="feedback">Feedback</option>
          <option value="other">Something else</option>
        </select>
      </label>
      <label>Your message<textarea name="message" rows="6" required maxlength="4000"></textarea></label>
      <button class="btn gold" type="submit">Send it</button>
    </form>
    <p class="note">Prefer social? <a href=""" + '"' + IG + '"' + """>Instagram</a> reaches the shop
    directly. The store is at 5900-A Leesburg Pike, Glen Forest Shopping Center, Falls Church
    (Bailey's Crossroads), VA 22041.</p>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <p class="kicker">On the map</p>
    <h2>Glen Forest Shopping Center</h2>
    <iframe class="map" title="Map to Masa Jewelry, 5900-A Leesburg Pike, Falls Church VA"
      src=""" + '"' + MAP_EMBED + '"' + """
      width="100%%" height="380" style="border:0;border-radius:14px"></iframe>
  </div>
</section>
""") % (PHONE_TEL, PHONE_DISPLAY) + FOOTER

# ---------------------------------------------------------------- privacy
PRIV_DESC = ("Privacy note for the Masa Jewelry website: what the contact form collects, where it "
             "goes, and what this site does not track.")
privacy_ld = [crumb(("Home", "/"), ("Privacy", "/privacy"))]
privacy = head("/privacy", "Privacy — Masa Jewelry", PRIV_DESC, privacy_ld) + """
<section class="band first">
  <div class="wrap">
    <p class="kicker">Privacy</p>
    <h1 class="ptitle">What this site keeps</h1>
    <p class="lede bandlede">The contact form collects your name and message (required) plus optional
    phone and email, and relays them by email so the shop's team can answer. Nothing else is
    collected: this site sets no cookies, runs no analytics, and carries no third-party trackers.
    Links to the shop's Instagram open Instagram's own site under its own privacy terms.</p>
    <p class="lede bandlede">Questions about this note? Use the <a href="/contact">contact page</a>.</p>
  </div>
</section>
""" + FOOTER

# ---------------------------------------------------------------- thanks
thanks = head("/thanks", "Thank You — Masa Jewelry",
              "Thanks for writing to Masa Jewelry — the note is on its way to the shop's team.",
              [crumb(("Home", "/"), ("Thanks", "/thanks"))]) + """
<section class="band first">
  <div class="wrap">
    <p class="kicker">Sent</p>
    <h1 class="ptitle">Thank you — your note is on its way.</h1>
    <p class="lede bandlede">The team watching this site reads every message and follows up. For
    anything urgent, call <a href="tel:%s">%s</a>.</p>
    <p class="more"><a class="btn gold" href="/">Back to the front page</a></p>
  </div>
</section>
""" % (PHONE_TEL, PHONE_DISPLAY) + FOOTER

# ---------------------------------------------------------------- 404
nf = head("/404", "Page Not Found — Masa Jewelry",
          "That page isn't here. Masa Jewelry — Middle Eastern gold at 5900-A Leesburg Pike, "
          "Falls Church, VA.", [crumb(("Home", "/"), ("Page not found", "/404"))]) + """
<section class="band first">
  <div class="wrap">
    <p class="kicker">Lost</p>
    <h1 class="ptitle">That page isn't here.</h1>
    <p class="lede bandlede">Masa Jewelry — Middle Eastern gold at 5900-A Leesburg Pike, Glen Forest
    Shopping Center, Falls Church, VA. Try the <a href="/collections">collections</a>, or
    <a href="/contact">write to the shop</a>.</p>
    <p class="more"><a class="btn gold" href="/">Back to the front page</a></p>
  </div>
</section>
""" + FOOTER

PAGES = {
    "index.html": index,
    "collections.html": collections,
    "necklaces-chains.html": necklaces,
    "rings-bracelets-earrings.html": rings,
    "about.html": about,
    "contact.html": contact,
    "privacy.html": privacy,
    "thanks.html": thanks,
    "404.html": nf,
}
for fn, doc in PAGES.items():
    with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
        f.write(doc)

CORE = ["/", "/collections", "/necklaces-chains", "/rings-bracelets-earrings",
        "/about", "/contact", "/privacy"]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in CORE:
    sm.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>" % (HOST, p, TODAY))
sm.append("</urlset>")
open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")

open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % HOST)

open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8").write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect x="2" y="2" width="60" height="60" rx="14" fill="#181310"/>'
    '<g transform="rotate(45 32 32)"><rect x="17" y="17" width="30" height="30" fill="#c9a227"/></g>'
    '<rect x="17" y="17" width="30" height="30" fill="#c9a227"/>'
    '<circle cx="32" cy="32" r="7" fill="#181310"/></svg>')

print("wrote %d pages + sitemap + robots + favicon to %s" % (len(PAGES), OUT))
