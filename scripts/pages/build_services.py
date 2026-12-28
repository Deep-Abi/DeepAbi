"""Services page — high-level overview of DeepAbi's eight service categories.

The detailed Website Development material that used to live on this page has
moved, unchanged, to service-website-development.html (built by
build_website_development.py). This page now carries one overview block per
service, using the same .service-block component the page always used:
alternating image side, small label, title, short description, capability
list, CTA.

Each block's id matches the slug used by the navbar mega menu
(services.html#web-applications and friends), so those links now land on real
content instead of the top of the page.

Images are temporary re-uses of existing project assets. Swapping in a real
one later means changing the (image, folder) pair in SERVICES below — nothing
else changes.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_site import (page, picture, SERVICE_REGISTRY, PUBLIC_SERVICE_SLUGS, WEBSITE_ONLY_MODE,
                        WEBSITE_SUBSERVICES)
from build_site import buyer_questions

# Buyer questions for the Services page. This page exists to help a visitor
# choose, so every question here is about telling the services apart or about
# what to do when none of them is obviously right. Nothing here repeats a
# question answered on an individual service page.
BUYER_QUESTIONS = [
  ('I am not sure which of these I need. What should I describe?',
   'The problem, not the solution. What is being retyped between systems, what breaks regularly, what takes a person a day that should take an hour. That description places the work far more reliably than choosing a service name first.'),
  ('What is the difference between a website and a web application?',
   'A website presents the business so a visitor can understand it and get in touch. A web application is software people sign into and use to do their work &mdash; records, workflow, permissions, reporting. They are built differently and cost differently, and the distinction matters more than the fact both run in a browser.'),
  ('Can more than one of these be part of the same project?',
   'Often, yes &mdash; a store with an integration behind it, or an application with automation inside it. Where that makes sense, the parts are scoped together and each one identified, so they are planned against the same decisions rather than reconciled afterwards. Sometimes running them as separate pieces of work is the better call, and we will say so.'),
  ('What if none of these fits what we need?',
   'We will say so. Being told a problem is better solved by a tool you can buy, or by changing a process rather than building anything, is more useful than being sold the nearest-looking service.'),
]
buyer_questions_section = buyer_questions(
    BUYER_QUESTIONS, heading="Choosing between these")

SCHEMA = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.deepabi.com/"},
    {"@type": "ListItem", "position": 2, "name": "Services", "item": "https://www.deepabi.com/services.html"}
  ]
}
</script>'''


def service_block(anchor, eyebrow, title, desc, items, image_name, image_alt, icon,
                  cta_label, cta_href, folder="assets/images/services", reverse=False):
    """The page's existing service block, unchanged apart from two additions:
    a `folder` argument (so a block can use an image from any asset folder) and
    a per-service CTA label/href in place of a fixed 'Get Started'."""
    order_class = " reverse" if reverse else ""
    items_html = "\n".join(
        f'            <div class="service-list-item"><i class="fa-solid fa-check" aria-hidden="true"></i>{i}</div>'
        for i in items)
    return f'''
      <div class="service-block{order_class}" id="{anchor}" data-reveal>
        <div class="service-visual-wrap">
          <div class="service-visual">
            {picture(image_name, image_alt, 560, 373, folder)}
          </div>
          <div class="service-big-icon"><i class="{icon}" aria-hidden="true"></i></div>
        </div>
        <div>
          <span class="eyebrow">{eyebrow}</span>
          <h2 style="font-size:30px; margin-bottom:14px;">{title}</h2>
          <p style="margin-bottom:22px;">{desc}</p>
          <div class="service-list">
{items_html}
          </div>
          <a href="{cta_href}" class="service-learn-more">{cta_label} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
        </div>
      </div>'''


# (anchor, eyebrow, title, description, capabilities, image, folder, alt, icon,
#  cta label, cta href)
# All eight services now have a dedicated page; each CTA links straight to it.
# ---------------------------------------------------------------------------
# Landing-page overview sections.
#
# One section per PUBLIC category, built by walking SERVICE_REGISTRY, so the
# name, the order and the dedicated-page destination are the registry's and
# cannot drift from the desktop and mobile menus. Only the per-service detail
# below (eyebrow verb, summary, bullets, artwork, icon) lives here.
#
# Each summary is condensed from that service's OWN dedicated page, not newly
# invented wording. The two retained non-public pages (Mobile Applications,
# Desktop Applications) deliberately have no entry: they are reachable from
# the pages that describe them, never advertised here as separate services.
# ---------------------------------------------------------------------------
SERVICE_DETAIL = {
    "website-development": (
        "Launch",
        "Responsive, scalable websites and online stores for businesses, brands and organisations &mdash; fast to load, easy to update, and structured so they can grow without a rebuild.",
        ["Business and corporate websites", "Online stores and checkout",
         "Content updates without a developer", "Built to grow without a rebuild"],
        "website_development", "assets/images/services",
        "Illustration of a website being built: a laptop and a monitor showing page layouts and code, with miniature figures working on them",
        "fa-solid fa-window-maximize"),
    "custom-software": (
        "Build",
        "When no off-the-shelf product fits the way you actually operate, the software is built around the process &mdash; not the process bent around the software.",
        ["Operations and workflow systems", "Role-based access and approvals",
         "Reporting built on your own data", "Web, mobile or desktop delivery"],
        "custom_business_software", "assets/images/services",
        "Illustration of software built to order: miniature builders arranging coloured blocks into a board on a desktop screen",
        "fa-solid fa-code"),
    "web-applications": (
        "Run",
        "Software your team opens in a browser to do the work of the business &mdash; record, check, approve, report &mdash; with Android for the people who are away from a desk.",
        ["Dashboards and customer portals", "Internal operations and approvals",
         "Android apps for work on site", "One record across web and mobile"],
        "application_development", "assets/images/services",
        "Illustration of an application development cycle: a phone screen, an app launching, a testing checklist and a developer at a desk linked in a loop",
        "fa-solid fa-mobile-screen"),
    "saas-products": (
        "Productise",
        "Software delivered as an ongoing online product: customers sign up, get their own account and data, and pay for continued access. We build these for clients &mdash; the product is yours.",
        ["Sign-up and customer accounts", "Separate workspace per customer",
         "Plans, billing and renewals", "Administration for the product owner"],
        "saas_product_development", "assets/images/services",
        "Illustration of a subscription software product: a tiered platform with a dashboard, user accounts and cloud services being connected by miniature figures",
        "fa-solid fa-cubes"),
    "ai-automation": (
        "Automate",
        "Most businesses lose hours a week to work nobody chose to do &mdash; copying details between systems, compiling the same report, answering the same question. This removes those hours.",
        ["Workflow automation", "Document data extraction",
         "Routine report generation", "Human review and approval steps"],
        "ai_automation", "assets/images/services",
        "Illustration of automated workflows: a humanoid robot at the centre of linked screens showing data moving between connected systems",
        "fa-solid fa-robot"),
    "integrations": (
        "Connect",
        "Most businesses do not need another system. They need the ones they already pay for to talk to each other &mdash; and the software they already depend on to stop holding them back.",
        ["Connect the tools you already run", "Enter a record once, not twice",
         "Scheduled imports and exports", "Improve software you already own"],
        # Illustrative only. The artwork carries a readable AWS logo under
        # "Cloud Adoption". AWS is already named in the DeepAbi technology
        # stack, so it reads as a migration target, not an endorsement.
        "integration_modernisation", "assets/images/services",
        "Illustration of an IT modernisation sequence: discovery and analysis, strategy and planning, migration and re-architecture, then cloud adoption",
        "fa-solid fa-diagram-project"),
    "software-maintenance": (
        "Sustain",
        "Launch is the start. Browsers update, devices change, security issues surface and requirements move &mdash; hosting, updates and support are what keep software useful through all of it.",
        ["Hosting, domains and certificates", "Dependency and security updates",
         "Performance tuning as data grows", "Fixes for software others built"],
        "cloud_maintenance", "assets/images/services",
        "Illustration of cloud hosting and maintenance: miniature engineers servicing server racks cabled to a glowing cloud",
        "fa-solid fa-cloud"),
    "complete-it-services": (
        "Partner",
        "One partner for everything on this page, and for keeping it running afterwards. We scope the work, design it, build it, check it and then look after it &mdash; so you deal with one team rather than coordinating several.",
        ["Single point of contact for IT", "Scoping, design and quality checks",
         "Coordination across the services above", "Day-to-day running after launch"],
        # Was services/landing_page, whose screen carries a "trusted by" row of
        # real trademarks (Google, Microsoft, airbnb, HubSpot, Slack). On a
        # DeepAbi service card that reads as a client or partner list.
        "complete_it_services", "assets/images/services",
        "Illustration of an end-to-end IT service: linked platforms for planning, design, build, testing and delivery, each with miniature figures at work",
        "fa-solid fa-handshake-angle"),
}

SERVICES = []
for _i, _svc in enumerate([_s for _s in SERVICE_REGISTRY if _s.get("menu")], 1):
    _d = SERVICE_DETAIL.get(_svc["slug"])
    if not _d:
        continue
    _verb, _desc, _items, _img, _folder, _alt, _icon = _d
    SERVICES.append((
        _svc["slug"],
        f"{_i:02d} \u00b7 {_verb}",
        _svc["label"],
        _desc, _items, _img, _folder, _alt, _icon,
        f'Explore {_svc["label"]}', _svc["page"],
    ))

VISIBLE = [row for row in SERVICES if row[0] in PUBLIC_SERVICE_SLUGS]

blocks = "\n".join(
    service_block(anchor, eyebrow, title, desc, items, img, alt, icon, cta_label, cta_href,
                  folder=folder, reverse=(i % 2 == 1))
    for i, (anchor, eyebrow, title, desc, items, img, folder, alt, icon, cta_label, cta_href)
    in enumerate(VISIBLE))

quicknav = "\n".join(
    f'        <a href="#{anchor}">{title}</a>' for anchor, _e, title, *_rest in VISIBLE)

# A pill row of one is noise, so it only renders with more than one service.
# The pill row of service names is gone: the hero now carries exactly the same
# eight links directly above it, so this repeated the list twice on one screen.
# `quicknav` is left defined in case the row is ever wanted back.
quicknav_block = ""

# In website-only mode the page would otherwise carry a single block of
# content. The website sub-offerings are summarised here as compact cards
# that link into their sections on the dedicated Website Development page,
# so the overview stays useful without duplicating that page wholesale.
if WEBSITE_ONLY_MODE:
    _cards = "\n".join(
        '        <a href="%s" class="card"><div class="card-icon"><i class="%s"></i></div>'
        '<h3>%s</h3><p>%s.</p></a>' % (href, icon, label, blurb)
        for icon, label, blurb, href in WEBSITE_SUBSERVICES[1:])
    website_offerings = (
        '\n  <div class="section section-alt">\n'
        '    <div class="container">\n'
        '      <div class="section-head center" data-reveal>\n'
        '        <h2>What a website project can include</h2>\n'
        '        <p style="margin:0 auto;">Each of these is covered in detail on the '
        'Website Development page.</p>\n'
        '      </div>\n'
        '      <div class="grid-4" data-reveal>\n' + _cards + '\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n\n')
else:
    website_offerings = ""

# Visible wording tracks the registry: the page must describe what is
# actually on offer, not the full eight-service catalogue.
if WEBSITE_ONLY_MODE:
    hero_h1 = "Websites built for how your business needs to be found"
    hero_lede = ("Business, corporate, landing page and portfolio websites &mdash; with the "
                 "maintenance, SEO and performance work that keeps them earning their place "
                 "after launch.")
    hero_cta = "Explore Website Development"
    cta_h2 = "Ready to start your website project?"
    cta_p = ("Tell us what your business needs from its website and we'll come back with a "
             "realistic scope &mdash; no obligation.")
    seo_title = "Website Development Services in Chennai | DeepAbi Innovations"
    seo_desc = ("Professional website development in Chennai \u2014 business, corporate, landing "
                "page and portfolio websites, with ongoing maintenance, SEO and performance "
                "optimization.")
else:
    hero_h1 = "Build new systems. Connect what you run. Keep it working."
    hero_lede = ("Five areas of work covering the whole life of a business system &mdash; "
                 "automating the repetitive parts, building what no tool fits, connecting "
                 "the tools you already have, and supporting all of it after launch.")
    hero_cta = "Explore Solutions"
    cta_h2 = "Not sure which of these fits?"
    cta_p = ("Describe the problem rather than the solution &mdash; what gets retyped, what "
             "breaks, or what takes too long. We'll tell you which of these applies, or if "
             "none does.")
    seo_title = "Software Development Services | DeepAbi Innovations"
    seo_desc = ("Websites and e-commerce, custom software, apps, SaaS, AI automation, "
                "system integration and ongoing IT support \u2014 and how to choose "
                "between them.")

# ---------------------------------------------------------------------------
# Services hero illustration: visibility follows the service configuration.
#
# The artwork names all eight service lines as text baked into the image -
# Website Development plus Web Applications, Mobile Applications, Desktop
# Applications, Custom Software, SaaS Products, AI & Automation and Software
# Maintenance. While only Website Development is public, that advertises seven
# services the rest of the page deliberately does not offer, and the wording
# cannot be corrected without regenerating the artwork.
#
# So the whole visual is hidden in website-only mode and the hero becomes a
# single column, which leaves no empty image slot behind. Nothing is deleted:
# the asset, all four of its formats and the picture() call below are preserved
# exactly, and the illustration returns on its own as soon as more than one
# service is public. The flag is derived, not hand-set, so it cannot drift out
# of step with SERVICE_REGISTRY.
# Held off for a second reason now. The artwork names the OLD eight service
# lines as text baked into the image - including Mobile Applications, Desktop
# Applications and SaaS Products, which are no longer presented as top-level
# services, and omitting Integrations & Modernisation, which is. Showing it
# would advertise a service list the rest of the page contradicts. The asset,
# all four formats and the picture() call below are preserved untouched; this
# returns to a derived flag once replacement artwork naming the five groups is
# supplied. See the asset list in the delivery notes.
SHOW_SERVICES_HERO_ILLUSTRATION = False

SERVICES_HERO_ILLUSTRATION = picture(
    "services-hero-illustration",
    "Illustration of connected service modules orbiting a central hub, representing DeepAbi's full-lifecycle service offering",
    480, 400, "assets/images/services", loading="eager")

if SHOW_SERVICES_HERO_ILLUSTRATION:
    # loading="eager" on the picture above: when shown, this illustration is fully
    # inside the first viewport at every width tested and is the page's largest
    # contentful paint. Deliberately not fetchpriority="high".
    services_hero_visual = (
        '      <div class="services-hero-visual">\n'
        '        <div class="hero-visual-glow" aria-hidden="true"></div>\n'
        '        ' + SERVICES_HERO_ILLUSTRATION + '\n'
        '      </div>\n')
    services_hero_grid_class = "container services-hero-grid"
else:
    services_hero_visual = ""
    services_hero_grid_class = "container services-hero-grid services-hero-text-only"

# ---------------------------------------------------------------------------
# Hero service list.
#
# Built from SERVICES itself, so the names, anchors and wording are whatever
# the page actually renders further down - never a list typed out separately
# that can drift from the sections it points at. Each entry's slug is already
# the id of its section, so the links cannot point at an anchor that is not
# there.
#
# The blurb is the real description shortened to its opening clause: the full
# paragraph belongs in the section, not in a hero chip.
# ---------------------------------------------------------------------------
def _hero_blurb(desc, limit=86):
    """First clause of the real description, cut on a boundary, never mid-word."""
    for mark in (" \u2014 ", ". "):
        head = desc.split(mark)[0]
        if len(head) <= limit:
            return head.rstrip(" .,")
    head = desc[:limit]
    return head[:head.rfind(" ")].rstrip(" .,") + "\u2026"


def hero_service_items():
    rows = []
    for svc in SERVICES:
        slug, _eyebrow, title, desc, _feats, _img, _folder, _alt, icon = svc[:9]
        # Name only. One-line descriptions were truncating mid-phrase, and the
        # full explanation is in the section each link points at.
        rows.append(
            f'        <li><a class="sv-chip" href="#{slug}">'
            f'<i class="{icon}" aria-hidden="true"></i>'
            f'<span class="sv-chip-name">{title}</span></a></li>')
    return "\n".join(rows)


hero_services_html = hero_service_items()


body = f'''
  <div class="page-header services-hero sv-hero">
    <div class="hero-bg" aria-hidden="true">
      <div class="mesh-blob blob-1"></div>
      <div class="mesh-blob blob-2"></div>
    </div>
    <div class="container sv-hero-inner">
      <h1>Find the Service That Fits the Problem</h1>
      <p>Each service below answers a different business problem. If you are not sure which applies, describe what is costing time and we will help you place it.</p>
      <div class="sv-hero-actions">
        <a href="contact.html" class="btn btn-accent btn-lg">Discuss Your Project <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>
    </div>
    <div class="sv-hero-art">
      {picture("deepabi-services-art-transparent",
               "Five connected software panels: a website, a business dashboard, an automation workflow, a mobile application and cloud health monitoring",
               1920, 640, "assets/images/services", css_class="sv-hero-art-img", eager=True)}
    </div>
    <div class="container">
      <nav class="sv-hero-nav" aria-label="Services on this page">
        <ul class="sv-chips">
{hero_services_html}
        </ul>
      </nav>
    </div>
  </div>

  <div class="section" id="service-categories" style="padding-bottom:0;">
    <div class="container">
{quicknav_block}
{blocks}
    </div>
  </div>

{website_offerings}{buyer_questions_section}  <div class="section">
    <div class="container">
      <div class="cta-section" data-reveal>
        <h2>{cta_h2}</h2>
        <p>{cta_p}</p>
        <a href="contact.html" class="btn btn-accent">Start Your Project <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>
    </div>
  </div>
'''

page(
    filename="services.html",
    active="services",
    title=seo_title,
    description=seo_desc,
    body=body,
    extra_css='<link rel="stylesheet" href="css/pages/services.css">',
    schema=SCHEMA,
    body_class="hero-dark",
)
