# -*- coding: utf-8 -*-
"""
Build script for the DeepAbi static site.
Assembles each HTML page from a shared <head> SEO block, navbar, mobile menu,
floating contact launcher, and footer, plus page-specific body content and
page-specific CSS/JS includes. Run once during development; output is plain
static HTML with no runtime dependency on this script.
"""
import os as _os
import re as _re
import hashlib as _hashlib

ROOT = _os.path.dirname(_os.path.abspath(__file__))  # deepabi-site/ (parent of scripts/)
ROOT = _os.path.dirname(ROOT) if _os.path.basename(ROOT) == "scripts" else ROOT
SITE_URL = "https://www.deepabi.com"

# ---------------- Brand copy ----------------
MISSION = "Driving Economic Empowerment for People"
MISSION_DETAIL = "We build technology that creates real economic opportunity for the businesses and people behind it."
ABOUT_MISSION_PARAGRAPH = "DeepAbi is committed to driving economic empowerment by helping businesses, entrepreneurs and organizations establish a strong digital presence through modern, scalable and innovative technology solutions. Every website, application and digital experience we build is designed to create opportunities, improve accessibility and contribute to sustainable business growth."
VISION_HEADLINE = "Ambition Beyond Imagination"
VISION_BODY = "We envision DeepAbi becoming a globally trusted technology company delivering innovative digital experiences that transform businesses and empower communities worldwide."
VISION_DETAIL = "Becoming a globally trusted technology company delivering experiences that transform businesses worldwide."
ABOUT_VISION_PARAGRAPH = "DeepAbi envisions becoming a globally respected technology company that continuously pushes the boundaries of innovation, engineering excellence and digital transformation. Our ambition extends beyond conventional solutions, striving to create technologies that inspire growth, empower businesses and shape the future of digital experiences."
TAGLINE_PRIMARY = "Driving Economic Empowerment Through Technology"
TAGLINE_SECONDARY = "Ambition Beyond Imagination"
TAGLINE_THIRD = "Engineering Tomorrow's Intelligence"

# ---------------- Contact ----------------
# Single source of truth for every contact detail rendered across the site.
#
# TWO addresses, with different jobs. Do not collapse them into one.
#   EMAIL_PRIMARY   - the public business address. Used for every general
#                     enquiry CTA, the floating contact button, the top bar,
#                     the mobile menu and the primary contact metadata.
#   EMAIL_SECONDARY - the approved technical address. Used where a technical
#                     contact is intended: the footer contact list and the
#                     Contact page's email card.
# EMAIL is kept as an alias of EMAIL_PRIMARY so existing call sites keep
# working; new code should name the address it means.
EMAIL_PRIMARY = "hello@deepabi.com"          # public / general enquiries
EMAIL_SECONDARY = "deepabi.tech@gmail.com"   # technical contact
EMAIL = EMAIL_PRIMARY
PHONE_1_DISPLAY = "+91 89460 97125"      # primary
PHONE_1_TEL = "+918946097125"
PHONE_2_DISPLAY = "+91 93445 97125"      # secondary
PHONE_2_TEL = "+919344597125"
WHATSAPP_URL = f"https://wa.me/{PHONE_1_TEL.replace('+','')}"

# ---------------- SEO keyword pool (used sparingly, naturally, across pages) ----------------
# Google ignores meta keywords for ranking; this stays only as a compact,
# honest summary of what the company does and where. Real targeting lives in
# the titles, headings, body copy and structured data.
#
# Two pools, selected by the service-visibility flags further down (see
# SEO_KEYWORDS near SERVICE_REGISTRY). The full pool is the company's long-term
# list. The website-only pool is that SAME list with every entry that advertises
# a hidden service removed - nothing reworded, nothing added. Restoring the
# services restores the full list.
SEO_KEYWORDS_ALL = (
    "software development company in Chennai, software company in Chennai, "
    "custom software development Chennai, application development company Chennai, "
    "website development company in Chennai, ecommerce website development Chennai, "
    "web application development Chennai, Android app development Chennai, "
    "SaaS development Chennai, AI automation solutions Chennai, "
    "business automation Chennai, system integration Chennai, "
    "cloud hosting and software maintenance Chennai, "
    "software development company in Mogappair, website development company in Mogappair, "
    "DeepAbi Innovations, DeepAbi"
)

# Entries kept verbatim from the list above. The removed ones named services
# that are not public: custom software, application / web / mobile / desktop
# development, SaaS, AI and business automation, software maintenance, and the
# two generic "software development/company" descriptors. "software company
# Ambattur" and "software company Anna Nagar" have since been dropped from both
# lists: DeepAbi is based in Mogappair, Chennai and those entries claimed a
# presence in other suburbs that nothing on the site supports. Locality signal
# lives in the real address, in areaServed and in the meta descriptions, which
# all name Mogappair, Chennai.
SEO_KEYWORDS_WEBSITE_ONLY = (
    "website development company in Chennai, "
    "website development company in Mogappair, "
    "DeepAbi Innovations, DeepAbi"
)


# Home | Services | Projects | About | Contact.
# The "services" KEY is unchanged - every page passes active="services" and the
# mega-menu builder keys off it - but the visible label is now "Services".
# Technologies left the main menu to keep it to five items; it is still linked
# from the footer and from the service pages that depend on it.
NAV_ITEMS = [
    ("home", "index.html", "Home"),
    ("services", "services.html", "Services"),
    ("projects", "projects.html", "Projects"),
    ("about", "about.html", "About"),
    ("contact", "contact.html", "Contact"),
]

# ===========================================================================
# SERVICE REGISTRY  —  the single source of truth for service visibility
# ===========================================================================
# Every service DeepAbi has built content for lives here. `public` decides
# whether it appears anywhere on the public website: navigation, the Services
# page, the home "What We Build" grid, the Projects demo categories, the
# Contact form's service selector, related-service links, structured data and
# the sitemap all derive from this list. Nothing is deleted when a service is
# hidden — its generator, its dedicated page, its demos and its assets stay in
# the project exactly as they are, and its page keeps working at its URL.
#
# TO RESTORE A SERVICE: set its "public" to True and rebuild every page
# (see docs/BUILD.md). To restore all eight, set them all to True.
#
#   slug        the service identifier, used as the page anchor, the demo
#               category key and the dedicated page filename suffix
#   label       display name (may contain HTML entities, e.g. &amp;)
#   icon        Font Awesome class
#   menu_blurb  one-line description used in the navbar mega menu
#   page        the dedicated page for this service
#   contact     the label shown in the Contact form's service selector
#   public      whether the service is currently offered publicly
# ---------------------------------------------------------------------------
SERVICE_REGISTRY = [
    # ---- The eight service categories the company leads with, in the agreed
    # order. `menu` puts a service in the Services menu; `public` makes its
    # page indexable. Website Development leads.
    #
    # NOTE: "Consulting, Design & QA" is an agreed category with no page yet,
    # so it is not listed here. It appears as an unlinked card on the home
    # page and is reported as needing a destination; adding its page here is
    # all that is required to put it in the menu. ----
    {"slug": "website-development", "label": "Website Development &amp; E-commerce",
     "icon": "fa-solid fa-window-maximize",
     "menu_blurb": "Business sites, portals and online stores",
     "page": "service-website-development.html",
     "footer": True, "menu": True,
     "contact": "Website or E-commerce", "public": True},

    {"slug": "custom-software", "label": "Custom Business Software",
     "icon": "fa-solid fa-code",
     "menu_blurb": "Systems built around your exact process",
     "page": "service-custom-software.html",
     "footer": True, "menu": True,
     "contact": "Custom Software", "public": True},

    {"slug": "web-applications", "label": "Application Development",
     "icon": "fa-solid fa-mobile-screen",
     "menu_blurb": "Web and Android applications",
     "page": "service-web-applications.html",
     "footer": True, "menu": True,
     "contact": "Web or Android Application", "public": True},

    {"slug": "saas-products", "label": "SaaS &amp; Product Development",
     "icon": "fa-solid fa-cubes",
     "menu_blurb": "Subscription software with customer accounts",
     "page": "service-saas-products.html",
     "footer": True, "menu": True,
     "contact": "SaaS or Product Development", "public": True},

    {"slug": "ai-automation", "label": "AI &amp; Automation",
     "icon": "fa-solid fa-robot",
     "menu_blurb": "Automate repetitive work and document handling",
     "page": "service-ai-automation.html",
     "footer": True, "menu": True,
     "contact": "AI &amp; Automation", "public": True},

    {"slug": "integrations", "label": "Integration &amp; Modernisation",
     "icon": "fa-solid fa-diagram-project",
     "menu_blurb": "Connect existing tools and improve existing software",
     "page": "service-integrations.html",
     "footer": True, "menu": True,
     "contact": "Integration &amp; Modernisation", "public": True},

    {"slug": "software-maintenance", "label": "Cloud &amp; Maintenance",
     "icon": "fa-solid fa-cloud",
     "menu_blurb": "Hosting, updates and support after launch",
     "page": "service-software-maintenance.html",
     "footer": True, "menu": True,
     "contact": "Cloud &amp; Maintenance", "public": True},

    {"slug": "complete-it-services", "label": "Complete IT Services",
     "icon": "fa-solid fa-handshake-angle",
     "menu_blurb": "One partner across everything IT",
     "page": "service-complete-it-services.html",
     "footer": True, "menu": True,
     "contact": "Complete IT Services", "public": True},

    # ---- Capabilities described inside the categories above. Their pages stay
    # unlisted until their content has been folded in and reviewed. The mobile
    # applications page still describes iOS and must not be linked while the
    # agreed scope is web and Android only. ----
    {"slug": "mobile-applications", "label": "Mobile Applications",
     "icon": "fa-solid fa-mobile-screen",
     "menu_blurb": "Apps built around your services",
     "page": "service-mobile-applications.html",
     "menu": False,
     "contact": "Web or Android Application", "public": False},

    {"slug": "desktop-applications", "label": "Desktop Applications",
     "icon": "fa-solid fa-desktop",
     "menu_blurb": "Internal tools and desktop software",
     "page": "service-desktop-applications.html",
     "menu": False,
     "contact": "Custom Software", "public": False},
]


ALL_SERVICE_SLUGS = [s["slug"] for s in SERVICE_REGISTRY]
PUBLIC_SERVICES = [s for s in SERVICE_REGISTRY if s["public"]]
PUBLIC_SERVICE_SLUGS = [s["slug"] for s in PUBLIC_SERVICES]
HIDDEN_SERVICE_SLUGS = [s["slug"] for s in SERVICE_REGISTRY if not s["public"]]

# True when Website Development is the only public service. This is DERIVED,
# not a separate switch: make any other service public and the site returns to
# its multi-service presentation automatically.
WEBSITE_ONLY_MODE = PUBLIC_SERVICE_SLUGS == ["website-development"]

# What the shared footer says the company builds. It has to agree with what is
# actually public: while only Website Development is switched on, the footer
# must not advertise applications or custom software. This derives from the
# same flags as the navigation and the sitemap, so restoring a service restores
# the wording with it. The locality wording is deliberately left untouched here
# - geographic targeting is a separate decision.
if WEBSITE_ONLY_MODE:
    FOOTER_BUILDS = "builds professional websites"
else:
    FOOTER_BUILDS = "builds AI automation, custom software and web applications"

# Meta keywords follow the same flags. Google ignores this tag for ranking, so
# this is a consistency correction, not an optimisation.
SEO_KEYWORDS = SEO_KEYWORDS_WEBSITE_ONLY if WEBSITE_ONLY_MODE else SEO_KEYWORDS_ALL


# ---------------------------------------------------------------------------
# Shared service-page sections
#
# Every service page carries the same eight parts in the same order: headline
# and introduction, who it helps, problems addressed, example capabilities,
# delivery process, ongoing support, related services, enquiry CTA. The three
# below are generated from one place so the pages cannot drift apart as copy
# is edited. Audience and problem copy comes from scripts/pages/service_data.py.
# ---------------------------------------------------------------------------
def audience_needs(pairs, heading="Who this is for",
                   lede="Example situations, not completed client projects.",
                   cta_href=None, cta_label=None):
    """One section that replaces the separate "Who this is for" chip row and
    "Problems this addresses" card grid.

    Those two sections listed the same audiences twice - once as a decorative
    chip with no information in it, then again as a card whose label repeated
    the chip. This pairs each audience with the one practical need a site
    answers for them, so a visitor recognises themselves and reads what they
    would get in the same glance.

    `pairs` is a list of (icon, audience, need) tuples. The need is written as
    an example situation ("A shop ... needs ..."), never as delivered work, and
    the lede above the list says so - keep that distinction in any new entry.

    Rendered as a description list: the audience is the term, the need is its
    description. That is what the content actually is, it gives screen readers
    the pairing for free, and it avoids a grid of near-empty cards.

    `cta_href`/`cta_label` add a single closing link, for pages that want one
    route onward after the reader has placed themselves. Omit both for none.

    Opt-in: who_it_helps() and problems_addressed() below are unchanged and
    still used by the other service pages.
    """
    if not pairs:
        return ""
    rows = "\n        ".join(
        f'''<div class="an-row">
          <dt class="an-who"><i class="{icon}" aria-hidden="true"></i>{who}</dt>
          <dd class="an-need">{need}</dd>
        </div>''' for icon, who, need in pairs)
    cta = ""
    if cta_href and cta_label:
        cta = f'''
      <div class="an-cta">
        <a href="{cta_href}" class="btn btn-accent">{cta_label} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>'''
    return f'''  <div class="section section-alt">
    <div class="container">
      <div class="section-head center" data-reveal>
        <h2>{heading}</h2>
        <p style="margin:0 auto;">{lede}</p>
      </div>
      <dl class="an-list" data-reveal>
        {rows}
      </dl>{cta}
    </div>
  </div>
'''


#: Decorative connector drawn behind the numbered audience badges. It is an
#: inline SVG rather than an image so it inherits the page's colours and costs
#: no request; preserveAspectRatio="none" lets it stretch to whatever height
#: the four rows end up at, which is why no circles are drawn in it (they would
#: stretch into ellipses) and the dots are CSS instead.
_AUD_CONNECTOR = '''<svg class="aud-sc-line" viewBox="0 0 72 400" preserveAspectRatio="none"
             aria-hidden="true" focusable="false">
          <defs>
            <linearGradient id="audScLine" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stop-color="#00D9C8"></stop>
              <stop offset="1" stop-color="#8B5CF6"></stop>
            </linearGradient>
          </defs>
          <path d="M36 50 C 4 92, 4 108, 36 150 C 68 192, 68 208, 36 250 C 4 292, 4 308, 36 350"
                fill="none" stroke="url(#audScLine)" stroke-width="2.5" stroke-linecap="round"></path>
        </svg>'''


def audience_showcase(audience, figure, icon_folder, heading="Who this is for",
                      icon_frame=False):
    """The two-column "Who this is for" layout: numbered points on the left,
    one approved illustration on the right.

    `audience` is a list of ("text", "icon-name") pairs and `figure` is
    ("image-name", alt, width, height) for the right-hand artwork. Both images
    come from `icon_folder`.

    Everything readable is real HTML: the headings, the numbers and the point
    text are markup, not pixels, so they reflow, scale with the reader's font
    size and are selectable. The small icons are decorative (`alt=""`) because
    the point beside each one already says the same thing, and the large
    illustration carries its own baked-in labels, which is why nothing repeats
    them in HTML and why its alt attribute spells them out instead.

    The list is an <ol>: the order is the content, so the printed 01-04 chips
    are a visual echo of it and are hidden from assistive technology.

    `icon_frame` draws a soft circular tile behind each icon. Set it for flat
    line icons, which otherwise float unanchored beside the pill; leave it off
    for artwork that already carries its own badge, where a second ring would
    double up.

    skip_formats: this artwork is transparent and sits on tinted pills. A JPEG
    derivative would be flattened onto white and show as a hard box, so JPEG is
    refused as a fallback here even if one is ever added to the folder - PNG is
    the floor.
    """
    if not audience or not figure:
        return ""
    wrap_cls = "aud-sc-listwrap framed" if icon_frame else "aud-sc-listwrap"
    items = []
    for i, (text, icon) in enumerate(audience, start=1):
        art = picture(icon, "", 160, 160, icon_folder, css_class="aud-sc-art",
                      skip_formats=("jpg", "jpeg"))
        items.append(f'''<li class="aud-sc-item">
            <span class="aud-sc-ico" aria-hidden="true">{art}</span>
            <span class="aud-sc-pill">
              <span class="aud-sc-num" aria-hidden="true">{i:02d}</span>
              <span class="aud-sc-text">{text}</span>
            </span>
          </li>''')
    points = "\n          ".join(items)
    fig_name, fig_alt, fig_w, fig_h = figure
    art = picture(fig_name, fig_alt, fig_w, fig_h, icon_folder,
                  css_class="aud-sc-figure-art", skip_formats=("jpg", "jpeg"))
    return f'''  <div class="section sc-section">
    <div class="container aud-sc-grid">
      <div class="aud-sc-col" data-reveal>
        <div class="section-head sc-head">
          <h2>{heading}</h2>
        </div>
        <div class="{wrap_cls}">
          {_AUD_CONNECTOR}
          <ol class="aud-sc-list">
          {points}
          </ol>
        </div>
      </div>
      <div class="aud-sc-figure" data-reveal>
        {art}
      </div>
    </div>
  </div>
'''


def problem_outcome_cards(cards, icon_folder, heading="Problems this addresses",
                          lede="Example situations, not completed client projects."):
    """Three cards, each pairing a problem with the outcome that replaces it.

    `cards` is a list of ("icon-name", problem, outcome). The illustration is
    decorative (alt=""); the problem heading and the outcome label beneath it
    are real HTML, so they reflow and scale rather than being baked into a
    composite image.

    The arrow between the two is CSS and is hidden from assistive technology -
    the outcome is introduced by a visually hidden "becomes" instead, which is
    what the arrow means.

    The lede is deliberate: these are illustrative situations, not delivered
    client work, and the page has to say so rather than imply a case study.

    skip_formats: as in audience_showcase(), the artwork is transparent and a
    flattened JPEG fallback would show as a hard white box on the tinted card.
    """
    if not cards:
        return ""
    out = []
    for icon, problem, outcome in cards:
        art = picture(icon, "", 480, 360, icon_folder, css_class="po-art",
                      skip_formats=("jpg", "jpeg"))
        out.append(f'''<li class="po-card" data-reveal>
            <span class="po-figure" aria-hidden="true">{art}</span>
            <h3 class="po-problem">{problem}</h3>
            <span class="po-arrow" aria-hidden="true"></span>
            <span class="sr-only">becomes</span>
            <p class="po-outcome">{outcome}</p>
          </li>''')
    body = "\n          ".join(out)
    lede_html = f'''
        <p style="margin:0 auto;">{lede}</p>''' if lede else ""
    return f'''  <div class="section section-alt sc-section">
    <div class="container">
      <div class="section-head center sc-head" data-reveal>
        <h2>{heading}</h2>{lede_html}
      </div>
      <ul class="po-grid">
          {body}
      </ul>
    </div>
  </div>
'''


def before_after(rows, icon_folder, heading="Problems this addresses"):
    """The "Problems this addresses" layout: one row per problem, stating the
    situation today on the left and what replaces it on the right.

    `rows` is a list of ((before-text, before-icon), (after-text, after-icon)).
    The arrow between the two halves is drawn in CSS, so it rotates to point
    downwards when the row stacks on a narrow screen instead of forcing the
    page sideways. It is decorative; the relationship is given to screen
    readers by the visually hidden "becomes" between the two halves, which is
    what the arrow means.

    As above, the icons are decorative and the text beside them is the content.
    """
    if not rows:
        return ""
    out = []
    for (b_text, b_icon), (a_text, a_icon) in rows:
        b_art = picture(b_icon, "", 160, 160, icon_folder, css_class="cbs-ba-art",
                        skip_formats=("jpg", "jpeg"))
        a_art = picture(a_icon, "", 160, 160, icon_folder, css_class="cbs-ba-art",
                        skip_formats=("jpg", "jpeg"))
        out.append(f'''<li class="cbs-ba-row">
            <span class="cbs-ba-cell cbs-ba-before">
              <span class="cbs-ba-ico" aria-hidden="true">{b_art}</span>
              <span class="cbs-ba-text">{b_text}</span>
            </span>
            <span class="cbs-ba-arrow" aria-hidden="true"></span>
            <span class="sr-only">becomes</span>
            <span class="cbs-ba-cell cbs-ba-after">
              <span class="cbs-ba-ico" aria-hidden="true">{a_art}</span>
              <span class="cbs-ba-text">{a_text}</span>
            </span>
          </li>''')
    body = "\n          ".join(out)
    return f'''  <div class="section section-alt sc-section cbs-problems">
    <div class="container">
      <div class="section-head center sc-head" data-reveal>
        <h2>{heading}</h2>
      </div>
      <ul class="cbs-ba-list" data-reveal>
          {body}
      </ul>
    </div>
  </div>
'''


#: Accent rule shapes under a concept headline. The approved references give
#: each concept its own, so the rule is data, not a single house style.
_PC_RULES = {
    "none": "",
    "cyan": '<span class="pc-rule pc-rule-cyan" aria-hidden="true"></span>',
    "gold": '<span class="pc-rule pc-rule-gold" aria-hidden="true"></span>',
    "violet": '<span class="pc-rule pc-rule-violet" aria-hidden="true"></span>',
    "gradient": '<span class="pc-rule pc-rule-grad" aria-hidden="true"></span>',
    "tri": ('<span class="pc-rule pc-rule-tri" aria-hidden="true">'
            '<i></i><i></i><i></i></span>'),
}


def concept_section(c, folder):
    """One planned concept: a visual card, then an explanation panel.

    This follows the approved reference sheets, which are NOT one template
    eight times. Each concept differs in how its label is set, whether its
    header is centred, which accent rule sits under the headline, how the
    three feature points are presented and how the example is shown. Those
    differences are carried in the data as `tag`, `align`, `rule`, `feats`
    and `example` so a new concept can pick an existing treatment without a
    new code path - but do not collapse them into one look, that was
    explicitly not what was approved.

    Everything a visitor reads is live HTML: the label, the title, the
    headline, the description, the three features, the example and its flow,
    the link and the closing note. The small icons are decorative (alt="");
    the main illustration keeps a descriptive alt, as it is the only thing
    conveying what the screen looks like.

    THE LABEL IS LOAD-BEARING. None of these systems has been built. The
    per-concept "Planned concept" chip and the band's lede above them are now
    the only things saying so - the closing line "Illustrative interface;
    working model planned." was removed at the owner's request - so do not
    restyle the chip into invisibility or drop the lede. `link` is optional
    and points at an enquiry, never at a demo: there is no working model to
    link to. Add a real link only once one exists.

    skip_formats: the artwork is transparent, so a flattened JPEG fallback
    would show as a hard white box. PNG is the floor.
    """
    def ico(name, cls):
        return picture(name, "", 96, 96, folder, css_class=cls,
                       skip_formats=("jpg", "jpeg"))

    # The "check" treatment replaces the supplied icon with a gold tick, as
    # the reference does, so no <img> is emitted for it at all - a hidden one
    # would be markup and bytes for something that never renders. Those three
    # icon files stay in the folder; they document which asset belongs to the
    # concept if the treatment ever changes back.
    _ico_feat = c.get("feats", "card") != "check"
    feats = "\n".join(
        '            <li class="pc-feat">\n'
        + ('              <span class="pc-feat-ico" aria-hidden="true">%s</span>\n'
           % ico(i, "pc-feat-art") if _ico_feat else
           '              <i class="fa-solid fa-check pc-feat-tick" aria-hidden="true"></i>\n')
        + '              <span class="pc-feat-txt"><b>%s</b>%s</span>\n'
          '            </li>' % (term, desc)
        for i, term, desc in c["features"])

    flow = ""
    if c.get("flow"):
        steps = "\n".join(
            '              <li class="pc-step%s">%s<span>%s</span></li>'
            % ((" " + s[2]) if len(s) > 2 else "",
               ico(s[0], "pc-step-art"), s[1])
            for s in c["flow"])
        flow = ('\n            <ol class="pc-flow">\n%s\n            </ol>'
                % steps)

    ex_label = c.get("example_label", "Example flow:")
    ex_text = ('\n            <p class="pc-ex-text"><b>%s</b> %s</p>'
               % (ex_label, c["example"])) if c.get("example") else ""
    ex_lead = ('\n            <p class="pc-ex-lead">%s</p>' % ex_label) \
        if (flow and not c.get("example")) else ""
    # An explicit modifier rather than leaving the CSS to infer "has no flow"
    # with :has() - the note styling is not worth a support question.
    ex_cls = "pc-example" if flow else "pc-example pc-example-note"
    example = ('          <div class="%s">%s%s%s\n          </div>\n'
               % (ex_cls, ex_text, ex_lead, flow)) if (ex_text or flow) else ""

    link = ('          <a class="pc-explore" href="%s">%s '
            '<i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>\n'
            % (c["link"][1], c["link"][0])) if c.get("link") else ""

    img, alt, w, h = c["image"]
    art = picture(img, alt, w, h, folder, css_class="pc-shot",
                  skip_formats=("jpg", "jpeg"))
    return (
        '      <article class="pc pc-%s" id="concept-%s" data-reveal>\n'
        '        <div class="pc-visual">\n'
        '          <p class="pc-tag pc-tag-%s">Planned concept</p>\n'
        '          <h3>%s</h3>\n'
        '          %s\n'
        '        </div>\n'
        '        <div class="pc-panel">\n'
        '          <h4 class="pc-headline">%s</h4>\n'
        '          %s\n'
        '          <p class="pc-desc">%s</p>\n'
        '          <ul class="pc-feats pc-feats-%s">\n%s\n          </ul>\n'
        '%s%s'
        '        </div>\n'
        '      </article>' % (
            c.get("align", "left"), c["slug"], c["tag"], c["name"], art,
            c["headline"], _PC_RULES[c.get("rule", "none")], c["desc"],
            c.get("feats", "card"), feats, example, link))


def concept_sections(concepts, folder, heading, lede):
    """The planned concepts, one full-width unit each, stacked down the page.

    The band's own lede says in plain words that none of these is built. It
    is not decoration either: the per-concept label and closing note are easy
    to skim past on their own.
    """
    if not concepts:
        return ""
    blocks = "\n".join(concept_section(c, folder) for c in concepts)
    return ('  <div class="section section-alt pc-section">\n'
            '    <div class="container">\n'
            '      <div class="section-head center" data-reveal>\n'
            '        <h2>%s</h2>\n'
            '        <p style="margin:0 auto;">%s</p>\n'
            '      </div>\n'
            '%s\n'
            '    </div>\n'
            '  </div>\n' % (heading, lede, blocks))


#: ---------------------------------------------------------------------------
#: Application Development page sections (.ad-*)
#:
#: Built from the approved reference sheets for service-web-applications.html.
#: Kept separate from the Custom Business Software renderers on purpose: that
#: page shows planned product concepts, this one shows what an application is,
#: who it suits and the kinds of thing it could do. Do not merge the two.
#:
#: Everything a visitor reads is live HTML. The supplied artwork is a set of
#: app mockups: the text inside them is illustrative, which the page says in
#: words rather than leaving to inference.
#:
#: skip_formats: all of this artwork is transparent, so a flattened JPEG
#: fallback would show as a hard white box. PNG is the floor.
#: ---------------------------------------------------------------------------
_AD_SKIP = ("jpg", "jpeg")

# Framing table for the Application Development artwork.
#
# Several of these illustrations sit on a canvas much bigger than the drawing:
# spreadsheet_icon is 31x33 of pixels drawn on a 96x64 canvas, so a 46px icon
# box was showing about 15px of picture. Sizing the <img> box is therefore not
# the same as sizing what a visitor sees.
#
# Each entry is (scale, tx%, ty%): scale the image uniformly until the drawing
# meets its box on the tighter axis, then shift it so an off-centre drawing is
# recentred. The scale is uniform, so nothing is stretched, and only fully
# transparent pixels are ever clipped - no interface text is cropped.
#
# Measured from the alpha channel, not by eye. Regenerate after replacing any
# artwork in this folder:
#     python scripts/measure_art_bounds.py assets/images/services/applications/png
# Names missing from the table are drawn untouched, so a new asset is never
# broken by its absence - it just is not reframed until it is measured.
_AD_ART = {
    "application_architecture": (1.000, -0.00, 1.09),  # art 640x313 of 640x320
    "application_on_the_go": (1.013, 8.12, -0.62),  # art 342x316 of 480x320
    "application_onboarding": (1.060, -0.94, 0.19),  # art 437x496 of 480x526
    "application_request_workflow": (1.100, -0.16, -4.27),  # art 582x282 of 640x328
    "application_search_navigation": (1.000, -0.00, -2.01),  # art 480x691 of 480x720
    "customer_invoice_app": (1.051, 2.92, -1.22),  # art 452x234 of 480x246
    "customer_requests_icon": (1.600, -0.52, -0.00),  # art 45x40 of 96x64
    "disconnected_tools_icon": (1.280, -4.69, -9.38),  # art 51x50 of 96x64
    "distributor_stock_app": (1.032, 2.81, 1.56),  # art 453x310 of 480x320
    "repeat_process_icon": (1.778, 0.52, -0.00),  # art 41x36 of 96x64
    "service_request_app": (1.118, -1.98, 4.07),  # art 319x220 of 480x246
    "spreadsheet_icon": (1.939, 0.52, -0.78),  # art 31x33 of 96x64
}


def _art_frame(name, css_class, art):
    """Wrap a <picture> in a frame that sizes the drawing, not the image box.

    Emits the measured scale/offset as custom properties; the CSS for each
    frame turns them into one transform. An unmeasured name gets the frame
    element but no transform, which renders exactly as it would have before.
    """
    s, tx, ty = _AD_ART.get(name, (1.0, 0.0, 0.0))
    style = ""
    if (s, tx, ty) != (1.0, 0.0, 0.0):
        style = ' style="--art-s:%s;--art-x:%s%%;--art-y:%s%%"' % (
            round(s, 3), round(tx, 2), round(ty, 2))
    return '<span class="%s"%s>%s</span>' % (css_class, style, art)


def app_overview(d, folder):
    """The opening explainer: eyebrow, headline, lede, one wide mockup and a
    one-line summary of what the mockup shows.

    The summary bar is not a caption of the picture - it restates the flow in
    words, so a reader who cannot see the mockup still gets the point.
    """
    if not d:
        return ""
    img, alt, w, h = d["image"]
    art = _art_frame(img, "ad-hero-frame",
                     picture(img, alt, w, h, folder, css_class="ad-hero-shot",
                             skip_formats=_AD_SKIP))
    return f'''  <div class="section ad-section">
    <div class="container ad-overview" data-reveal>
      <p class="ad-eyebrow"><span>{d["eyebrow"]}</span></p>
      <h2>{d["heading"]}</h2>
      <p class="ad-lede">{d["lede"]}</p>
      <div class="ad-hero-figure">
        {art}
      </div>
      <p class="ad-inshort"><b>In short:</b> {d["in_short"]}</p>
    </div>
  </div>
'''


def audience_architecture(d, folder):
    """"Who this is for" numbered rows beside the architecture diagram.

    The numbers are an <ol>, so the order is real; the printed 01-04 chips are
    a visual echo and are hidden from assistive technology. The icons are
    decorative - the label beside each one already says the same thing.
    """
    if not d:
        return ""
    rows = "\n".join(
        '            <li class="ad-aud-row">\n'
        '              <span class="ad-aud-num" aria-hidden="true">%02d</span>\n'
        '              <span class="ad-aud-body">\n'
        '                %s\n'
        '                <span class="ad-aud-text">%s</span>\n'
        '              </span>\n'
        '            </li>' % (i, _art_frame(icon, "ad-aud-ico",
                                             picture(icon, "", 96, 64, folder,
                                                     css_class="ad-aud-art",
                                                     skip_formats=_AD_SKIP)),
                               label)
        for i, (icon, label) in enumerate(d["audience"], start=1))
    img, alt, w, h = d["architecture"]
    art = _art_frame(img, "ad-arch-frame",
                     picture(img, alt, w, h, folder, css_class="ad-arch-shot",
                             skip_formats=_AD_SKIP))
    return f'''  <div class="section section-alt ad-section">
    <div class="container ad-aud-grid">
      <div class="ad-aud-col" data-reveal>
        <h2 class="ad-h2-rule">{d["audience_heading"]}</h2>
        <ol class="ad-aud-list">
{rows}
        </ol>
      </div>
      <div class="ad-arch" data-reveal>
        <h3>{d["architecture_heading"]} <span>{d["architecture_note"]}</span></h3>
        <div class="ad-arch-figure">
          {art}
        </div>
      </div>
    </div>
  </div>
'''


def example_apps(d, folder):
    """Example applications: a mockup thumbnail beside its name and what it
    would do, down a dotted rail.

    The "Illustrative examples" chip is load-bearing, not decoration: none of
    these has been built for anyone, and the page has to say so rather than
    let four polished mockups imply a portfolio. Keep it, and keep the lede.
    """
    if not d:
        return ""
    rows = "\n".join(
        '        <li class="ad-ex-row" data-reveal>\n'
        '          <span class="ad-ex-shot" aria-hidden="true">%s</span>\n'
        '          <span class="ad-ex-body">\n'
        '            <b>%s</b>\n'
        '            <span>%s</span>\n'
        '          </span>\n'
        '        </li>' % (_art_frame(img, "ad-ex-frame",
                                      picture(img, "", w, h, folder,
                                              css_class="ad-ex-art",
                                              skip_formats=_AD_SKIP)),
                           title, desc)
        for img, title, desc, w, h in d["examples"])
    return f'''  <div class="section ad-section">
    <div class="container">
      <div class="ad-ex-head" data-reveal>
        <h2 class="ad-h2-rule">{d["examples_heading"]}</h2>
        <p class="ad-chip"><i class="fa-solid fa-circle-info" aria-hidden="true"></i>{d["examples_chip"]}</p>
      </div>
      <p class="ad-ex-lede" data-reveal>{d["examples_lede"]}</p>
      <ol class="ad-ex-list">
{rows}
      </ol>
    </div>
  </div>
'''


def problem_solution_cards(d, folder):
    """Four problem/solution cards: the situation, then what an application
    does about it.

    Each pair is a <dl>-like block but written as heading + paragraph so the
    "Problem:" and "Solution:" labels are real words, not colour alone. The
    illustrations are decorative; the text carries everything.
    """
    if not d:
        return ""
    cards = "\n".join(
        '        <li class="ad-ps-card" data-reveal>\n'
        '          <span class="ad-ps-figure" aria-hidden="true">%s</span>\n'
        '          <div class="ad-ps-body">\n'
        '            <p class="ad-ps-label ad-ps-problem">'
        '<i class="fa-solid fa-triangle-exclamation" aria-hidden="true"></i>Problem:</p>\n'
        '            <h3>%s</h3>\n'
        '            <div class="ad-ps-solution">\n'
        '              <p class="ad-ps-label">'
        '<i class="fa-solid fa-circle-check" aria-hidden="true"></i>Solution:</p>\n'
        '              <p class="ad-ps-fix">%s</p>\n'
        '            </div>\n'
        '          </div>\n'
        '        </li>' % (_art_frame(img, "ad-ps-frame",
                                      picture(img, "", w, h, folder,
                                              css_class="ad-ps-art",
                                              skip_formats=_AD_SKIP)),
                           problem, solution)
        for img, problem, solution, w, h in d["problems"])
    return f'''  <div class="section section-alt ad-section">
    <div class="container">
      <div class="ad-ps-head" data-reveal>
        <h2>{d["problems_heading"]}</h2>
        <p>{d["problems_lede"]}</p>
      </div>
      <ul class="ad-ps-grid">
{cards}
      </ul>
    </div>
  </div>
'''


# ---------------------------------------------------------------------------
# SaaS & Product Development page (.sp-*)
#
# These renderers belong to the SaaS Products page alone. Two other service
# pages already have bespoke sections - Custom Business Software uses .pc-*
# for its eight planned concepts, Application Development uses .ad-* - and the
# three must not be merged: they illustrate different services and their
# layouts are approved separately.
#
# Artwork for this page lives one level deeper than usual
# (<folder>/<fmt>/<group>/<name>.<fmt>), so the names passed to picture()
# carry their group prefix, e.g. "audience/saas_product_idea". picture()
# joins folder + format + name, so this needs no change there.
#
# Every asset in this set was measured before use: all twenty are cropped
# tight to their artwork (100% of canvas on both axes) and carry real
# transparency, so unlike the Application Development set they need no
# scale/offset framing and no JPEG fallback.
# ---------------------------------------------------------------------------

_SP_SKIP = ("jpg", "jpeg")


def saas_audience(d, folder):
    """"Who this is for": a heading and lede on the left, four illustrated
    situations across the right.

    The four items are a list, in the approved order. Their illustrations are
    decorative - the caption under each one carries the meaning - so they are
    marked aria-hidden and the caption is a real heading.
    """
    if not d:
        return ""
    items = "\n".join(
        '          <li class="sp-aud-item">\n'
        '            <span class="sp-aud-shot" aria-hidden="true">%s</span>\n'
        '            <h3>%s</h3>\n'
        '          </li>' % (picture(img, "", w, h, folder,
                                     css_class="sp-aud-art",
                                     skip_formats=_SP_SKIP), label)
        for img, label, w, h in d["items"])
    return f'''  <div class="section section-alt sp-section">
    <div class="container sp-aud-grid">
      <div class="sp-aud-intro" data-reveal>
        <span class="sp-rule" aria-hidden="true"></span>
        <h2>{d["heading"]}</h2>
        <p>{d["lede"]}</p>
      </div>
      <ul class="sp-aud-list" data-reveal>
{items}
      </ul>
    </div>
  </div>
'''


def saas_transformation(d, folder):
    """"Problems this addresses": four numbered steps, each showing a starting
    point turning into an outcome.

    The reference draws these as skewed panels climbing left to right under a
    long arrow. The skew is decoration applied to the panel only - every panel
    counter-skews its contents so no text is ever slanted - and it is dropped
    below the desktop breakpoint, where the panels stack as plain cards.

    The arrow between the two states is a real character in the markup rather
    than a background image, so it survives a reader zooming in.
    """
    if not d:
        return ""
    steps = "\n".join(
        '          <li class="sp-tr-step">\n'
        '            <div class="sp-tr-head">\n'
        '              <span class="sp-tr-num" aria-hidden="true">%02d</span>\n'
        '              <h3>%s</h3>\n'
        '            </div>\n'
        '            <div class="sp-tr-flow">\n'
        '              <span class="sp-tr-state">\n'
        '                <span class="sp-tr-shot" aria-hidden="true">%s</span>\n'
        '                <span class="sp-tr-label">%s</span>\n'
        '              </span>\n'
        '              <span class="sp-tr-arrow" aria-hidden="true">&rarr;</span>\n'
        '              <span class="sp-tr-state">\n'
        '                <span class="sp-tr-shot" aria-hidden="true">%s</span>\n'
        '                <span class="sp-tr-label sp-tr-after">%s</span>\n'
        '              </span>\n'
        '            </div>\n'
        '          </li>' % (
            i, title,
            picture(b_img, "", b_w, b_h, folder, css_class="sp-tr-art",
                    skip_formats=_SP_SKIP), b_label,
            picture(a_img, "", a_w, a_h, folder, css_class="sp-tr-art",
                    skip_formats=_SP_SKIP), a_label)
        for i, (title, b_img, b_label, b_w, b_h,
                a_img, a_label, a_w, a_h) in enumerate(d["steps"], start=1))
    return f'''  <div class="section sp-section">
    <div class="container sp-tr-grid">
      <div class="sp-tr-intro" data-reveal>
        <span class="sp-rule" aria-hidden="true"></span>
        <h2>{d["heading"]}</h2>
        <p>{d["lede"]}</p>
      </div>
      <div class="sp-tr-track" data-reveal>
        <ol class="sp-tr-steps">
{steps}
        </ol>
        <p class="sp-tr-note">{d["note"]}</p>
      </div>
    </div>
  </div>
'''


def saas_concepts(d, folder):
    """"Planned SaaS product concepts": four rows, each an interface mockup
    beside the concept's icon, name and description.

    NONE OF THESE IS A LAUNCHED PRODUCT. The mockups are convincing enough
    that the page has to say so in words rather than rely on the reader
    inferring it: the lede under the heading says the concepts are planned,
    and every row carries a visible "Planned concept" tag. Keep both if this
    copy is ever reworked, and do not add links to working models that do not
    exist.

    Rows alternate mockup-left / mockup-right to match the reference; the
    alternation is presentational, so the markup order is the reading order
    and mobile stacks every row the same way round.
    """
    if not d:
        return ""
    rows = "\n".join(
        '        <li class="sp-cp-row%s">\n'
        '          <div class="sp-cp-figure" aria-hidden="true">%s</div>\n'
        '          <div class="sp-cp-body">\n'
        '            <span class="sp-cp-icon" aria-hidden="true">%s</span>\n'
        '            <div class="sp-cp-text">\n'
        '              <p class="sp-cp-tag">%s</p>\n'
        '              <h3>%s</h3>\n'
        '              <p class="sp-cp-desc">%s</p>\n'
        '            </div>\n'
        '          </div>\n'
        '        </li>' % (
            " sp-cp-flip" if i % 2 == 0 else "",
            picture(mock, "", mw, mh, folder, css_class="sp-cp-art",
                    skip_formats=_SP_SKIP),
            picture(icon, "", iw, ih, folder, css_class="sp-cp-ico",
                    skip_formats=_SP_SKIP),
            d["tag"], title, desc)
        for i, (mock, icon, title, desc, mw, mh, iw, ih)
        in enumerate(d["concepts"], start=1))
    return f'''  <div class="section section-alt sp-section">
    <div class="container">
      <div class="sp-cp-head" data-reveal>
        <h2>{d["heading"]}</h2>
        <p>{d["lede"]}</p>
      </div>
      <ol class="sp-cp-list">
{rows}
      </ol>
    </div>
  </div>
'''


# ---------------------------------------------------------------------------
# Integration & Modernisation page (.im-*)
#
# Built from the two approved reference sheets. A fourth bespoke section set,
# kept separate from .ad-* (Application Development), .sp-* (SaaS & Product
# Development) and .pc-* (Custom Business Software): four services, four
# approved layouts, and merging them would couple pages that are approved
# apart.
#
# Artwork sits one level deeper than usual
# (<folder>/<fmt>/<group>/<name>.<fmt>), so names carry their group prefix,
# e.g. "icons/separate_systems_icon". picture() joins folder + format + name,
# so it needs no change.
#
# Every asset here was measured and looked at before use: all 26 are cropped
# tight to their artwork and carry real transparency, so none needs the
# scale/offset framing the Application Development set required.
#
# The feature chips use the site's existing icon font rather than the
# supplied raster icons, because the reference draws them as flat line glyphs
# at roughly 16px - a 128px full-colour illustration shrunk to that size
# reads as a smudge and fights the text beside it.
# ---------------------------------------------------------------------------

_IM_SKIP = ("jpg", "jpeg")


def im_audience(d, folder):
    """"Who this is for": four numbered situations on the left, the connected
    systems diagram on the right.

    The numbers are an <ol>, so the order is real; the printed badges repeat
    it visually and are hidden from assistive technology. Each row's icon is
    decorative - the title beside it says the same thing in words.
    """
    if not d:
        return ""
    rows = "\n".join(
        '            <li class="im-aud-row">\n'
        '              <span class="im-aud-num" aria-hidden="true">%d</span>\n'
        '              <span class="im-aud-ico" aria-hidden="true">%s</span>\n'
        '              <span class="im-aud-text">\n'
        '                <b>%s</b>\n'
        '                <span>%s</span>\n'
        '              </span>\n'
        '            </li>' % (i, picture(icon, "", 128, 152, folder,
                                          css_class="im-aud-art",
                                          skip_formats=_IM_SKIP), title, desc)
        for i, (icon, title, desc) in enumerate(d["items"], start=1))
    img, alt, w, h = d["figure"]
    art = picture(img, alt, w, h, folder, css_class="im-aud-shot",
                  skip_formats=_IM_SKIP)
    return f'''  <div class="section section-alt im-section">
    <div class="container im-aud-grid">
      <div class="im-aud-col" data-reveal>
        <h2>{d["heading"]}</h2>
        <p class="im-lede">{d["lede"]}</p>
        <ol class="im-aud-list">
{rows}
        </ol>
      </div>
      <div class="im-aud-figure" data-reveal>
        {art}
      </div>
    </div>
  </div>
'''


def im_problems(d, folder):
    """"Problems this addresses": the two flows on the left, the four
    outcomes on the right.

    Each flow is a labelled band plus one wide diagram. The diagrams carry
    their own captions as pixels, so the band's label is the only text the
    page itself states for them - it is a real heading, not part of the
    picture, and it is what a screen reader announces for that flow.

    The outcome rows are written as "before - arrow - after" with the arrow
    as a real character, so the pairing survives zoom and copy-paste.
    """
    if not d:
        return ""
    flows = "\n".join(
        '          <li class="im-flow">\n'
        '            <span class="im-flow-label"><b>%s</b></span>\n'
        '            <span class="im-flow-shot">%s</span>\n'
        '          </li>' % (label, picture(img, alt, w, h, folder,
                                            css_class="im-flow-art",
                                            skip_formats=_IM_SKIP))
        for label, img, alt, w, h in d["flows"])
    outs = "\n".join(
        '          <li class="im-out-row">\n'
        '            <span class="im-out-ico" aria-hidden="true">%s</span>\n'
        '            <span class="im-out-before">%s</span>\n'
        '            <span class="im-out-arrow" aria-hidden="true">&rarr;</span>\n'
        '            <span class="im-out-after">%s</span>\n'
        '          </li>' % (picture(icon, "", 128, 140, folder,
                                     css_class="im-out-art",
                                     skip_formats=_IM_SKIP), before, after)
        for icon, before, after in d["outcomes"])
    return f'''  <div class="section im-section">
    <div class="container">
      <div class="im-pr-head" data-reveal>
        <h2>{d["heading"]}</h2>
        <p class="im-lede">{d["lede"]}</p>
      </div>
      <div class="im-pr-grid">
        <ul class="im-flow-list" data-reveal>
{flows}
        </ul>
        <ul class="im-out-list" data-reveal>
{outs}
        </ul>
      </div>
    </div>
  </div>
'''


def im_products(d, folder):
    """"Integration & modernisation products we could build": one row per
    concept, diagram left, description right.

    NONE OF THESE EXISTS YET. Every row carries a visible "Planned concept"
    tag and the lede under the heading says the same thing in a sentence,
    because the diagrams are detailed enough to be mistaken for screenshots
    of a shipped product. Keep both if this copy is reworked, and do not add
    links to working models that do not exist.

    A concept whose artwork is withheld is simply absent from the data, so
    the section renders the rest and nothing shows a gap or a placeholder.
    """
    if not d or not d.get("products"):
        return ""
    rows = "\n".join(
        '        <li class="im-pd-row">\n'
        '          <div class="im-pd-figure">%s</div>\n'
        '          <div class="im-pd-body">\n'
        '            <p class="im-pd-tag">%s</p>\n'
        '            <h3>%s</h3>\n'
        '            <p class="im-pd-desc">%s</p>\n'
        '            <ul class="im-pd-chips">\n%s\n'
        '            </ul>\n'
        '          </div>\n'
        '        </li>' % (
            picture(img, alt, w, h, folder, css_class="im-pd-art",
                    skip_formats=_IM_SKIP),
            d["tag"], title, desc,
            "\n".join(
                '              <li class="im-chip"><i class="%s" aria-hidden="true"></i>%s</li>'
                % (ic, label) for ic, label in chips))
        for img, alt, title, desc, chips, w, h in d["products"])
    return f'''  <div class="section section-alt im-section">
    <div class="container">
      <div class="im-pd-head" data-reveal>
        <h2>{d["heading"]}</h2>
        <p class="im-lede">{d["lede"]}</p>
      </div>
      <ol class="im-pd-list">
{rows}
      </ol>
    </div>
  </div>
'''


# ---------------------------------------------------------------------------
# AI & Automation page (.aa-*)
#
# Built from the two approved reference sheets. The fifth bespoke section set
# on the site, kept apart from .ad-*, .sp-*, .im-* and .pc-*: five services,
# five approved layouts.
#
# Artwork is nested one level deeper than usual
# (<folder>/<fmt>/<group>/<name>.<fmt>), so names carry their group prefix,
# e.g. "icons/human_review_icon". picture() needs no change for that.
#
# All 24 assets were measured and looked at before use: every one is cropped
# tight to its artwork and carries real transparency, so none needs the
# scale/offset framing the Application Development set required.
# ---------------------------------------------------------------------------

_AA_SKIP = ("jpg", "jpeg")

# Framing for the twelve trigger / automation / result step icons. They are
# drawn on a 128x128 canvas but fill only 48-88% of it, so at a ~30px box the
# smallest would show about 14px of picture. Each entry is (scale, tx%, ty%),
# measured from the alpha channel - scale until the drawing meets its box,
# then shift to recentre it. Uniform scale, so nothing is stretched, and the
# clip only ever removes transparent pixels.
#
# Regenerate after replacing any of these icons:
#     python scripts/measure_art_bounds.py assets/images/services/ai_and_automation/png/icons
_AA_STEP_ART = {
    "admin_automation_route_tasks": (1.524, -1.17, 0.00),
    "admin_result_nothing_missed": (1.219, -7.42, 1.95),
    "admin_trigger_request": (1.730, -1.56, 1.56),
    "documents_automation_extract_ai": (1.293, -1.95, -0.78),
    "documents_result_human_review": (1.910, 0.00, 1.17),
    "documents_trigger_invoice_pdf": (1.208, -1.56, 3.91),
    "spreadsheet_automation_check_add": (1.320, 1.17, 1.17),
    "spreadsheet_result_current_sheet": (1.939, 0.00, 0.00),
    "spreadsheet_trigger_form_order": (1.829, -4.30, -1.56),
    "tools_automation_sync_fields": (1.707, -2.73, 1.95),
    "tools_result_agreed_records": (1.855, -2.34, 4.30),
    "tools_trigger_record_change": (1.143, -5.47, -0.39),
}


def _aa_step_icon(name, folder):
    """One step icon, framed so the drawing fills its box rather than the
    transparent canvas around it. An unmeasured name renders untouched."""
    if not name:
        return ""
    sc, tx, ty = _AA_STEP_ART.get(name.rsplit("/", 1)[-1], (1.0, 0.0, 0.0))
    style = ""
    if (sc, tx, ty) != (1.0, 0.0, 0.0):
        style = ' style="--art-s:%s;--art-x:%s%%;--art-y:%s%%"' % (
            round(sc, 3), round(tx, 2), round(ty, 2))
    return ('<span class="aa-step-ico"%s aria-hidden="true">%s</span>'
            % (style, picture(name, "", 128, 128, folder,
                              css_class="aa-step-art", skip_formats=_AA_SKIP)))


def aa_audience(d, folder):
    """"Who this is for": four audience rows, each tracing trigger ->
    automation -> result, beside the connected automation illustration.

    Every step is real text with its own labelled chip, so the three stages
    are readable in order by a screen reader and survive a reader zooming in.
    The arrows between them are decorative. The row icons are decorative too;
    the title beside each one already names the audience.
    """
    if not d:
        return ""
    rows = "\n".join(
        '          <li class="aa-aud-row">\n'
        '            <span class="aa-aud-who">\n'
        '              <span class="aa-aud-ico" aria-hidden="true">%s</span>\n'
        '              <b>%s</b>\n'
        '            </span>\n'
        '            <span class="aa-aud-flow">\n'
        '              <span class="aa-step aa-step-trigger">\n'
        '                <span class="aa-step-head">%s<span class="aa-step-tag">%s</span></span>\n'
        '                <span class="aa-step-text">%s</span>\n'
        '              </span>\n'
        '              <span class="aa-step-arrow" aria-hidden="true">&rarr;</span>\n'
        '              <span class="aa-step aa-step-auto">\n'
        '                <span class="aa-step-head">%s<span class="aa-step-tag">%s</span></span>\n'
        '                <span class="aa-step-text">%s</span>\n'
        '              </span>\n'
        '              <span class="aa-step-arrow" aria-hidden="true">&rarr;</span>\n'
        '              <span class="aa-step aa-step-result">\n'
        '                <span class="aa-step-head">%s<span class="aa-step-tag">%s</span></span>\n'
        '                <span class="aa-step-text">%s</span>\n'
        '              </span>\n'
        '            </span>\n'
        '          </li>' % (
            picture(icon, "", 160, 193, folder, css_class="aa-aud-art",
                    skip_formats=_AA_SKIP),
            who,
            _aa_step_icon(t_icon, folder), d["trigger_label"], trigger,
            _aa_step_icon(a_icon, folder), d["automation_label"], automation,
            _aa_step_icon(r_icon, folder), d["result_label"], result)
        for icon, who, trigger, automation, result, t_icon, a_icon, r_icon
        in d["items"])
    img, alt, w, h = d["figure"]
    art = picture(img, alt, w, h, folder, css_class="aa-aud-shot",
                  skip_formats=_AA_SKIP)
    return f'''  <div class="section section-alt aa-section aa-audience">
    <div class="container">
      <div class="aa-head" data-reveal>
        <span class="aa-rule" aria-hidden="true"></span>
        <h2>{d["heading"]}</h2>
        <p class="aa-lede">{d["lede"]}</p>
      </div>
      <div class="aa-aud-grid">
        <ul class="aa-aud-list" data-reveal>
{rows}
        </ul>
        <div class="aa-aud-figure" data-reveal>
          {art}
        </div>
      </div>
    </div>
  </div>
'''


def aa_problems(d, folder):
    """"Problems this addresses": the before/after panels and the request flow.

    Part 1 sets the situation against the result: three equal panels - Before,
    Automation hub, After - across the full width, joined by arrows, each
    carrying its own interface mockup. Part 2 is the five steps a request goes
    through, spaced out as one run of cards.

    The three interface images already contain their own small UI text, so the
    live HTML beside each panel says something the picture does not, rather
    than captioning it. Every heading, label and explanation on the page is
    real text; the images sit only in their own slots.
    """
    if not d:
        return ""

    arrow = ('        <li class="aa-ba-arrow" aria-hidden="true">'
             '<span></span></li>')
    panels = []
    for n, p in enumerate(d["panels"]):
        if n:
            panels.append(arrow)
        panels.append(
            '        <li class="aa-ba-panel aa-ba-%s">\n'
            '          <div class="aa-ba-copy">\n'
            '            <h3>%s</h3>\n'
            '            <p>%s</p>\n'
            '          </div>\n'
            '          <div class="aa-ba-shot">%s</div>\n'
            '        </li>' % (
                p["kind"], p["title"], p["text"],
                picture(p["image"], p["alt"], p["w"], p["h"], folder,
                        css_class="aa-ba-art", skip_formats=_AA_SKIP)))
    panels = "\n".join(panels)

    steps = "\n".join(
        '        <li class="aa-wf-step">\n'
        '          <span class="aa-wf-ico" aria-hidden="true">%s</span>\n'
        '          <b class="aa-wf-name">%s</b>\n'
        '          <span class="aa-wf-text">%s</span>\n'
        '        </li>' % (
            picture(icon, "", 160, 160, folder, css_class="aa-wf-art",
                    skip_formats=_AA_SKIP), name, text)
        for icon, name, text in d["steps"])

    return f'''  <div class="section aa-section aa-problems">
    <div class="container">
      <div class="aa-head" data-reveal>
        <span class="aa-rule" aria-hidden="true"></span>
        <h2>{d["heading"]}</h2>
        <p class="aa-lede">{d["lede"]}</p>
      </div>
      <ol class="aa-ba" data-reveal>
{panels}
      </ol>
      <div class="aa-wf-head" data-reveal>
        <h3>{d["steps_heading"]}</h3>
        <p>{d["steps_lede"]}</p>
      </div>
      <ol class="aa-wf" data-reveal>
{steps}
      </ol>
      <p class="aa-closing" data-reveal>
        <i class="fa-solid fa-circle-check" aria-hidden="true"></i>{d["closing"]}
      </p>
    </div>
  </div>
'''


_CIS_SKIP = ("jpg", "jpeg")


def cis_sections(d, folder):
    """Complete IT Services: the seven sections between hero and CTA.

    The page presents one ongoing IT partnership - working alongside a
    client's own team, or taking agreed day-to-day responsibility. Nothing
    here promises round-the-clock cover or an uptime figure, because neither
    has been agreed.

    Every heading, description, card label, arrow and badge is live HTML and
    CSS. Several of the supplied crops are interface mockups that carry their
    own small text; those sit in their own slots and their wording is never
    repeated on top of them.
    """
    if not d:
        return ""
    P = lambda n, alt, w, h, cls: picture(
        n, alt, w, h, folder, css_class=cls, skip_formats=_CIS_SKIP)

    # 1 - Who this is for
    aud = "\n".join(
        '          <li class="cs-aud-card">\n'
        '            <span class="cs-aud-ico" aria-hidden="true">%s</span>\n'
        '            <span class="cs-aud-copy"><b>%s</b><span>%s</span></span>\n'
        '          </li>' % (P("icons/" + ic, "", 120, 120, "cs-ico-art"), t, x)
        for ic, t, x in d["audience"])

    # 2 - Problems this addresses: problem -> outcome pairs
    pairs = "\n".join(
        '          <li class="cs-pair">\n'
        '            <span class="cs-pr-problem">\n'
        '              <span class="cs-pr-ico" aria-hidden="true">%s</span>\n'
        '              <b>%s</b>\n'
        '            </span>\n'
        '            <span class="cs-pr-arrow" aria-hidden="true"></span>\n'
        '            <span class="cs-pr-outcome">\n'
        '              <span class="cs-pr-ico" aria-hidden="true">%s'
        '<span class="cs-pr-tick" aria-hidden="true"></span></span>\n'
        '              <b>%s</b>\n'
        '            </span>\n'
        '          </li>' % (
            P("icons/" + pi, "", 120, 120, "cs-ico-art"), pt,
            P("icons/" + oi, "", 120, 120, "cs-ico-art"), ot)
        for pi, pt, oi, ot in d["pairs"])

    # 3 - What we do for your business
    cols = "\n".join(
        '          <li class="cs-do-col">\n'
        '            <h3>%s</h3>\n'
        '            <p>%s</p>\n'
        '            <ul class="cs-do-list">\n%s\n'
        '            </ul>\n'
        '          </li>' % (
            t, x, "\n".join(
                '              <li><i class="fa-solid fa-check" aria-hidden="true"></i>%s</li>' % i
                for i in items))
        for t, x, items in d["do"])

    # 4 - Choose how we work together
    modes = "\n".join(
        '          <li class="cs-mode cs-mode-%s">\n'
        '            <div class="cs-mode-copy">\n'
        '              <h3>%s</h3>\n'
        '              <p>%s</p>\n'
        '            </div>\n'
        '            <div class="cs-mode-shot">%s</div>\n'
        '          </li>' % (
            # Each team crop already carries its own DeepAbi / client chips,
            # so the split is not repeated as live chips beside the picture.
            k, t, x,
            P("images/" + im, al, w, h, "cs-mode-art"))
        for k, t, x, _tags, im, al, w, h in d["modes"])

    # 6 - How we get started
    starts = []
    for n, (ic, t, x) in enumerate(d["start"], 1):
        if n > 1:
            starts.append('          <li class="cs-go-arrow" aria-hidden="true"></li>')
        starts.append(
            '          <li class="cs-go-step">\n'
            '            <span class="cs-go-n">%d</span>\n'
            '            <span class="cs-go-ico" aria-hidden="true">%s</span>\n'
            '            <span class="cs-go-copy"><b>%s</b><span>%s</span></span>\n'
            '          </li>' % (n, P("icons/" + ic, "", 120, 120, "cs-ico-art"), t, x))
    starts = "\n".join(starts)

    # 7 - What you can see
    see = "\n".join(
        '            <li class="cs-see-item">\n'
        '              <span class="cs-see-ico" aria-hidden="true">%s</span>\n'
        '              <b>%s</b>\n'
        '            </li>' % (P("icons/" + ic, "", 120, 120, "cs-ico-art"), t)
        for ic, t in d["see"])

    out = []
    out.append(
        '  <div class="section cs-section cs-who" id="who-this-is-for">\n'
        '    <div class="container">\n'
        '      <div class="cs-who-grid">\n'
        '        <div class="cs-who-copy" data-reveal>\n'
        '          <span class="cs-rule" aria-hidden="true"></span>\n'
        '          <h2>%s</h2>\n'
        '          <p class="cs-lede">%s</p>\n'
        '          <ul class="cs-aud-list">\n%s\n'
        '          </ul>\n'
        '        </div>\n'
        '        <div class="cs-who-shot" data-reveal>%s</div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n' % (
            d["who_h2"], d["who_lede"], aud,
            P("images/" + d["who_img"][0], d["who_img"][1], 600, 342, "cs-who-art")))

    out.append(
        '  <div class="section section-alt cs-section cs-problems">\n'
        '    <div class="container">\n'
        '      <div class="cs-head" data-reveal>\n'
        '        <span class="cs-rule" aria-hidden="true"></span>\n'
        '        <h2>%s</h2>\n'
        '        <p class="cs-lede">%s</p>\n'
        '      </div>\n'
        '      <ol class="cs-pairs" data-reveal>\n%s\n'
        '      </ol>\n'
        '      <div class="cs-status" data-reveal>\n'
        '        <div class="cs-status-shot">%s</div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n' % (
            d["pr_h2"], d["pr_lede"], pairs,
            # The crop already carries the dashboard's own title and badge,
            # so neither is repeated here as live text beside it.
            P("images/" + d["status_img"][0], d["status_img"][1], 1599, 155, "cs-status-art")))

    out.append(
        '  <div class="section cs-section cs-do">\n'
        '    <div class="container">\n'
        '      <div class="cs-head" data-reveal>\n'
        '        <span class="cs-rule" aria-hidden="true"></span>\n'
        '        <h2>%s</h2>\n'
        '        <p class="cs-lede">%s</p>\n'
        '      </div>\n'
        '      <ul class="cs-do-grid" data-reveal>\n%s\n'
        '      </ul>\n'
        '    </div>\n'
        '  </div>\n' % (d["do_h2"], d["do_lede"], cols))

    out.append(
        '  <div class="section section-alt cs-section cs-choose">\n'
        '    <div class="container">\n'
        '      <div class="cs-head" data-reveal>\n'
        '        <span class="cs-rule" aria-hidden="true"></span>\n'
        '        <h2>%s</h2>\n'
        '        <p class="cs-lede">%s</p>\n'
        '      </div>\n'
        '      <ul class="cs-modes" data-reveal>\n%s\n'
        '      </ul>\n'
        '    </div>\n'
        '  </div>\n' % (d["modes_h2"], d["modes_lede"], modes))

    out.append(
        '  <div class="section cs-section cs-runs">\n'
        '    <div class="container">\n'
        '      <div class="cs-runs-grid" data-reveal>\n'
        '        <div class="cs-runs-copy">\n'
        '          <span class="cs-rule" aria-hidden="true"></span>\n'
        '          <h2>%s</h2>\n'
        '          <p class="cs-lede">%s</p>\n'
        '        </div>\n'
        '        <div class="cs-runs-cycle">%s</div>\n'
        '        <div class="cs-runs-tickets">%s</div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n' % (
            # The cycle graphic already carries the four stage names, their
            # descriptions and the "ongoing service" pill, so none of that is
            # repeated as live text beside it.
            d["runs_h2"], d["runs_lede"],
            P("images/" + d["cycle_img"][0], d["cycle_img"][1], 850, 202, "cs-cycle-art"),
            P("images/" + d["tickets_img"][0], d["tickets_img"][1], 333, 175, "cs-tickets-art")))

    out.append(
        '  <div class="section section-alt cs-section cs-start">\n'
        '    <div class="container">\n'
        '      <div class="cs-head" data-reveal>\n'
        '        <span class="cs-rule" aria-hidden="true"></span>\n'
        '        <h2>%s</h2>\n'
        '        <p class="cs-lede">%s</p>\n'
        '      </div>\n'
        '      <ol class="cs-go" data-reveal>\n%s\n'
        '      </ol>\n'
        '    </div>\n'
        '  </div>\n' % (d["start_h2"], d["start_lede"], starts))

    out.append(
        '  <div class="section cs-section cs-see">\n'
        '    <div class="container">\n'
        '      <div class="cs-see-grid" data-reveal>\n'
        '        <div class="cs-see-copy">\n'
        '          <span class="cs-rule" aria-hidden="true"></span>\n'
        '          <h2>%s</h2>\n'
        '          <p class="cs-lede">%s</p>\n'
        '        </div>\n'
        '        <div class="cs-see-shot">%s</div>\n'
        '        <div class="cs-see-side">\n'
        '          <ul class="cs-see-list">\n%s\n'
        '          </ul>\n'
        '        </div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n' % (
            d["see_h2"], d["see_lede"],
            P("images/" + d["see_img"][0], d["see_img"][1], 768, 215, "cs-see-art"),
            see))

    return "".join(out)



_CM_SKIP = ("jpg", "jpeg")

# Each Cloud & Maintenance icon sits on a canvas with its own transparent
# margin, so the glyphs would otherwise render at wildly different visual
# sizes (the artwork fills anywhere from 37% to 68% of its box). These are
# measured from each file's alpha bounding box: a uniform scale plus a
# recentring shift, so nothing is stretched and only empty pixels are clipped.
_CM_ART = {
    "agree_action": (1.415, 2.21, 3.57), "agree_scope": (1.248, -3.85, -2.99),
    "alerts_status": (1.354, 1.92, 1.82), "applications_hosting": (1.193, -5.17, 2.70),
    "apps_status": (1.403, 0.00, 0.86), "attention_status": (1.086, 0.00, 0.00),
    "backup_check_alert": (1.171, -1.00, -1.92), "backups_recovery": (1.090, 1.19, 1.95),
    "backups_status": (1.413, 0.94, 4.92), "begin_ongoing_care": (1.369, 0.00, -8.21),
    "change_history": (1.451, 1.64, 4.62), "cloud_applications": (1.083, 1.89, 1.12),
    "cloud_environments": (1.172, 2.66, 2.08), "cost_capacity": (1.200, -5.56, 3.16),
    "cost_visibility": (1.212, 5.19, 6.17), "detect": (1.280, 4.31, 2.88),
    "health_monitoring": (1.197, -0.58, -0.54), "improve": (1.569, 0.79, -1.49),
    "investigate": (1.477, 9.38, 5.83), "local_server_migration": (1.071, -0.40, 2.81),
    "maintain": (1.336, 4.69, -3.17), "monitoring_alerts": (1.149, -3.53, 5.62),
    "multiple_cloud_services": (1.086, 2.23, -0.97), "observe": (1.340, 2.03, 1.89),
    "plan_changes": (1.318, -7.86, -8.21), "planned_maintenance": (1.270, 4.07, 3.19),
    "problem_warning": (1.323, 0.00, 5.88), "record_review": (1.123, -1.59, -0.81),
    "recovery_readiness": (1.149, 3.53, 0.54), "resolve": (1.427, 1.82, 3.51),
    "respond": (1.486, 8.46, -2.34), "review_completed": (1.097, -0.69, -5.07),
    "review_environment": (1.288, -1.82, -6.14), "routine_upkeep": (1.166, 2.38, -1.96),
    "security_access": (1.161, -1.76, 3.70),
    "set_maintenance_routines": (1.105, 0.00, -8.96),
    "working_status": (1.095, 0.00, -6.06),
}


def _cm_icon(name, folder, cls="cm-ico"):
    """One framed icon: the span carries the measured scale and offset."""
    s, tx, ty = _CM_ART.get(name, (1.0, 0.0, 0.0))
    return ('<span class="%s" style="--art-s:%s;--art-x:%s%%;--art-y:%s%%" '
            'aria-hidden="true">%s</span>' % (
                cls, s, tx, ty,
                picture("icons/" + name, "", 120, 120, folder,
                        css_class="cm-art", skip_formats=_CM_SKIP)))


def cm_sections(d, folder):
    """Cloud & Maintenance: the seven sections between hero and CTA.

    The page is about ongoing cloud operations and maintenance only - it does
    not restate the general IT support page, and it promises no round-the-
    clock monitoring, uptime figure or automatic recovery, none of which has
    been agreed.

    Every heading, description, card, arrow, status label and button is live
    HTML and CSS. The four dashboard crops carry their own interface text and
    illustrative dates, so nothing is written over them and each is labelled
    as an example rather than customer data.
    """
    if not d:
        return ""
    I = lambda n, cls="cm-ico": _cm_icon(n, folder, cls)
    P = lambda n, alt, w, h, cls: picture(
        "images/" + n, alt, w, h, folder, css_class=cls, skip_formats=_CM_SKIP)

    aud = "\n".join(
        '          <li class="cs-aud-card">\n'
        '            %s\n'
        '            <span class="cs-aud-copy"><b>%s</b><span>%s</span></span>\n'
        '          </li>' % (I(ic, "cs-aud-ico cm-ico"), t, x)
        for ic, t, x in d["audience"])

    pairs = "\n".join(
        '          <li class="cs-pair">\n'
        '            <span class="cs-pr-problem">\n'
        '              %s\n'
        '              <b>%s</b>\n'
        '            </span>\n'
        '            <span class="cs-pr-arrow" aria-hidden="true"></span>\n'
        '            <span class="cs-pr-outcome">\n'
        '              %s\n'
        '              <b>%s</b>\n'
        '            </span>\n'
        '          </li>' % (
            I(d["problem_icon"], "cs-pr-ico cm-ico"), pt,
            I(oi, "cs-pr-ico cm-ico"), ot)
        for pt, oi, ot in d["pairs"])

    manage = "\n".join(
        '          <li class="cs-do-col cm-manage-card">\n'
        '            <span class="cm-manage-head">%s<h3>%s</h3></span>\n'
        '            <p>%s</p>\n'
        '            <ul class="cs-do-list">\n%s\n'
        '            </ul>\n'
        '          </li>' % (
            I(ic, "cm-manage-ico cm-ico"), t, x,
            "\n".join('              <li><i class="fa-solid fa-check" '
                      'aria-hidden="true"></i>%s</li>' % i for i in items))
        for ic, t, x, items in d["manage"])

    cycle = []
    for n, (ic, t, x) in enumerate(d["cycle"]):
        if n:
            cycle.append('            <li class="cm-cy-arrow" aria-hidden="true"></li>')
        cycle.append(
            '            <li class="cm-cy-step">\n'
            '              %s\n'
            '              <span class="cm-cy-copy"><b>%s</b><span>%s</span></span>\n'
            '            </li>' % (I(ic, "cm-cy-ico cm-ico"), t, x))
    cycle = "\n".join(cycle)

    seq = []
    for n, (ic, t, x, approval) in enumerate(d["sequence"], 1):
        if n > 1:
            seq.append('          <li class="cm-sq-arrow" aria-hidden="true"></li>')
        seq.append(
            '          <li class="cm-sq-step%s">\n'
            '            <span class="cm-sq-n">%d</span>\n'
            '            %s\n'
            '            <b>%s</b>\n'
            '            <span class="cm-sq-text">%s</span>\n'
            '%s'
            '          </li>' % (
                " cm-sq-approval" if approval else "", n,
                I(ic, "cm-sq-ico cm-ico"), t, x,
                ('            <span class="cm-sq-flag">%s</span>\n' % d["approval_label"])
                if approval else ""))
    seq = "\n".join(seq)

    see = "\n".join(
        '            <li class="cs-see-item">\n'
        '              %s\n'
        '              <span class="cm-see-copy"><b>%s</b><span>%s</span></span>\n'
        '            </li>' % (I(ic, "cs-see-ico cm-ico"), t, x)
        for ic, t, x in d["see"])

    starts = []
    for n, (ic, t, x) in enumerate(d["start"], 1):
        if n > 1:
            starts.append('          <li class="cs-go-arrow" aria-hidden="true"></li>')
        starts.append(
            '          <li class="cs-go-step">\n'
            '            <span class="cs-go-n">%d</span>\n'
            '            %s\n'
            '            <span class="cs-go-copy"><b>%s</b><span>%s</span></span>\n'
            '          </li>' % (n, I(ic, "cs-go-ico cm-ico"), t, x))
    starts = "\n".join(starts)

    o = []
    o.append(
        '  <div class="section cs-section cm-section cs-who" id="who-this-is-for">\n'
        '    <div class="container">\n'
        '      <div class="cs-who-grid">\n'
        '        <div class="cs-who-copy" data-reveal>\n'
        '          <span class="cs-rule" aria-hidden="true"></span>\n'
        '          <h2>%s</h2>\n'
        '          <p class="cs-lede">%s</p>\n'
        '          <ul class="cs-aud-list">\n%s\n'
        '          </ul>\n'
        '        </div>\n'
        '        <div class="cs-who-shot cm-plain-shot" data-reveal>%s</div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n' % (
            d["who_h2"], d["who_lede"], aud,
            P(d["who_img"][0], d["who_img"][1], 520, 347, "cs-who-art")))

    o.append(
        '  <div class="section section-alt cs-section cm-section">\n'
        '    <div class="container">\n'
        '      <div class="cs-head" data-reveal>\n'
        '        <span class="cs-rule" aria-hidden="true"></span>\n'
        '        <h2>%s</h2>\n'
        '        <p class="cs-lede">%s</p>\n'
        '      </div>\n'
        '      <ol class="cs-pairs" data-reveal>\n%s\n'
        '      </ol>\n'
        '      <div class="cs-status" data-reveal>%s</div>\n'
        '      <p class="cm-illus" data-reveal>%s</p>\n'
        '    </div>\n'
        '  </div>\n' % (
            d["pr_h2"], d["pr_lede"], pairs,
            P(d["strip_img"][0], d["strip_img"][1], 900, 54, "cs-status-art"),
            d["illustrative"]))

    o.append(
        '  <div class="section cs-section cm-section">\n'
        '    <div class="container">\n'
        '      <div class="cs-head" data-reveal>\n'
        '        <span class="cs-rule" aria-hidden="true"></span>\n'
        '        <h2>%s</h2>\n'
        '        <p class="cs-lede">%s</p>\n'
        '      </div>\n'
        '      <ul class="cs-do-grid" data-reveal>\n%s\n'
        '      </ul>\n'
        '    </div>\n'
        '  </div>\n' % (d["manage_h2"], d["manage_lede"], manage))

    o.append(
        '  <div class="section section-alt cs-section cm-section">\n'
        '    <div class="container">\n'
        '      <div class="cm-runs" data-reveal>\n'
        '        <div class="cm-runs-copy">\n'
        '          <span class="cs-rule" aria-hidden="true"></span>\n'
        '          <h2>%s</h2>\n'
        '          <p class="cs-lede">%s</p>\n'
        '          <ol class="cm-cycle">\n%s\n'
        '          </ol>\n'
        '        </div>\n'
        '        <div class="cm-runs-shot">%s\n'
        '          <span class="cm-illus">%s</span>\n'
        '        </div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n' % (
            d["cycle_h2"], d["cycle_lede"], cycle,
            P(d["ops_img"][0], d["ops_img"][1], 551, 241, "cm-shot-art"),
            d["illustrative"]))

    o.append(
        '  <div class="section cs-section cm-section">\n'
        '    <div class="container">\n'
        '      <div class="cs-head" data-reveal>\n'
        '        <span class="cs-rule" aria-hidden="true"></span>\n'
        '        <h2>%s</h2>\n'
        '        <p class="cs-lede">%s</p>\n'
        '      </div>\n'
        '      <div class="cm-example" data-reveal>\n'
        '        %s\n'
        '        <span class="cm-example-copy"><b>%s</b><span>%s</span></span>\n'
        '      </div>\n'
        '      <ol class="cm-seq" data-reveal>\n%s\n'
        '      </ol>\n'
        '    </div>\n'
        '  </div>\n' % (
            d["seq_h2"], d["seq_lede"],
            I(d["example_icon"], "cm-example-ico cm-ico"),
            d["example_title"], d["example_text"], seq))

    o.append(
        '  <div class="section section-alt cs-section cm-section">\n'
        '    <div class="container">\n'
        '      <div class="cm-see" data-reveal>\n'
        '        <div class="cm-see-copy">\n'
        '          <span class="cs-rule" aria-hidden="true"></span>\n'
        '          <h2>%s</h2>\n'
        '          <p class="cs-lede">%s</p>\n'
        '          <ul class="cs-see-list">\n%s\n'
        '          </ul>\n'
        '        </div>\n'
        '        <div class="cm-see-shot">%s\n'
        '          <span class="cm-illus">%s</span>\n'
        '        </div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n' % (
            d["see_h2"], d["see_lede"], see,
            P(d["maint_img"][0], d["maint_img"][1], 900, 379, "cm-shot-art"),
            d["illustrative"]))

    o.append(
        '  <div class="section cs-section cm-section">\n'
        '    <div class="container">\n'
        '      <div class="cs-head" data-reveal>\n'
        '        <span class="cs-rule" aria-hidden="true"></span>\n'
        '        <h2>%s</h2>\n'
        '        <p class="cs-lede">%s</p>\n'
        '      </div>\n'
        '      <ol class="cs-go" data-reveal>\n%s\n'
        '      </ol>\n'
        '    </div>\n'
        '  </div>\n' % (d["start_h2"], d["start_lede"], starts))

    return "".join(o)


def aa_roles(d, folder):
    """"Automation and AI do different jobs": three cards reading left to
    right, each with its own diagram.

    This replaced a generic stock photograph beside two paragraphs. The
    heading, the lede, every card title and explanation and the connectors
    between the cards are real HTML, so the three roles are readable in
    order, selectable, and translatable; only the three diagrams are images,
    and each one is large enough to read at desktop size.

    The arrows are decorative and are rotated to point downward once the
    cards stack, so the sequence still reads on a phone.
    """
    if not d:
        return ""
    cards = []
    for i, c in enumerate(d["cards"]):
        if i:
            cards.append('        <li class="aa-rl-arrow" aria-hidden="true">'
                         '<i class="fa-solid fa-arrow-right"></i></li>')
        cards.append(
            '        <li class="aa-rl-card">\n'
            '          <div class="aa-rl-head">\n'
            '            <span class="aa-rl-ico" aria-hidden="true">%s</span>\n'
            '            <div>\n'
            '              <h3>%s</h3>\n'
            '              <p>%s</p>\n'
            '            </div>\n'
            '          </div>\n'
            '          <div class="aa-rl-figure">%s</div>\n'
            '        </li>' % (
                picture(c["icon"], "", 160, 154, folder,
                        css_class="aa-rl-icoart", skip_formats=_AA_SKIP),
                c["title"], c["text"],
                picture(c["image"], c["alt"], c["w"], c["h"], folder,
                        css_class="aa-rl-art", skip_formats=_AA_SKIP)))
    return f'''  <div class="section aa-section aa-roles">
    <div class="container">
      <div class="aa-head" data-reveal>
        <span class="aa-rule" aria-hidden="true"></span>
        <h2>{d["heading"]}</h2>
        <p class="aa-lede">{d["lede"]}</p>
      </div>
      <ol class="aa-rl-list" data-reveal>
{chr(10).join(cards)}
      </ol>
    </div>
  </div>
'''


def aa_products(d, folder):
    """"Automation products we could build": one full-width row per concept.

    Every concept gets the same wide rectangle - explanation on one side, one
    large mockup on the other. An earlier build put the first concept in a
    feature row and crowded the remaining four into a two-up grid, which left
    each of those mockups about a quarter of the page wide and unreadable.
    Five equal rows cost vertical space and give every concept a legible
    picture, which is the trade the owner asked for.

    NONE OF THESE EXISTS YET. Each row carries a visible "Planned concept" tag
    and the lede repeats it in a sentence, because the mockups are detailed
    enough to pass for screenshots of a shipped product. Keep both if this
    copy is reworked, and do not link to working models that do not exist.
    """
    if not d or not d.get("products"):
        return ""
    rows = "\n".join(
        '        <li class="aa-pd-row" data-reveal>\n'
        '          <div class="aa-pd-body">\n'
        '            <span class="aa-pd-icon" aria-hidden="true">%s</span>\n'
        '            <p class="aa-pd-tag">%s</p>\n'
        '            <h3>%s</h3>\n'
        '            <p class="aa-pd-desc">%s</p>\n'
        '            <ul class="aa-pd-chips">\n%s\n'
        '            </ul>\n'
        '          </div>\n'
        '          <div class="aa-pd-figure">%s</div>\n'
        '        </li>' % (
            picture(p["icon"], "", 160, 191, folder, css_class="aa-pd-ico",
                    skip_formats=_AA_SKIP),
            d["tag"], p["title"], p["desc"],
            "\n".join(
                '              <li class="aa-chip"><i class="%s" aria-hidden="true"></i>%s</li>'
                % (ic, label) for ic, label in p["chips"]),
            picture(p["image"], p["alt"], p["w"], p["h"], folder,
                    css_class="aa-pd-art", skip_formats=_AA_SKIP))
        for p in d["products"])
    return f'''  <div class="section section-alt aa-section">
    <div class="container">
      <div class="aa-head" data-reveal>
        <span class="aa-rule" aria-hidden="true"></span>
        <h2>{d["heading"]}</h2>
        <p class="aa-lede">{d["lede"]}</p>
      </div>
      <ul class="aa-pd-list">
{rows}
      </ul>
    </div>
  </div>
'''


def who_it_helps(audience, heading="Who this is for", icon_folder=None):
    """A short row of audience chips.

    `audience` items are plain strings, or ("text", "icon-name") pairs when a
    service has approved per-item icons. The icon is decorative: the chip's
    text is the content and is always real HTML, so alt="" keeps the icon out
    of the accessibility tree rather than repeating the label to a screen
    reader. Services without icons are unaffected - a plain list of strings
    renders exactly as before.
    """
    if not audience:
        return ""
    items = []
    for a in audience:
        if isinstance(a, (tuple, list)):
            text, icon = a[0], a[1]
            art = picture(icon, "", 320, 213, icon_folder,
                          css_class="aud-ico") if icon_folder else ""
            items.append(f'<li class="aud-chip has-ico">{art}<span>{text}</span></li>')
        else:
            items.append(f'<li class="aud-chip">{a}</li>')
    chips = "\n          ".join(items)
    return f'''  <div class="section section-alt">
    <div class="container">
      <div class="section-head center" data-reveal>
        <h2>{heading}</h2>
      </div>
      <ul class="aud-list" data-reveal>
          {chips}
      </ul>
    </div>
  </div>
'''


def problems_addressed(use_cases, heading="Problems this addresses",
                       lede="Example situations, not completed customer projects.",
                       icon_folder=None):
    """`use_cases` is a list of (label, description) pairs, or
    (label, description, icon-name) triples where approved icons exist.

    As in who_it_helps(), the icon is decorative and the paragraph carries the
    meaning, so alt="" avoids announcing the same thing twice.
    """
    if not use_cases:
        return ""
    rows = []
    for uc in use_cases:
        label, text = uc[0], uc[1]
        icon = uc[2] if len(uc) > 2 else None
        art = picture(icon, "", 320, 213, icon_folder,
                      css_class="pa-ico") if (icon and icon_folder) else ""
        head_cls = ' class="pa-head has-ico"' if art else ' class="pa-head"'
        rows.append(f'''<div class="pa-item" data-reveal>
          <div{head_cls}>{art}<span class="tag">{label}</span></div>
          <p>{text}</p>
        </div>''')
    rows = "\n        ".join(rows)
    return f'''  <div class="section">
    <div class="container">
      <div class="section-head center" data-reveal>
        <h2>{heading}</h2>
        <p style="margin:0 auto;">{lede}</p>
      </div>
      <div class="pa-grid">
        {rows}
      </div>
    </div>
  </div>
'''



def buyer_questions(items, heading="Questions buyers usually ask",
                    lede="", closing="", alt=False):
    """A compact block of plain question-and-answer pairs.

    Static markup, not an accordion: the answers are short enough that hiding
    them behind a control would add interaction without saving space, and
    leaving them in the document means they are readable with JavaScript off
    and legible to answer engines that read the page rather than operate it.

    `items` is a list of (question, answer) pairs. Both are plain HTML. No
    FAQPage structured data is emitted - these are page content, and marking
    them up as an FAQ makes a rich-result claim nobody has asked for.

    Answers must stay promise-free: say how DeepAbi works, not what a result
    will be. Each page gets its own questions; see the per-page tables in the
    builders rather than adding a shared default here.
    """
    if not items:
        return ""
    rows = "\n        ".join(
        f'''<div class="bq-item" data-reveal>
          <h3 class="bq-q">{q}</h3>
          <p class="bq-a">{a}</p>
        </div>''' for q, a in items)
    lede_html = f'\n        <p style="margin:0 auto;">{lede}</p>' if lede else ""
    close_html = (f'\n      <p class="bq-close" data-reveal>{closing}</p>'
                  if closing else "")
    band = " section-alt" if alt else ""
    return f'''  <div class="section{band} bq-section">
    <div class="container">
      <div class="section-head center" data-reveal>
        <h2>{heading}</h2>{lede_html}
      </div>
      <div class="bq-grid">
        {rows}
      </div>{close_html}
    </div>
  </div>
'''


def ongoing_support(line):
    """The same commitment on every service page, with one service-specific
    opening sentence. Deliberately states that coverage and response times are
    agreed per engagement rather than published as a guarantee."""
    return f'''  <div class="section section-alt">
    <div class="container">
      <div class="section-head center" data-reveal>
        <h2>Ongoing support</h2>
      </div>
      <div class="os-note" data-reveal>
        <p>{line}</p>
        <p>Support covers fixes, dependency and security updates, performance work and small improvements. Larger pieces of work are scoped and quoted separately. Coverage, monitoring and response times are agreed per engagement rather than offered as a blanket guarantee.</p>
        <a href="service-software-maintenance.html" class="btn btn-secondary">How maintenance works <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>
    </div>
  </div>
'''


def is_service_public(slug):
    """Used by the service-page generator to decide noindex, and by any
    generator that needs to filter its own content by service."""
    return slug in PUBLIC_SERVICE_SLUGS


def service_page(slug):
    for s in SERVICE_REGISTRY:
        if s["slug"] == slug:
            return s["page"]
    raise KeyError(slug)


# ---------------- Website sub-services ----------------
# The offerings that live INSIDE Website Development, as sections of
# service-website-development.html. In website-only mode these replace the
# eight top-level services in the navigation and on the home page, so the
# menus stay full and useful instead of collapsing to a single item. Each
# anchor matches a section id on that page.
WEBSITE_SUBSERVICES = [
    ("fa-solid fa-window-maximize", "Website Development", "Complete websites for businesses and brands", "service-website-development.html"),
    ("fa-solid fa-rocket", "Landing Pages", "Single-purpose pages built around one goal", "service-website-development.html#landing-pages"),
    ("fa-solid fa-building", "Corporate Websites", "Structured sites for multi-department organizations", "service-website-development.html#corporate-websites"),
    ("fa-solid fa-store", "Business Websites", "A credible presence for service businesses", "service-website-development.html#business-websites"),
    ("fa-solid fa-images", "Portfolio Websites", "Image-forward sites for studios and professionals", "service-website-development.html#portfolio-websites"),
    ("fa-solid fa-screwdriver-wrench", "Website Maintenance", "Updates, security and monitoring after launch", "service-website-development.html#website-maintenance"),
    ("fa-solid fa-magnifying-glass-chart", "SEO", "Technical and on-page groundwork to be found", "service-website-development.html#seo"),
    ("fa-solid fa-gauge-high", "Performance Optimization", "Core Web Vitals and faster page loads", "service-website-development.html#performance-optimization"),
]


def services_menu_items():
    """(icon, label, blurb, href) for every navigation surface.

    Website-only mode shows the website sub-services; otherwise it shows one
    entry per public top-level service. Both the desktop mega menu, the mobile
    accordion and the footer services column read from this one function, so
    they can never drift apart.
    """
    if WEBSITE_ONLY_MODE:
        return list(WEBSITE_SUBSERVICES)
    return [(s["icon"], s["label"], s["menu_blurb"], s["page"])
            for s in PUBLIC_SERVICES if s.get("menu", True)]


# Menu wording follows what is actually on offer.
if WEBSITE_ONLY_MODE:
    SERVICES_MENU_TITLE = "Website Development"
    SERVICES_MENU_SUBTITLE = "Professional websites for businesses, brands and organizations."
    SERVICES_MENU_FOOT = "Looking for a website built around your business?"
    SERVICES_MENU_CTA = "Explore Website Services"
else:
    SERVICES_MENU_TITLE = "Services"
    SERVICES_MENU_SUBTITLE = "Build new systems, connect existing tools, improve what you already run &mdash; and keep it working."
    SERVICES_MENU_FOOT = "Not sure which of these fits? Tell us the problem."
    SERVICES_MENU_CTA = "Explore Services"

# Kept as a module-level name because existing call sites import it.
SERVICES_MENU = services_menu_items()


def head(title, description, canonical_path, og_image="assets/images/backgrounds/og-social-banner.jpg",
         extra_css="", schema="", extra_keywords="", noindex=False):
    canonical = f"{SITE_URL}/{canonical_path}" if canonical_path else SITE_URL
    keywords = SEO_KEYWORDS + (f", {extra_keywords}" if extra_keywords else "")
    # "follow" is kept so crawlers still traverse the page's links, and the
    # page is never blocked in robots.txt - a blocked page can't be read, so
    # its noindex would never be seen.
    robots = "noindex, follow" if noindex else "index, follow"
    return f'''<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<meta name="description" content="{description}" />
<meta name="keywords" content="{keywords}" />
<meta name="author" content="DeepAbi" />
<link rel="canonical" href="{canonical}" />
<meta name="robots" content="{robots}" />

<!-- Open Graph -->
<meta property="og:type" content="website" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{description}" />
<meta property="og:url" content="{canonical}" />
<meta property="og:image" content="{SITE_URL}/{og_image}" />
<meta property="og:site_name" content="DeepAbi" />

<!-- Twitter Card -->
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{title}" />
<meta name="twitter:description" content="{description}" />
<meta name="twitter:image" content="{SITE_URL}/{og_image}" />

<!-- Favicons -->
<link rel="icon" type="image/x-icon" href="assets/images/logos/favicon.ico" />
<link rel="icon" type="image/png" sizes="48x48" href="assets/images/logos/favicon-48.png" />
<link rel="icon" type="image/png" sizes="32x32" href="assets/images/logos/favicon-32.png" />
<link rel="icon" type="image/png" sizes="16x16" href="assets/images/logos/favicon-16.png" />
<link rel="apple-touch-icon" sizes="180x180" href="assets/images/logos/favicon-180.png" />
<link rel="manifest" href="site.webmanifest" />
<meta name="theme-color" content="#081F4D" />

<!-- Fonts -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css"
      integrity="sha512-DTOQO9RWCH3ppGqcWaEA1BIZOC6xxalwEsw9c2QQeAIftl+Vegovlnee1c9QX4TctnWMn13TZye+giMm8e2LwA=="
      crossorigin="anonymous" referrerpolicy="no-referrer" />

<!-- Styles -->
<link rel="stylesheet" href="css/common.css">
{extra_css}
{schema}'''


def _services_mega(active):
    """Services navbar entry: a real link to services.html plus the mega panel."""
    cls = ' class="nav-mega-trigger active" aria-current="page"' if active else ' class="nav-mega-trigger"'
    items = "\n".join(
        f'''          <a href="{href}" class="mega-item">
            <span class="mega-ico"><i class="{icon}" aria-hidden="true"></i></span>
            <span class="mega-item-body">
              <span class="mega-item-title">{title} <i class="fa-solid fa-arrow-right mega-arrow" aria-hidden="true"></i></span>
              <span class="mega-item-desc">{desc}</span>
            </span>
          </a>''' for icon, title, desc, href in SERVICES_MENU)
    return f'''      <div class="nav-mega" id="servicesNav">
        <a href="services.html"{cls} id="servicesTrigger" aria-haspopup="true" aria-expanded="false" aria-controls="servicesMega">Services <i class="fa-solid fa-chevron-down mega-chev" aria-hidden="true"></i></a>
        <div class="mega" id="servicesMega" role="group" aria-label="Services">
          <div class="mega-head">
            <h2>{SERVICES_MENU_TITLE}</h2>
            <p>{SERVICES_MENU_SUBTITLE}</p>
          </div>
          <div class="mega-grid">
{items}
          </div>
          <div class="mega-foot">
            <p>{SERVICES_MENU_FOOT}</p>
            <a href="services.html" class="mega-foot-cta">{SERVICES_MENU_CTA} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
          </div>
        </div>
      </div>'''


def _services_accordion():
    """Mobile equivalent: the same items as an expandable accordion."""
    items = "\n".join(
        f'''        <a href="{href}"><span class="m-acc-ico"><i class="{icon}" aria-hidden="true"></i></span>{title}</a>'''
        for icon, title, desc, href in SERVICES_MENU)
    return f'''    <div class="m-acc">
      <button type="button" class="m-acc-trigger" id="mServicesTrigger" aria-expanded="false" aria-controls="mServicesPanel">Services <i class="fa-solid fa-chevron-down m-acc-chev" aria-hidden="true"></i></button>
      <div class="m-acc-panel" id="mServicesPanel">
{items}
        <a href="services.html" class="m-acc-all">{SERVICES_MENU_CTA} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>
    </div>'''


def navbar(active):
    main_links = []
    for key, href, label in NAV_ITEMS:
        if key == "services":
            main_links.append(_services_mega(active == "services"))
        elif key == active:
            main_links.append(f'      <a href="{href}" class="active" aria-current="page">{label}</a>')
        else:
            main_links.append(f'      <a href="{href}">{label}</a>')
    main_links_html = "\n".join(main_links)

    mobile_links = "\n".join(
        _services_accordion() if key == "services" else f'    <a href="{href}">{label}</a>'
        for key, href, label in NAV_ITEMS
    )

    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header id="navbar">
  <div class="navbar-topbar">
    <div class="container topbar-inner">
      <div class="topbar-contact">
        <a href="tel:{PHONE_1_TEL}"><i class="fa-solid fa-phone" aria-hidden="true"></i> {PHONE_1_DISPLAY}</a>
        <a href="{WHATSAPP_URL}" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i> WhatsApp</a>
        <a href="mailto:{EMAIL}"><i class="fa-solid fa-envelope" aria-hidden="true"></i> {EMAIL}</a>
      </div>
      <div class="topbar-tagline">{TAGLINE_THIRD}</div>
    </div>
  </div>
  <div class="container nav-inner">
    <a href="index.html" class="logo" aria-label="DeepAbi Innovations — home">
      <picture class="logo-full">
        <source srcset="assets/images/logos_icons/web/logo.avif" type="image/avif">
        <source srcset="assets/images/logos_icons/web/logo.webp" type="image/webp">
        <img src="assets/images/logos_icons/web/logo.png" alt="DeepAbi Innovations" width="324" height="132">
      </picture>
      <picture class="logo-plate">
        <source srcset="assets/images/logos_icons/web/logo-plate.avif" type="image/avif">
        <source srcset="assets/images/logos_icons/web/logo-plate.webp" type="image/webp">
        <img src="assets/images/logos_icons/web/logo-plate.png" alt="DeepAbi Innovations" width="288" height="132">
      </picture>
    </a>
    <nav class="nav-links" aria-label="Primary">
{main_links_html}
    </nav>
    <div class="nav-right">
      <button class="menu-toggle" id="menuToggle" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu"><i class="fa-solid fa-bars" aria-hidden="true"></i></button>
    </div>
  </div>
</header>

<div id="mobile-menu">
  <div class="mobile-menu-head">
    <a href="index.html" class="logo" aria-label="DeepAbi Innovations — home">
      <picture class="logo-full">
        <source srcset="assets/images/logos_icons/web/logo.avif" type="image/avif">
        <source srcset="assets/images/logos_icons/web/logo.webp" type="image/webp">
        <img src="assets/images/logos_icons/web/logo.png" alt="DeepAbi Innovations" width="324" height="132">
      </picture>
    </a>
    <button class="menu-toggle" id="menuClose" aria-label="Close menu"><i class="fa-solid fa-xmark" aria-hidden="true"></i></button>
  </div>
  <nav aria-label="Mobile">
{mobile_links}
  </nav>
  <div class="mobile-contact">
    <a href="tel:{PHONE_1_TEL}"><i class="fa-solid fa-phone" aria-hidden="true"></i> {PHONE_1_DISPLAY}</a>
    <a href="tel:{PHONE_2_TEL}"><i class="fa-solid fa-phone" aria-hidden="true"></i> {PHONE_2_DISPLAY}</a>
    <a href="mailto:{EMAIL}"><i class="fa-solid fa-envelope" aria-hidden="true"></i> {EMAIL}</a>
  </div>
</div>'''


def contact_fab():
    return f'''<div class="contact-fab" id="contactFab">
  <div class="fab-menu" id="fabMenu" role="menu" aria-hidden="true">
    <a role="menuitem" class="fab-item" href="{WHATSAPP_URL}" target="_blank" rel="noopener noreferrer" aria-label="Chat with DeepAbi on WhatsApp">
      <span class="fab-icon fab-whatsapp"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i></span><span class="fab-label">WhatsApp</span>
    </a>
    <a role="menuitem" class="fab-item" href="tel:{PHONE_1_TEL}" aria-label="Call DeepAbi at {PHONE_1_DISPLAY}">
      <span class="fab-icon fab-call"><i class="fa-solid fa-phone" aria-hidden="true"></i></span><span class="fab-label">Call Us</span>
    </a>
    <a role="menuitem" class="fab-item" href="mailto:{EMAIL}" aria-label="Email DeepAbi">
      <span class="fab-icon fab-email"><i class="fa-solid fa-envelope" aria-hidden="true"></i></span><span class="fab-label">Email</span>
    </a>
  </div>
  <button class="fab-main" id="fabToggle" aria-expanded="false" aria-controls="fabMenu" aria-label="Open contact options">
    <i class="fa-solid fa-comment-dots" id="fabIconOpen" aria-hidden="true"></i>
    <i class="fa-solid fa-xmark" id="fabIconClose" aria-hidden="true"></i>
  </button>
</div>'''


def _footer_service_links(limit=8):
    """The footer services column.

    Normally the services flagged `footer` in the registry, which preserves the
    approved four-link column exactly. In website-only mode there is only one
    such service, so the first few website sub-offerings are listed instead and
    an All Services row is added - otherwise the column would be a single link.
    Either way it is derived from the registry, so the footer can never
    advertise a service the navigation has hidden."""
    if WEBSITE_ONLY_MODE:
        entries = services_menu_items()[:limit]
        add_all = True
    else:
        # The five primary groups, so the footer carries the same list as the
        # Services menu. A limit of 4 previously cut Maintenance & Support,
        # and a service flagged `footer` but not `menu` (Web Applications) was
        # taking one of those slots.
        entries = [(x["icon"], x["label"], x["menu_blurb"], x["page"])
                   for x in PUBLIC_SERVICES
                   if x.get("footer") and x.get("menu", True)][:limit]
        add_all = False
    rows = [
        f'          <li><a href="{href}"><i class="fa-solid fa-chevron-right" aria-hidden="true"></i> {label}</a></li>'
        for _icon, label, _blurb, href in entries
    ]
    if add_all:
        rows.append('          <li><a href="services.html"><i class="fa-solid fa-chevron-right" aria-hidden="true"></i> All Services</a></li>')
    return "\n".join(rows)


def footer(show_mission=True):
    """`show_mission=False` drops the one-line mission strip. Used by the home
    page, which carries the full Mission/Vision section immediately above the
    footer - the strip there was the same sentence twice in a row."""
    mission_strip = f'''  <div class="footer-mission">
    <div class="container">
      <span class="footer-mission-label">Our Mission</span>
      <p>&ldquo;{MISSION}&rdquo;</p>
    </div>
  </div>
''' if show_mission else ""

    footer_services = _footer_service_links()
    return f'''<footer>
{mission_strip}  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-logo">
          <picture class="footer-logo-img">
            <source srcset="assets/images/logos_icons/web/logo-plate.avif" type="image/avif">
            <source srcset="assets/images/logos_icons/web/logo-plate.webp" type="image/webp">
            <img src="assets/images/logos_icons/web/logo-plate.png" alt="DeepAbi Innovations" width="288" height="132">
          </picture>
        </div>
        <p>{TAGLINE_PRIMARY}. Based in Mogappair, Chennai, DeepAbi Innovations {FOOTER_BUILDS} for businesses in Chennai, elsewhere in India and overseas.</p>
        <div class="footer-social">
          <a href="https://www.instagram.com/deepabi_innovations/" target="_blank" rel="noopener noreferrer" aria-label="DeepAbi Innovations on Instagram"><i class="fa-brands fa-instagram" aria-hidden="true"></i></a>
          <a href="https://www.facebook.com/profile.php?id=61593491164948" target="_blank" rel="noopener noreferrer" aria-label="DeepAbi Innovations on Facebook"><i class="fa-brands fa-facebook-f" aria-hidden="true"></i></a>
        </div>
      </div>
      <div class="footer-col">
        <h3 class="footer-col-title">Company</h3>
        <ul>
          <li><a href="index.html"><i class="fa-solid fa-chevron-right" aria-hidden="true"></i> Home</a></li>
          <li><a href="about.html"><i class="fa-solid fa-chevron-right" aria-hidden="true"></i> About</a></li>
          <li><a href="projects.html"><i class="fa-solid fa-chevron-right" aria-hidden="true"></i> Projects</a></li>
          <li><a href="technologies.html"><i class="fa-solid fa-chevron-right" aria-hidden="true"></i> Technologies</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3 class="footer-col-title">Services</h3>
        <ul>
{footer_services}
        </ul>
      </div>
      <div class="footer-col footer-col-contact">
        <h3 class="footer-col-title">Contact</h3>
        <ul>
          <li><a href="mailto:{EMAIL}"><i class="fa-solid fa-envelope" aria-hidden="true"></i><span><em>Email</em>{EMAIL}</span></a></li>
          <li><a href="mailto:{EMAIL_SECONDARY}"><i class="fa-solid fa-envelope" aria-hidden="true"></i><span><em>Technical</em>{EMAIL_SECONDARY}</span></a></li>
          <li><a href="tel:{PHONE_1_TEL}"><i class="fa-solid fa-phone" aria-hidden="true"></i><span><em>Phone</em>{PHONE_1_DISPLAY}</span></a></li>
          <li><a href="tel:{PHONE_2_TEL}"><i class="fa-solid fa-phone" aria-hidden="true"></i><span><em>Phone</em>{PHONE_2_DISPLAY}</span></a></li>
          <li><a href="{WHATSAPP_URL}" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i><span><em>WhatsApp</em>Chat with us</span></a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span id="year"></span> DeepAbi Innovations. All rights reserved.</span>
      <span class="legal"><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Service</a></span>
    </div>
  </div>
</footer>

<!-- The toast has exactly one consumer: the contact form, which does not
     send anything - it hands the enquiry to the visitor's own mail client.
     So the shipped default must not claim a delivery. It previously read
     "Message sent successfully!" with a green tick, which would have been
     a false statement in any state that showed the toast before
     js/pages/contact.js had rewritten it. The default is now the honest
     hand-off wording and the icon is an envelope, not a success tick.
     role="status" lets assistive technology announce it when it appears. -->
<div class="toast" id="toast" role="status" aria-live="polite"><i class="fa-solid fa-envelope-open-text" aria-hidden="true"></i><span id="toastMsg">Your email app should open with this enquiry ready to send.</span></div>'''


# ---------------------------------------------------------------------------
# Asset versioning
#
# The stylesheets and scripts were linked as bare paths (css/pages/home.css),
# so a browser that had cached an older copy kept serving it after a rebuild -
# the page's markup changed, its CSS did not, and the layout looked half-updated
# with no way for a visitor to know. Every local css/js reference now carries
# ?v=<first 8 hex of the file's SHA-256>, so the URL changes exactly when the
# file's CONTENT changes: a rebuild that does not touch a file leaves its URL
# (and its cached copy) alone, and any real edit invalidates it immediately.
# Applied to the finished HTML in write_page(), so it covers every page and
# every stylesheet without each builder having to opt in.
_ASSET_RE = _re.compile(r'(?P<attr>href|src)="(?P<path>(?:css|js)/[A-Za-z0-9_./-]+\.(?:css|js))"')


def _asset_version(path):
    """Short content hash for a project-relative asset path, or None if absent."""
    full = _os.path.join(ROOT, path)
    try:
        with open(full, "rb") as fh:
            return _hashlib.sha256(fh.read()).hexdigest()[:8]
    except OSError:
        return None


def version_assets(html):
    def repl(m):
        v = _asset_version(m.group("path"))
        if v is None:
            return m.group(0)
        return f'{m.group("attr")}="{m.group("path")}?v={v}"'
    return _ASSET_RE.sub(repl, html)


def picture(name, alt, w, h, folder, css_class="", loading="lazy", eager=False, skip_formats=()):
    """Build a <picture> element with automatic format detection and a strict
    priority order: AVIF > WebP > PNG > JPG/JPEG. Only <source> tags for
    formats that actually exist on disk for this image are emitted, so an
    image that only ships as AVIF+JPG (no WebP/PNG) still produces valid,
    minimal markup. `folder` is the page-scoped asset directory, e.g.
    "assets/images/home". Explicit width/height prevents layout shift;
    `eager=True` marks the hero-priority image (eager load + fetchpriority high),
    everything else lazy-loads with async decoding.

    Pass loading="eager" (leaving eager=False) for an image that is inside the
    first viewport but is not the page's priority hero: it loads in the normal
    batch instead of being deferred, without claiming high fetch priority.

    `skip_formats` omits formats that exist on disk but are not wanted for a
    particular image. It is used for the home hero, where the JPEG is a different
    crop and aspect ratio from the other derivatives and would render wrongly if a
    browser fell through to it."""
    loading_attr = "eager" if eager else loading
    fetchpriority = ' fetchpriority="high"' if eager else ''
    cls = f' class="{css_class}"' if css_class else ''

    FORMAT_PRIORITY = [
        ("avif", "image/avif"),
        ("webp", "image/webp"),
        ("png", "image/png"),
    ]
    found = {}
    for ext, _ in FORMAT_PRIORITY:
        if ext in skip_formats:
            continue
        path = _os.path.join(ROOT, folder, ext, f"{name}.{ext}")
        if _os.path.exists(path):
            found[ext] = True
    # fallback <img> src: prefer jpg, then jpeg, then png, then whatever's found.
    # `skip_formats` applies here too, so an image whose JPEG derivative does not
    # match the other formats can opt out of it and fall back to PNG instead.
    img_src = None
    for ext in ("jpg", "jpeg"):
        if ext in skip_formats:
            continue
        path = _os.path.join(ROOT, folder, ext, f"{name}.{ext}")
        if _os.path.exists(path):
            img_src = f"{folder}/{ext}/{name}.{ext}"
            break
    if img_src is None and "png" in found:
        img_src = f"{folder}/png/{name}.png"
    if img_src is None:
        # last resort: use the highest-priority format found as the <img> src too
        for ext, _ in FORMAT_PRIORITY:
            if ext in found:
                img_src = f"{folder}/{ext}/{name}.{ext}"
                break
    if img_src is None:
        raise FileNotFoundError(f"No image file found for '{name}' in '{folder}' (checked avif/webp/png/jpg/jpeg)")

    sources = "\n        ".join(
        f'<source srcset="{folder}/{ext}/{name}.{ext}" type="{mime}">'
        for ext, mime in FORMAT_PRIORITY if ext in found
    )

    return f'''<picture{cls}>
        {sources}
        <img src="{img_src}" alt="{alt}" width="{w}" height="{h}" loading="{loading_attr}"{fetchpriority} decoding="async">
      </picture>'''


def art_directed_picture(breakpoints, alt, w, h, folder, css_class="", eager=False):
    """Build a <picture> element that swaps to a DIFFERENT image per
    breakpoint (art direction), not just a different format of the same
    image. `breakpoints` is an ordered list of (media_query_or_None, name)
    tuples, most-specific first, ending with (None, default_name) for the
    default/desktop case. Each name still gets the full AVIF > WebP > PNG
    format-priority treatment, auto-detected from disk. Desktop images are
    NEVER downscaled for smaller screens — each breakpoint loads its own
    dedicated source image."""
    FORMAT_PRIORITY = [
        ("avif", "image/avif"),
        ("webp", "image/webp"),
        ("png", "image/png"),
    ]
    loading_attr = "eager" if eager else "lazy"
    fetchpriority = ' fetchpriority="high"' if eager else ''
    cls = f' class="{css_class}"' if css_class else ''

    def found_formats(name):
        found = {}
        for ext, _ in FORMAT_PRIORITY:
            if _os.path.exists(_os.path.join(ROOT, folder, ext, f"{name}.{ext}")):
                found[ext] = True
        return found

    sources = []
    default_name = breakpoints[-1][1]
    for media, name in breakpoints:
        found = found_formats(name)
        media_attr = f' media="{media}"' if media else ''
        for ext, mime in FORMAT_PRIORITY:
            if ext in found:
                sources.append(f'<source{media_attr} srcset="{folder}/{ext}/{name}.{ext}" type="{mime}">')

    img_src = None
    for ext in ("jpg", "jpeg"):
        path = _os.path.join(ROOT, folder, ext, f"{default_name}.{ext}")
        if _os.path.exists(path):
            img_src = f"{folder}/{ext}/{default_name}.{ext}"
            break
    if img_src is None:
        img_src = f"{folder}/png/{default_name}.png"

    sources_html = "\n        ".join(sources)
    return f'''<picture{cls}>
        {sources_html}
        <img src="{img_src}" alt="{alt}" width="{w}" height="{h}" loading="{loading_attr}"{fetchpriority} decoding="async">
      </picture>'''


def page(filename, active, title, description, body, canonical_path=None, show_footer_mission=True,
         extra_css="", extra_js="", og_image="assets/images/backgrounds/og-social-banner.jpg",
         schema="", body_class="", extra_keywords="", noindex=False):
    canonical_path = canonical_path if canonical_path is not None else filename
    body_attr = f' class="{body_class}"' if body_class else ''
    html = f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<script>document.documentElement.className=document.documentElement.className.replace('no-js','js');</script>
{head(title, description, canonical_path, og_image, extra_css, schema, extra_keywords, noindex)}
</head>
<body{body_attr}>

{navbar(active)}

<main id="main">
{body}
</main>

{footer(show_footer_mission)}

{contact_fab()}

<script src="js/common.js"></script>
{extra_js}
</body>
</html>
'''
    html = version_assets(html)
    with open(_os.path.join(ROOT, filename), "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {filename} ({len(html)} bytes)")
