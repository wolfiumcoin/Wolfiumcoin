#!/usr/bin/env python3
"""Builds the static site into ./site.  Edit CONFIG, then run: python3 build.py"""
import json
from html import escape
from pathlib import Path

# Everything in [brackets] still has to be filled in.
CONFIG = {
    "name": "Olga Rogers",
    "domain": "olgarogersrealtor.com",
    "brokerage": "LoKation Real Estate",  # Florida requires it in all advertising
    "title": "Licensed Real Estate Sales Associate (Florida)",
    "license": "[License #]",
    "phone": "[Phone]",
    "email": "[Email]",
    "address": "[Office address], Miami, FL",
    "form_endpoint": "",  # e.g. a form service URL; empty = opens the visitor's mail app
    "socials": {"Facebook": "", "Instagram": "", "LinkedIn": "", "YouTube": "", "TikTok": ""},
    "idx_url": "",  # IDX frame link from Flexmls/Matrix; when set it replaces all sample listings
    "demo_listings": True,  # set False once the MLS/IDX feed is connected
}
C = {k: (escape(v) if isinstance(v, str) else v) for k, v in CONFIG.items()}
OUT = Path(__file__).parent / "site"
if CONFIG["idx_url"]:
    C["demo_listings"] = False
SEARCH_LINK = '<p class="center"><a class="btn" href="listings.html">Search MLS Listings</a></p>'

COMMUNITIES = [
    ("Miami Beach", "miami-beach", "Ocean breezes, Art Deco streets and waterfront condos."),
    ("Brickell", "brickell", "High-rise living in the heart of Miami's financial district."),
    ("Coral Gables", "coral-gables", "Tree-lined boulevards and Mediterranean architecture."),
    ("Coconut Grove", "coconut-grove", "A leafy bayside village with a relaxed pace."),
    ("Aventura", "aventura", "Shopping, golf and marinas between Miami and Fort Lauderdale."),
]

NAV = [
    ("Home", "index.html", []),
    ("About", "about.html", []),
    ("Properties", "listings.html", [("Search", "listings.html"), ("Active", "listings.html?status=Active"), ("Sold", "listings.html?status=Sold")]),
    ("Communities", "communities.html", [(n, f"community-{s}.html") for n, s, _ in COMMUNITIES]),
    ("Buyers", "buyers.html", []),
    ("Sellers", "sellers.html", []),
    ("News", "news.html", []),
    ("Contact", "contact.html", []),
]

# Made-up sample data, replaced by the IDX feed later.
# city, street, price, beds, baths, sqft, type, zip, status
RAW = [
    ("Miami Beach", "100 Sample Bay Drive", 4850000, 5, 6, 4900, "Single Family", "33139", "Active"),
    ("Coral Gables", "220 Example Palm Avenue", 3295000, 5, 4, 4100, "Single Family", "33134", "Active"),
    ("Brickell", "300 Demo Tower Unit 4102", 1895000, 3, 3, 2150, "Condo", "33131", "Active"),
    ("Coconut Grove", "41 Sample Banyan Lane", 2450000, 4, 4, 3300, "Single Family", "33133", "Active"),
    ("Aventura", "55 Example Marina Way Unit 908", 815000, 2, 2, 1420, "Condo", "33180", "Active"),
    ("Miami Beach", "610 Demo Ocean Court Unit 7B", 1150000, 2, 2, 1310, "Condo", "33140", "Active"),
    ("Brickell", "77 Sample River Street Unit 1804", 689000, 1, 1, 820, "Condo", "33130", "Active"),
    ("Coral Gables", "808 Example Granada Terrace", 1575000, 3, 2, 2280, "Townhouse", "33146", "Active"),
    ("Coconut Grove", "915 Demo Hammock Road", 1290000, 3, 3, 1980, "Townhouse", "33133", "Active"),
    ("Aventura", "12 Sample Lakes Circle", 975000, 4, 3, 2450, "Townhouse", "33180", "Active"),
    ("Miami", "134 Example Little Grove Street", 735000, 3, 2, 1650, "Single Family", "33145", "Active"),
    ("Miami", "150 Demo Edgewater Unit 2205", 549000, 1, 2, 905, "Condo", "33137", "Active"),
    ("Miami Beach", "19 Sample Island Drive", 6200000, 6, 7, 6100, "Single Family", "33139", "Sold"),
    ("Coral Gables", "23 Example Cocoplum Way", 2100000, 4, 3, 3050, "Single Family", "33143", "Sold"),
    ("Brickell", "29 Demo Key Unit 3301", 925000, 2, 2, 1240, "Condo", "33131", "Sold"),
]
LISTINGS = [dict(zip(("city", "address", "price", "beds", "baths", "sqft", "type", "zip", "status"), r),
                 id=f"DEMO-{i+1:03d}", img=f"assets/img/home-{i % 6}.svg") for i, r in enumerate(RAW)]


def house(i):
    """Simple original illustration used where real photos will go."""
    sky = ["#9cc3d5", "#e8b89a", "#7fa9c4", "#c9b7d1", "#a8cfc4", "#f0cf9a"][i]
    if i % 2:  # tower
        body = '<rect x="300" y="120" width="200" height="380" fill="#f4efe6"/>' + "".join(
            f'<rect x="{318+c*45}" y="{142+r*42}" width="30" height="26" fill="#56707f"/>' for r in range(8) for c in range(4))
    else:  # villa
        body = ('<rect x="170" y="290" width="460" height="190" fill="#f4efe6"/><rect x="150" y="270" width="500" height="24" fill="#a0947b"/>'
                '<rect x="260" y="180" width="250" height="92" fill="#fbf8f2"/><rect x="245" y="166" width="280" height="18" fill="#a0947b"/>'
                + "".join(f'<rect x="{x}" y="330" width="80" height="100" fill="#56707f"/>' for x in (205, 310, 510))
                + '<rect x="415" y="350" width="60" height="130" fill="#8a6f4d"/>')
    palm = lambda x: (f'<path d="M{x} 500q14-130 0-220" stroke="#6d5a43" stroke-width="12" fill="none"/>'
                      f'<path d="M{x} 282q-55-35-92 8q48-18 92-8q-35-62-85-52q55 8 85 52q4-70 62-72q-48 22-62 72q48-40 94-5q-55-10-94 5" fill="#3f6b4f"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 560" preserveAspectRatio="xMidYMid slice">'
            f'<rect width="800" height="560" fill="{sky}"/><circle cx="640" cy="110" r="46" fill="#fff6dd"/>{body}{palm(105)}{palm(705)}'
            '<rect y="480" width="800" height="80" fill="#cbb893"/></svg>')


def money(n):
    return f"${n:,.0f}"


def card(l):
    return (f'<a class="card" href="listing.html?id={l["id"]}" style="background-image:url({l["img"]})">'
            f'<span class="badge">{l["status"]}</span><span class="info"><em>{l["address"]}, {l["city"]}, FL {l["zip"]}</em>'
            f'<strong>{money(l["price"])}</strong><small>{l["beds"]} Beds · {l["baths"]} Baths · {l["sqft"]:,} Sq Ft</small></span></a>')


def options(values, label="Any"):
    return f'<option value="">{label}</option>' + "".join(f'<option value="{v}">{t}</option>' for v, t in values)


def form(subject="Website inquiry"):
    return f'''<form class="contact" data-subject="{subject}">
<input name="first" placeholder="First Name" aria-label="First name" required><input name="last" placeholder="Last Name" aria-label="Last name" required>
<input name="phone" type="tel" placeholder="Phone" aria-label="Phone"><input name="email" type="email" placeholder="E-mail" aria-label="E-mail" required>
<textarea name="message" rows="4" placeholder="Message" aria-label="Message"></textarea><button class="btn">Submit</button><p class="form-note" role="status"></p></form>'''


def page(file, title, body, contact=True):
    nav = ""
    for label, href, sub in NAV:
        kids = "".join(f'<a href="{h}">{t}</a>' for t, h in sub)
        nav += f'<div class="item"><a href="{href}">{label}</a>{f"<div class=sub>{kids}</div>" if sub else ""}</div>'
    socials = "".join(f'<a href="{escape(u)}" rel="noopener">{n}</a>' for n, u in C["socials"].items() if u)
    demo = '<div class="demo">Preview — all properties shown are made-up samples, not real listings.</div>' if C["demo_listings"] else ""
    contact_block = f'<section class="section" id="contact"><h2><span>Get in</span> Touch</h2>{form()}</section>' if contact else ""
    noindex = '<meta name="robots" content="noindex">' if C["demo_listings"] else ""
    html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{C["name"]}, Miami, Florida real estate. Search homes and condos for sale.">
<link rel="canonical" href="https://{C["domain"]}/{"" if file == "index.html" else file}">{noindex}
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Julius+Sans+One&family=Playfair+Display&family=Lato:wght@300;400;700&display=swap">
<link rel="stylesheet" href="assets/style.css"></head><body>
{demo}<div class="topbar"><span>{C["phone"]}</span><span>{C["email"]}</span></div>
<header><a class="logo" href="index.html">{C["name"]}<small>{C["brokerage"]}</small></a>
<button class="burger" aria-label="Menu" aria-expanded="false">☰</button><nav>{nav}</nav></header>
<main>{body}{contact_block}</main>
<footer><div class="logo">{C["name"]}<small>{C["brokerage"]}</small></div>
<p>{C["name"]}, {C["title"]} · {C["license"]}<br>{C["brokerage"]}<br>{C["address"]}<br>{C["phone"]} · {C["email"]}</p>
<p class="socials">{socials}</p>
<p class="legal">Information on this website is for general purposes only, is deemed reliable but not guaranteed, and should be independently verified.
If you have difficulty accessing any content, please contact us so we can provide it in another format.</p>
<p class="legal">{C["name"]} and {C["brokerage"]} are committed to the letter and spirit of the federal Fair Housing Act and the Florida Fair Housing Act.
We do not discriminate on the basis of race, color, religion, sex, disability, familial status or national origin. Equal Housing Opportunity.</p>
<p class="legal">© 2026 {C["name"]}. All rights reserved. · <a href="privacy.html">Privacy Policy</a></p></footer>
<script>window.SITE={json.dumps({"email": CONFIG["email"], "endpoint": CONFIG["form_endpoint"]})}</script>
<script src="assets/listings.js"></script><script src="assets/app.js"></script></body></html>'''
    (OUT / file).write_text(html, encoding="utf-8")


def text_page(file, title, paragraphs, extra=""):
    body = f'<section class="banner"><h1>{title}</h1></section><section class="section prose">' + "".join(paragraphs) + extra + "</section>"
    page(file, f"{title} | {C['name']}", body)


def build():
    (OUT / "assets" / "img").mkdir(parents=True, exist_ok=True)
    for i in range(6):
        (OUT / f"assets/img/home-{i}.svg").write_text(house(i))
    (OUT / "assets/listings.js").write_text("window.LISTINGS=" + json.dumps(LISTINGS, indent=1) + ";\n")
    active = [l for l in LISTINGS if l["status"] == "Active"]
    cities = [(c, c) for c in sorted({l["city"] for l in LISTINGS})]
    nums = lambda top: [(n, f"{n}+") for n in range(1, top + 1)]
    tiles = "".join(f'<a class="tile" href="community-{s}.html" style="background-image:url(assets/img/home-{i}.svg)"><span>{n}<small>View</small></span></a>'
                    for i, (n, s, _) in enumerate(COMMUNITIES))

    home = f'''<section class="hero"><div><h1>Find your place in Miami</h1><p>Homes and condos across South Florida</p></div></section>
<form class="quick" action="listings.html" method="get"><h2>Quick Search</h2>
<label>Area / City<select name="city">{options(cities)}</select></label><label>Beds<select name="beds">{options(nums(5))}</select></label>
<label>Baths<select name="baths">{options(nums(5))}</select></label><label>Max Price<select name="max">{options([(v, money(v)) for v in (750000, 1000000, 2000000, 3000000, 5000000)])}</select></label>
<button class="btn">Search</button><a href="listings.html">Advanced Search</a></form>
<section class="cta"><a href="listings.html"><small>Find my</small>Dream Home</a><a href="sellers.html#valuation"><small>What is my</small>Property Value</a><a href="#contact"><small>Join our</small>Mailing List</a></section>
<section class="section meet"><div class="portrait">Photo of {C["name"]}</div><div><h2><span>Meet</span> {C["name"]}</h2>
<p class="kicker">Clear advice. Steady follow-through.</p><p>Buying or selling a home in Miami moves quickly. {C["name"]} helps you understand the market,
weigh your options and stay on top of every step, from the first showing to the closing table.</p><a class="btn" href="about.html">Learn More</a></div></section>
<section class="section"><h2><span>Featured</span> Properties</h2><div class="grid">{"".join(map(card, active[:6]))}</div><p class="center"><a class="btn" href="listings.html">View All Listings</a></p></section>
<section class="section"><h2><span>Featured</span> Communities</h2><div class="tiles">{tiles}</div></section>'''
    if C["idx_url"]:  # no sample data next to the live MLS search
        start, end = home.index('<form class="quick"'), home.index('<section class="cta">')
        home = home[:start] + SEARCH_LINK + home[end:]
        start, end = home.index('<section class="section"><h2><span>Featured</span> Properties'), home.index('<section class="section"><h2><span>Featured</span> Communities')
        home = home[:start] + home[end:]
    page("index.html", f"{C['name']} | Miami, FL Real Estate", home)

    zips = [(z, z) for z in sorted({l["zip"] for l in LISTINGS})]
    types = [(t, t) for t in sorted({l["type"] for l in LISTINGS})]
    listings = f'''<section class="banner"><h1>Listings</h1></section>
<section class="section"><form id="search" class="search">
<label class="wide">Keyword / MLS #<input name="q" placeholder="Address, city, or MLS #"></label>
<label>Status<select name="status">{options([("Active", "Active"), ("Sold", "Sold")])}</select></label>
<label>City<select name="city">{options(cities)}</select></label><label>Postal Code<select name="zip">{options(zips)}</select></label>
<label>Property Type<select name="type">{options(types)}</select></label>
<label>Min Price<input name="min" type="number" min="0" step="50000" placeholder="No Min"></label><label>Max Price<input name="max" type="number" min="0" step="50000" placeholder="No Max"></label>
<label>Beds<select name="beds">{options(nums(5))}</select></label><label>Baths<select name="baths">{options(nums(5))}</select></label>
<label>Sort<select name="sort"><option value="high">Price: High to Low</option><option value="low">Price: Low to High</option></select></label>
<button class="btn">Search</button><button type="reset" class="link">Reset</button></form>
<p id="count" role="status"></p><div id="results" class="grid"></div><div id="pager"></div></section>'''
    if C["idx_url"]:
        listings = f'<section class="banner"><h1>Listings</h1></section><iframe class="idx" src="{C["idx_url"]}" title="MLS property search"></iframe>'
    page("listings.html", f"Listings | {C['name']}", listings)
    page("listing.html", f"Property | {C['name']}", f'<section class="section" id="detail"></section><section class="section" id="contact"><h2><span>Ask about</span> this property</h2>{form("Property inquiry")}</section>', contact=False)

    text_page("about.html", "About", [f"<p>{C['name']} is a real estate sales associate with {C['brokerage']}, serving buyers, sellers and investors in Miami and South Florida.</p>",
                                      "<p>[Add Olga's own story here: experience, languages spoken, specialties and a photo.]</p>"])
    text_page("buyers.html", "Buyers", ["<p>A clear path to your new home:</p><ol><li><b>Talk.</b> Your goals, timing and budget.</li><li><b>Get pre-approved.</b> Know what you can offer.</li>"
                                        "<li><b>Tour.</b> A short list that fits.</li><li><b>Offer.</b> Price and terms backed by comparable sales.</li><li><b>Close.</b> Inspection, appraisal, title and keys.</li></ol>",
                                        '<p><a class="btn" href="listings.html">Start Searching</a></p>'])
    text_page("sellers.html", "Sellers", ["<p>Selling well starts with the right price and good presentation.</p><ol><li>Market analysis of comparable sales.</li><li>Preparation and staging advice.</li>"
                                          "<li>Photography and listing on the MLS.</li><li>Showings, offers and negotiation.</li><li>Closing.</li></ol>"],
              extra=f'<h2 id="valuation">What is my property worth?</h2><p>Send the address in the message field.</p>{form("Home valuation request")}')
    text_page("news.html", "News", ["<p>Market notes from " + C["name"] + " will appear here.</p>"])
    text_page("contact.html", "Contact", [f"<p>{C['phone']}<br>{C['email']}<br>{C['address']}</p>"])
    text_page("privacy.html", "Privacy Policy", ["<p>Details you send through a form on this site (name, phone, e-mail, message) are used only to answer your request. They are not sold.</p>",
                                                 "<p>This site loads fonts from Google Fonts, which receives your IP address. To have your details deleted, contact us.</p>"])
    all_tiles = f'<section class="banner"><h1>Communities</h1></section><section class="section"><div class="tiles">{tiles}</div></section>'
    page("communities.html", f"Communities | {C['name']}", all_tiles)
    for name, slug, blurb in COMMUNITIES:
        here = [l for l in active if l["city"] == name]
        page(f"community-{slug}.html", f"{name} Homes for Sale | {C['name']}",
             f'<section class="banner"><h1>{name}</h1><p>{blurb}</p></section><section class="section">' +
             (SEARCH_LINK if C["idx_url"] else f'<div class="grid">{"".join(map(card, here))}</div>') + '</section>')


if __name__ == "__main__":
    build()
    print("Built", len(list(OUT.glob("*.html"))), "pages")
