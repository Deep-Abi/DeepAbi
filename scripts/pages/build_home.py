import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_site import (page, picture, PUBLIC_SERVICE_SLUGS, WEBSITE_ONLY_MODE,
                        WEBSITE_SUBSERVICES)
from build_site import buyer_questions
from build_site import MISSION, MISSION_DETAIL, VISION_HEADLINE, VISION_DETAIL, TAGLINE_PRIMARY

# Buyer questions for the home page. The home page introduces DeepAbi, so these
# answer the questions a first-time visitor has about the company itself -
# what it builds, where it is, what has actually been delivered, and how to
# begin. Questions about choosing between services belong on the Services
# page, and questions about a particular service on that service's page.
BUYER_QUESTIONS = [
  ('What does DeepAbi actually build?',
   'Websites and online stores, custom business software, web, mobile and desktop applications, SaaS products, AI and process automation, and integrations between systems you already run. Support and maintenance can be scoped alongside any of it where you want that. The Services page sets out which of those answers which kind of problem.'),
  ('Where is DeepAbi based, and do you take work from elsewhere?',
   'We are based in Mogappair, Chennai. We work remotely and welcome enquiries from businesses across India and in the United States, United Kingdom, Australia, Canada, the United Arab Emirates and Singapore. We agree how to work together during the first conversations.'),
  ('How much of the work shown on this site has been delivered?',
   'One client website has been delivered and launched, and it is linked from the Projects page so you can look at the live site. Everything else presented on this site is labelled as a planned concept, and those labels are accurate &mdash; they illustrate how a system of that kind could work rather than something already built.'),
  ('How does a project start?',
   'A first conversation about what the work involves, then a written scope setting out what is included, what is not, and what it costs. Nothing is built before that is agreed. If the right next step turns out to be smaller than a project &mdash; a review, or a single fix &mdash; we will say so.'),
]

# Structured data lists only what is publicly offered, so the markup and the
# visible page agree.
import json as _json
if WEBSITE_ONLY_MODE:
    _knows = ["Website Development", "Business Websites", "Corporate Websites",
              "Landing Page Development", "Portfolio Websites", "Website Maintenance",
              "Search Engine Optimization", "Website Performance Optimization"]
else:
    # Mirrors the eight public service categories in SERVICE_REGISTRY, so the
    # structured data describes exactly what the Services menu offers - no
    # more (nothing hidden is advertised) and no less (e-commerce, Android and
    # cloud were previously missing here while being public on the site).
    _knows = ["Website Development", "E-commerce Website Development",
              "Custom Business Software", "Web Application Development",
              "Android Application Development", "SaaS Product Development",
              "AI and Business Automation", "Software Integrations",
              "Legacy Software Modernisation", "Cloud Hosting",
              "Software Maintenance and Support"]
# Indented to sit cleanly inside the surrounding JSON-LD block.
KNOWS_ABOUT = _json.dumps(_knows, indent=2).replace('\n', '\n  ')

# Organization.description has to agree with what is actually public, the same
# way knowsAbout already does. While only Website Development is switched on it
# must not advertise the seven hidden services. Both strings are JSON string
# contents, so they carry no quotes or backslashes. Restoring the services
# restores the full description.
if WEBSITE_ONLY_MODE:
    ORG_DESCRIPTION = ("DeepAbi Innovations is a website development company in Chennai "
                       "building business, corporate, landing page and portfolio websites, "
                       "with website maintenance, SEO and performance optimisation.")
else:
    ORG_DESCRIPTION = ("DeepAbi Innovations is a software and IT solutions company in "
                       "Chennai. We build business websites and e-commerce stores, custom "
                       "business software, web and Android applications, and SaaS products; "
                       "we automate repetitive work with AI, connect and modernise the "
                       "systems a company already runs, and keep everything running "
                       "afterwards with cloud hosting, maintenance and support.")

SCHEMA = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "DeepAbi Innovations",
  "alternateName": "DeepAbi",
  "url": "https://www.deepabi.com",
  "logo": "https://www.deepabi.com/assets/images/logos/favicon-512.png",
  "description": "__ORG_DESCRIPTION__",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Mogappair, Chennai",
    "addressRegion": "Tamil Nadu",
    "addressCountry": "IN"
  },
  "areaServed": [
    { "@type": "Place", "name": "Mogappair, Chennai" },
    { "@type": "City", "name": "Chennai" },
    { "@type": "AdministrativeArea", "name": "Tamil Nadu" },
    { "@type": "Country", "name": "India" }
  ],
  "knowsAbout": __KNOWS_ABOUT__,
  "email": "hello@deepabi.com",
  "telephone": ["+918946097125", "+919344597125"],
  "sameAs": [
    "https://www.instagram.com/deepabi_innovations/",
    "https://www.facebook.com/profile.php?id=61593491164948"
  ]
}
</script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "DeepAbi",
  "url": "https://www.deepabi.com"
}
</script>'''

SCHEMA = SCHEMA.replace('__KNOWS_ABOUT__', KNOWS_ABOUT)
SCHEMA = SCHEMA.replace('__ORG_DESCRIPTION__', ORG_DESCRIPTION)

# The home hero is the largest paint on the site.
#
# The hero artwork is deepabi-globe: a transparent-background night-Earth
# illustration. Formats on disk and the order served:
#   AVIF 1672x941, 273KB  ->  WebP 1672x941, 256KB  ->  PNG 1280x720, 255KB
# The two large derivatives are 1.7768:1 and the PNG fallback 1.7778:1 - the
# same picture to within 0.05% - so whichever one a browser picks fills the
# reserved box identically. All three keep the alpha channel, which the hero's
# layout depends on: the artwork sits straight on the navy with no card, frame
# or shadow behind it.
#
# "jpg" stays skipped as a guard rather than a fix: there is no JPEG derivative
# of this image today, and picture() would otherwise prefer one for the <img>
# fallback the moment a flattened export appeared in assets/images/home/jpg/.
# An opaque JPEG would print a blue rectangle behind the globe and, if its crop
# differed, would not line up with the clipping that css/pages/home.css applies.
# Drop HERO_SKIP only alongside a JPEG that matches the AVIF crop AND keeps a
# transparent background - which JPEG cannot - so in practice it stays.
HERO_SKIP = ("jpg",)

# ---------------------------------------------------------------------------
# Device showcase: visibility follows the service configuration.
#
# The three screenshots inside this showcase are mock-ups of the DeepAbi
# homepage, and the mock-up text is baked into the artwork. It still reads
# "Building Intelligent Digital Solutions" - the heading this site replaced -
# and "modern, scalable and high-performance websites and applications", which
# offers applications the site deliberately does not sell while only Website
# Development is public. Neither line can be corrected without regenerating the
# artwork.
#
# So the showcase is hidden in website-only mode. Nothing is deleted: all three
# assets keep every format on disk, the markup below is preserved verbatim, and
# the showcase returns on its own as soon as more than one service is public.
# The flag is derived from SERVICE_REGISTRY, not hand-set, so it cannot drift.
#
# The section around it is unaffected - its heading, lede and the Responsive
# Website Design block below are all independent of the showcase, so removing
# the element removes its box and its margins with it and leaves no gap.
WHAT_WE_BUILD = [
    ("fa-solid fa-window-maximize", "Website Development &amp; E-commerce",
     "Business, corporate and brand websites, plus online stores with product pages, carts and checkout &mdash; built to load fast and read well on a phone.",
     "website-development"),
    ("fa-solid fa-code", "Custom Business Software",
     "Systems built around how your business actually works, for the jobs where no off-the-shelf product fits the way your team runs.",
     "custom-software"),
    ("fa-solid fa-mobile-screen", "Application Development",
     "Applications your team and customers log into and work inside &mdash; in the browser, and on Android for the people who are away from a desk.",
     "web-applications"),
    ("fa-solid fa-cubes", "SaaS &amp; Product Development",
     "Software as a Service: a product customers subscribe to rather than buy once, with sign-up, separate workspaces per customer, plans and billing.",
     "saas-products"),
    ("fa-solid fa-robot", "AI &amp; Automation",
     "Automate the repetitive steps in your day &mdash; data entry, document handling, routing and routine reporting &mdash; with a person still reviewing what matters.",
     "ai-automation"),
    ("fa-solid fa-diagram-project", "Integration &amp; Modernisation",
     "Connect the tools you already pay for so a record is entered once, and improve software you already own rather than replacing it by default.",
     "integrations"),
    ("fa-solid fa-cloud", "Cloud &amp; Maintenance",
     "Hosting, deployment, security and dependency updates, performance work and small improvements after launch &mdash; including for software somebody else built.",
     "software-maintenance"),
    ("fa-solid fa-handshake-angle", "Complete IT Services",
     "One partner across everything IT: advice and scoping, design, build, quality checks, and running the systems day to day once they are live.",
     "complete-it-services"),
]



def build_card(icon, title, desc, anchor, href=None):
    """`anchor` is the service slug; each card links to that service's own
    dedicated page. anchor=None falls back to the Services overview."""
    if href is None:
        href = f"service-{anchor}.html" if anchor else "services.html"
    # href="" means this category has no page yet. Rather than link somewhere
    # misleading, the card renders without the "Learn more" action.
    more = ('' if href == '' else
            f'\n        <a href="{href}" class="wwb-more">Learn more '
            f'<i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>')
    extra = ' wwb-card-nolink' if href == '' else ''
    return f'''<div class="wwb-card{extra}" data-reveal>
        <div class="wwb-icon"><i class="{icon}" aria-hidden="true"></i></div>
        <h3>{title}</h3>
        <p>{desc}</p>{more}
      </div>'''


# Only services marked public in the SERVICE_REGISTRY reach the grid. In
# website-only mode the eight website sub-offerings take their place, so the
# grid stays full instead of collapsing to a single card and leaving a gap.
if WEBSITE_ONLY_MODE:
    _cards = [(icon, label, blurb + ".", href)
              for icon, label, blurb, href in WEBSITE_SUBSERVICES]
    wwb_cards_html = "\n      ".join(
        build_card(icon, title, desc, None, href=href) for icon, title, desc, href in _cards)
    wwb_lede = ("Professional websites for businesses, brands and organizations &mdash; built to "
                "load fast, read well on a phone and make getting in touch obvious.")
else:
    # Every agreed category is shown. A category whose slug has no public page
    # (none at present) is rendered without a link rather
    # than pointed at an unrelated page.
    _visible = [c for c in WHAT_WE_BUILD
                if c[3] is None or c[3] in PUBLIC_SERVICE_SLUGS]
    wwb_cards_html = "\n      ".join(
        build_card(c[0], c[1], c[2], c[3], href=("" if c[3] is None else None))
        for c in _visible)
    wwb_lede = ("We build new systems, connect the tools you already run, improve software "
                "you already own, and keep all of it working after launch.")



def testimonial_slide(active, avatar, alt, quote, name, role):
    active_cls = " active" if active else ""
    return f'''<div class="testimonial-slide{active_cls}">
            <div class="testimonial-card">
              <i class="fa-solid fa-quote-left testimonial-quote-mark" aria-hidden="true"></i>
              <div class="testimonial-stars"><i class="fa-solid fa-star" aria-hidden="true"></i><i class="fa-solid fa-star" aria-hidden="true"></i><i class="fa-solid fa-star" aria-hidden="true"></i><i class="fa-solid fa-star" aria-hidden="true"></i><i class="fa-solid fa-star" aria-hidden="true"></i></div>
              <p class="quote">"{quote}"</p>
              <div class="testimonial-person">
                {picture(avatar, alt, 56, 56, "assets/images/testimonials", css_class="avatar-img")}
                <div><h3>{name}</h3><span>{role}</span></div>
              </div>
            </div>
          </div>'''


# Verified client testimonials only.
#
# This list is EMPTY on purpose. It previously held four entries attributed to
# named people at named companies (Aarav Rao / Northline Consulting, Priya
# Kapoor / Verdant Foods Co., Samuel Ntuli / Harborview Logistics, Meera Joshi
# / Fieldstone Analytics), including a measurable claim that contact form
# submissions doubled. None of them was real, so all four were removed.
#
# Add a tuple here ONLY for a testimonial a real client has actually given and
# approved for publication:
#
#     (avatar_name, avatar_alt, quote, person_name, person_role)
#
# The whole visible section below is generated from this list. With the list
# empty, no heading, carousel, arrows, dots or spacing are emitted at all, so
# the page has no placeholder and no gap. Adding the first verified entry
# brings the section back with no other change needed.
TESTIMONIALS = []

testimonial_slides_html = "\n          ".join(
    testimonial_slide(i == 0, *t) for i, t in enumerate(TESTIMONIALS)
)

# The testimonials section exists only when there is something verified to put
# in it. No entries means no section at all - not an empty heading or carousel.
if TESTIMONIALS:
    testimonials_section = f'''

  <!-- ============ TESTIMONIALS (carousel) ============ -->
  <section class="section section-alt">
    <div class="container">
      <div class="section-head center" data-reveal>
        <!-- <span class="eyebrow">Client Feedback</span> -->
        <h2>Testimonials</h2>
        <p style="margin:0 auto;">What clients say about working with us.</p>
      </div>
      <div class="testimonial-carousel" data-reveal id="testimonialCarousel">
        <button type="button" class="testimonial-arrow prev" id="testimonialPrev" aria-label="Previous testimonial"><i class="fa-solid fa-chevron-left" aria-hidden="true"></i></button>
        <div class="testimonial-track" id="testimonialTrack">
          {testimonial_slides_html}
        </div>
        <button type="button" class="testimonial-arrow next" id="testimonialNext" aria-label="Next testimonial"><i class="fa-solid fa-chevron-right" aria-hidden="true"></i></button>
        <div class="testimonial-dots" id="testimonialDots" role="tablist" aria-label="Testimonial navigation"></div>
      </div>
    </div>
  </section>
'''
else:
    testimonials_section = ""

# Visible hero copy, the H1 and the meta description describe what is actually
# on offer. All three revert with the registry flags.
if WEBSITE_ONLY_MODE:
    # The headline is authored as the lines it is meant to set in, not as one
    # string: css/pages/home.css shows each span as a block above 600px, so the
    # desktop break points are deliberate rather than whatever the column width
    # happens to produce, and inline below it so narrow screens wrap naturally.
    # The whitespace between the spans keeps the accessible name a single
    # sentence.
    hero_heading_lines = ["AI-Powered Solutions", "Built Around", "Your Business"]
    hero_sub = "Websites. Intelligent applications. Automation."
    hero_eyebrow = "Welcome to DeepAbi"
    hero_tagline = "Built Around Your Business"
    seo_desc = ("DeepAbi Innovations builds business, corporate, landing page and portfolio "
                "websites for businesses in Mogappair and across Chennai, with maintenance, "
                "SEO and performance support.")
    seo_title = "DeepAbi Innovations | Website Development Company in Chennai"
else:
    # Exactly two headline lines on desktop. "Built Around Your Business" is no
    # longer part of the <h1>: it is a separate, smaller supporting line below
    # it, carrying the gold-to-violet gradient and the typing reveal.
    hero_heading_lines = ["Software Built Around", "How Your Business Works"]
    hero_tagline = "Built Around Your Business"
    hero_eyebrow = "Welcome to DeepAbi"
    hero_sub = "Websites, applications, SaaS, automation and ongoing support \u2014 built in Chennai, open to projects worldwide."
    seo_title = "DeepAbi Innovations | Software, Web &amp; AI Development Company"
    seo_desc = ("Websites, custom software, applications, SaaS products, automation and "
                "integrations. Based in Mogappair, Chennai; open to projects across India "
                "and overseas.")

# Line 1 stays white; line 2 carries the ice-blue-to-cyan gradient.
hero_heading_html = "\n          ".join(
    f'<span class="hero-hl{" hero-hl-grad" if i else ""}">{line}</span>'
    for i, line in enumerate(hero_heading_lines)
)

# The mission/vision cards are no longer shown on the home page. The markup is
# kept verbatim rather than deleted: the wording is the company's own and the
# same two headlines appear on about.html, so this is a visibility decision,
# not a content one. Flip this back to True to restore the band exactly as it
# was - css/pages/home.css still carries its .mv-band rules.
SHOW_HOME_MISSION_VISION = True

MISSION_VISION_SECTION = f'''
  <!-- ============ MISSION / VISION ============ -->
  <!-- These two cards used to sit inside the hero, below the headline and the
       globe, which made the hero band carry two unrelated jobs and left the
       illustration running into the cards. They are now their own section with
       their own vertical rhythm. The markup, the copy and the card classes are
       unchanged - only the wrapper around them is new. The navy background
       continues from the hero so the two bands still read as one dark top to
       the page. -->
  <section class="mv-band" id="mission-vision">
    <div class="container">
      <div class="hero-mv-grid">
        <div class="hero-mv-card">
          <div class="hero-mv-icon"><i class="fa-solid fa-bullseye" aria-hidden="true"></i></div>
          <span class="hero-mv-label">Mission</span>
          <h2 class="hero-mv-title">{MISSION}</h2>
          <p>{MISSION_DETAIL}</p>
        </div>
        <div class="hero-mv-card">
          <div class="hero-mv-icon"><i class="fa-solid fa-star" aria-hidden="true"></i></div>
          <span class="hero-mv-label">Vision</span>
          <h2 class="hero-mv-title">{VISION_HEADLINE}</h2>
          <p>{VISION_DETAIL}</p>
        </div>
      </div>
    </div>
  </section>
'''

mission_vision_section = MISSION_VISION_SECTION if SHOW_HOME_MISSION_VISION else ""
buyer_questions_section = buyer_questions(BUYER_QUESTIONS, alt=True)

# ---------------------------------------------------------------------------
# Section C: business problems we solve.
#
# These are EXAMPLE situations, deliberately worded as patterns rather than as
# work already delivered for a named client. Each one names the group that
# addresses it, so the section connects a reader's own symptom to a service
# instead of repeating the service descriptions from section B.
# ---------------------------------------------------------------------------
BUSINESS_PROBLEMS = [
    ("fa-solid fa-keyboard", "The same details get typed in twice",
     "An enquiry arrives, then someone re-enters it into a spreadsheet, and again into an invoice.",
     "AI &amp; Business Automation", "service-ai-automation.html"),
    ("fa-solid fa-link-slash", "Tools do not talk, so records drift apart",
     "The same customer exists in three systems under three slightly different names.",
     "Integrations &amp; Modernisation", "service-integrations.html"),
    ("fa-solid fa-comments", "Approvals live in scattered messages",
     "A request is approved in a chat thread, and nobody can find who agreed to what, or when.",
     "Custom Business Software", "service-custom-software.html"),
    ("fa-solid fa-table-list", "Reports are assembled by hand",
     "Someone spends the first morning of every week copying figures into the same summary.",
     "AI &amp; Business Automation", "service-ai-automation.html"),
    ("fa-solid fa-file-invoice", "Documents are processed one at a time",
     "Invoices, forms or delivery notes are read and retyped because nothing extracts them.",
     "AI &amp; Business Automation", "service-ai-automation.html"),
    ("fa-solid fa-screwdriver-wrench", "Existing software needs fixes or new features",
     "Something built a while ago still works, but has become slow to change or risky to touch.",
     "Maintenance &amp; Support", "service-software-maintenance.html"),
]

problems_html = "\n        ".join(
    f'''<div class="prob-item" data-reveal>
          <div class="prob-icon"><i class="{icon}" aria-hidden="true"></i></div>
          <div class="prob-body">
            <h3>{title}</h3>
            <p>{desc}</p>
            <a class="prob-link" href="{href}">{service} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
          </div>
        </div>'''
    for icon, title, desc, service, href in BUSINESS_PROBLEMS)

# ---------------------------------------------------------------------------
# Section F: maintenance and ongoing support.
#
# Deliberately scoped: it says what maintenance covers and where it stops, so
# it does not read as unlimited support. Response times are not stated here
# because none has been agreed as a published commitment.
# ---------------------------------------------------------------------------
MAINTENANCE_POINTS = [
    ("fa-solid fa-bug", "Bug fixes and troubleshooting", "Reported faults reproduced and traced to the cause, not patched at the surface."),
    ("fa-solid fa-rotate", "Dependency and compatibility updates", "Browsers, devices and the libraries underneath your software all keep moving."),
    ("fa-solid fa-gauge-high", "Performance improvements", "A system that was quick with a thousand records is not automatically quick with a hundred thousand."),
    ("fa-solid fa-heart-pulse", "Monitoring and backup checks", "Where monitoring and backups are part of the agreed arrangement, they are verified rather than assumed."),
    ("fa-solid fa-circle-plus", "Small enhancements", "The extra field everyone keeps asking for, or the screen that takes three clicks too many."),
    ("fa-solid fa-clipboard-check", "Assessment of software built elsewhere", "We take on other people's software where the code is in a reviewable state &mdash; starting with an assessment, not a promise."),
]

maintenance_html = "\n        ".join(
    f'''<div class="rf-item" data-reveal>
          <div class="rf-icon"><i class="{icon}" aria-hidden="true"></i></div>
          <h4>{title}</h4>
          <p>{desc}</p>
        </div>'''
    for icon, title, desc in MAINTENANCE_POINTS)

body = f'''
  <!-- ============ HERO ============ -->
  <section class="hero" id="hero">
    <div class="hero-bg" aria-hidden="true">
      <canvas id="particles"></canvas>
      <div class="mesh-blob blob-1"></div>
      <div class="mesh-blob blob-2"></div>
      <div class="mesh-blob blob-3"></div>
    </div>

    <div class="container hero-grid">
      <!-- The three hero blocks deliberately carry no data-reveal. The entrance
           animation hides its target with opacity:0 until JavaScript marks it
           visible, which for above-the-fold content delays the largest paint by
           roughly a second (measured: LCP 3096ms -> 2536ms at 375px and 3908ms
           -> 2904ms at 1440px on a throttled connection). Below the fold the
           reveal costs nothing and is left exactly as it was. -->
      <div class="hero-content">
        <p class="hero-eyebrow">{hero_eyebrow}</p>
        <h1 class="hero-heading">
          {hero_heading_html}
        </h1>
        <!-- The complete phrase ships in .tag-text, so it is readable with
             JavaScript off and under reduced motion. The looping animation
             marks .tag-text aria-hidden and moves the accessible text to a
             single visually hidden copy, so a screen reader announces the
             phrase once rather than on every loop. -->
        <p class="hero-tagline" id="heroTagline"><span class="tag-text">{hero_tagline}</span></p>
        <p class="hero-sub">{hero_sub}</p>

        <div class="hero-actions">
          <a href="contact.html" class="btn btn-accent">Discuss Your Project <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
          <a href="services.html" class="btn btn-secondary">Explore Services</a>
        </div>
      </div>

      <div class="hero-visual" id="heroParallax">
        <!-- Hero device illustration. AVIF and WebP are 1448x1086 and the PNG
             fallback 1280x960 - both exactly 4:3, so no derivative is
             stretched. The width/height attributes carry the PNG's own pixel
             size to reserve the right box before the image arrives. The file
             is transparent and composites straight onto the hero's navy, so
             no mask, crop or fade is applied. eager=True keeps it out of the
             lazy-load batch: this is the hero image. -->
        {picture(
            "deepabi-hero-transparent",
            "A desktop monitor, tablet and phone showing DeepAbi business software, with an AI Assistant badge",
            1280, 960, "assets/images/home", css_class="hero-art", eager=True
        )}
      </div>
      <ul class="hero-benefits">
        <li class="hb-card"><i class="fa-solid fa-laptop-code hb-icon" aria-hidden="true"></i>
          <div><h2 class="hb-title">Thoughtful Design</h2><p>Clean, user-focused experiences that work.</p></div></li>
        <li class="hb-card"><i class="fa-solid fa-layer-group hb-icon" aria-hidden="true"></i>
          <div><h2 class="hb-title">Connected Systems</h2><p>Web, mobile and business tools that work together.</p></div></li>
        <li class="hb-card"><i class="fa-solid fa-chart-simple hb-icon" aria-hidden="true"></i>
          <div><h2 class="hb-title">Built to Scale</h2><p>Reliable, secure and ready for growth.</p></div></li>
        <li class="hb-card"><i class="fa-solid fa-headset hb-icon" aria-hidden="true"></i>
          <div><h2 class="hb-title">Ongoing Support</h2><p>Real help, updates and long-term care.</p></div></li>
      </ul>
    </div>

    <!-- The hero statistics strip was removed here. It animated four counters -
         12+ Projects Delivered, 2+ Years Building, 24/7 Support & Monitoring and
         15+ Technologies Mastered - none of which was evidenced, and the 24/7
         figure was a service-level promise rather than a statistic. No
         replacement numbers have been invented. If verified figures are ever
         available, the strip was a `.stat-strip.hero-stats` grid of
         `.stat-item` blocks, each holding a `span.counter[data-target]`
         animated by initCounters() in js/common.js. -->

  </section>

  <!-- ============ WHAT WE BUILD ============ -->
  <section class="section" id="what-we-build">
    <div class="container">
      <div class="section-head center" data-reveal>
        <!-- <span class="eyebrow cyan">What We Do</span> -->
        <h2>What We Build</h2>
        <p style="margin:0 auto;">{wwb_lede}</p>
      </div>
      <div class="wwb-grid">
      {wwb_cards_html}
      </div>
    </div>
  </section>

  <!-- ============ BUSINESS PROBLEMS (C) ============ -->
  <section class="section section-alt" id="problems">
    <div class="container">
      <div class="section-head center" data-reveal>
        <h2>Problems This Work Solves</h2>
        <p style="margin:0 auto;">Common situations we are asked about. These are example use cases, not completed customer projects.</p>
      </div>
      <div class="prob-grid">
        {problems_html}
      </div>
    </div>
  </section>

  <!-- ============ FEATURED PROJECT ============ -->
  <section class="section" id="featured-project">
    <div class="container">
      <div class="section-head" data-reveal>
        <h2>Our Success Stories</h2>
        <p>A commercial website built around products and customer enquiries.</p>
      </div>
      <!-- The featured story is the one delivered client project. It shows the
           same screenshot as the Projects page case study and points at the
           same destination that card uses - the live client site - so the two
           pages never disagree about what this project is or where it goes. -->
      <div class="featured-project" data-reveal>
        <div class="featured-visual">
          <a class="featured-visual-link" href="https://hmunique.com/" target="_blank" rel="noopener noreferrer"
             aria-label="Visit the live HM Unique website, hmunique.com, in a new tab">
            {picture("hmunique-live-site", "Screenshot of the HM Unique home page, showing the site header, navigation and the Electricals banner", 800, 550, "assets/images/projects")}
          </a>
          <span class="featured-badge" aria-hidden="true"><i class="fa-solid fa-window-maximize"></i></span>
        </div>
        <div class="featured-copy">
          <span class="featured-kicker">Website Development</span>
          <h3 class="featured-title"><a class="featured-title-link" href="https://hmunique.com/" target="_blank" rel="noopener noreferrer">Commercial Hardware &amp; Industrial Supply</a></h3>
          <p class="featured-desc">A corporate website bringing product categories, business information and customer enquiries together.</p>
          <ul class="featured-list">
            <li><i class="fa-solid fa-check" aria-hidden="true"></i> Responsive design</li>
            <li><i class="fa-solid fa-check" aria-hidden="true"></i> Product showcase</li>
            <li><i class="fa-solid fa-check" aria-hidden="true"></i> Business information</li>
            <li><i class="fa-solid fa-check" aria-hidden="true"></i> Enquiry integration</li>
          </ul>
          <a href="https://hmunique.com/" class="btn btn-violet" target="_blank" rel="noopener noreferrer"
             aria-label="View the project: visit the live HM Unique website in a new tab">View Project <i class="fa-solid fa-arrow-up-right-from-square" aria-hidden="true"></i></a>
        </div>
      </div>
    </div>
  </section>
{testimonials_section}
  <!-- ============ WHY DEEPABI ============ -->
  <section class="section" id="why-deepabi">
    <div class="container">
      <div class="section-head center" data-reveal>
        <!-- <span class="eyebrow">Why Choose Us</span> -->
        <h2>Why DeepAbi</h2>
        <p style="margin:0 auto;">An AI, custom software and IT solutions company built around reliability, transparency and work you can actually verify.</p>
      </div>
      <div class="grid-3">
        <div class="card why-card" data-reveal><div class="card-icon"><i class="fa-solid fa-bolt" aria-hidden="true"></i></div><h3>Fast, Disciplined Delivery</h3><p>Clear timelines and structured phases, with a working first phase agreed before the whole scope is committed.</p></div>
        <div class="card why-card" data-reveal><div class="card-icon"><i class="fa-solid fa-shield-halved" aria-hidden="true"></i></div><h3>Secure by Design</h3><p>Access control, dependency hygiene and sensible defaults built in from the first commit, not bolted on afterward.</p></div>
        <div class="card why-card" data-reveal><div class="card-icon"><i class="fa-solid fa-diagram-project" aria-hidden="true"></i></div><h3>Built to Change</h3><p>Systems are structured so the next requirement is an edit, not a rebuild &mdash; because the second version always arrives.</p></div>
        <div class="card why-card" data-reveal><div class="card-icon"><i class="fa-solid fa-magnifying-glass-chart" aria-hidden="true"></i></div><h3>Connected, Not Isolated</h3><p>New software is designed to exchange data with the tools you already run, so it does not become one more island.</p></div>
        <div class="card why-card" data-reveal><div class="card-icon"><i class="fa-solid fa-headset" aria-hidden="true"></i></div><h3>Supported After Launch</h3><p>We stay involved with fixes, updates and small improvements &mdash; and a direct line to the people who built it.</p></div>
        <div class="card why-card" data-reveal><div class="card-icon"><i class="fa-solid fa-gauge-high" aria-hidden="true"></i></div><h3>Maintainable by Design</h3><p>Readable code, documented decisions and a handover that means you own what you paid for.</p></div>
      </div>
    </div>
  </section>

  <!-- ============ PROCESS ============ -->
  <section class="section section-alt">
    <div class="container">
      <div class="section-head center" data-reveal>
        <!-- <span class="eyebrow">Our Process</span> -->
        <h2>How We Work</h2>
        <p style="margin:0 auto;">Seven stages take your project from first conversation to a fully supported, live product.</p>
      </div>
      <div class="process-track" data-reveal>
        <div class="process-step"><div class="process-dot"><i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i><span class="process-num">01</span></div><h3>Discover</h3><p>Goals &amp; audience</p></div>
        <div class="process-step"><div class="process-dot"><i class="fa-solid fa-chart-line" aria-hidden="true"></i><span class="process-num">02</span></div><h3>Research</h3><p>Market analysis</p></div>
        <div class="process-step"><div class="process-dot"><i class="fa-solid fa-pen-ruler" aria-hidden="true"></i><span class="process-num">03</span></div><h3>Design</h3><p>Wireframes &amp; UI</p></div>
        <div class="process-step"><div class="process-dot"><i class="fa-solid fa-code" aria-hidden="true"></i><span class="process-num">04</span></div><h3>Development</h3><p>Scalable build</p></div>
        <div class="process-step"><div class="process-dot"><i class="fa-solid fa-vial" aria-hidden="true"></i><span class="process-num">05</span></div><h4>Testing</h4><p>Cross-device QA</p></div>
        <div class="process-step"><div class="process-dot"><i class="fa-solid fa-rocket" aria-hidden="true"></i><span class="process-num">06</span></div><h3>Deployment</h3><p>Production launch</p></div>
        <div class="process-step"><div class="process-dot"><i class="fa-solid fa-screwdriver-wrench" aria-hidden="true"></i><span class="process-num">07</span></div><h3>Maintenance</h3><p>Ongoing support</p></div>
      </div>
    </div>
  </section>

  <!-- ============ MAINTENANCE &amp; SUPPORT (F) ============ -->
  <section class="section section-alt" id="maintenance">
    <div class="container">
      <div class="section-head center" data-reveal>
        <h2>After Launch: Maintenance &amp; Support</h2>
        <p style="margin:0 auto;">Keep your software running smoothly with hosting, updates, fixes and ongoing improvements.</p>
      </div>
      <div class="rf-grid">
        {maintenance_html}
      </div>
      <div class="maint-note" data-reveal>
        <p>Larger pieces of work &mdash; a capability the system never had &mdash; are scoped and quoted separately rather than absorbed into a support arrangement. Coverage and response times are agreed per engagement.</p>
        <a href="service-software-maintenance.html" class="btn btn-secondary">Explore Cloud &amp; Maintenance <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>
    </div>
  </section>

{mission_vision_section}{buyer_questions_section}
  <!-- ============ CTA ============ -->
  <section class="section section-cta-wrap">
    <div class="container">
      <div class="cta-section" data-reveal>
        <h2>Tell us what you want to build, automate or fix</h2>
        <p>Describe the problem rather than the solution &mdash; what gets retyped, what breaks, or what takes too long. We are based in Mogappair, Chennai, and work with businesses there, elsewhere in India and overseas.</p>
        <a href="contact.html" class="btn btn-accent">Start Your Project <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>
    </div>
  </section>
'''

page(
    filename="index.html",
    active="home",
    title=seo_title,
    description=seo_desc,
    body=body,
    canonical_path="",
    # The full Mission/Vision section sits directly above the footer on this
    # page, so the footer's one-line mission strip would repeat it verbatim.
    show_footer_mission=False,
    extra_css='<link rel="stylesheet" href="css/pages/home.css">',
    extra_js='<script src="js/pages/home.js"></script>',
    schema=SCHEMA,
    body_class="hero-dark",
)
