#!/usr/bin/env python3
"""Builds the Sidai Embroidery static site (pages share one header/footer).

Edit the CONFIG block, then run:  python3 tools/build.py
Pages are written to ../site/. Upload the contents of site/ (or the zip) to public_html.
"""
import html, json, os

# ----------------------------------------------------------------- CONFIG
# Leave a value empty ("") until the owner confirms it. Empty values show as
# "to be added" on the Contact page, and WhatsApp buttons open WhatsApp with the
# message typed but no chat picked until WHATSAPP is set.
WHATSAPP = "254792573840"         # international format, digits only, e.g. "254712345678"
PHONE = "0792 573 840"         # as people should see it, e.g. "0712 345 678"
EMAIL = ""               # e.g. "orders@sidaiembroidery.co.ke"
LOCATION = "Narok town, opposite Chambai Hotel"            # e.g. "Shop 12, Example Mall, Nairobi"
MAP_LINK = "https://www.google.com/maps/search/?api=1&query=Chambai+Hotel+Narok"            # Google Maps share link for the shop
HOURS = ""               # e.g. "Mon to Sat, 8 AM to 6 PM"
INSTAGRAM = ""           # full URLs
FACEBOOK = ""
TIKTOK = "https://www.tiktok.com/@sidai.embroidery"
DOMAIN = ""              # e.g. "https://sidaiembroidery.co.ke" (used for share previews)
# ------------------------------------------------------------------------

OWNER = "Constine Chepchirchir"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
NAME = "Sidai Embroidery"
TAGLINE = "Stitching identity. Delivering excellence."
HELLO = "Hello Sidai Embroidery, I would like to ask about "
e = html.escape

WA_SVG = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1s-.5-.1-.7.1-.8 1-.9 1.2-.3.2-.6.1a8.2 8.2 0 0 1-4.1-3.6c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1.1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.2 4.6c1.9.8 2.7.9 3.6.7a3.1 3.1 0 0 0 2-1.4 2.5 2.5 0 0 0 .2-1.4c-.1-.2-.3-.3-.6-.4zM12 21.8a9.8 9.8 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.8 17.8L.1 24l6.3-1.7a11.8 11.8 0 0 0 5.6 1.4 11.8 11.8 0 0 0 8.4-20.1z"/></svg>')

PAGES = [("index.html", "Home"), ("services.html", "What we stitch"), ("gallery.html", "Our work"),
         ("about.html", "About"), ("contact.html", "Order")]


def wa_btn(label="Order on WhatsApp", msg=HELLO, cls="btn btn-wa"):
    return f'<a class="{cls}" data-wa="{e(msg)}" href="contact.html">{WA_SVG}{e(label)}</a>'


def img(name, alt, cls="", sizes=None):
    return (f'<picture><source srcset="assets/img/{name}.webp" type="image/webp">'
            f'<img src="assets/img/{name}.jpg" alt="{e(alt)}" loading="lazy" decoding="async"{f" class={cls}" if cls else ""}></picture>')


def loop(name, label="", cls=""):
    return (f'<video class="loop{(" " + cls) if cls else ""}" data-src="assets/media/{name}.mp4" poster="assets/media/{name}.jpg" muted loop playsinline preload="none"'
            f' aria-label="{e(label)}"></video>')


def head(file, title, desc):
    full = f"{title} · {NAME}" if file != "index.html" else f"{NAME} · {TAGLINE}"
    base = DOMAIN.rstrip("/") + "/" if DOMAIN else ""
    ld = {"@context": "https://schema.org", "@type": "Store", "name": NAME, "slogan": TAGLINE,
          "description": "Personalised Maasai fleece blankets, school logos and labels, hotel linens and corporate embroidery in Kenya.",
          "address": {"@type": "PostalAddress", "addressLocality": "Narok", "addressCountry": "KE"}}
    ld["founder"] = {"@type": "Person", "name": OWNER}
    if WHATSAPP: ld["telephone"] = "+" + WHATSAPP
    if EMAIL: ld["email"] = EMAIL
    if LOCATION: ld["address"]["streetAddress"] = LOCATION
    cfg = {"whatsapp": WHATSAPP, "hello": HELLO}
    nav = "".join(f'<a href="{f}"{" aria-current=page" if f == file else ""}>{e(t)}</a>' for f, t in PAGES)
    mnav = "".join(f'<a class="l" href="{f}">{e(t)}</a>' for f, t in PAGES)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#101b3d">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{base}assets/img/og.jpg">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Cormorant+Garamond:wght@600;700&family=Great+Vibes&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
<script>window.SIDAI={json.dumps(cfg)};</script>
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="{NAME} home"><span class="s">Sidai</span><span class="e">EMBROIDERY</span></a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <div class="hdr-cta">
      {wa_btn("Order on WhatsApp", HELLO, "btn btn-wa btn-sm")}
      <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="mnav" id="mnav" aria-hidden="true">
  <button class="mnav-close" aria-label="Close menu">&times;</button>
  {mnav}
  <div class="foot">{wa_btn()}</div>
</div>
<main id="main">
"""


def foot():
    social = [(u, n) for u, n in ((INSTAGRAM, "Instagram"), (FACEBOOK, "Facebook"), (TIKTOK, "TikTok")) if u]
    soc = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{n}</a></li>' for u, n in social)
    reach = []
    if PHONE: reach.append(f'<li><a href="tel:+{e(WHATSAPP or PHONE.replace(" ", ""))}">{e(PHONE)}</a></li>')
    if EMAIL: reach.append(f'<li><a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a></li>')
    if LOCATION: reach.append(f'<li><a href="{e(MAP_LINK)}" target="_blank" rel="noopener">{e(LOCATION)}</a></li>' if MAP_LINK else f'<li>{e(LOCATION)}</li>')
    reach.append(f'<li><a data-wa="{e(HELLO)}" href="contact.html">WhatsApp us</a></li>')
    links = "".join(f'<li><a href="{f}">{e(t)}</a></li>' for f, t in PAGES)
    return f"""</main>
<footer class="ftr">
  <div class="wrap">
    <div class="cols">
      <div>
        <a class="logo" href="index.html"><span class="s">Sidai</span><span class="e">EMBROIDERY</span></a>
        <p style="margin-top:18px;max-width:360px">{TAGLINE} Names, messages and logos stitched onto blankets, uniforms, linens and branded wear in Narok, Kenya.</p>
      </div>
      <div><h4>Pages</h4><ul>{links}</ul></div>
      <div><h4>Reach us</h4><ul>{"".join(reach)}{soc}</ul></div>
    </div>
    <div class="base"><span>&copy; <span id="yr">2026</span> {NAME}. Every stitch counts.</span><span>Powered by <a href="https://ivulatechnologies.com" target="_blank" rel="noopener">Ivula Technologies</a></span></div>
  </div>
</footer>
<a class="fab" data-wa="{e(HELLO)}" href="contact.html" aria-label="Chat with Sidai Embroidery on WhatsApp">{WA_SVG}</a>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""


def page_hero(tag, title, text, poster, video=None):
    v = (f'<video class="loop" data-src="assets/media/{video}.mp4" poster="assets/media/{poster}.jpg" muted loop playsinline preload="none" aria-hidden="true"></video>'
         if video else f'<img class="poster" src="{poster}" alt="" aria-hidden="true">')
    return f"""<section class="hero page-hero">
  {v}
  <div class="wrap"><span class="tag">{e(tag)}</span><h1>{title}</h1><p>{text}</p></div>
</section>
"""


def cta(title="Have something you want stitched?", text="Send the name, message or logo on WhatsApp. We will reply with a design proof and a price before we stitch anything."):
    return f"""<section class="cta"><div class="wrap"><h2>{title}</h2><p>{text}</p>{wa_btn("Start your order on WhatsApp")}</div></section>
"""


# ------------------------------------------------------------------ pages
def index():
    h = head("index.html", "Home", "Sidai Embroidery: personalised Maasai fleece blankets with names and messages, school logos and labels, hotel linens and corporate branding, stitched in Kenya. Order on WhatsApp.")
    h += f"""<section class="hero">
  <video data-wide="assets/media/hero-wide.mp4" data-tall="assets/media/hero-tall.mp4" data-wide-poster="assets/media/hero-wide.jpg" data-tall-poster="assets/media/hero-tall.jpg" muted loop playsinline autoplay aria-hidden="true"></video>
  <div class="wrap">
    <span class="tag">{TAGLINE}</span>
    <h1>Names, logos and messages, stitched to last.</h1>
    <p>Personalised Maasai fleece blankets, school badges and labels, hotel linens and branded wear, embroidered on our own machines in Narok town.</p>
    <div class="ctas">{wa_btn()}<a class="btn btn-ghost" href="gallery.html">See our work</a></div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head reveal"><span class="eyebrow">What we stitch</span><h2>One shop for everything you want embroidered</h2><p class="lead">Bring a name, a Bible verse, a school crest or a company logo. We turn it into thread.</p></div>
    <div class="cards">
      <a class="card wide reveal" href="services.html#blankets">{img("name-blankets", "Rolled fleece blankets embroidered with names, tied with white ribbon")}<div class="in"><h3>Personalised Maasai fleece blankets</h3><p>A shuka-lined fleece with a name or message. Birthdays, babies, graduations and thank-yous.</p><span class="more">See blankets</span></div></a>
      <a class="card wide reveal" href="services.html#corporate">{img("thank-you-blankets", "Branded thank-you fleece blankets for a company, with an embroidered logo")}<div class="in"><h3>Corporate gifts and branding</h3><p>Your logo on blankets, polos, aprons and caps, for staff, clients and events.</p><span class="more">See corporate</span></div></a>
      <a class="card reveal" href="services.html#schools"><div class="patch label"><span class="sample">Sample layout</span><div class="crest"><b>YOUR SCHOOL</b><i>Strive and excel</i><small>EST. 19XX</small></div></div><div class="in"><h3>School logos and labelling</h3><p>Crests on sweaters and blazers, and name labels that survive the wash.</p><span class="more">See schools</span></div></a>
      <a class="card reveal" href="services.html#hotels"><div class="patch towel"><span class="sample">Sample layout</span><div class="crest"><i>Your Hotel</i><small>NAIROBI</small></div></div><div class="in"><h3>Hotel linens and towels</h3><p>Towels, robes and linens finished with your hotel or lodge name.</p><span class="more">See hotels</span></div></a>
      <a class="card reveal" href="services.html#wear">{loop("maasai-dress", "A white dress embroidered with Maasai shields and beadwork patterns", "top")}<div class="in"><h3>Custom and Maasai-inspired wear</h3><p>Dresses, scarves and outfits with stitched designs that carry our culture.</p><span class="more">See wear</span></div></a>
    </div>
  </div>
</section>

<section class="bg-navy">
  <div class="wrap">
    <div class="sec-head reveal"><span class="eyebrow">In the workshop</span><h2>Watch it being stitched</h2><p class="lead">Real orders on our multi-needle embroidery machines. What you see here is what you get.</p></div>
    <div class="reel">
      <figure class="reveal">{loop("hero-tall", "Machine stitching You are the best onto yellow fleece")}<figcaption>A message in thread</figcaption></figure>
      <figure class="reveal">{loop("logo-stitch", "Machine stitching a company logo onto yellow fleece")}<figcaption>A company logo on fleece</figcaption></figure>
      <figure class="reveal">{loop("before-after", "Plain black aprons before, and with a gold embroidered logo after")}<figcaption>Before and after: branded aprons</figcaption></figure>
      <figure class="reveal">{loop("shuka-scarf", "Showing a red shuka scarf")}<figcaption>Shuka scarves</figcaption></figure>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head reveal"><span class="eyebrow">How ordering works</span><h2>From your phone to finished thread</h2></div>
    <div class="steps">
      <div class="step reveal"><h3>Send your idea</h3><p>WhatsApp us the item, the name or message, and your logo if you have one.</p></div>
      <div class="step reveal"><h3>Approve the proof</h3><p>We confirm the design, thread colours, quantity and price before we start.</p></div>
      <div class="step reveal"><h3>We stitch it</h3><p>Your order goes onto the machine and gets a careful finish by hand.</p></div>
      <div class="step reveal"><h3>Collect or receive</h3><p>Pick it up or we agree delivery with you. Gift ribbon on request.</p></div>
    </div>
  </div>
</section>

<section class="bg-paper">
  <div class="wrap split">
    <div class="media reveal">{img("scripture-fleece", "White fleece lined with a red shuka, embroidered with Numbers 6:24-25 and praying hands")}</div>
    <div class="reveal">
      <span class="eyebrow">A gift that lasts</span>
      <h2>A blanket that says exactly what you mean</h2>
      <p class="lead">A favourite verse, a baby's name, a "thank you" from your team. Stitched words do not fade like print.</p>
      <ul><li>Warm fleece with a Maasai shuka lining</li><li>Any name, message or verse, in the font and colour you choose</li><li>Rolled and tied with ribbon, ready to give</li></ul>
      {wa_btn("Order a blanket", HELLO + "a personalised Maasai fleece blanket.")}
    </div>
  </div>
</section>

<section class="bg-navy" style="padding:50px 0">
  <div class="wrap promises">
    <div><b>Premium quality</b><span>Good fleece, strong thread, a clean finish.</span></div>
    <div><b>On-time delivery</b><span>We agree a date with you and keep it.</span></div>
    <div><b>You approve first</b><span>See the design before a single stitch.</span></div>
    <div><b>Craftsmanship</b><span>Precision machines, careful hands.</span></div>
  </div>
</section>
"""
    return h + cta() + foot()


def services():
    h = head("services.html", "What we stitch", "Embroidery services from Sidai Embroidery: personalised Maasai fleece blankets, corporate gifts and branding, school logos and labels, hotel linens and towels, and custom wear.")
    h += page_hero("What we stitch", "Embroidery for gifts, schools, hotels and businesses",
                   "Tell us the item and the words or logo. We handle the design, the thread colours and the stitching.", "hero-wide", "hero-wide")

    def block(id_, eyebrow, title, text, points, media, msg, rev=False, navy=False, land=False):
        lis = "".join(f"<li>{p}</li>" for p in points)
        return f"""<section id="{id_}"{' class="bg-navy"' if navy else (' class="bg-paper"' if rev else '')}>
  <div class="wrap split{' rev' if rev else ''}">
    <div class="media{' land' if land else ''} reveal">{media}</div>
    <div class="reveal"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2><p class="lead">{text}</p><ul>{lis}</ul>{wa_btn("Ask about " + eyebrow.lower(), HELLO + msg)}</div>
  </div>
</section>
"""
    h += block("blankets", "Fleece blankets", "Personalised Maasai fleece blankets",
               "Soft fleece on one side, a bright Maasai shuka on the other, and the words that matter stitched where everyone can see them.",
               ["Names for babies, children and couples", "Bible verses and blessings", "Birthday, graduation, wedding and farewell gifts", "Any fleece colour we have in stock, with matching thread"],
               img("name-blankets", "Fleece blankets embroidered with names"), "a personalised Maasai fleece blanket.")
    h += block("corporate", "Corporate", "Corporate gifts and branding",
               "Branded blankets for clients and staff, and your logo on polos, aprons, caps and uniforms. We digitise your logo so it stitches cleanly.",
               ["Thank-you and year-end gifts with your logo", "Staff uniforms, polos and aprons", "Event and conference merchandise", "Repeat orders stitched the same every time"],
               img("thank-you-blankets", "Company thank-you fleece blankets with an embroidered logo"), "corporate embroidery with our logo.", rev=True)
    h += block("schools", "Schools", "School logos and labelling",
               "Crests on sweaters, blazers and sports kit, and name labels that stay on through a whole term of washing.",
               ["School crest on sweaters, blazers and track suits", "Student name labels for uniforms and bags", "Clubs, houses and sports teams", "Bulk orders for the start of term"],
               '<div class="patch label" style="position:relative;height:100%"><span class="sample">Sample layout, not a client</span><div class="crest"><b>YOUR SCHOOL</b><i>Strive and excel</i><small>NAME · FORM 2</small></div></div>',
               "school logos and name labels.", navy=True)
    h += block("hotels", "Hotels", "Hotel linens and towels",
               "Towels, bathrobes, napkins and linens finished with your hotel, lodge or restaurant name. Quiet luxury your guests notice.",
               ["Bath towels, hand towels and robes", "Table napkins and kitchen aprons", "Staff uniforms to match", "Stitching that survives hotel laundry"],
               loop("before-after", "Plain black aprons before, and with a gold embroidered logo after"), "embroidered linens and towels for our hotel.", rev=True)
    h += block("wear", "Custom wear", "Custom and Maasai-inspired wear",
               "Dresses, scarves, jackets and caps with designs stitched in, from Maasai shields and beadwork patterns to your own artwork.",
               ["Maasai-inspired dresses and outfits", "Shuka scarves and wraps", "Names and messages on jackets and hoodies", "One-off pieces for weddings and events"],
               loop("maasai-dress", "White dress embroidered with Maasai shields"), "custom embroidered wear.")
    h += """<section class="bg-paper"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Before you message us</span><h2>What to send for a quick quote</h2></div>
<div class="steps"><div class="step reveal"><h3>The item</h3><p>Blanket, towel, polo, sweater, cap, or bring your own.</p></div><div class="step reveal"><h3>The words or logo</h3><p>Type the exact text, or send the logo as a clear picture.</p></div><div class="step reveal"><h3>Colours and quantity</h3><p>Thread and fabric colours, and how many pieces.</p></div><div class="step reveal"><h3>Your date</h3><p>When you need it, and whether you will collect or need delivery.</p></div></div></div></section>
"""
    return h + cta() + foot()


GALLERY = [
    ("img", "name-blankets", "Name blankets", "Fleece blankets with names, ready to gift.", "blankets"),
    ("vid", "hero-wide", "A name on purple fleece", "Stitching a name onto a fleece blanket.", "blankets workshop"),
    ("img", "thank-you-blankets", "Company thank-you blankets", "Branded fleece gifts with a stitched logo.", "corporate blankets"),
    ("vid", "scripture-stitch", "A blessing in thread", "Numbers 6:24-25 being stitched onto white fleece.", "blankets workshop"),
    ("img", "scripture-fleece", "Scripture fleece", "White fleece with a shuka lining and a stitched verse.", "blankets"),
    ("vid", "logo-stitch", "Logo on fleece", "A company logo going onto a yellow fleece.", "corporate workshop"),
    ("vid", "before-after", "Branded aprons", "Plain aprons before, and with a gold logo after.", "corporate"),
    ("vid", "hero-tall", "You are the best", "A message stitched onto yellow fleece.", "workshop blankets"),
    ("vid", "maasai-dress", "Maasai-inspired dress", "A white dress with Maasai shields and beadwork.", "wear"),
    ("vid", "shuka-scarf", "Shuka scarves", "Bright shuka scarves from the shop.", "wear"),
]


def gallery():
    h = head("gallery.html", "Our work", "Photos and videos of real Sidai Embroidery orders: name blankets, scripture fleece, corporate logos, branded aprons and Maasai-inspired wear.")
    h += page_hero("Our work", "Real orders, straight from the workshop",
                   "Every photo and video here is our own work. Tap a photo to see it bigger, or play a video. More on our TikTok, @sidai.embroidery.", "hero-tall", "logo-stitch")
    chips = [("all", "All"), ("blankets", "Blankets"), ("corporate", "Corporate"), ("wear", "Wear"), ("workshop", "In the workshop")]
    h += '<section><div class="wrap"><div class="chips" role="group" aria-label="Filter">' + "".join(
        f'<button class="chip" data-f="{k}" aria-pressed="{str(k == "all").lower()}">{t}</button>' for k, t in chips) + '</div><div class="grid">'
    for kind, f, t, c, tags in GALLERY:
        if kind == "img":
            m = img(f, c)
        else:
            m = f'<video src="assets/media/{f}.mp4" poster="assets/media/{f}.jpg" controls playsinline preload="none" aria-label="{e(c)}"></video>'
        h += f'<figure class="item" data-tags="{tags}">{m}<figcaption><b>{e(t)}</b>{e(c)}</figcaption></figure>'
    h += '</div></div></section><dialog class="lb" aria-label="Photo"><button aria-label="Close">&times;</button><img alt=""></dialog>\n'
    return h + cta("Want something like this?", "Send us a screenshot of the piece you like and tell us what to change. We will quote on WhatsApp.") + foot()


def about():
    h = head("about.html", "About", "About Sidai Embroidery, a Kenyan embroidery shop stitching names, messages and logos onto blankets, uniforms, linens and branded wear.")
    h += page_hero("About us", "Sidai means good. We stitch it in.",
                   "Sidai is the Maa word for good and beautiful. It is the standard we hold every piece to.", "scripture-stitch", "scripture-stitch")
    h += f"""<section>
  <div class="wrap split">
    <div class="media reveal">{loop("shuka-scarf", "Showing a red shuka scarf in the shop")}</div>
    <div class="reveal">
      <span class="eyebrow">Our story</span>
      <h2>Identity, stitched with care</h2>
      <p class="lead">Sidai Embroidery puts names, messages and logos onto the things people keep: a baby's first blanket, a school sweater, a hotel towel, a gift from a company to its people.</p>
      <p>We work on computerised multi-needle embroidery machines and finish every piece by hand. Our Maasai fleece blankets pair soft fleece with the bright shuka our culture is known for, so each gift carries both a personal message and a piece of home.</p>
      <p>Sidai Embroidery is run by {OWNER}. Message her directly on WhatsApp with what you would like stitched.</p>
      <p>Whether it is one blanket or a few hundred uniforms, you see and approve the design before we stitch.</p>
      {wa_btn("Talk to us on WhatsApp")}
    </div>
  </div>
</section>
<section class="bg-navy">
  <div class="wrap">
    <div class="sec-head reveal"><span class="eyebrow">What we promise</span><h2>Every stitch counts. Every detail matters.</h2></div>
    <div class="promises">
      <div><b>Premium quality</b><span>Good materials and a perfect finish.</span></div>
      <div><b>On-time delivery</b><span>We value your time and your date.</span></div>
      <div><b>Customer satisfaction</b><span>You approve the design first.</span></div>
      <div><b>Expert craftsmanship</b><span>Precision embroidery with care.</span></div>
    </div>
  </div>
</section>
<section class="bg-paper">
  <div class="wrap split rev">
    <div class="media land reveal">{loop("hero-wide", "Embroidery machine stitching a name")}</div>
    <div class="reveal"><span class="eyebrow">The workshop</span><h2>Machines that stitch, hands that finish</h2><p class="lead">Multi-needle machines let us stitch several thread colours in one run and repeat a design exactly for bulk orders. Trimming, checking and wrapping are done by hand.</p></div>
  </div>
</section>
"""
    return h + cta() + foot()


def contact():
    def row(label, val, link=None):
        if not val:
            return f'<dt>{label}</dt><dd class="todo">To be added</dd>'
        v = e(val)
        return f'<dt>{label}</dt><dd>{f"<a href={chr(34)}{e(link)}{chr(34)}>{v}</a>" if link else v}</dd>'
    h = head("contact.html", "Order", "Order embroidery from Sidai Embroidery on WhatsApp: personalised fleece blankets, school logos, hotel linens and corporate branding.")
    items = ["Personalised Maasai fleece blanket", "Corporate gifts or branding", "School logo or name labels",
             "Hotel linens or towels", "Custom or Maasai-inspired wear", "Something else"]
    opts = "".join(f"<option>{e(i)}</option>" for i in items)
    wa_disp = PHONE or ("+" + WHATSAPP if WHATSAPP else "")
    wa_link = "https://wa.me/" + WHATSAPP if WHATSAPP else None
    h += f"""<section style="padding-top:70px">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Order</span><h1 style="font-size:clamp(2.3rem,5vw,3.6rem)">Tell us what to stitch</h1><p class="lead">Fill this in and press the button. WhatsApp opens with your order already typed, so you only press send. We reply with a design proof and a price.</p></div>
    <div class="order">
      <form class="form" id="order">
        <label><span>What would you like?</span><select name="item">{opts}</select></label>
        <div class="row">
          <label><span>How many?</span><input name="qty" inputmode="numeric" placeholder="e.g. 1, or 50"></label>
          <label><span>Needed by</span><input name="date" type="date"></label>
        </div>
        <label><span>Name, message or verse to stitch <span class="hint">(type it exactly)</span></span><textarea name="text" placeholder="e.g. Tiarah Angel"></textarea></label>
        <div class="row">
          <label><span>Colours</span><input name="colours" placeholder="e.g. pink fleece, white thread"></label>
          <label><span>Collection or delivery</span><select name="delivery"><option value="">Choose</option><option>I will collect</option><option>Please deliver</option></select></label>
        </div>
        <label style="display:flex;gap:10px;align-items:center;font-weight:500"><input type="checkbox" name="logo" style="width:auto"> I have a logo or design to send</label>
        <label><span>Anything else?</span><textarea name="notes" placeholder="Font style, placement, gift ribbon..."></textarea></label>
        <label><span>Your name</span><input name="name" autocomplete="name"></label>
        <button class="btn btn-wa" type="submit">{WA_SVG}Send order on WhatsApp</button>
      </form>
      <aside class="info">
        <h3>Reach us</h3>
        <dl>
          {row("WhatsApp", wa_disp, wa_link)}
          {row("Talk to", OWNER)}
          {row("Phone", PHONE, ("tel:+" + WHATSAPP if WHATSAPP else "tel:" + PHONE.replace(" ", "")) if PHONE else None)}
          {row("Email", EMAIL, "mailto:" + EMAIL if EMAIL else None)}
          {row("Find us", LOCATION, MAP_LINK or None)}
          {row("Open", HOURS)}
          {row("TikTok", "@sidai.embroidery" if TIKTOK else "", TIKTOK or None)}
        </dl>
        <p style="margin-top:26px">{wa_btn("Just say hello")}</p>
      </aside>
    </div>
  </div>
</section>
"""
    return h + foot()


def notfound():
    h = head("404.html", "Page not found", "This page does not exist.")
    h += f'<section style="text-align:center;padding:140px 0"><div class="wrap"><span class="eyebrow">404</span><h1>This thread came loose</h1><p class="lead" style="margin:0 auto 26px">The page you wanted is not here. Try the home page or order straight on WhatsApp.</p><a class="btn btn-line" href="index.html">Go home</a> {wa_btn()}</div></section>'
    return h + foot()


if __name__ == "__main__":
    for name, fn in (("index.html", index), ("services.html", services), ("gallery.html", gallery),
                     ("about.html", about), ("contact.html", contact), ("404.html", notfound)):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(fn())
    print("built", OUT)
