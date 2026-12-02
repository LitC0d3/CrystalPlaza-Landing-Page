"""Generates the static Crystal Plaza site.

Run:  python _src/build.py
Writes plain HTML into the project root. The HTML files are the deliverable; this
script only keeps the shared header/footer and content in one place.
"""
import html
from urllib.parse import quote
import json
import re
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "_src", "data")
E = html.escape

def load(name):
    with open(os.path.join(DATA, name), encoding="utf8") as f:
        return json.load(f)

# ------------------------------------------------------------------ icons
ICONS = {
    "arrow": '<path d="M4 12h16M14 6l6 6-6 6"/>',
    "out": '<path d="M7 17 17 7M8 7h9v9"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "left": '<path d="m15 6-6 6 6 6"/>',
    "right": '<path d="m9 6 6 6-6 6"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "menu": '<path d="M3 8h18M3 16h18"/>',
    "check": '<path d="m5 12 4.5 4.5L19 7"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3 7 9 6 9-6"/>',
    "alert": '<circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5v.01"/>',
    "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5v.01"/>',
    "tiktok": '<path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5M14 3c.5 2.6 2.4 4.5 5 5"/>',
    "pinterest": '<circle cx="12" cy="12" r="9"/><path d="M11 8.5c3-1 5.5.5 5 3.5-.4 2.3-2.5 3.5-4.3 2.4M11.5 10 9 20"/>',
    "youtube": '<rect x="2.5" y="5.5" width="19" height="13" rx="3"/><path d="m10 9.5 5 2.5-5 2.5z"/>',
}
def icon(name, label=None):
    a = f'role="img" aria-label="{E(label)}"' if label else 'aria-hidden="true"'
    return f'<svg class="icon" viewBox="0 0 24 24" {a}>{ICONS[name]}</svg>'

# ------------------------------------------------------------------ data
PHONE = "(973) 992-8100"
PHONE_HREF = "tel:+19739928100"
EMAIL = "events@crystalplaza.com"
# Public address of the site once it is live: used for link previews, Google and the sitemap.
SITE_URL = "https://www.crystalplaza.com"
ADDRESS = {"street": "305 W Northfield Rd", "city": "Livingston", "region": "NJ", "zip": "07039"}
SOCIAL = [
    ("instagram", "Instagram", "https://www.instagram.com/crystalplaza/"),
    ("tiktok", "TikTok", "https://www.tiktok.com/@crystalplazanj?lang=en"),
    ("pinterest", "Pinterest", "https://www.pinterest.com/crystalplazanj/"),
    ("youtube", "YouTube", "https://www.youtube.com/channel/UCYNYKus_80f1aSpkwTh_RVg"),
]
NAV = [("venue.html", "Venue"), ("services.html", "Services"), ("gallery.html", "Gallery"),
       ("vendors.html", "Vendors"), ("journal.html", "Journal"), ("contact.html", "Contact")]

EVENT_TYPES = ["Wedding", "Bar/Bat Mitzvah", "Fundraiser", "Gala", "Holiday Party", "Meeting", "Film/TV Shoot", "Other"]
GUESTS = ["100-125", "125-150", "150-175", "175-200", "200-225", "225-250", "250-275", "275-300", "300-325", "325-350", "350-380 (max)"]
CATERING = ["Crystal Plaza Onsite Catering", "Kosher Catering", "South Asian Catering", "Other"]
BUDGET = ["$150 - $200pp", "$200 - $250pp", "$250 - $300pp", "$300 - $350pp", "$350 - $400pp", "$400pp +"]
HEARD = ["Family/Friend", "Past Guest", "Google", "Instagram", "Facebook", "Tik Tok", "Wedding Wire", "The Knot", "New Jersey Bride", "Other"]

ROOMS = load("rooms.json")
SERVICES = load("services.json")
VENDORS = load("vendors.json")
POSTS = load("posts.json")
GCAP = {1: 'The Mansion · Front entrance', 2: 'Grand Ballroom', 3: 'The Penthouse', 4: 'The Mansion · Chandelier', 10: 'The Atrium', 13: 'The Mansion · Front entrance', 17: 'The Mansion · Palladian doors', 21: 'The Atrium', 26: 'The Mansion · Palladian doors', 32: 'The Atrium', 40: 'The Grounds', 47: 'Grand Ballroom', 48: 'The Mansion · Palladian doors', 55: 'The Mansion · Palladian doors', 56: 'Grand Ballroom', 57: 'The Mansion · Palladian doors', 60: 'The Grounds'}
def _saturation(path):
    import colorsys
    from PIL import Image
    im = Image.open(path).convert("RGB").resize((48, 48))
    px = list(im.getdata())
    return sum(colorsys.rgb_to_hsv(*[c / 255 for c in p])[1] for p in px) / len(px)

_GDIR = os.path.join(ROOT, "assets", "img", "gallery")
# colour photographs lead; natively black-and-white frames follow
_UPLOADS = load("gallery.json") if os.path.exists(os.path.join(ROOT, "_src", "data", "gallery.json")) else []
UPLOAD_CAP = {u["file"]: u.get("caption") or "Wedding · Crystal Plaza" for u in _UPLOADS}
_up_order = [u["file"] for u in sorted(_UPLOADS, key=lambda u: u.get("added", ""), reverse=True)]
_SAT = {f: _saturation(os.path.join(_GDIR, f)) for f in os.listdir(_GDIR) if f.endswith(".webp")}
# newest uploads lead; then colour photographs; natively black-and-white frames follow
GALLERY = [f for f in _up_order if f in _SAT] + sorted((f for f in _SAT if f not in UPLOAD_CAP), key=lambda f: (_SAT[f] < 0.08, f))
IG_FALLBACK = sorted(_SAT, key=lambda f: -_SAT[f])[:6]
INSTAGRAM = "https://www.instagram.com/crystalplaza/"

# ------------------------------------------------------------------ shell
def head(title, desc, pre, current=None, path="index.html", share="assets/img/share/crystal-plaza.jpg"):
    nav = "".join(
        f'<li><a href="{pre}{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">{base_tag(path)}
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#F6F5F2">
<link rel="icon" href="{pre}assets/brand/favicon.png">
<link rel="apple-touch-icon" href="{pre}assets/brand/apple-touch-icon.png">
<link rel="canonical" href="{canonical(path)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Crystal Plaza">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical(path)}">
<meta property="og:image" content="{SITE_URL}/{share}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">{schema(path)}
<link rel="preload" href="{pre}assets/fonts/bodoni-moda.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/css/site.css">
<script>
(function(d){{var h=d.documentElement;h.classList.add("js");
h.classList.add(matchMedia("(prefers-reduced-motion: reduce)").matches?"calm":"motion");
var home=/(^|[/])(index[.]html)?$/.test(location.pathname),seen=false;
try{{seen=!!sessionStorage.getItem("cp-seen");}}catch(e){{}}
if(home||!seen)h.classList.add("is-loading");
setTimeout(function(){{h.classList.add("is-ready");h.classList.remove("is-loading");}},5000);}})(document);
</script>
<script src="{pre}assets/js/site.js" defer></script>
</head>
<body>
<div class="preloader" aria-hidden="true"><div class="preloader__mark"><img class="preloader__crest" src="{pre}assets/brand/crest.webp" alt="" width="708" height="912"><img class="preloader__word" src="{pre}assets/brand/logo.png" alt="" width="1500" height="147"><span class="preloader__rule"></span><span class="preloader__line">Livingston, New Jersey</span></div></div>
<a class="skip" href="#main">Skip to content</a>
""", nav

def base_tag(path):
    if path != "404.html":
        return ""
    return """
<script>if(location.protocol!=="file:")document.write('<base href="/">')</script>"""

def canonical(path):
    return SITE_URL + "/" + ("" if path == "index.html" else path)

def schema(path):
    if path != "index.html":
        return ""
    data = {
        "@context": "https://schema.org", "@type": "EventVenue", "name": "Crystal Plaza",
        "description": "A historic mansion turned wedding and event venue in Livingston, New Jersey.",
        "url": SITE_URL + "/", "telephone": PHONE, "email": EMAIL,
        "image": SITE_URL + "/assets/img/share/crystal-plaza.jpg",
        "address": {"@type": "PostalAddress", "streetAddress": ADDRESS["street"], "addressLocality": ADDRESS["city"],
                    "addressRegion": ADDRESS["region"], "postalCode": ADDRESS["zip"], "addressCountry": "US"},
        "sameAs": [u for _, _, u in SOCIAL],
    }
    return '\n<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"

def share_image(src, name):
    """1200x630 JPEG for link previews (WhatsApp, Instagram DMs, Facebook, iMessage)."""
    from PIL import Image, ImageOps
    out = os.path.join(ROOT, "assets", "img", "share", name + ".jpg")
    if not os.path.exists(out):
        os.makedirs(os.path.dirname(out), exist_ok=True)
        im = ImageOps.fit(Image.open(os.path.join(ROOT, src)).convert("RGB"), (1200, 630), Image.LANCZOS, centering=(.5, .45))
        im.save(out, "JPEG", quality=86, optimize=True, progressive=True)
        with open(out + ".json", "w", encoding="utf8") as f:
            json.dump({"prompt": f"Sourced, not generated: crop of the Crystal Plaza photograph {src} (from the client's own website crystalplaza.com, used with the owner's authorization) for link previews.",
                       "createdAt": "2026-12-02T18:00:00Z"}, f, indent=2)
    return f"assets/img/share/{name}.jpg"

def running_head(pre, nav):
    return f"""<header class="head">
  <div class="head__in">
    <a class="head__logo" href="{pre}index.html"><img src="{pre}assets/brand/logo.png" alt="Crystal Plaza" width="1500" height="147"></a>
    <nav aria-label="Main"><ul class="nav">{nav}</ul></nav>
    <a class="btn" href="{pre}contact.html">Book your event</a>
    <button class="menu-btn" type="button" data-open-menu aria-expanded="false" aria-controls="drawer">{icon("menu", "Open menu")}</button>
  </div>
</header>
"""

def drawer(pre):
    links = "".join(f'<li><a href="{pre}{h}">{t}</a></li>' for h, t in [("index.html", "Home")] + NAV)
    return f"""<div class="drawer on-ink" id="drawer" aria-hidden="true" inert>
  <div class="drawer__top"><img src="{pre}assets/brand/logo.png" alt="Crystal Plaza" width="1500" height="147"><button type="button" data-close-menu>{icon("close", "Close menu")}</button></div>
  <ul>{links}</ul>
  <a class="btn btn--paper" href="{pre}contact.html">Book your event {icon("arrow")}</a>
  <div class="drawer__meta"><a href="{PHONE_HREF}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>Livingston, New Jersey</span></div>
</div>
"""

def footer(pre):
    social = "".join(f'<a href="{u}" target="_blank" rel="noopener">{icon(i, n)}</a>' for i, n, u in SOCIAL)
    rooms = "".join(f'<li><a href="{pre}venue/{r["slug"]}.html">{E(r["name"])}</a></li>' for r in ROOMS)
    return f"""<footer class="foot on-ink">
  <img class="foot__logo" src="{pre}assets/brand/logo.png" alt="Crystal Plaza" width="1500" height="147" loading="lazy">
  <div class="foot__grid">
    <div>
      <h2>About</h2>
      <p>Crystal Plaza brings elegance and continued excellence to every event, one at a time. Based in Livingston, NJ.</p>
      <div class="social">{social}</div>
    </div>
    <div><h2>The rooms</h2><ul>{rooms}</ul></div>
    <div><h2>Explore</h2><ul><li><a href="{pre}services.html">Services</a></li><li><a href="{pre}gallery.html">Gallery</a></li><li><a href="{pre}vendors.html">Vendors</a></li><li><a href="{pre}journal.html">Journal</a></li></ul></div>
    <div><h2>Contact</h2><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{PHONE_HREF}">{PHONE}</a></li><li><a href="{pre}contact.html">Book your event</a></li></ul></div>
  </div>
  <div class="foot__base">
    <span>&copy; Crystal Plaza 2026</span>
    <a class="foot__group" href="https://crystalplazagroup.com/" target="_blank" rel="noopener"><img src="{pre}assets/brand/cpg-logo-light.png" alt="" width="249" height="291" loading="lazy">A Crystal Plaza Group company</a>
  </div>
</footer>
"""

PAGES = []
NL = chr(10)
def page(path, title, desc, body, current=None, chrome=True, lightbox=False, share=None, index=True):
    depth = path.count("/")
    pre = "../" * depth
    share_rel = share_image(share, os.path.splitext(os.path.basename(path))[0]) if share else share_image("assets/img/home/08.webp", "crystal-plaza")
    top, nav = head(title, desc, pre, current, path, share_rel)
    if index:
        PAGES.append(path)
    out = top
    if chrome:
        out += running_head(pre, nav)
    out += drawer(pre)
    out += f'<main id="main">\n{body(pre, nav)}\n</main>\n'
    out += footer(pre)
    if path != "contact.html":
        out += f'''<nav class="actionbar" aria-label="Quick contact"><a href="{PHONE_HREF}">{icon("phone")}Call</a><a href="{pre}contact.html">Schedule a tour {icon("arrow")}</a></nav>
'''
    if lightbox:
        out += f"""<div class="lb" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer" aria-hidden="true">
  <div class="lb__bar"><span class="lb__count label num"></span><button type="button" class="lb__close">{icon("close", "Close")}</button></div>
  <button type="button" class="lb__prev">{icon("left", "Previous photo")}</button>
  <div class="lb__img"></div>
  <button type="button" class="lb__next">{icon("right", "Next photo")}</button>
  <div class="lb__cap"></div>
</div>
"""
    out += "</body>\n</html>\n"
    out = responsive(out)
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf8", newline="\n") as f:
        f.write(out)
    print("wrote", path)

_COL = {}
def _colour(src):
    if src not in _COL:
        _COL[src] = _saturation(os.path.join(ROOT, src))
    return _COL[src]

# ------------------------------------------------------------------ responsive images
# Every photograph has a large web master (assets/img/<folder>/NN.webp) and a small
# variant (assets/img/<folder>/sm/NN.webp). The browser picks the one its slot needs.
_DIM = {}
def _width(rel):
    if rel not in _DIM:
        from PIL import Image
        f = os.path.join(ROOT, rel)
        _DIM[rel] = Image.open(f).size[0] if os.path.exists(f) else None
    return _DIM[rel]

_IMG_RE = re.compile(r'<img ([^>]*?)src="((?:\.\./)*)(assets/img/([a-z-]+)/(\d+)\.webp)"([^>]*)>')

def _sizes(ctx, tag):
    near = ctx[-400:]
    if "cover__photo" in tag:
        return "(max-width: 860px) 100vw, 61vw"
    if '<li><a href="' in ctx[-260:] and 'class="ig"' in ctx[-2000:]:
        return "(max-width: 640px) 50vw, (max-width: 1100px) 33vw, 17vw"
    if 'class="fig"><button' in near and "/gallery/" in tag:
        return "(max-width: 640px) 100vw, (max-width: 1100px) 50vw, 25vw"
    if "story__plate" in near:
        return "(max-width: 860px) 86vw, 72vw"
    if "data-fader" in ctx[-1400:] or "svc__plate" in near:
        return "(max-width: 860px) 100vw, 60vw"
    if 'class="fig is-wide' in near:
        return "100vw"
    if 'class="fig ' in near or "inquiry__aside" in near or 'class="fig wipe"' in near or "celebrations__plates" in ctx[-800:]:
        return "(max-width: 860px) 100vw, 50vw"
    if "contents__plate" in ctx[-1200:] or "closing__plate" in near:
        return "(max-width: 860px) 100vw, 45vw"
    return "100vw"

def responsive(html):
    def sub(m):
        tag = m.group(0)
        if "srcset=" in tag:
            return tag
        attrs, pre, rel, folder, num, rest = m.groups()
        small_rel = f"assets/img/{folder}/sm/{num}.webp"
        big, small = _width(rel), _width(small_rel)
        if not big or not small or small >= big:
            return tag
        ctx = html[max(0, m.start() - 4000):m.start()]
        return (f'<img {attrs}src="{pre}{rel}" srcset="{pre}{small_rel} {small}w, {pre}{rel} {big}w" '
                f'sizes="{_sizes(ctx, tag)}"{rest}>')
    return _IMG_RE.sub(sub, html)

# ------------------------------------------------------------------ components
def tally(r, cls=""):
    cells = ""
    for label, key in (("Size", "size"), ("Guests", "guests"), ("Where", "where")):
        v = r["tally"].get(key)
        cells += f'<div><dt>{label}</dt><dd{" class=\"is-open\"" if not v else ""}>{E(v) if v else "On request"}</dd></div>'
    return f'<dl class="tally {cls}">{cells}</dl>'

def spec_line(r):
    t = r["tally"]
    return " · ".join(x for x in (t.get("size"), ("Up to " + t["guests"].replace("Up to ", "")) if t.get("guests") else None, t.get("where")) if x)

def contents(pre, heading="The rooms", sub="Six rooms, one house"):
    items, figs = "", ""
    for i, r in enumerate(ROOMS):
        items += f'''<li class="citem{" is-active" if i == 0 else ""}"><a href="{pre}venue/{r["slug"]}.html"><span class="citem__no num">No. {i+1:02d}</span><span><span class="citem__name">{E(r["name"])}</span><span class="citem__spec">{E(spec_line(r))}</span></span></a></li>'''
        figs += f'''<figure class="{"is-shown" if i == 0 else ""}"><img src="{pre}{r["cover"]}" alt="{E(r["cover_alt"])}" loading="lazy" width="1086" height="724"><figcaption>No. {i+1:02d} · {E(r["name"])}</figcaption></figure>'''
    return f'''<section class="section on-ink" aria-labelledby="contents-h">
  <div class="wrap contents" data-contents>
    <div>
      <div class="contents__head"><h2 class="display d-m" id="contents-h">{heading}</h2><span class="folio">{sub}</span></div>
      <ol>{items}</ol>
    </div>
    <div class="contents__plate">{figs}</div>
  </div>
</section>'''

def next_spread(pre, r, i):
    return f'''<a class="next on-ink" href="{pre}venue/{r["slug"]}.html">
  <div class="next__text"><span><span class="display d-l" style="display:block">{E(r["name"])}</span><span class="folio" style="display:block;margin-top:16px">Next · No. {i+1:02d} of 06</span></span><span class="link">Turn the page {icon("arrow")}</span></div>
  <div class="next__plate"><img src="{pre}{r["cover"]}" alt="{E(r["cover_alt"])}" loading="lazy" width="1086" height="724"></div>
</a>'''

def opener_text(folio, title, intro, extra=""):  # folio kept for call compatibility; not rendered above the title
    return f'''<section class="opener--text">
  <div class="wrap">
    <div><h1 class="display d-xl">{title}</h1></div>
    <div>{intro}{extra}</div>
  </div>
</section>'''

STORY = [  # one wedding day, room by room; every claim comes from the room's own copy
    ("penthouse", "Getting ready", "assets/img/penthouse/03.webp", "A bride laughing with her bridesmaids in the Penthouse"),
    ("gardens", "The ceremony", "assets/img/gardens/09.webp", "A candlelit aisle leading to the gazebo in the Gardens at night"),
    ("living-room", "Cocktails", "assets/img/living-room/08.webp", "Guests at cocktails beneath hanging wisteria"),
    ("ballroom", "Dinner and dancing", "assets/img/ballroom/04.webp", "A couple embracing on the Grand Ballroom floor, her veil sweeping beneath the chandeliers"),
    ("atrium", "Beneath the skylight", "assets/img/venue/09.webp", "The Atrium beneath its fifty-foot skylight"),
    ("vault", "The VIP treatment", "assets/img/vault/11.webp", "A groom in a white dinner jacket in the Vault"),
]

def story(pre):
    from PIL import Image
    by = {r["slug"]: r for r in ROOMS}
    slides = ""
    for k, (slug, title, src, alt) in enumerate(STORY):
        r = by[slug]
        w, h = Image.open(os.path.join(ROOT, src)).size
        slides += f'''<article class="story__slide{" is-active" if k == 0 else ""}" aria-roledescription="slide" aria-label="{k + 1} of {len(STORY)}: {E(title)}">
      <a class="story__plate" href="{pre}venue/{slug}.html" tabindex="-1" aria-hidden="true"><img src="{pre}{src}" alt="{E(alt)}" loading="lazy" width="{w}" height="{h}" draggable="false"></a>
      <div class="story__cap"><span class="story__num num">{k + 1:02d}</span><div><h3 class="display d-m"><a href="{pre}venue/{slug}.html">{E(title)}</a></h3><p>{E(r["name"])} · {E(r["tally"]["size"]) if r["tally"].get("size") and r["tally"]["size"] != "On request" else E(r["tally"].get("where", ""))}</p></div></div>
    </article>'''
    return f'''<section class="story on-ink" aria-labelledby="story-h" data-story>
  <div class="wrap story__head">
    <div><h2 class="display d-l" id="story-h">From first look to last dance</h2><p class="folio" style="margin-top:14px">One day, six rooms, one house</p></div>
    <div class="story__ctrl"><span class="story__count num" aria-live="polite"><b>01</b> / {len(STORY):02d}</span><button type="button" class="story__btn" data-dir="-1">{icon("left", "Previous moment")}</button><button type="button" class="story__btn" data-dir="1">{icon("right", "Next moment")}</button></div>
  </div>
  <div class="story__track" role="region" aria-roledescription="carousel" aria-label="A wedding day at Crystal Plaza, room by room" tabindex="0">
    {slides}
  </div>
  <div class="wrap"><div class="story__bar"><span></span></div></div>
</section>'''

def instagram(pre, heading="On Instagram"):
    tiles = "".join(
        f'<li><a href="{INSTAGRAM}" target="_blank" rel="noopener"><img src="{pre}assets/img/gallery/{f}" alt="A celebration at Crystal Plaza" loading="lazy" width="600" height="600"></a></li>'
        for f in IG_FALLBACK)
    return f'''<section class="section rule-top" aria-labelledby="ig-h">
  <div class="wrap">
    <div class="portfolio__head"><div><h2 class="display d-l" id="ig-h">{heading}</h2><p class="folio" style="margin-top:14px">@crystalplaza</p></div><a class="link" href="{INSTAGRAM}" target="_blank" rel="noopener">Follow @crystalplaza {icon("out")}</a></div>
    <ul class="ig" data-ig data-count="6">{tiles}</ul>
  </div>
</section>'''

def closing(pre):
    return f'''<section class="section on-ink" aria-labelledby="close-h">
  <div class="wrap closing">
    <div class="closing__plate wipe"><img src="{pre}assets/img/gallery/38.webp" alt="A bride in the gold-and-white Grand Ballroom, her gown arranged on the dance floor" loading="lazy" width="724" height="1086"></div>
    <div>
      <h2 class="display d-l" id="close-h">See the house in person</h2>
      <p class="lede" style="margin-top:24px">To schedule a tour of Crystal Plaza or to discuss your event, give us a call or fill out the inquiry form. We look forward to speaking with you.</p>
      <div class="contact-lines"><a href="{PHONE_HREF}">{icon("phone")}{PHONE}</a><a href="mailto:{EMAIL}">{icon("mail")}{EMAIL}</a></div>
      <a class="btn btn--paper" href="{pre}contact.html">Schedule your tour {icon("arrow")}</a>
    </div>
  </div>
</section>'''

def ctype(t):
    return f"contact.html?type={quote(t)}" if t else "contact.html"

def options(values, selected=None, placeholder=None):
    o = f'<option value="">{E(placeholder)}</option>' if placeholder else ""
    for v in values:
        o += f'<option value="{E(v)}"{" selected" if v == selected else ""}>{E(v.replace("-", "–"))}</option>'
    return o

# ------------------------------------------------------------------ pages
def home(pre, nav):
    cover_nav = "".join(f'<li><a href="{pre}{h}">{t}</a></li>' for h, t in NAV)
    lines = [
        ("ballroom", "30 chandeliers, one marble dance floor", "The Grand Ballroom · 5,000 sq ft · up to 350 guests"),
        ("gardens", "Vows under the gazebo", "The Gardens · 5 acres · Italian street lamps"),
        (None, "Glatt kosher, cooked in-house", "Rabbi-supervised kitchen · Kosher weddings"),
        ("penthouse", "Getting ready, upstairs", "The Penthouse · 3,000 sq ft private suite"),
    ]
    cl = ""
    for slug, b, s in lines:
        href = f"{pre}venue/{slug}.html" if slug else f"{pre}services.html#kosher-weddings"
        cl += f'<a class="cline" href="{href}"><b>{E(b)}</b><span>{E(s)}</span></a>'
    month_sel = '<option value="">Not sure yet</option>'
    portfolio_imgs = [
        ("gallery/12.webp", "A couple seated among gold chairs and white florals", "Plate · Wedding", 724, 1086),
        ("gallery/33.webp", "A couple framed by a wall of white hydrangeas beneath a crystal chandelier", "Plate · Wedding", 1086, 724),
        ("home/09.webp", "A couple, she in a blush lehenga and he in a black tuxedo, crossing the Grand Ballroom", "Plate · The Grand Ballroom", 1500, 1000),
        ("gallery/28.webp", "A towering pink and coral floral arrangement over gold reception tables", "Plate · The Grand Ballroom", 768, 1024),
        ("gallery/59.webp", "Guests at a reception table beneath a cascade of pink roses", "Plate · Reception", 724, 1086),
        ("home/10.webp", "A candlelit reception table with tall lilac and blue florals", "Plate · Reception", 1500, 1000),
    ]
    pf = "".join(f'<figure class="fig wipe"><img src="{pre}assets/img/{src}" alt="{E(alt)}" loading="lazy" width="{w}" height="{h}"><figcaption><b>{E(cap.split(" · ")[1])}</b> · Crystal Plaza</figcaption></figure>' for src, alt, cap, w, h in portfolio_imgs)
    ce = ""
    for s in SERVICES:
        ce += f'<li><a href="{pre}services.html#{s["slug"]}"><b>{E(s["name"])}</b><span>{E(s["short"])}</span></a></li>'
    return f'''<section class="cover" aria-label="Crystal Plaza">
  <div class="cover__topline">
    <nav aria-label="Main"><ul class="cover__nav">{cover_nav}</ul></nav>
    <span class="cover__issue">Livingston, NJ · The Wedding Issue</span>
    <button class="menu-btn" type="button" data-open-menu aria-expanded="false" aria-controls="drawer">{icon("menu", "Open menu")}</button>
  </div>
  <div class="cover__plate">
    <div class="cover__mast cover__mast--light" aria-hidden="true"><img src="{pre}assets/brand/logo.png" alt="" width="1500" height="147"></div>
    <img class="cover__photo" src="{pre}assets/img/home/08.webp" alt="The Grand Ballroom dressed for a reception: crystal chandeliers, a gold ceiling, long tables of pink roses and a lit dance floor" width="1500" height="1125" fetchpriority="high">
    <a class="cover__mobile-line" href="{pre}venue/ballroom.html"><b>30 chandeliers, one marble dance floor</b><span>The Grand Ballroom · 5,000 sq ft · up to 350</span></a>
    <p class="cover__caption">On the cover: the Grand Ballroom, Livingston, New Jersey.</p>
  </div>
  <h1 class="cover__mast cover__mast--dark"><img src="{pre}assets/brand/logo.png" alt="Crystal Plaza: luxury wedding and event venue in Livingston, NJ" width="1500" height="147"></h1>
  <div class="cover__lines">{cl}</div>
  <div class="strip on-ink" role="search" aria-label="Check your date">
  <form action="{pre}contact.html" method="get" data-strip>
    <p class="strip__title">Check your date</p>
    <div class="strip__field"><label for="s-type">Event</label><select id="s-type" name="type">{options(EVENT_TYPES, "Wedding")}</select>{icon("down")}</div>
    <div class="strip__field"><label for="s-guests">Guests</label><select id="s-guests" name="guests">{options(GUESTS, "200-225")}</select>{icon("down")}</div>
    <div class="strip__field"><label for="s-month">Month</label><select id="s-month" name="month" data-months>{month_sel}</select>{icon("down")}</div>
    <button class="btn btn--paper" type="submit">Check your date {icon("arrow")}</button>
  </form>
  </div>
</section>

<section class="section" aria-labelledby="letter-h">
  <div class="wrap letter">
    <div class="letter__title">
      <h2 class="display d-xl" id="letter-h">Flawless. <span class="italic">Legacy.</span></h2>
    </div>
    <div class="letter__body">
      <p class="lede">Nestled in Livingston, NJ, Crystal Plaza is a historic mansion turned award-winning venue, where 19th-century grandeur meets modern sophistication.</p>
      <div class="prose"><p>With impeccable service, exquisite cuisine, and a dedicated team, we craft unforgettable celebrations in an elegant, one-of-a-kind setting. Set on five acres of well-manicured gardens, the house holds a collection of distinctive spaces, each designed to host a different part of your celebration: getting ready, the ceremony, cocktails, dinner and dancing, and the after-party, all under one roof.</p></div>
      <div class="letter__sig"><a class="btn" href="{pre}venue.html">Explore the venue {icon("arrow")}</a><a class="link" href="{pre}contact.html">Schedule your tour {icon("arrow")}</a></div>
    </div>
  </div>
</section>

{contents(pre)}

<section class="feature on-ink" aria-labelledby="feat-h">
  <div class="feature__top">
    <div class="feature__plate wipe"><img src="{pre}assets/img/home/01.webp" alt="The Grand Ballroom set for dinner beneath crystal chandeliers and a gold-detailed ceiling" loading="lazy" width="1086" height="724"></div>
    <div class="feature__title"><h2 class="display d-xl" id="feat-h">The Grand Ballroom</h2><span class="folio">Feature · No. 01</span></div>
  </div>
  <div class="feature__body on-ink">
    <div class="prose"><p class="lede">The magnificence of Crystal Plaza is best captured in our Grand Ballroom.</p><p>Within the glamorous room you&rsquo;ll find over 30 crystal chandeliers adorning the ceilings and walls, a gold-detailed ceiling, ornate columns along the walls, a round white marble dance floor, and floor-to-ceiling glass windows overlooking the garden.</p></div>
    <div>{tally(ROOMS[0])}<p style="margin-top:32px"><a class="link" href="{pre}venue/ballroom.html">Read the feature {icon("arrow")}</a></p></div>
  </div>
</section>

<section class="section" aria-labelledby="cele-h">
  <div class="wrap celebrations">
    <div>
      <h2 class="display d-l" id="cele-h">Every kind of celebration</h2>
      <p class="lede muted" style="margin-top:20px;max-width:34ch">From weddings to milestone celebrations, Crystal Plaza has been the backdrop for life&rsquo;s most meaningful moments.</p>
      <ul class="celist">{ce}</ul>
      <p style="margin-top:32px"><a class="btn btn--ghost" href="{pre}services.html">Explore services {icon("arrow")}</a></p>
    </div>
    <div class="celebrations__plates">
      <figure class="fig wipe"><img src="{pre}assets/img/services/03.webp" alt="A South Asian wedding couple beneath a floral canopy in the Atrium" loading="lazy" width="1500" height="1500"><figcaption><b>South Asian weddings</b> · The Atrium</figcaption></figure>
      <figure class="fig"><img src="{pre}assets/img/services/02.webp" alt="A couple kissing beneath a white floral chuppah" loading="lazy" width="1086" height="724" style="aspect-ratio:1;object-fit:cover"><figcaption><b>Kosher weddings</b></figcaption></figure>
      <figure class="fig"><img src="{pre}assets/img/services/04.webp" alt="Guests dancing under colored lights at a Bar Mitzvah" loading="lazy" width="1230" height="1068" style="aspect-ratio:1;object-fit:cover"><figcaption><b>Mitzvahs</b> · The Grand Ballroom</figcaption></figure>
    </div>
  </div>
</section>

{story(pre)}

<section class="section" aria-labelledby="pf-h">
  <div class="wrap">
    <div class="portfolio__head"><div><h2 class="display d-l" id="pf-h">Real weddings, real rooms</h2></div><a class="link" href="{pre}gallery.html">See the full gallery {icon("arrow")}</a></div>
    <div class="portfolio">{pf}</div>
  </div>
</section>
{instagram(pre)}
{closing(pre)}'''

def venue(pre, nav):
    intro = '''<p class="lede">Nestled in Livingston, NJ, Crystal Plaza is a luxury wedding and event venue where 19th-century grandeur meets modern sophistication.</p>'''
    return opener_text("The venue", "Explore the house", intro) + f'''
<section class="section" style="padding-top:0">
  <div class="wrap">
    <figure class="fig wipe"><img src="{pre}assets/img/venue/13.webp" alt="The Crystal Plaza mansion: a stone and ivy facade behind a curved porte-cochère and paved forecourt" width="1087" height="723" style="width:100%;aspect-ratio:21/9;object-fit:cover"><figcaption><b>The Mansion</b> · Five acres in Livingston, New Jersey</figcaption></figure>
    <div class="letter" style="margin-top:var(--space-5)">
      <div><h2 class="display d-m">One house, every part of the day</h2></div>
      <div class="prose"><p>Set on five acres of well-manicured gardens, our historic mansion houses a collection of distinctive spaces, each thoughtfully designed to host a different part of your celebration. From the grandeur of our 5,000 sq. ft. Grand Ballroom to the picturesque beauty of our 5-acre Gardens, the modern elegance of The Atrium beneath a fifty-foot skylight, the stately warmth of The Living Room, the 3,000 sq. ft. Penthouse suite for pre-event pampering, and the VIP experience of The Vault, our venue is built to host weddings, corporate events, Bar and Bat Mitzvahs, Sweet 16s, milestone celebrations, and more.</p><p>Explore each of our spaces below to imagine how your celebration might come to life at Crystal Plaza. When you&rsquo;re ready, we&rsquo;d love to welcome you for a private tour.</p><p><a class="btn" href="{pre}contact.html">Schedule your tour {icon("arrow")}</a></p></div>
    </div>
  </div>
</section>
{contents(pre, "Contents", "Six rooms · No. 01–06")}
''' + "".join(room_row(pre, r, i) for i, r in enumerate(ROOMS)) + closing(pre)

def room_row(pre, r, i):
    return f'''<section class="section{" rule-top" if i else ""}" aria-labelledby="r-{r["slug"]}">
  <div class="wrap svc{" is-flip" if i % 2 else ""}" style="border-top:0;padding:0">
    <figure class="svc__plate fig wipe"><img src="{pre}{r["cover"]}" alt="{E(r["cover_alt"])}" loading="lazy" width="1086" height="724" style="aspect-ratio:3/2"><figcaption><b>{E(r["name"])}</b> · Plate 1 of {len(r["images"])}</figcaption></figure>
    <div class="svc__text"><h2 class="display d-l" id="r-{r["slug"]}">{E(r["name"])}</h2><p class="folio" style="margin:-8px 0 20px">No. {i+1:02d} of 06</p><div class="prose"><p>{E(r["summary"])}</p></div>{tally(r)}<p style="margin-top:32px"><a class="link" href="{pre}venue/{r["slug"]}.html">Read the feature {icon("arrow")}</a></p></div>
  </div>
</section>'''

def room_page(r, i):
    def body(pre, nav):
        plates = ""
        imgs = [im for im in r["images"] if im["src"] != r["hero"]]
        n = len(imgs)
        for k, im in enumerate(imgs):
            cls = "is-tall" if im["h"] > im["w"] else ""
            if not cls and k in (0,) :
                cls = "is-wide"
            plates += f'''<figure class="fig {cls}"><button type="button" data-lb="{pre}{im["src"]}" data-cap="{E(r["name"])} · Plate {k+1} of {n}"><img src="{pre}{im["src"]}" alt="{E(im["alt"])}" loading="lazy" width="{im["w"]}" height="{im["h"]}"></button><figcaption><b>{E(r["name"])}</b> · Plate {k+1} of {n}</figcaption></figure>'''
        nxt = ROOMS[(i + 1) % len(ROOMS)]
        paras = "".join(f"<p>{E(p)}</p>" for p in r["body"])
        extra = [im for im in r["images"] if im["src"] != r["hero"] and im["w"] > im["h"] and _colour(im["src"]) >= .1]
        extra = sorted(extra, key=lambda im: -_colour(im["src"]))[:3]
        fades = "".join(f'<img src="{pre}{im["src"]}" alt="{E(im["alt"])}" width="{im["w"]}" height="{im["h"]}" loading="lazy" decoding="async">' for im in extra)
        n_f = len(extra) + 1
        ui = f'''<div class="fader__ui"><button type="button" data-fade="-1">{icon("left", "Previous photograph")}</button><span class="fader__count num" aria-live="polite"><b>01</b> / {n_f:02d}</span><button type="button" data-fade="1">{icon("right", "Next photograph")}</button><button type="button" class="fader__pause" aria-pressed="false" aria-label="Pause slideshow"><span></span></button></div>''' if extra else ""
        return f'''<section class="opener">
  <figure class="opener__plate" data-fader aria-roledescription="carousel" aria-label="Photographs of {E(r["name"])}"><img class="is-on" src="{pre}{r["hero"]}" alt="{E(r["hero_alt"])}" width="1086" height="724" fetchpriority="high">{fades}<figcaption>On the opening page: {E(r["name"])}</figcaption>{ui}</figure>
  <div class="opener__text">
    <div><h1 class="display d-xl">{E(r["name"])}</h1><p class="folio" style="margin-top:20px">Feature · No. {i+1:02d} of 06</p></div>
    <div class="prose">{paras}</div>
    <div>{tally(r)}<p style="margin-top:28px;display:flex;gap:24px;flex-wrap:wrap;align-items:center"><a class="btn" href="{pre}contact.html">Schedule your tour {icon("arrow")}</a><a class="link" href="{pre}venue.html">All rooms {icon("arrow")}</a></p></div>
  </div>
</section>
<section class="section" aria-label="Photographs of {E(r["name"])}">
  <div class="wrap plates">{plates}</div>
</section>
{next_spread(pre, nxt, (i + 1) % len(ROOMS))}'''
    page(f"venue/{r['slug']}.html", f"{r['name']} | Crystal Plaza, Livingston NJ", r["summary"][:155], body, "venue.html", lightbox=True, share=r["hero"])

def services(pre, nav):
    feats, more = "", ""
    for s_ in SERVICES:
        if s_["slug"] in ("weddings", "kosher-weddings", "south-asian-weddings"):
            feats += f'''<article class="svc-feature on-ink" id="{s_["slug"]}">
  <div class="feature__top">
    <div class="feature__plate wipe"><img src="{pre}{s_["image"]}" alt="{E(s_["alt"])}" loading="lazy" width="1500" height="1500"></div>
    <div class="feature__title"><h2 class="display d-xl">{E(s_["name"])}</h2></div>
  </div>
  <div class="feature__body"><div class="prose"><p class="folio" style="margin:0 0 16px">{E(s_["short"])}</p><p class="lede">{E(s_["text"])}</p></div><div><a class="btn btn--paper" href="{pre}{ctype(s_["form_type"])}">{E(s_["cta"])} {icon("arrow")}</a></div></div>
</article>'''
        else:
            more += f'''<article class="brief" id="{s_["slug"]}"><h3 class="display d-m">{E(s_["name"])}</h3><p class="folio">{E(s_["short"])}</p><p>{E(s_["text"])}</p><a class="link" href="{pre}{ctype(s_["form_type"])}">{E(s_["cta"])} {icon("arrow")}</a></article>'''
    intro = '<p class="lede">Weddings, mitzvahs, galas and milestone celebrations, with a dedicated team, in-house catering and an on-premise kosher kitchen.</p>'
    return opener_text("Services", "Our services", intro) + f'''
{feats}
<section class="section" aria-labelledby="more-h"><div class="wrap"><h2 class="display d-l" id="more-h">And every other occasion</h2><div class="briefs">{more}</div></div></section>
{closing(pre)}'''

def gallery(pre, nav):
    figs = ""
    from PIL import Image
    n = len(GALLERY)
    for k, f in enumerate(GALLERY):
        w, h = Image.open(os.path.join(ROOT, "assets", "img", "gallery", f)).size
        src = f"{pre}assets/img/gallery/{f}"
        num = int(f.split(".")[0])
        cap = UPLOAD_CAP.get(f) or GCAP.get(num, "Celebration · Crystal Plaza" if num in (16, 22, 31, 44, 45, 46, 50) else "Wedding · Crystal Plaza")
        room, _, occ = cap.partition(" · ")
        figs += f'''<figure class="fig"><button type="button" data-lb="{src}" data-cap="{E(cap)}"><img src="{src}" alt="{E(cap)}, photographed at a Crystal Plaza celebration" loading="lazy" width="{w}" height="{h}"></button><figcaption><b>{E(room)}</b>{(" · " + E(occ)) if occ else ""}</figcaption></figure>'''
    intro = '<p class="lede">From unforgettable weddings to milestone celebrations: the beauty of the house, and the stories it helps bring to life.</p>'
    return opener_text("The portfolio", "Our gallery", intro, f'<p style="margin-top:24px"><a class="link" href="https://www.instagram.com/crystalplaza/" target="_blank" rel="noopener">More on Instagram {icon("out")}</a></p>') + f'''
<section class="section" style="padding-top:0"><div class="wrap masonry">{figs}</div></section>
{instagram(pre, "Latest on Instagram")}
{closing(pre)}'''

def vendors(pre, nav):
    secs, chips = "", '<button class="chip" type="button" data-cat="all" aria-pressed="true">All</button>'
    for c in VENDORS:
        slug = c["cat"].lower().replace(" & ", "-").replace(", ", "-").replace(" ", "-")
        chips += f'<button class="chip" type="button" data-cat="{slug}" aria-pressed="false">{E(c["cat"])}</button>'
        lis = "".join(f'<li><a href="{E(v["url"])}" target="_blank" rel="noopener">{E(v["name"])}{icon("out")}<span class="sr-only"> (opens in a new tab)</span></a></li>' for v in c["items"])
        secs += f'<section data-cat="{slug}"><h2>{E(c["cat"])}</h2><ul>{lis}</ul></section>'
    intro = '<p class="lede">We&rsquo;ve handpicked the best of the best event services, so you don&rsquo;t have to search for anything less than perfect.</p>'
    return opener_text("The directory", "Our vendors", intro) + f'''
<section class="section" style="padding-top:0"><div class="wrap">
  <div class="dir-filter" data-dir-filter role="group" aria-label="Filter vendors by category">{chips}</div>
  <div class="directory" style="margin-top:var(--space-5)">{secs}</div>
</div></section>
{closing(pre)}'''

def journal(pre, nav):
    cards = "".join(f'''<a class="post-card" href="{pre}journal/{p["slug"]}.html"><img src="{pre}{p["image"]}" alt="" loading="lazy" width="947" height="709"><h2 class="display d-m">{E(p["title"])}</h2><span class="folio">{E(p["date_long"])} · {E(p["author"])}</span><p class="muted">{E(p["excerpt"])}</p><span class="link">Read more {icon("arrow")}</span></a>''' for p in POSTS)
    return opener_text("The journal", "Journal", '<p class="lede">Guides and notes from the house, for couples planning their celebration in New Jersey.</p>') + f'''
<section class="section" style="padding-top:0"><div class="wrap posts">{cards}</div></section>
{closing(pre)}'''

def post_page(p):
    def body(pre, nav):
        return f'''<article class="section">
  <header class="article" style="margin-bottom:var(--space-5)"><h1 class="display d-xl">{E(p["title"])}</h1><p class="folio" style="margin-top:20px">{E(p["date_long"])} · By {E(p["author"])}</p><p class="lede muted" style="margin-top:24px">{E(p["excerpt"])}</p></header>
  <figure class="article__cover"><img src="{pre}{p["image"]}" alt="" width="947" height="709" style="width:100%"></figure>
  <div class="article">{re.sub(r"^<h3>(.*?)</h3>", r'<p class="lede"></p>', p["html"].strip(), count=1)}<p style="margin-top:48px;display:flex;gap:24px;flex-wrap:wrap;align-items:center"><a class="btn" href="{pre}contact.html">Schedule your tour {icon("arrow")}</a><a class="link" href="{pre}journal.html">Back to the journal {icon("arrow")}</a></p></div>
</article>'''
    page(f"journal/{p['slug']}.html", f"{p['title']} | Crystal Plaza Journal", p["excerpt"], body, "journal.html")

def contact(pre, nav):
    def chips(name, values, label):
        out = ""
        for k, v in enumerate(values):
            out += f'<input type="radio" id="{name}-{k}" name="{name}" value="{E(v)}" data-label="{E(label)}"><label for="{name}-{k}">{icon("check")}{E(v)}</label>'
        return f'<div class="chips">{out}</div>'
    err = lambda msg: f'<p class="err">{icon("alert")}{msg}</p>'
    return f'''<section class="section">
  <div class="wrap inquiry">
    <aside class="inquiry__aside">
      <h1 class="display d-xl">Get in touch</h1>
      <p class="lede" style="margin:24px 0">To schedule a tour of Crystal Plaza or to discuss your event, call us or fill out the form. We look forward to speaking with you.</p>
      <div class="contact-lines"><a href="{PHONE_HREF}">{icon("phone")}{PHONE}</a><a href="mailto:{EMAIL}">{icon("mail")}{EMAIL}</a></div>
      <figure class="fig" style="margin-top:var(--space-4)"><img src="{pre}assets/img/gallery/29.webp" alt="A couple beneath a crystal chandelier, framed by white roses" width="724" height="1086" loading="lazy"><figcaption><b>Wedding</b> · Crystal Plaza</figcaption></figure>
    </aside>
    <div>
      <form class="form" id="inquiry" novalidate>
        <div>
          <span class="flabel">Name<span class="req" aria-hidden="true">*</span></span>
          <div class="frow">
            <div class="field"><label class="sr-only" for="f-first">First name</label><input id="f-first" name="first_name" data-label="First name" autocomplete="given-name" placeholder="First name" required>{err("Please enter your first name.")}</div>
            <div class="field"><label class="sr-only" for="f-last">Last name</label><input id="f-last" name="last_name" data-label="Last name" autocomplete="family-name" placeholder="Last name" required>{err("Please enter your last name.")}</div>
          </div>
        </div>
        <div class="frow">
          <div class="field"><label class="flabel" for="f-phone">Phone<span class="req" aria-hidden="true">*</span></label><input id="f-phone" name="phone" type="tel" data-label="Phone" autocomplete="tel" placeholder="(973) 555-0100" required pattern="[0-9()+\\-. ]{{7,}}">{err("Please enter a phone number we can reach you at.")}</div>
          <div class="field"><label class="flabel" for="f-email">Email<span class="req" aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" data-label="Email" autocomplete="email" placeholder="you@example.com" required>{err("Please enter a valid email address.")}</div>
        </div>
        <fieldset data-required><legend>Event type<span class="req" aria-hidden="true">*</span></legend>{chips("event_type", EVENT_TYPES, "Event type")}{err("Please choose an event type.")}</fieldset>
        <div class="field reveal" data-reveal="event_type=Other" hidden><label class="flabel" for="f-type-other">Other event type</label><input id="f-type-other" name="event_type_other" data-label="Other event type" placeholder="Tell us more" data-req>{err("Please tell us the event type.")}</div>
        <fieldset data-required><legend>Do you have a specific date in mind?<span class="req" aria-hidden="true">*</span></legend>{chips("has_date", ["Yes", "No"], "Specific date in mind")}{err("Please choose yes or no.")}</fieldset>
        <div class="field reveal" data-reveal="has_date=Yes" hidden><label class="flabel" for="f-date">Date</label><input id="f-date" name="event_date" type="date" data-label="Date" data-req>{err("Please choose your date.")}</div>
        <div class="field reveal" data-reveal="has_date=No" hidden><label class="flabel" for="f-flex">Flexible date</label><p class="hint">Tell us more about the dates you are considering (days of the week, month, year?)</p><textarea id="f-flex" name="date_notes" data-label="Flexible date" placeholder="e.g. a Saturday in spring 2027"></textarea></div>
        <div class="frow">
          <div class="field"><label class="flabel" for="f-guests">Estimated guest count<span class="req" aria-hidden="true">*</span></label><select id="f-guests" name="guests" data-label="Estimated guest count" required>{options(GUESTS, placeholder="Select an option")}</select>{err("Please choose a guest count.")}</div>
          <div class="field"><label class="flabel" for="f-budget">Budget range<span class="req" aria-hidden="true">*</span></label><select id="f-budget" name="budget" data-label="Budget range" required>{options(BUDGET, placeholder="Select an option")}</select>{err("Please choose a budget range.")}</div>
        </div>
        <fieldset data-required><legend>Catering<span class="req" aria-hidden="true">*</span></legend><p class="hint">Tell us more about your catering requests.</p>{chips("catering", CATERING, "Catering")}{err("Please choose a catering option.")}</fieldset>
        <div class="field reveal" data-reveal="catering=Other" hidden><label class="flabel" for="f-cat-other">Other catering</label><input id="f-cat-other" name="catering_other" data-label="Other catering" placeholder="Tell us more" data-req>{err("Please tell us about your catering.")}</div>
        <div class="field"><label class="flabel" for="f-heard">How did you hear about us?</label><select id="f-heard" name="heard" data-label="How did you hear about us">{options(HEARD, placeholder="Select an option")}</select></div>
        <div class="field"><label class="flabel" for="f-notes">Any additional questions or notes we should be aware of?</label><textarea id="f-notes" name="notes" data-label="Notes"></textarea></div>
        <div class="form__foot"><button class="btn" type="submit"><span>Send inquiry</span> {icon("arrow")}</button><p class="form__status" role="status" aria-live="polite"></p></div>
      </form>
      <div class="form__done" id="inquiry-done" tabindex="-1" hidden>
        <h2 class="display d-l">Thank you</h2>
        <p class="folio" style="margin:16px 0 20px">Inquiry ready</p>
        <p class="lede">Your inquiry is on its way to our events team. If your email app didn&rsquo;t open, write to <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="{PHONE_HREF}">{PHONE}</a>.</p>
      </div>
    </div>
  </div>
</section>'''

def not_found(pre, nav):
    # relative paths; on a live server a <base href="/"> keeps them working from any broken address
    links = "".join(f'<li><a href="venue/{r["slug"]}.html"><span class="num">{k + 1:02d}</span><b>{E(r["name"])}</b></a></li>' for k, r in enumerate(ROOMS))
    return f'''<section class="section nf on-ink">
  <img class="nf__bg" src="{pre}assets/img/gardens/09.webp" alt="" width="1920" height="1280" fetchpriority="high">
  <div class="wrap nf__in">
    <div>
      <h1 class="display d-xl">This page has turned</h1>
      <p class="folio" style="margin-top:20px">Error 404</p>
      <p class="lede" style="margin-top:28px;max-width:30ch">The page you were looking for has moved. The rooms, the gallery and our events team are all still here.</p>
      <p style="margin-top:36px;display:flex;gap:24px;flex-wrap:wrap;align-items:center"><a class="btn btn--paper" href="index.html">Back to the cover {icon("arrow")}</a><a class="link" href="contact.html">Schedule a tour {icon("arrow")}</a></p>
    </div>
    <ul class="nf__rooms">{links}</ul>
  </div>
</section>'''

# ------------------------------------------------------------------ build
if __name__ == "__main__":
    page("index.html", "Crystal Plaza | Luxury Wedding & Event Venue in Livingston, NJ",
         "A historic mansion turned award-winning wedding and event venue in Livingston, NJ: Grand Ballroom, five acres of gardens, kosher catering and six distinct spaces.",
         home, chrome=False)
    page("venue.html", "The Venue | Crystal Plaza, Livingston NJ", "Six distinctive spaces in a historic mansion on five acres: Grand Ballroom, Gardens, Atrium, Living Room, Penthouse and Vault.", venue, "venue.html")
    for i, r in enumerate(ROOMS):
        room_page(r, i)
    page("services.html", "Services | Crystal Plaza, Livingston NJ", "Weddings, kosher and South Asian weddings, Bar and Bat Mitzvahs, Sweet 16s, corporate functions, celebrations and productions at Crystal Plaza.", services, "services.html")
    page("gallery.html", "Gallery | Crystal Plaza, Livingston NJ", "Photographs of weddings and celebrations at Crystal Plaza.", gallery, "gallery.html", lightbox=True)
    page("vendors.html", "Vendors | Crystal Plaza, Livingston NJ", "Crystal Plaza's preferred vendors: florists, entertainment, photography, hotels, catering and more.", vendors, "vendors.html")
    page("journal.html", "Journal | Crystal Plaza, Livingston NJ", "Guides for planning your wedding at Crystal Plaza.", journal, "journal.html")
    for p in POSTS:
        post_page(p)
    page("contact.html", "Book Your Event | Crystal Plaza, Livingston NJ", "Schedule a tour or send an event inquiry to Crystal Plaza.", contact, "contact.html")
    page("404.html", "Page not found | Crystal Plaza", "This page has moved. Find the rooms, the gallery and our contact details here.", not_found, index=False)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf8", newline="") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>' + NL + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + NL)
        for pth in PAGES:
            f.write(f"  <url><loc>{canonical(pth)}</loc></url>" + NL)
        f.write("</urlset>" + NL)
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf8", newline="") as f:
        f.write("User-agent: *" + NL + "Allow: /" + NL + NL + f"Sitemap: {SITE_URL}/sitemap.xml" + NL)
    print("wrote sitemap.xml, robots.txt")
