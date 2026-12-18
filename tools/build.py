#!/usr/bin/env python3
"""Builds every HTML page of urbansportsadda.com from one place.
Run:  python3 tools/build.py   (from the repo root)"""
import json, os, re, html
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.urbansportsadda.com"
PHONE_D, PHONE_T, WA = "+91 99995 75042", "+919999575042", "919999575042"
EMAIL = "urbansportsadda@gmail.com"
INSTA = "https://www.instagram.com/urbansportsadda.gurugram/"
ADDR = "Near AIPL Joy Square, Sector-63A, Kadarpur, Gurugram, Haryana 122098"
MAPS = "https://maps.google.com/?cid=16852166316088139731"
MAP_EMBED = "https://maps.google.com/maps?q=Urban+Sports+Adda+near+AIPL+Joy+Square+Sector+63A+Kadarpur+Gurugram&z=16&output=embed"
GA = "GTM-PPLZN2Q8"
HOURS = "6:00 AM – 11:00 PM"
e = html.escape

CSS = open(os.path.join(ROOT, "tools/site.css")).read()
CSS = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
CSS = re.sub(r"\s*\n\s*", "", CSS)

I = {  # inline icons
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.2-.2-.5-.3z"/></svg>',
 "call": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "star": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
 "play": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>',
 "shuttle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="7" cy="17" r="3"/><path d="m9 15 9-9M10 11l3-6 6 6-6 3"/></svg>',
 "paddle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><ellipse cx="10" cy="9" rx="6" ry="6.5" transform="rotate(-35 10 9)"/><path d="m14 14 6 6"/><circle cx="19" cy="5" r="1.6" fill="currentColor"/></svg>',
}

def pic(name, alt, widths=(480, 960), sizes="100vw", cls="", eager=False, w=960, h=540):
    srcset = ", ".join(f"/assets/img/{name}-{x}.webp {x}w" for x in widths)
    fallback = f"/assets/img/{name}-{max(widths)}.jpg"
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture><source type="image/webp" srcset="{srcset}" sizes="{sizes}">'
            f'<img{c} src="{fallback}" alt="{e(alt)}" width="{w}" height="{h}" {load}></picture>')

def wa_link(text):
    return f"https://wa.me/{WA}?text={quote(text)}"

SPORTS = ["360° Box Cricket", "Football", "Pickleball", "Badminton", "Basketball", "Paddleball", "RC Car Racing", "Corporate event", "Birthday party"]

def head(title, desc, url, image, extra_schema, preload=""):
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#000000">
<meta name="google-site-verification" content="-yR6b7Q7aVyj_3AkSeJBESOenTgdWSc7JQ6rxxoWpf0">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Urban Sports Adda">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/icon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<link rel="preload" href="/assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
{preload}<style>{CSS}</style>
{extra_schema}
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());</script>
<script async src="https://www.googletagmanager.com/gtm.js?id={GA}"></script>
<script src="/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="logo" href="/" aria-label="Urban Sports Adda home"><img src="/assets/img/logo-480.webp" srcset="/assets/img/logo-480.webp 480w, /assets/img/logo-960.webp 960w" sizes="230px" alt="Urban Sports Adda" width="225" height="26"></a>
<nav class="nav" id="nav" aria-label="Main">
<a href="/#sports">Sports</a><a href="/#events">Events &amp; parties</a><a href="/#cafe">Café</a><a href="/#visit">Visit</a>
</nav>
<button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav">{I['menu']}</button>
<a class="btn btn-y" href="#book" data-book="">Book a slot</a>
</div></header>
<main id="main">
"""

def schema_tag(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"

def footer():
    links = "".join(f'<li><a href="/{p["slug"]}">{e(p["nav"])} in Gurugram</a></li>' for p in PAGES)
    opts = "".join(f"<option>{e(s)}</option>" for s in SPORTS)
    return f"""</main>
<footer class="foot"><div class="wrap foot-grid">
<div><img src="/assets/img/logo-480.webp" alt="Urban Sports Adda" width="190" height="22" loading="lazy">
<p>Multi-sport arena off Golf Course Extension Road. Open every day, {HOURS}.</p>
<p>{e(ADDR)}<br><a href="tel:{PHONE_T}">{PHONE_D}</a> &nbsp; <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h2 class="fh">Play</h2><ul>{links}</ul></div>
<div><h2 class="fh">Visit</h2><ul><li><a href="{MAPS}" target="_blank" rel="noopener">Directions on Google Maps</a></li><li><a href="{wa_link('Hi Urban Sports Adda!')}" target="_blank" rel="noopener">WhatsApp us</a></li><li><a href="{INSTA}" target="_blank" rel="noopener">Instagram</a></li></ul></div>
</div><div class="wrap"><p style="margin-top:32px">© 2026 Urban Sports Adda</p></div></footer>
<div class="dock"><a class="btn btn-o" href="tel:{PHONE_T}">{I['call']}Call</a><a class="btn btn-y" href="#book" data-book="">{I['wa']}Book on WhatsApp</a></div>
<dialog id="book" aria-labelledby="bookTitle"><form class="sheet" id="bookForm">
<button type="button" class="x" aria-label="Close">×</button>
<h2 class="display" id="bookTitle">Book a slot</h2>
<p>Send your request on WhatsApp. We reply with available slots and prices.</p>
<label for="f-sport">What do you want to book?</label><select id="f-sport" name="sport">{opts}</select>
<label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required>
<div class="two"><div><label for="f-date">Date</label><input id="f-date" name="date" type="date"></div><div><label for="f-time">Time</label><input id="f-time" name="time" type="time"></div></div>
<label for="f-players">Number of players</label><input id="f-players" name="players" type="number" min="1" max="200" inputmode="numeric">
<button class="btn" type="submit">{I['wa']}Send on WhatsApp</button>
</form></dialog>
</body>
</html>
"""

# ---------------- service pages ----------------
PAGES = [
 dict(slug="box-cricket-gurugram", nav="Box Cricket", sport="360° Box Cricket", img="cricket",
  title="Box Cricket in Gurugram | 360° Box Cricket, Sector 63A – Urban Sports Adda",
  desc="Book 360° box cricket in Sector 63A, Gurugram near AIPL Joy Square & Golf Course Extension Road. Floodlit, café, parking. Open 6 AM–11 PM. Call +91 99995 75042.",
  h1=["360° box cricket", "in Gurugram"],
  intro="Our round, fully netted box means every shot is in play — no fetching the ball, no dead overs. Floodlit for night games, with a café and parking on site.",
  points=[("Hit in every direction", "The 360° round box keeps the ball in play from every angle, so matches stay fast and high-scoring."),
          ("Night matches", "Floodlights for after-work games, open until 11 PM every day."),
          ("A visit from Irfan Pathan", "Former India all-rounder Irfan Pathan visited Urban Sports Adda. We were honoured to host him."),
          ("Café between innings", "Burgers, wraps, shakes and cold coffee at the in-house Urban Café.")],
  faqs=[("Where can I play box cricket near Golf Course Extension Road?", "Urban Sports Adda is near AIPL Joy Square, Sector-63A, Kadarpur, Gurugram — just off Golf Course Extension Road and close to Sectors 58, 62, 65 and 66."),
        ("What are the box cricket timings?", "We are open every day from 6:00 AM to 11:00 PM."),
        ("How do I book a box cricket slot?", "Tap Book on WhatsApp with your date and time, or call +91 99995 75042."),
        ("Can we organise a cricket tournament for our office?", "Yes. We run corporate box cricket tournaments and team outings. Message us on WhatsApp with your date and team size.")]),
 dict(slug="pickleball-gurugram", nav="Pickleball", sport="Pickleball", img="pickleball",
  title="Pickleball Court in Gurugram | Sector 63A – Urban Sports Adda",
  desc="Play pickleball in Gurugram at Urban Sports Adda, Sector 63A near AIPL Joy Square. Beginners welcome, floodlit courts, café & parking. Book: +91 99995 75042.",
  h1=["Pickleball courts", "in Gurugram"],
  intro="Pickleball is easy to learn and hard to put down. Book a court in Sector 63A for doubles with friends, family or colleagues — morning or night.",
  points=[("Easy for beginners", "A small court and light paddle mean most new players are rallying within minutes."),
          ("Built for doubles", "Perfect for friends, couples and office groups of four."),
          ("6 AM to 11 PM", "Play before work or after it, every day of the week."),
          ("More sports next door", "Combine pickleball with box cricket, badminton or paddleball at the same venue.")],
  faqs=[("Where can I play pickleball near Sector 63A Gurugram?", "At Urban Sports Adda, near AIPL Joy Square, Sector-63A, Kadarpur, Gurugram 122098."),
        ("Is pickleball good for beginners?", "Yes. It is one of the easiest racquet sports to pick up, for all ages."),
        ("How do I book a pickleball court?", "Send your preferred date and time on WhatsApp, or call +91 99995 75042.")]),
 dict(slug="football-turf-gurugram", nav="Football", sport="Football", img="cricket",
  title="Football Turf in Gurugram | Book Turf in Sector 63A – Urban Sports Adda",
  desc="Book a football turf in Gurugram at Urban Sports Adda, Sector 63A near Golf Course Extension Road. Floodlit, café & parking. Open 6 AM–11 PM. +91 99995 75042.",
  h1=["Football turf", "in Gurugram"],
  intro="Bring your squad for a game on the floodlit turf in Sector 63A — easy to reach from Golf Course Extension Road, with a café for the post-match refuel.",
  points=[("Floodlit turf", "Evening and night games until 11 PM."),
          ("Easy to reach", "Near AIPL Joy Square, just off Golf Course Extension Road."),
          ("Leagues and tournaments", "Weekly games, office leagues and friendly tournaments."),
          ("Refuel after the match", "Burgers, wraps, shakes and juices at the in-house café.")],
  faqs=[("Where is the football turf near Golf Course Extension Road?", "Urban Sports Adda, near AIPL Joy Square, Sector-63A, Kadarpur, Gurugram 122098."),
        ("How do I book the football turf?", "Message us on WhatsApp or call +91 99995 75042."),
        ("Can we host a football tournament?", "Yes. Share your date and number of teams on WhatsApp and we will set it up.")]),
 dict(slug="badminton-court-gurugram", nav="Badminton", sport="Badminton", img="hero-poster",
  title="Badminton Court in Gurugram | Sector 63A – Urban Sports Adda",
  desc="Book a badminton court in Gurugram at Urban Sports Adda, Sector 63A near AIPL Joy Square. Open 6 AM–11 PM, café & parking. Book: +91 99995 75042.",
  h1=["Badminton courts", "in Gurugram"],
  intro="Singles or doubles, early morning or late evening — book a badminton court near Golf Course Extension Road, open every day from 6 AM to 11 PM.",
  points=[("Open 6 AM to 11 PM", "Seven days a week."),
          ("All levels welcome", "From weekend players to regulars."),
          ("Central location", "Near AIPL Joy Square, close to Sectors 58, 62, 65 and 66."),
          ("Café and parking", "Everything you need on site.")],
  faqs=[("Where can I play badminton near Sector 63A Gurugram?", "At Urban Sports Adda, near AIPL Joy Square, Sector-63A, Kadarpur, Gurugram 122098."),
        ("How do I book a badminton court?", "Message us on WhatsApp or call +91 99995 75042.")]),
 dict(slug="corporate-events-gurugram", nav="Corporate Events", sport="Corporate event", img="cricket",
  title="Corporate Team Outing & Sports Events Venue in Gurugram – Urban Sports Adda",
  desc="Plan a corporate team outing, sports day or tournament in Gurugram. 7 sports, café & parking at Urban Sports Adda, Sector 63A. Enquire on WhatsApp: +91 99995 75042.",
  h1=["Corporate team outings", "in Gurugram"],
  intro="Take the team out of the office and onto the field. We run managed sports days, tournaments and team outings with seven sports and food at one venue.",
  points=[("Seven sports, one venue", "Box cricket, football, badminton, pickleball, basketball, paddleball and RC car racing."),
          ("Tournaments run for you", "Fixtures, umpiring and on-ground coordination for teams of any size."),
          ("Food sorted", "Snacks, meals and drinks from the in-house café."),
          ("Close to offices", "Near Golf Course Extension Road, easy from Golf Course Road and Sohna Road.")],
  faqs=[("Can Urban Sports Adda host a corporate team outing?", "Yes. We host team outings, tournaments and sports days. Message us on WhatsApp with your date and group size."),
        ("Which activities are available for corporate groups?", "Box cricket, football, badminton, pickleball, basketball, paddleball, RC car racing and the in-house café.")]),
 dict(slug="birthday-party-venue-gurugram", nav="Birthday Parties", sport="Birthday party", img="rc-racing",
  title="Birthday Party Venue in Gurugram | Sports Birthday Parties – Urban Sports Adda",
  desc="Host an active birthday party in Gurugram for kids or adults — RC car racing, box cricket, pickleball & café at Urban Sports Adda, Sector 63A. Enquire: +91 99995 75042.",
  h1=["Sports birthday parties", "in Gurugram"],
  intro="Skip the party hall. Celebrate with RC car racing, box cricket, basketball and more — for kids and adults, with food from our café.",
  points=[("Kids and adults", "Active parties for children, teens and grown-ups."),
          ("Games everyone loves", "RC car racing, box cricket, basketball, pickleball and paddleball."),
          ("Party food", "Pizzas, burgers, fries, shakes and desserts from the café."),
          ("Easy for guests", "Near AIPL Joy Square, with parking at the venue.")],
  faqs=[("Can I host a kids' birthday party at Urban Sports Adda?", "Yes. Message us on WhatsApp with the date, number of guests and age group."),
        ("Is food available for birthday parties?", "Yes — the café serves pizzas, burgers, wraps, shakes, juices and desserts.")]),
]

BIZ = json.load(open(os.path.join(ROOT, "tools/business.json")))

def business():
    b = dict(BIZ)
    b["logo"] = SITE + "/assets/img/icon-512.png"
    b["image"] = [SITE + "/assets/img/cricket-960.jpg", SITE + "/assets/img/pickleball-480.jpg", SITE + "/assets/img/rc-racing-960.jpg"]
    b["sameAs"] = [INSTA, MAPS]
    b["hasMap"] = MAPS
    return b

def faq_html(faqs):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def tape(lines):
    return "".join(f'<span class="tape-line"><span class="tape">{e(l)}</span></span>' for l in lines)

def visit_block():
    return f"""<section id="visit"><div class="wrap visit">
<div><h2 class="display">{tape(["Find the adda"])}</h2>
<ul class="contact" style="margin-top:28px">
<li><small>Address</small>{e(ADDR)}</li>
<li><small>Open every day</small>{HOURS}</li>
<li><small>Call or WhatsApp</small><a href="tel:{PHONE_T}">{PHONE_D}</a></li>
<li><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<div class="btns"><a class="btn btn-y" href="{MAPS}" target="_blank" rel="noopener">{I['pin']}Get directions</a><a class="btn btn-o" href="{INSTA}" target="_blank" rel="noopener">Instagram</a></div></div>
<div class="map"><button class="btn btn-y" data-src="{MAP_EMBED}">Show map</button></div>
</div></section>"""

def service_page(p):
    url = f"{SITE}/{p['slug']}"
    schema = schema_tag({"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": " ".join(p["h1"]), "serviceType": p["sport"], "url": url, "description": p["desc"],
         "areaServed": {"@type": "City", "name": "Gurugram"}, "provider": {"@id": SITE + "/#business"}},
        business(),
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": p["nav"], "item": url}]},
        {k: v for k, v in faq_schema(p["faqs"]).items() if k != "@context"}]})
    W = {"hero-poster": ((480, 960), 1280, 720), "pickleball": ((480, 816), 816, 464), "cricket": ((480, 960), 1280, 960), "rc-racing": ((480, 960), 1280, 853)}
    ws, w, h = W[p["img"]]
    img = pic(p["img"], f"{p['sport']} at Urban Sports Adda, Gurugram", widths=ws, eager=True, w=w, h=h)
    reasons = "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in p["points"])
    others = "".join(f'<li><a href="/{o["slug"]}">{e(o["nav"])}</a></li>' for o in PAGES if o is not p)
    pre = '<link rel="preload" as="image" type="image/webp" imagesrcset="' + ", ".join(f"/assets/img/{p['img']}-{x}.webp {x}w" for x in ws) + '" imagesizes="100vw">\n'
    out = head(p["title"], p["desc"], url, f"{SITE}/assets/img/{p['img']}-{max(ws)}.jpg", schema, pre)
    if p["slug"] == "birthday-party-venue-gurugram":
        img = '<video class="bvid" autoplay muted loop playsinline preload="metadata" poster="/assets/img/birthday-poster.jpg" aria-label="Kids birthday party at Urban Sports Adda, Gurugram"><source src="/assets/video/birthday-party.mp4" type="video/mp4"></video>'
    out += f"""<section class="page-hero">{img}<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / {e(p['nav'])}</nav>
<h1 class="display">{tape(p['h1'])}</h1>
<p class="lead" style="margin:22px 0 28px">{e(p['intro'])}</p>
<div class="btns"><a class="btn btn-y" href="#book" data-book="{e(p['sport'])}">{I['wa']}Book on WhatsApp</a><a class="btn btn-o" href="tel:{PHONE_T}">{I['call']}{PHONE_D}</a></div>
</div></section>
<section style="padding-top:24px"><div class="wrap"><h2 class="display" style="margin-bottom:28px">{tape(['Why play here'])}</h2><ul class="reasons">{reasons}</ul></div></section>
<section class="faq" style="padding-top:0"><div class="wrap"><h2 class="display" style="margin-bottom:24px">{tape(['Questions'])}</h2>{faq_html(p['faqs'])}</div></section>
{visit_block()}
<section style="padding-top:0"><div class="wrap"><h2 style="font-size:24px;margin:0 0 16px">More at Urban Sports Adda</h2><ul class="chips"><li><a href="/">All sports</a></li>{others}</ul></div></section>
"""
    return out + footer()

# ---------------- home ----------------
HOME_FAQ = [
 ("Where is Urban Sports Adda?", "Near AIPL Joy Square, Sector-63A, Kadarpur, Gurugram, Haryana 122098 — just off Golf Course Extension Road."),
 ("What are the timings?", "Open every day from 6:00 AM to 11:00 PM."),
 ("Which sports can I play?", "360° box cricket, football, pickleball, badminton, basketball, paddleball and RC car racing, plus an in-house café."),
 ("How do I book?", "Tap Book on WhatsApp and send your date and time, or call +91 99995 75042. We reply with available slots and prices."),
 ("Can I host a corporate event or birthday party?", "Yes. We host team outings, tournaments and birthday parties for kids and adults. Message us with your date and group size."),
 ("Is there parking?", "Yes, parking is available at the venue."),
]

def home():
    title = "Urban Sports Adda | Box Cricket, Pickleball & Football in Sector 63A, Gurugram"
    desc = "Box cricket, pickleball, football, badminton & RC racing in Sector 63A, Gurugram near AIPL Joy Square. Open 6 AM–11 PM. Corporate events & parties. Call +91 99995 75042."
    schema = schema_tag(dict(business(), **{"@context": "https://schema.org"})) + schema_tag(faq_schema(HOME_FAQ))
    pre = '<link rel="preload" as="image" type="image/webp" imagesrcset="/assets/img/hero-poster-480.webp 480w, /assets/img/hero-poster-960.webp 960w" imagesizes="100vw">\n'
    hero_img = pic("hero-poster", "Basketball game on the outdoor court at Urban Sports Adda, Gurugram", widths=(480, 960), eager=True, w=1280, h=720)
    def row(name, line, slug=None, img=None, icon=None, book=None):
        t = f'<img class="thumb" src="/assets/img/{img}-480.webp" alt="" width="84" height="84" loading="lazy" decoding="async">' if img else f'<span class="ph">{I[icon]}</span>'
        n = f'<a href="/{slug}">{e(name)}</a>' if slug else e(name)
        return f'<li class="row">{t}<div><h3>{n}</h3><p>{e(line)}</p></div><button class="mini" data-book="{e(book or name)}">Book</button></li>'
    rows = "".join([
        row("Pickleball", "Floodlit courts, easy for first-timers.", "pickleball-gurugram", img="pickleball"),
        row("Football", "Shares the round arena with box cricket.", "football-turf-gurugram", img="cricket"),
        row("Badminton", "Singles and doubles, morning to night.", "badminton-court-gurugram", icon="shuttle"),
        row("Basketball", "Full outdoor court with a painted key.", img="basketball"),
        row("Paddleball", "Fast, social and easy to pick up.", icon="paddle"),
        row("RC car racing", "A proper off-road track with ramps and berms.", img="rc-racing", book="RC Car Racing"),
    ])
    menu = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in [
        ("Loaded fries", "Crispy, cheesy"), ("Gourmet burgers", "Stacked high"), ("Wraps", "Quick and filling"), ("Pizzas", "Hot, made to share"),
        ("Fresh juices", "Cold-pressed energy"), ("Protein shakes", "After the game"), ("Cold coffee", "Chilled and creamy"), ("Desserts", "For the winners")])
    out = head(title, desc, SITE + "/", SITE + "/assets/img/cricket-960.jpg", schema, pre)
    out += f"""<section class="hero" style="padding:0"><div class="hero-media">{hero_img}
<video muted loop playsinline preload="none" aria-hidden="true" data-src="/assets/video/hero-irfan-960.mp4" data-src-sm="/assets/video/hero-irfan-640.mp4"></video></div>
<div class="wrap">
<h1 class="display"><span class="tape-line"><span class="tape">Seven sports.</span></span><span class="tape-line"><span class="tape">One adda.</span></span></h1>
<p class="lead">Box cricket, pickleball, football, badminton, basketball, paddleball and RC car racing near AIPL Joy Square, Sector 63A, Gurugram.</p>
<div class="btns"><a class="btn btn-y" href="#book" data-book="">{I['wa']}Book on WhatsApp</a><a class="btn btn-o" href="tel:{PHONE_T}">{I['call']}{PHONE_D}</a></div>
<ul class="facts"><li>{I['clock']}<span><strong>Open daily</strong> {HOURS}</span></li><li>{I['star']}<span><strong>4.7 on Google</strong> from 31 reviews</span></li><li>{I['pin']}<span><strong>Sector 63A</strong>, off Golf Course Extension Road</span></li></ul>
</div></section>

<section id="sports"><div class="wrap">
<div class="sec-head"><h2 class="display">{tape(['Pick your game'])}</h2><p>Every court is floodlit and bookable by the hour. Tap Book and we confirm the slot on WhatsApp.</p></div>
<div class="board">
<article class="flagship">{pic('cricket', '360 degree round box cricket arena at Urban Sports Adda', widths=(480, 960), sizes='(max-width:900px) 100vw, 600px', w=960, h=720)}
<div class="in"><h3><a href="/box-cricket-gurugram" style="text-decoration:none">360° box cricket</a></h3><p>Our round, fully netted box keeps every shot in play. The format everyone asks for, and the reason most teams come back.</p>
<div class="btns"><button class="btn btn-y" data-book="360° Box Cricket">Book box cricket</button><a class="btn btn-o" href="/box-cricket-gurugram">Details</a></div></div></article>
<ul class="rows">{rows}</ul>
</div></div></section>

<section class="band" id="events"><div class="wrap">
<h2 class="display">{tape(['Bring the whole', 'office. Or the', 'whole class.'])}</h2>
<p class="lead" style="margin-top:22px">Managed sports days, tournaments and birthday parties, with food from our café. Tell us the date and headcount and we plan the rest.</p>
<div class="duo">
<article class="offer">{pic('cricket', 'Corporate team at Urban Sports Adda', widths=(480, 960), sizes='(max-width:820px) 100vw, 560px', w=960, h=540)}<div class="in"><h3>Corporate team outings</h3>
<ul><li>Box cricket and football tournaments, run end to end</li><li>Seven sports for mixed groups and skill levels</li><li>Meals and drinks for the whole team</li></ul>
<div class="btns"><button class="btn btn-y" data-book="Corporate event">Plan an outing</button><a class="btn btn-o" href="/corporate-events-gurugram">Details</a></div></div></article>
<article class="offer"><video class="bvid" autoplay muted loop playsinline preload="metadata" poster="/assets/img/birthday-poster.jpg" aria-label="Birthday party at Urban Sports Adda"><source src="/assets/video/birthday-party.mp4" type="video/mp4"></video><div class="in"><h3>Birthday parties</h3>
<ul><li>RC car racing, box cricket and basketball</li><li>For kids, teens and adults</li><li>Pizzas, burgers and shakes for the guests</li></ul>
<div class="btns"><button class="btn btn-y" data-book="Birthday party">Plan a party</button><a class="btn btn-o" href="/birthday-party-venue-gurugram">Details</a></div></div></article>
</div></div></section>

<section id="star"><div class="wrap star">
<div class="star-media">{pic('irfan-pathan', 'Irfan Pathan at Urban Sports Adda', widths=(480,), sizes='380px', w=480, h=853)}
<button class="play" data-video="/assets/video/irfan-pathan.mp4">{I['play']}Watch the visit</button></div>
<div><h2 class="display">{tape(['Irfan Pathan', 'visited the Adda'])}</h2>
<p class="lead" style="margin-top:22px">The former India all-rounder dropped by to see the Adda for himself. We were honoured to host him.</p>
<ul class="numbers"><li><b>301</b><span>international wickets</span></li><li><b>2,821</b><span>international runs</span></li><li><b>173</b><span>international matches</span></li></ul></div>
</div></section>

<section class="paper" id="cafe"><div class="wrap">
<div class="sec-head"><h2 class="display">{tape(['Urban Café'])}</h2><p>Order between games or after them. Everything is made fresh at the venue.</p></div>
<ul class="menu">{menu}</ul></div></section>

<section class="faq"><div class="wrap"><h2 class="display" style="margin-bottom:24px">{tape(['Questions'])}</h2>{faq_html(HOME_FAQ)}</div></section>
{visit_block()}
"""
    return out + footer()

def page404():
    out = head("Page not found | Urban Sports Adda Gurugram", "This page doesn't exist. Book box cricket, pickleball and more at Urban Sports Adda, Gurugram.", SITE + "/404", SITE + "/assets/img/cricket-960.jpg", "")
    out = out.replace('content="index, follow, max-image-preview:large"', 'content="noindex"')
    out += f"""<section class="page-hero"><div class="wrap"><h1 class="display">{tape(['Wrong court'])}</h1>
<p class="lead" style="margin:22px 0 28px">This page doesn't exist. Here's where to go instead.</p>
<div class="btns"><a class="btn btn-y" href="/">Go to the homepage</a><a class="btn btn-o" href="/box-cricket-gurugram">Box cricket</a></div></div></section>"""
    return out + footer()

if __name__ == "__main__":
    open(os.path.join(ROOT, "index.html"), "w").write(home())
    for p in PAGES:
        open(os.path.join(ROOT, p["slug"] + ".html"), "w").write(service_page(p))
    open(os.path.join(ROOT, "404.html"), "w").write(page404())
    import shutil; shutil.copy(os.path.join(ROOT, "tools/site.js"), os.path.join(ROOT, "site.js"))
    print("built", 2 + len(PAGES), "pages")
