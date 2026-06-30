# -*- coding: utf-8 -*-
"""
Cartelier Experiences — static site generator.
Builds every page the brand primer specifies, with shared chrome.
Run:  python build.py
"""

SITE = "Cartelier Experiences"

# ----------------------------------------------------------------------------
# Shared chrome
# ----------------------------------------------------------------------------
def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — {SITE}</title>
  <meta name="description" content="{desc}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700&family=Open+Sans:wght@300;400;500;600&family=Allura&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="styles.css" />
  <link rel="stylesheet" href="pages.css" />
</head>
<body>"""

COMPASS_SM = """<svg viewBox="0 0 48 48" width="34" height="34" fill="none" stroke="currentColor">
            <circle cx="24" cy="24" r="21" stroke-width="0.8" opacity="0.55"/>
            <path d="M24 3 L27 21 L45 24 L27 27 L24 45 L21 27 L3 24 L21 21 Z" stroke-width="0.8" fill="currentColor" fill-opacity="0.06"/>
            <path d="M24 9 L25.4 22.6 L39 24 L25.4 25.4 L24 39 L22.6 25.4 L9 24 L22.6 22.6 Z" stroke-width="0.6" opacity="0.7"/>
          </svg>"""

def nav(cta_href="index.html#connect"):
    return f"""
  <header class="nav" id="nav">
    <div class="nav__inner">
      <a href="index.html#top" class="brand" aria-label="Cartelier Experiences — home">
        <span class="brand__mark" aria-hidden="true">{COMPASS_SM}</span>
        <span class="brand__word">
          <span class="brand__name">Cartelier</span>
          <span class="brand__sub">Experiences</span>
        </span>
      </a>
      <nav class="nav__links" aria-label="Primary">
        <div class="nav__item"><a href="who-we-are.html">Who We Are</a></div>
        <div class="nav__item">
          <a href="index.html#journeys">Journeys <span class="nav__caret">&#9662;</span></a>
          <div class="nav__menu">
            <a href="personal-journeys.html">Personal Journeys</a>
            <a href="signature-milestones.html">Signature Milestones</a>
            <a href="the-inner-circle.html">The Inner Circle</a>
            <a href="the-live-pursuit.html">The Live Pursuit</a>
          </div>
        </div>
        <div class="nav__item"><a href="the-cartelier-way.html">The Cartelier Way</a></div>
        <div class="nav__item"><a href="founders-note.html">Founder&#39;s Note</a></div>
        <a href="{cta_href}" class="nav__cta">Connect with Us</a>
      </nav>
      <button class="nav__toggle" id="navToggle" aria-label="Open menu" aria-expanded="false">
        <span></span><span></span>
      </button>
    </div>
  </header>

  <div class="drawer" id="drawer" aria-hidden="true">
    <nav class="drawer__links">
      <a href="who-we-are.html">Who We Are</a>
      <div class="drawer__group">
        <a href="index.html#journeys">Journeys</a>
        <a class="drawer__sub" href="personal-journeys.html">Personal Journeys</a>
        <a class="drawer__sub" href="signature-milestones.html">Signature Milestones</a>
        <a class="drawer__sub" href="the-inner-circle.html">The Inner Circle</a>
        <a class="drawer__sub" href="the-live-pursuit.html">The Live Pursuit</a>
      </div>
      <a href="the-cartelier-way.html">The Cartelier Way</a>
      <a href="founders-note.html">Founder&#39;s Note</a>
      <a href="{cta_href}" class="drawer__cta">Connect with Us</a>
    </nav>
    <p class="drawer__sign">The Journey is You</p>
  </div>
"""

FOOTER = """
  <footer class="footer">
    <div class="wrap footer__inner">
      <div class="footer__brand">
        <span class="brand__mark brand__mark--lg" aria-hidden="true">
          <svg viewBox="0 0 48 48" width="40" height="40" fill="none" stroke="currentColor">
            <circle cx="24" cy="24" r="21" stroke-width="0.8" opacity="0.55"/>
            <path d="M24 9 L25.4 22.6 L39 24 L25.4 25.4 L24 39 L22.6 25.4 L9 24 L22.6 22.6 Z" stroke-width="0.6"/>
          </svg>
        </span>
        <p class="footer__sign">The Journey is You</p>
      </div>
      <div class="footer__cols">
        <div class="footer__col">
          <h4>Journeys</h4>
          <a href="personal-journeys.html">Personal Journeys</a>
          <a href="signature-milestones.html">Signature Milestones</a>
          <a href="the-inner-circle.html">The Inner Circle</a>
          <a href="the-live-pursuit.html">The Live Pursuit</a>
        </div>
        <div class="footer__col">
          <h4>Cartelier</h4>
          <a href="who-we-are.html">Who We Are</a>
          <a href="founders-note.html">Founder&#39;s Note</a>
          <a href="the-cartelier-way.html">The Cartelier Way</a>
          <a href="index.html#connect">Connect with Us</a>
        </div>
        <div class="footer__col">
          <h4>Trust</h4>
          <a href="privacy-and-discretion.html">Privacy &amp; Discretion</a>
          <a href="faq.html">Frequently Asked Questions</a>
          <a href="policies.html">Policies</a>
          <div class="footer__social">
            <a href="#" aria-label="Instagram">Instagram</a>
            <a href="#" aria-label="LinkedIn">LinkedIn</a>
          </div>
        </div>
        <div class="footer__col footer__col--news">
          <h4>Find Us</h4>
          <p class="footer__addr">Dubai, United Arab Emirates</p>
          <p class="footer__addr">India</p>
          <form class="news" id="newsForm" style="margin-top:1rem">
            <input type="email" placeholder="Newsletter" aria-label="Email for newsletter" />
            <button type="submit" aria-label="Subscribe">&#8594;</button>
          </form>
        </div>
      </div>
    </div>
    <div class="footer__base">
      <p>&copy; <span id="year"></span> Cartelier Experiences</p>
      <p>cartelierexperiences.com</p>
    </div>
  </footer>

  <a class="wa" href="https://wa.me/" target="_blank" rel="noopener" aria-label="Speak with us on WhatsApp">
    <svg viewBox="0 0 32 32" width="24" height="24" fill="currentColor"><path d="M16 3C9.4 3 4 8.3 4 14.9c0 2.3.7 4.5 1.9 6.4L4 29l7-1.8c1.8 1 3.9 1.5 6 1.5 6.6 0 12-5.3 12-11.9C29 8.3 23.6 3 16 3zm0 21.7c-1.9 0-3.7-.5-5.3-1.5l-.4-.2-4.1 1.1 1.1-4-.2-.4a9.6 9.6 0 0 1-1.5-5.1c0-5.4 4.5-9.8 10-9.8s10 4.4 10 9.8-4.5 9.8-9.6 9.8zm5.5-7.3c-.3-.2-1.8-.9-2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-.9 1.1-.2.2-.3.2-.6.1-.3-.2-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.5-.5c.2-.2.2-.3.3-.5.1-.2.1-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.2.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.3-.7.3-1.3.2-1.4-.1-.2-.3-.3-.6-.4z"/></svg>
  </a>

  <script src="main.js"></script>
</body>
</html>"""

def page(filename, title, desc, body, cta_href="index.html#connect"):
    html = head(title, desc) + nav(cta_href) + "\n  <main id=\"top\">\n" + body + "\n  </main>\n" + FOOTER
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", filename)

# ----------------------------------------------------------------------------
# Component helpers
# ----------------------------------------------------------------------------
def subhero(eyebrow, title, cine, line=None, copy=None):
    line_html = f'<p class="subhero__line">{line}</p>' if line else ""
    copy_html = f'<p class="subhero__copy">{copy}</p>' if copy else ""
    return f"""
    <section class="subhero">
      <div class="cine {cine}" aria-hidden="true"></div>
      <div class="wrap subhero__inner reveal">
        <p class="eyebrow">{eyebrow}</p>
        <h1 class="subhero__title">{title}</h1>
        {line_html}
        {copy_html}
        <a href="#connect" class="btn btn--ghost-light">Connect with Us</a>
      </div>
    </section>"""

def shape(items, dark=False):
    cells = "".join(
        f'<div class="shape__cell reveal"><h3 class="shape__term">{t}</h3>'
        f'<p class="shape__line">{l}</p><p>{c}</p></div>'
        for t, l, c in items
    )
    return f'<div class="shape{" shape--dark" if dark else ""}">{cells}</div>'

def section(inner, cls="", _id="", head_html=""):
    idattr = f' id="{_id}"' if _id else ""
    return f'<section class="section {cls}"{idattr}><div class="wrap">{head_html}{inner}</div></section>'

def head_block(eyebrow, title, lede=None, light=False, center=False):
    cls = "section__head"
    if light: cls += " section__head--light"
    if center: cls += " section__head--center"
    ledehtml = f'<p class="lede{" lede--light" if light else ""}">{lede}</p>' if lede else ""
    return f'<header class="{cls} reveal"><p class="eyebrow{"" if light else " eyebrow--dark"}">{eyebrow}</p><h2 class="display{" display--light" if light else ""}">{title}</h2>{ledehtml}</header>'

def worlds(items):
    cards = ""
    for title, tag, pepper, copy in items:
        cards += (f'<article class="world reveal"><h3 class="world__title">{title}</h3>'
                  f'<p class="world__tag">{tag}</p><p class="world__pepper">{pepper}</p>'
                  f'<p>{copy}</p></article>')
    return f'<div class="worlds">{cards}</div>'

def settings(items):
    out = ""
    for loc, title, cine, forline, copy, lens, layers in items:
        layerlis = "".join(f"<li>{x}</li>" for x in layers)
        out += f"""
      <article class="setting reveal">
        <div class="setting__media"><div class="cine {cine}" aria-hidden="true"></div></div>
        <div class="setting__text">
          <p class="setting__loc">{loc}</p>
          <h3 class="setting__title">{title}</h3>
          <p class="setting__for">{forline}</p>
          <p>{copy}</p>
          <p class="setting__lens">{lens}</p>
          <ul class="setting__layers">{layerlis}</ul>
        </div>
      </article>"""
    return out

def trust(eyebrow, title, oneliner, points, copy, dark=False):
    lis = "".join(f"<li>{p}</li>" for p in points)
    headcls = "section__head section__head--light reveal" if dark else "section__head reveal"
    eyecls = "eyebrow" if dark else "eyebrow eyebrow--dark"
    dispcls = "display display--light" if dark else "display"
    return f"""
      <header class="{headcls}"><p class="{eyecls}">{eyebrow}</p><h2 class="{dispcls}">{title}</h2></header>
      <div class="trust{" trust--dark" if dark else ""} reveal">
        <p class="lede{" lede--light" if dark else ""}">{oneliner}</p>
        <ul class="trust__points">{lis}</ul>
        <p class="trust__copy">{copy}</p>
      </div>"""

def tfield(i, label, typ="text", half=False):
    return f'<div class="field{" field--half" if half else ""}"><label for="{i}">{label}</label><input id="{i}" name="{i}" type="{typ}" /></div>'

def selfield(i, label, opts):
    o = '<option value="">Select</option>' + "".join(f"<option>{x}</option>" for x in opts)
    return f'<div class="field"><label for="{i}">{label}</label><div class="select-wrap"><select id="{i}" name="{i}">{o}</select></div></div>'

def tafield(i, label, ph=""):
    return f'<div class="field"><label for="{i}">{label}</label><textarea id="{i}" name="{i}" rows="3" placeholder="{ph}"></textarea></div>'

def inquiry(form_title, fields):
    return f"""
        <form class="form js-inquiry reveal" novalidate>
          <p class="form__title">{form_title}</p>
          {fields}
          <div class="form__actions">
            <button type="submit" class="btn btn--light">Connect with Us</button>
            <a class="form__whatsapp" href="https://wa.me/" target="_blank" rel="noopener">or speak with us on WhatsApp</a>
          </div>
          <p class="form__done" hidden>Thank you. A Cartelier curator will reach out to begin the conversation.</p>
        </form>"""

def connect(title, copy, form_html):
    return f"""
    <section class="section connect" id="connect">
      <div class="wrap connect__inner">
        <div class="connect__intro reveal">
          <p class="eyebrow">Begin a Conversation</p>
          <h2 class="display display--light">{title}</h2>
          <p class="lede lede--light">{copy}</p>
          <p class="connect__privacy">Shared details are handled discreetly by the Cartelier team.</p>
        </div>
        {form_html}
      </div>
    </section>"""

def endcta(sign, copy):
    return f"""
    <section class="section endcta" id="connect">
      <div class="wrap reveal">
        <p class="endcta__sign">{sign}</p>
        <p>{copy}</p>
        <a href="index.html#connect" class="btn btn--ghost-light">Connect with Us</a>
      </div>
    </section>"""

# standard contact fields used by several offerings
def base_fields(who_opts=None, timing=True):
    who_opts = who_opts or ["Couple", "Family", "Multi-generational family", "Friends", "Private group", "Solo"]
    f = tfield("name", "Your name")
    f += tfield("email", "Email", "email", half=True)
    f += tfield("whatsapp", "WhatsApp (optional)", "tel", half=True)
    f += selfield("who", "Who is travelling?", who_opts)
    if timing:
        f += selfield("timing", "Preferred timing", ["Known dates", "Flexible", "Seasonal"])
    return f

def anchors4(items):
    cells = ""
    for no, title, line, copy in items:
        cells += (f'<article class="anchor reveal"><span class="anchor__no">{no}</span>'
                  f'<h3>{title}</h3><p class="anchor__line">{line}</p><p>{copy}</p></article>')
    return f'<div class="anchors">{cells}</div>'

def steps_full(items):
    out = ""
    for name, one, para in items:
        out += (f'<li class="step step--full reveal"><span class="step__no">{name}</span>'
                f'<div><p class="step__one">{one}</p><p class="step__para">{para}</p></div></li>')
    return f'<ol class="steps steps--full">{out}</ol>'

def pursuits(items):
    cards = ""
    for loc, title, cine, copy, lens in items:
        cards += f"""<article class="pursuit reveal"><div class="cine {cine}" aria-hidden="true"></div>
          <div class="pursuit__body"><p class="pursuit__loc">{loc}</p><h3 class="pursuit__title">{title}</h3>
          <p>{copy}</p><p class="pursuit__lens">{lens}</p></div></article>"""
    return f'<div class="pursuits">{cards}</div>'

def calendar(items, dark=True):
    cells = "".join(f'<div class="cal reveal"><h3 class="cal__season">{s}</h3><p>{c}</p></div>' for s, c in items)
    return f'<div class="calendar{" calendar--dark" if dark else ""}">{cells}</div>'

# ============================================================================
#  PAGE CONTENT
# ============================================================================

# ---- Who We Are ----
who_body = (
    subhero("Who We Are", "We begin with the person,<br/>not the place.", "cine--compass",
            line="The Journey is You.",
            copy="Every journey is shaped around who you are, why you travel, who you travel with, what you seek, and what you want to remember. Our philosophy is guided by four anchors.")
    + section(
        anchors4([
            ("01", "Intimately Bespoke", "Every journey, instinctively yours.",
             "We design around you — your preferences, family context, occasion, pace and way of travelling shape every decision."),
            ("02", "Emotionally Immersive", "Memory over milestones.",
             "The most meaningful journeys are measured not by distance covered, but by what stays with you — a landscape, a meal, a conversation, a moment of stillness."),
            ("03", "Discreetly Luxurious", "Quiet luxury, delivered with precision.",
             "For us, luxury is privacy, timing, access, space, restraint and ease — knowing when to open doors, and when to leave room for silence."),
            ("04", "Seamless Stewardship", "Curation to conclusion, uninterrupted.",
             "A journey should feel effortless without ever feeling impersonal. From first conversation to final return, every detail is quietly held."),
        ]),
        cls="who",
        head_html=head_block("Our Philosophy", "Four anchors that shape<br/>every Cartelier journey."),
    )
    + f"""
    <section class="section compass">
      <div class="compass__media" aria-hidden="true"><div class="cine cine--compass"></div></div>
      <div class="wrap compass__inner">
        {head_block("The Cartelier Compass", "Every journey begins with the person,<br/>and is remembered through perspective.", light=True)}
        <div class="compass__grid">
          <div class="compass__item reveal"><h3>Person</h3><p>Who they are, who they travel with, their rhythm, preferences and way of being.</p></div>
          <div class="compass__item reveal"><h3>Purpose</h3><p>Why they travel — celebration, discovery, reset, connection, legacy or stillness.</p></div>
          <div class="compass__item reveal"><h3>Proximity</h3><p>What they are brought closer to — people, places, cultures and rare moments.</p></div>
          <div class="compass__item reveal"><h3>Perspective</h3><p>What stays with them — the feeling, memory and meaning they carry home.</p></div>
        </div>
      </div>
    </section>"""
    + endcta("The Journey is You",
             "Every Cartelier journey begins with you, is shaped by your purpose, deepened through proximity, and remembered through perspective.")
)

# ---- Founder's Note ----
founder_body = (
    subhero("Founder&#39;s Note", "A traveller&#39;s<br/>philosophy.", "cine--circle",
            line="On depth over distance.")
    + section(
        """<div class="note reveal">
          <p class="note__lead">Varun brings over two decades of experience across strategy, consulting and business transformation, shaped by work across India, the Middle East, North Africa and Europe.</p>
          <p>A lifelong traveller across 40+ countries, his relationship with travel has been formed through immersion rather than observation — through altitude, wilderness, remote roads, reef ecosystems, alpine winters, food regions, craft, architecture and local rhythm.</p>
          <p>These experiences shaped a simple belief: meaningful travel is not measured by distance, but by depth. It is shaped by who you are, why you travel, who you travel with, and what stays with you long after you return.</p>
          <p>At Cartelier Experiences, Varun brings together business discipline, first-hand travel depth and a traveller-first philosophy to shape journeys that feel personal, considered and quietly assured.</p>
          <p>Every Cartelier journey begins with the person, is shaped by purpose, deepened through proximity, and remembered through perspective.</p>
          <p class="note__sign">The Journey is You</p>
        </div>""")
    + endcta("The Journey is You", "When you are ready, we begin with a conversation.")
)

# ---- The Cartelier Way ----
way_body = (
    subhero("The Cartelier Way", "The Cartelier Way", "cine--personal",
            line="A quiet, considered way of shaping journeys around you.",
            copy="Every journey begins with a conversation. We listen closely, understand deeply, curate thoughtfully, refine with care, prepare every detail, steward the journey as it unfolds, and preserve what matters after you return.")
    + section(
        steps_full([
            ("Listen", "We begin with you.",
             "We start with a conversation, not a destination. Your reason for travelling, your pace, your preferences, your family context and your way of being shape the first brief."),
            ("Understand", "We look beneath the itinerary.",
             "We understand the purpose behind the journey — celebration, discovery, reset, connection, learning, legacy, adventure or stillness — and the people travelling with you."),
            ("Curate", "We shape what feels right, not what is available.",
             "Routes, stays, guides, experiences, tables, timing and access are selected around your intent. Nothing is added for volume. Every detail must have a reason."),
            ("Refine", "We edit until the journey feels like yours.",
             "A Cartelier journey is not rushed into final form. We refine the rhythm, remove what feels excessive, adjust what feels missing and shape the experience with you."),
            ("Prepare", "We align every detail before you travel.",
             "Documents, confirmations, transfers, rooming, preferences, dietary notes, celebrations, special requests and on-ground instructions are carefully coordinated before departure."),
            ("Steward", "We remain quietly present as the journey unfolds.",
             "From arrival to return, the journey is held with discretion. Timings, changes, assistance and small interventions are managed quietly so the experience feels effortless."),
            ("Preserve", "We help the journey stay with you.",
             "After you return, we reflect, listen and preserve what mattered — through feedback, memories, photographs, future preferences and a deeper understanding of how you travel."),
        ]),
        cls="way",
        head_html=head_block("How We Shape Your Journey", "A considered path from first<br/>conversation to lasting memory."),
    )
    + endcta("The Journey is You", "When you are ready, we begin with a conversation.")
)

# ---- Personal Journeys ----
pj_body = (
    subhero("Personal Journeys", "Personal Journeys", "cine--personal",
            line="For journeys shaped by purpose, privacy and pace.",
            copy="Some journeys begin with a place. <strong>Ours begin with you.</strong> Who you are, why you travel, who you travel with, what you seek, and what you want to remember — Cartelier shapes personal journeys with privacy, depth and quiet care, so the experience feels instinctively yours.")
    + section(
        shape([
            ("Purpose", "Why you travel.", "Celebration, discovery, reset, learning, connection, adventure or stillness."),
            ("Privacy", "How you want to be held.", "Discreet stays, quiet movement, personal space and protected time."),
            ("Pace", "How the journey should feel.", "Slow, active, immersive, restorative, social or deeply private."),
            ("Place", "Where the feeling belongs.", "The destination is chosen around intent, not trend."),
            ("Proximity", "What we bring you closer to.", "People, landscapes, cultures, rituals, specialists, seasons and rare moments."),
            ("Stewardship", "Everything quietly considered.", "From first conversation to final return, the journey is held with care."),
        ]),
        cls="who",
        head_html=head_block("How We Shape Personal Journeys", "Six dimensions, shaped<br/>around your intent."),
    )
    + section(
        worlds([
            ("Adrenaline to Aether", "Motion that leads to stillness.", "Verbier &middot; Courchevel &middot; Cortina &middot; Queenstown &amp; Fiordland",
             "High-altitude, deep-sea, desert, snow and wilderness journeys shaped around challenge, release and reset."),
            ("Whispers of the Wild", "Where nature sets the rhythm.", "Okavango Delta &middot; Gal&aacute;pagos &middot; Bwindi Forest &middot; Kangaroo Island",
             "Safari, forests, rivers and remote ecosystems experienced with privacy, patience and respect."),
            ("Palate &amp; Provenance", "The soul of a place, through its table.", "Etna &amp; Noto &middot; Douro Valley &middot; Margaret River &middot; Marrakech",
             "Food, wine, farms, kitchens, cellars, chefs and local traditions curated around taste and origin."),
            ("Edges &amp; Elements", "Rare landscapes. Fleeting seasons.", "White Desert Antarctica &middot; Svalbard &middot; Lapland &middot; Uluru&ndash;Kata Tjuta",
             "Polar frontiers, auroras, sacred desert, highlands and fjords that shift how you see the world."),
            ("Salt &amp; Solitude", "Private time shaped by water and stillness.", "Bora Bora &middot; Costa Smeralda &middot; Ningaloo Reef &middot; Pamalican Island",
             "Islands, villas, yachts, reefs and quiet coastlines designed around privacy and togetherness."),
            ("Odyssey of Origins", "Journeys into culture and civilisation.", "Paro &amp; Punakha &middot; Cairo to Luxor &middot; Sacred Valley &middot; Kyoto &amp; Naoshima",
             "Ancient cities, sacred landscapes, architecture, craft and living heritage entered with depth and context."),
        ]),
        cls="journeys",
        head_html=head_block("Journey Worlds", "Different ways a journey<br/>can become personal."),
    )
    + section(
        trust("Held With Care", "The journey should feel personal,<br/>not managed.",
              "The work behind a personal journey is often invisible.",
              ["Purpose", "Pace", "Privacy", "Stay selection", "Access", "Guides", "Dining", "Transfers",
               "Family context", "Special requests", "On-ground support", "Memory capture"],
              "Knowing when to add, when to edit, when to open a door, and when to leave space — Cartelier holds these details quietly so the journey feels natural, considered and entirely your own."),
        cls="who")
    + connect("Tell us what you seek.",
              "Share what you are drawn to, who you are travelling with, and what you want the journey to feel like. We will listen first, then shape the journey around you.",
              inquiry("Share Your Travel Intent",
                      tafield("intent", "What are you drawn to?", "A place, a feeling, a pace, a moment you have followed for years&hellip;") + base_fields()))
)

# ---- Signature Milestones ----
sm_form = (
    selfield("celebrating", "What are you celebrating?", ["40th birthday", "50th birthday", "60th birthday", "Anniversary", "18th birthday", "Graduation", "Family gathering", "Other"])
    + selfield("who", "Who is travelling?", ["Couple", "Family", "Friends", "Multi-generational family", "Private group"])
    + selfield("guests", "How many guests?", ["2&ndash;6", "6&ndash;10", "10&ndash;20", "20+"])
    + selfield("setting", "Preferred setting", ["Coast", "Villa", "Island", "Countryside", "City", "Mountain", "Not sure"])
    + selfield("matters", "What matters most?", ["Privacy", "Food", "Villa", "Yacht", "Music", "Family time", "Sport", "Culture", "Full coordination"])
    + selfield("timing", "Preferred timing", ["Known dates", "Flexible", "Seasonal"])
    + tfield("name", "Your name")
    + tfield("email", "Email", "email", half=True)
    + tfield("whatsapp", "WhatsApp (optional)", "tel", half=True)
)
sm_body = (
    subhero("Signature Milestones", "Signature Milestones", "cine--milestones",
            line="For life&#39;s defining moments, shaped around the people who matter.",
            copy="Some occasions deserve more than a destination. A birthday, anniversary or family gathering becomes meaningful when it is shaped around the person, the people beside them, and what the moment should leave behind.")
    + section(
        shape([
            ("Person", "Who the moment is for.", "Taste, pace, preferences, memories and way of being."),
            ("People", "Who matters most.", "Family, friends, children, partners and close circles."),
            ("Setting", "Where it should unfold.", "Villa, coastline, island, countryside, estate or private route."),
            ("Rhythm", "How the days should feel.", "Celebration, rest, togetherness, privacy and space."),
            ("Detail", "What makes it personal.", "Dining, music, letters, rituals, surprises and small gestures."),
            ("Stewardship", "Everything held quietly.", "Arrivals, rooming, transfers, timing, changes and on-ground care."),
        ]),
        cls="who",
        head_html=head_block("How We Shape the Moment", "Six considerations behind<br/>every celebration."),
    )
    + section(
        settings([
            ("Bodrum, Turkey", "The Aegean Birthday Weekend", "cine--milestones",
             "<b>For</b> 40th birthdays, close friends, couples&#39; groups and high-energy private gatherings.",
             "A private villa celebration shaped around yacht afternoons, long lunches, coastal dining, music and the easy intimacy of friends travelling together.",
             "Not a party weekend. A private Aegean celebration designed around friendship, energy and ease.",
             ["Private villa", "Yacht afternoon", "Birthday dinner", "Coastal dining", "Music evening", "Guest movement", "Late breakfast rhythm", "Personal touches"]),
            ("Sardinia, Italy", "The Sardinian Birthday House", "cine--personal",
             "<b>For</b> 50th and 60th birthdays, close family and friends, quiet luxury celebrations.",
             "A closed Mediterranean milestone shaped around a private villa, secluded coves, yacht days, island gastronomy and time with the people who matter most.",
             "Not a summer holiday. A deeply personal birthday house by the sea.",
             ["Private villa", "Yacht day", "Chef-led dinner", "Olive estate lunch", "Secluded coves", "Acoustic evening", "Family dining rhythm", "Discreet coordination"]),
            ("Wisconsin, USA", "The Golf Pilgrimage", "cine--circle",
             "<b>For</b> 50th birthdays, founder groups, golf-led friendships and passion-led milestones.",
             "A milestone birthday built around championship golf, private aviation, close friends, clubhouse dinners and the rare pleasure of travelling for something deeply personal.",
             "Not a golf trip. A birthday shaped around passion, friendship and precision.",
             ["Private charter", "Championship course access", "Close-friends itinerary", "Clubhouse dinners", "Recovery time", "Driver-led movement", "Rooming coordination", "Birthday evening"]),
        ]),
        cls="journeys",
        head_html=head_block("Signature Settings", "Three ways to mark<br/>a life moment."),
    )
    + section(
        trust("What Cartelier Holds Quietly", "The details should be felt,<br/>not managed by the family.",
              "The work behind a milestone is often invisible.",
              ["Occasion intent", "Guest flow", "Villa and rooming", "Dining rhythm", "Private moments", "Transfers",
               "Music and styling", "Children and elders", "Photography", "On-ground support", "Backup planning", "Memory capture"],
              "When to create a moment, when to leave space, and how to make the celebration feel personal without feeling produced."),
        cls="who")
    + connect("Mark the moment beautifully.",
              "Tell us what you are celebrating, who will be there, and what the moment should feel like. We will shape the setting, rhythm and care around the occasion.",
              inquiry("Share Your Milestone", sm_form))
)

# ---- The Inner Circle ----
ic_body = (
    subhero("The Inner Circle", "The Inner Circle", "cine--circle",
            line="For close circles shaped by purpose, perspective and exchange.",
            copy="Some journeys are designed for the few people who know how to listen, challenge, reflect and grow together. Shaped for private forums, founder groups and leadership cohorts seeking time away from the everyday.")
    + section(
        """<div class="prose reveal">
          <p>For close leadership groups, the destination is never just a backdrop. It shapes attention, openness, energy and memory.</p>
          <p>A forum retreat needs privacy without isolation, structure without heaviness, access without noise, and enough space for the conversations that cannot happen in ordinary rooms.</p>
          <p>Cartelier begins with the purpose of the circle: why the group is gathering, what needs to be protected, what should be opened up, and what each person should carry back.</p>
        </div>""",
        cls="who",
        head_html=head_block("When the Setting Serves the Conversation", "The right place changes the quality<br/>of what a group can share."),
    )
    + section(
        shape([
            ("Purpose", "Why the group gathers.", "Reflection, learning, renewal, celebration, transition, bonding, strategic clarity or deeper exchange."),
            ("Privacy", "Space held for trust.", "Stays, rooms, meals, movement and communication planned so the group feels protected and uninterrupted."),
            ("Rhythm", "Structure without heaviness.", "Days paced around dialogue, stillness, hosted experiences, meals, personal time and unforced connection."),
            ("Perspective", "A setting that opens thought.", "Places and experiences that shift the group out of routine and into a wider frame."),
            ("Access", "Meaningful doors, quietly opened.", "Private guides, local experts, chefs, artists, family-run estates and cultural custodians where relevant."),
            ("Stewardship", "Everything held in the background.", "Arrivals, transfers, rooming, dietary needs, meeting spaces and timing, managed quietly."),
        ]),
        cls="journeys",
        head_html=head_block("How We Shape the Circle", "Six dimensions behind<br/>an intimate retreat."),
    )
    + section(
        settings([
            ("Monte Carlo, Monaco", "The Strategic Circle", "cine--pursuit",
             "<b>Best for</b> founder groups, EO/YPO forums, senior leadership circles and family-business cohorts.",
             "A high-precision leadership retreat shaped around private dining, Riviera discretion, controlled movement, closed-door conversations and access to the principality&#39;s world of sport, finance, design and hospitality.",
             "Not a luxury escape. A sharp, private setting for leaders who want perspective without slowing the pace.",
             ["Private terrace dinners", "Harbour-side hosting", "Closed-room forum sessions", "Riviera drives", "Private wellness sessions", "Design and sport-led access"]),
            ("Marrakech, Morocco", "The Cultural Circle", "cine--milestones",
             "<b>Best for</b> forums seeking warmth, culture, bonding, food, conversation and a strong sense of place.",
             "A retreat shaped through riad privacy, desert stillness, craft, cuisine, gardens, music, hammam rituals and long-table conversations in settings both intimate and transporting.",
             "Not a Moroccan itinerary. A sensorial setting for exchange, reflection and time together.",
             ["Private riad stay", "Desert or Agafay experience", "Craft and design access", "Hosted garden lunch", "Hammam and recovery", "Chef-led Moroccan dining"]),
            ("Paro, Bhutan", "The Reflective Circle", "cine--circle",
             "<b>Best for</b> leadership forums seeking pause, emotional depth, clarity and renewal.",
             "A retreat shaped around stillness, mountain air, monastery walks, mindful conversation, private blessings, forest trails and time away from noise.",
             "Not a wellness retreat. A rare setting for reflection, trust and shared perspective.",
             ["Private monastery experiences", "Guided valley walks", "Blessing ceremony", "Quiet luxury lodge", "Facilitated reflection", "Slow meals and personal time"]),
        ]),
        cls="who",
        head_html=head_block("Signature Settings", "Three settings.<br/>Three ways to gather."),
    )
    + section(
        trust("What Cartelier Holds Quietly", "The less the group has to manage,<br/>the more fully it can gather.",
              "The work around an intimate retreat is often invisible.",
              ["Retreat intent", "Stay selection", "Rooming and privacy", "Meeting spaces", "Meals and hosting", "Local access",
               "Wellness and personal time", "Transfers and arrival", "Discreet communication", "On-ground support", "Facilitator needs", "Memory capture"],
              "Arrivals, spaces, timings, meals, privacy, movement, pauses and small changes through the day — held quietly so the group can stay with the purpose of gathering."),
        cls="journeys")
    + connect("Bring your circle somewhere meaningful.",
              "Tell us why your group is gathering, who is travelling, and what the retreat should help open up. We will shape the setting, rhythm and care around the circle.",
              inquiry("Share Your Inner Circle Retreat",
                      tafield("purpose", "Why is your circle gathering?", "Reflection, strategy, renewal, celebration&hellip;")
                      + selfield("size", "Group size", ["6&ndash;10", "10&ndash;20", "20+", "Not sure"])
                      + tfield("name", "Your name") + tfield("email", "Email", "email", half=True)
                      + tfield("whatsapp", "WhatsApp (optional)", "tel", half=True)
                      + selfield("timing", "Preferred timing", ["Known dates", "Flexible", "Seasonal"])))
)

# ---- The Live Pursuit ----
lp_body = (
    subhero("The Live Pursuit", "The Live Pursuit", "cine--pursuit",
            line="For sport, stage and spectacle that draw you closer.",
            copy="Some moments are not meant to be followed from afar. Cartelier shapes these journeys around what draws you in — with authenticated access, considered vantage, discreet movement and every detail around the moment quietly held.")
    + section(
        shape([
            ("Access", "The right route in.", "Premium seating, hosted spaces, private previews, suites, terraces and invitation-led possibilities through trusted channels."),
            ("Authenticity", "Access you can trust.", "Verified routes, direct collaborations and trusted partner networks wherever possible."),
            ("Vantage", "The right way to experience it.", "Centre court, ringside, front row, terrace, suite, yacht or camp — shaped around how close you want to feel."),
            ("Surroundings", "The journey around the event.", "Hotels, dining, transfers, family time and destination rhythm planned around the live moment."),
            ("Discretion", "Presence without noise.", "Private handling, controlled movement, low-visibility communication and quiet support where it matters."),
            ("Stewardship", "Held from start to finish.", "Confirmations, timing, movement, changes and on-ground coordination managed quietly."),
        ]),
        cls="who",
        head_html=head_block("How We Bring You Closer", "Six anchors around<br/>the live moment."),
    )
    + section(
        pursuits([
            ("London &middot; Countryside &middot; Scotland", "Wimbledon &amp; The British Season", "cine--personal",
             "A centre-court moment shaped into a wider British summer journey — London stays, private dining, countryside rhythm, Scotland extensions, golf and estates.",
             "Not Wimbledon tickets. A British season designed around the traveller."),
            ("Black Rock Desert, Nevada", "Burning Man", "cine--pursuit",
             "A temporary world of art, sound, desert and radical expression — entered with the right preparation, camp ecosystem, movement planning, privacy and decompression.",
             "Not a festival to simply attend. A world to enter properly."),
            ("Paris", "Paris Fashion Week / Couture", "cine--milestones",
             "A Paris journey shaped around the rhythm of fashion — runway energy, private previews, retail moments, atelier visits, exhibitions and palace-hotel calm.",
             "Not a show pass. A cultural and style-led Paris immersion."),
            ("Los Angeles", "A Ringside Night in LA", "cine--circle",
             "A boxing night or major live spectacle shaped around ringside energy, private hospitality, controlled movement, dining and the wider Los Angeles circuit.",
             "Not a fight night. A high-intensity live moment held with precision."),
        ])
        + '<p class="section__foot">Athlete, artist or insider-led access may be explored where feasible and confirmed through trusted partners.</p>',
        cls="journeys",
        head_html=head_block("Featured Pursuits", "Live moments we<br/>shape around you."),
    )
    + f"""
    <section class="section" style="background:var(--navy);color:#fff">
      <div class="wrap">
        {head_block("The Cartelier Live Calendar", "A seasonal view of moments<br/>worth travelling for.", lede="From Grand Slams and fashion weeks to festivals, finals, performances and cultural gatherings, we help identify the moments worth building a journey around.", light=True)}
        {calendar([
            ("January &ndash; March", "Grand Slams, awards season, fashion weeks, Super Bowl, Six Nations, major concerts."),
            ("April &ndash; June", "Coachella, Cannes, Monaco Grand Prix, Royal Ascot, Wimbledon build-up, Art Basel."),
            ("July &ndash; September", "Wimbledon, Burning Man, US Open, Venice Film Festival, summer festivals."),
            ("October &ndash; December", "F1 finales, art fairs, fashion moments, major concerts, year-end performances."),
        ])}
        <p class="section__foot section__foot--light">Ask us what is worth travelling for this season.</p>
      </div>
    </section>"""
    + connect("Tell us what draws you closer.",
              "Whether it is a final, a runway, a desert gathering, a ringside night or a cultural moment you have followed for years, we begin with why it matters to you. Share the moment — we will shape the journey around it.",
              inquiry("Share Your Live Pursuit",
                      tafield("moment", "The moment you&#39;re drawn to", "A final, a runway, a festival, a performance&hellip;")
                      + selfield("who", "Who is travelling?", ["Solo", "Couple", "Family", "Friends", "Private group"])
                      + tfield("name", "Your name") + tfield("email", "Email", "email", half=True)
                      + tfield("whatsapp", "WhatsApp (optional)", "tel", half=True)))
)

# ---- Utility: FAQ ----
faq_items = [
    ("How does working with Cartelier begin?", "With a conversation. We listen first — to who you are, why you travel and what you want to remember — before anything is planned."),
    ("Do you work to a fixed package?", "No. Every journey is shaped from a blank page around your intent. Nothing is off the shelf."),
    ("How do you protect our privacy?", "Discretion is built into everything — quiet movement, protected time and confidential handling. Shared details are held only within the Cartelier team."),
    ("Where are you based?", "Dubai and India, with a network of trusted partners across more than 70 countries."),
    ("Is there a typical journey size or budget?", "Journeys are bespoke and vary widely. We are happy to discuss scope privately once we understand what you are seeking."),
    ("How do we reach you?", "Through the form on any page, or directly on WhatsApp. A Cartelier curator will respond personally."),
]
faq_body = (
    f'<section class="section pagehead"><div class="wrap">{head_block("Frequently Asked Questions", "A few things, answered<br/>plainly.")}</div></section>'
    + section(
        '<div class="faq">' + "".join(
            f'<div class="faq__item reveal"><h3 class="faq__q">{q}</h3><p class="faq__a">{a}</p></div>' for q, a in faq_items
        ) + "</div>",
        cls="who")
    + endcta("The Journey is You", "When you are ready, we begin with a conversation.")
)

# ---- Utility: Privacy & Discretion ----
privacy_body = (
    f'<section class="section pagehead"><div class="wrap">{head_block("Privacy &amp; Discretion", "Discretion is not a policy.<br/>It is how we work.")}</div></section>'
    + section(
        """<div class="policy reveal">
          <p>Privacy and discretion sit at the centre of every Cartelier relationship. The details you share with us are held only within the Cartelier team and used solely to shape and steward your journey.</p>
          <h3>What we hold</h3>
          <p>Only what is needed to understand and plan your journey — your preferences, travel context, the people travelling with you and the practical details required to coordinate with trusted partners.</p>
          <h3>How we use it</h3>
          <p>To design, prepare and steward your journey, and to remember how you travel for future conversations. We do not sell or share your information for marketing by others.</p>
          <h3>Discretion on the ground</h3>
          <p>Quiet movement, low-visibility communication, confidential handling and protected time are built into how journeys are delivered. Where partners are involved, only the information necessary to serve you is shared.</p>
          <p style="color:var(--grey-mid);font-size:.9rem;margin-top:2rem">This summary reflects our approach and will be accompanied by a full privacy statement at launch.</p>
        </div>""",
        cls="who")
)

# ---- Utility: Policies ----
policies_body = (
    f'<section class="section pagehead"><div class="wrap">{head_block("Policies", "How we plan, change<br/>and care for journeys.")}</div></section>'
    + section(
        """<div class="policy reveal">
          <h3>Planning &amp; confirmation</h3>
          <p>Journeys are bespoke and confirmed in stages as details are agreed. Specific terms are shared in writing before any commitment is made on your behalf.</p>
          <h3>Changes</h3>
          <p>Travel evolves. We accommodate changes wherever possible, subject to partner availability and confirmation, and we hold the coordination quietly so it never falls to you.</p>
          <h3>Access &amp; availability</h3>
          <p>All private access and experiences are subject to availability, local permissions and partner confirmation.</p>
          <p style="color:var(--grey-mid);font-size:.9rem;margin-top:2rem">Full terms will accompany each engagement at launch.</p>
        </div>""",
        cls="who")
)

# ============================================================================
#  BUILD
# ============================================================================
if __name__ == "__main__":
    page("who-we-are.html", "Who We Are", "Cartelier begins with the person, not the place. Four anchors guide every journey we shape.", who_body, "#connect")
    page("founders-note.html", "Founder's Note", "Two decades of business depth, 40+ countries travelled, and a belief in depth over distance.", founder_body, "#connect")
    page("the-cartelier-way.html", "The Cartelier Way", "A quiet, considered way of shaping journeys around you, from first conversation to lasting memory.", way_body, "#connect")
    page("personal-journeys.html", "Personal Journeys", "Journeys shaped by purpose, privacy and pace, designed instinctively around you.", pj_body, "#connect")
    page("signature-milestones.html", "Signature Milestones", "Life's defining moments, shaped around the people who matter.", sm_body, "#connect")
    page("the-inner-circle.html", "The Inner Circle", "Close circles shaped by purpose, perspective and exchange.", ic_body, "#connect")
    page("the-live-pursuit.html", "The Live Pursuit", "Sport, stage and spectacle that draw you closer, with authenticated access and discreet movement.", lp_body, "#connect")
    page("faq.html", "Frequently Asked Questions", "A few things about working with Cartelier, answered plainly.", faq_body)
    page("privacy-and-discretion.html", "Privacy & Discretion", "Discretion is how we work. How Cartelier holds and protects what you share.", privacy_body)
    page("policies.html", "Policies", "How Cartelier plans, changes and cares for journeys.", policies_body)
    print("\nAll pages built.")
