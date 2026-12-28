"""Website Development — dedicated service page.

This page is where the detailed Website Development material from the old
Services page now lives. All eight blocks (Website Development, Landing Pages,
Corporate Websites, Business Websites, Portfolio Websites, Website
Maintenance, SEO, Performance Optimization) are carried over verbatim: same
markup, same copy, same capability lists, same images, same anchors, same
alternating layout. The sub-service pill row came across too.

The one deliberately new piece is the hero, which is a proper service-page
hero rather than the old first block promoted into that role.

This page also absorbed the three useful sections from the retired
service-detail.html — "What you get with a DeepAbi build", "How a website
development project runs" and "Often paired with Website Development" — with
their eyebrow labels removed. The legacy FAQ was not migrated. The old
"See It In Detail" cross-link section is gone with it, so this page is now the
single destination for Website Development.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_site import page, picture, WEBSITE_ONLY_MODE
from build_site import audience_showcase, problem_outcome_cards, ongoing_support, buyer_questions

# Buyer questions for the Website Development page. These answer concerns
# specific to a website or store build - where the store scope begins, what
# the search-engine groundwork does and does not settle, what accessible by
# design covers, and how updates work after launch. None of them promises an
# outcome, a ranking or a conformance level.
BUYER_QUESTIONS = [
  ('Is an online store part of a website project, or separate?',
   'It is a separate scope. A brochure or corporate site presents the business; a store adds a catalogue, cart, checkout, payment integration and stock and order handling. Which of those a project includes is agreed during scoping, so the work is quoted for what you actually need.'),
  ('Will the site be ready for search engines?',
   'The structural groundwork is part of every build: semantic HTML, a proper heading hierarchy, clean titles and descriptions, and a sitemap. That is what lets a search engine read the site correctly. Where a page then ranks also depends on how competitive those searches are, how established the site already is, and what you publish over time &mdash; none of which a build can settle on its own.'),
  ('What does &ldquo;accessible by design&rdquo; mean in practice here?',
   'Keyboard navigation, colour contrast and screen-reader support are handled as standard build practice rather than added afterwards. If your organisation has to meet a formal conformance standard, say so during scoping: that is a defined piece of work with its own testing, not something a general build can be assumed to cover.'),
  ('How does the site get updated after launch?',
   'That is settled during scoping, because it changes what gets built. Some sites are handed over with an editor so your team can change text and images; others are simpler to keep as a fixed build with changes handled by us. Either way, fixes, dependency and security updates and small improvements fall under a maintenance arrangement, and larger changes are quoted on their own.'),
]
buyer_questions_section = buyer_questions(
    BUYER_QUESTIONS, heading="Questions we are asked about website projects")
from service_data import BY_SLUG as SERVICE_FACTS

SCHEMA = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Website Development",
  "name": "Website Development",
  "description": "Professional website development for businesses, companies and brands — corporate, business, landing page and portfolio websites, built responsive, SEO-ready and fast.",
  "provider": {"@type": "Organization", "name": "DeepAbi Innovations", "url": "https://www.deepabi.com"},
  "areaServed": [
    { "@type": "Place", "name": "Mogappair, Chennai" },
    { "@type": "City", "name": "Chennai" },
    { "@type": "AdministrativeArea", "name": "Tamil Nadu" },
    { "@type": "Country", "name": "India" }
  ]
}
</script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.deepabi.com/"},
    {"@type": "ListItem", "position": 2, "name": "Services", "item": "https://www.deepabi.com/services.html"},
    {"@type": "ListItem", "position": 3, "name": "Website Development", "item": "https://www.deepabi.com/service-website-development.html"}
  ]
}
</script>'''


def service_block(anchor, eyebrow, title, desc, items, image_name, image_alt, icon, reverse=False,
                  cta_label="Get Started", folder="assets/images/services", visual_html=None):
    """Carried over from the Services page, with two additions: `cta_label`
    and `visual_html`.

    `visual_html` replaces the photograph with arbitrary markup. It exists
    because not every block has a usable photograph: the Landing Pages block
    had to drop its stock image (it carried real third-party trademarks) and
    no other asset in the project depicts a landing page without a brand, an
    invented metric or the wrong medium. Passing a CSS-drawn placeholder keeps
    the block's layout intact until real artwork exists."""
    order_class = " reverse" if reverse else ""
    items_html = "\n".join(
        f'            <div class="service-list-item"><i class="fa-solid fa-check" aria-hidden="true"></i>{i}</div>'
        for i in items)
    visual = visual_html if visual_html else picture(image_name, image_alt, 560, 373, folder)
    return f'''
      <div class="service-block{order_class}" id="{anchor}" data-reveal>
        <div class="service-visual-wrap">
          <div class="service-visual">
            {visual}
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
          <a href="contact.html" class="service-learn-more">{cta_label} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
        </div>
      </div>'''


# ---------------------------------------------------------------------------
# Website Development block: the offer follows the service configuration.
#
# The intro and the first feature bullet used to offer "custom web
# applications" - a service that is not public while only Website Development
# is. Both are now conditional. Nothing is deleted: the full-offer wording is
# kept verbatim below and returns automatically as soon as Web Applications is
# public again, because the flag is derived from SERVICE_REGISTRY rather than
# hand-set. The bullet list keeps six items either way, so the block's layout
# is unchanged.
WD_INTRO_ALL = ("We design and build fast, responsive websites and custom web applications "
                "tailored to your business \u2014 architected for growth from day one.")
WD_FEATURES_ALL = ["Custom Web Applications", "Component-Driven Front Ends",
                   "API &amp; CMS Integration", "Responsive, Cross-Device Development",
                   "Accessibility Built In", "Clean, Documented Codebase"]

WD_INTRO_WEBSITE_ONLY = ("We design and build fast, responsive websites tailored to your "
                         "business \u2014 architected for growth from day one.")
WD_FEATURES_WEBSITE_ONLY = ["Component-Driven Front Ends", "API &amp; CMS Integration",
                            "Responsive, Cross-Device Development", "Accessibility Built In",
                            "Clean, Documented Codebase", "Built to Grow Without a Rebuild"]

WD_INTRO = WD_INTRO_WEBSITE_ONLY if WEBSITE_ONLY_MODE else WD_INTRO_ALL
WD_FEATURES = WD_FEATURES_WEBSITE_ONLY if WEBSITE_ONLY_MODE else WD_FEATURES_ALL

# ---------------------------------------------------------------------------
# Moved here from the home page. A showcase of one site rendered across
# desktop, tablet and mobile is website-specific evidence; on a home page now
# led by AI, custom software and integrations it was the wrong headline claim
# in a prominent slot. The markup, images and copy are unchanged.
# ---------------------------------------------------------------------------

DEVICE_SHOWCASE = f'''      <!-- Looping device showcase.
           All three assets are 3:2 (1200x800 and 1200x801, within 0.08%), so
           the frame uses that ratio and object-fit:contain - nothing is
           cropped or stretched.

           The loop is pure CSS: each panel fades and scales in, holds, then
           hands over to the next on a 12s cycle. No JavaScript, so it works on
           this page without pulling in the home page's bundle, and it stops
           entirely under prefers-reduced-motion, where all three are shown
           side by side instead. -->
      <div class="device-loop" data-reveal="scale" role="group"
           aria-label="The same site shown on desktop, tablet and mobile">
        <div class="device-loop-item" data-role="desktop">
          <div class="device-loop-frame">
            {picture("deepabi-desktop", "DeepAbi website shown on a desktop display", 1200, 800, "assets/images/home")}
          </div>
          <span class="device-loop-label"><i class="fa-solid fa-desktop" aria-hidden="true"></i> Desktop</span>
        </div>
        <div class="device-loop-item" data-role="tablet">
          <div class="device-loop-frame">
            {picture("deepabi-tablet", "DeepAbi website shown on a tablet display", 1200, 801, "assets/images/home")}
          </div>
          <span class="device-loop-label"><i class="fa-solid fa-tablet-screen-button" aria-hidden="true"></i> Tablet</span>
        </div>
        <div class="device-loop-item" data-role="mobile">
          <div class="device-loop-frame">
            {picture("deepabi-mobile", "DeepAbi website shown on a mobile display", 1200, 801, "assets/images/home")}
          </div>
          <span class="device-loop-label"><i class="fa-solid fa-mobile-screen" aria-hidden="true"></i> Mobile</span>
        </div>
      </div>
'''

device_showcase = DEVICE_SHOWCASE

# Section B of the home page: the five service groups, in the order the
# company leads with them. Each entry's last field is the registry slug, so a
# group that is switched off in SERVICE_REGISTRY drops out of this grid
# automatically rather than linking to a page that is not public.

RESPONSIVE_FEATURES = [
    ("fa-solid fa-mobile-screen-button", "Mobile-First Layouts", "Designed for the smallest screen first, then scaled up with intention."),
    ("fa-solid fa-text-height", "Fluid Typography", "Type scales smoothly across breakpoints instead of jumping at fixed sizes."),
    ("fa-solid fa-hand-pointer", "Touch-Friendly UI", "Tap targets, spacing, and gestures built for real fingers, not just a mouse."),
    ("fa-solid fa-display", "Cross-Device QA", "Every build is checked on real desktop, tablet, and mobile viewports before launch."),
]


def responsive_feature(icon, title, desc):
    return f'''<div class="rf-item">
        <div class="rf-icon"><i class="{icon}" aria-hidden="true"></i></div>
        <div class="rf-text"><h3>{title}</h3><p>{desc}</p></div>
      </div>'''


rf_html = "\n        ".join(responsive_feature(*f) for f in RESPONSIVE_FEATURES)

_facts = SERVICE_FACTS.get("website-development", {})
# The approved design for these two sections: four numbered audience rows
# beside one illustration, then three problem/outcome cards. They replace the
# single merged audience_needs() list that stood here before - that function
# and its data are gone, so there is no second copy of this content anywhere
# on the page.
#
# icon_frame=True: this page's audience icons are flat line art with no badge
# of their own, unlike the Custom Business Software set, so the renderer draws
# the circular tile behind them.
_icons = _facts.get("icon_folder")
_audience = audience_showcase(
    _facts.get("audience"), _facts.get("audience_figure"), _icons,
    icon_frame=True,
)
_problems = problem_outcome_cards(_facts.get("problem_outcomes"), _icons)
# The "Discuss Your Website" link lived inside the old merged section. It is a
# real conversion path on this page, so it is kept, now closing the pair.
_problems += '''  <div class="section" style="padding-top:0;">
    <div class="container">
      <div class="an-cta">
        <a href="contact.html" class="btn btn-accent">Discuss Your Website <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>
    </div>
  </div>
'''

# Compact hero highlights, replacing the full-width pill row that used to sit
# in its own near-empty band below the hero. Six groups cover all nine
# on-page sections, including the e-commerce section the old row omitted
# entirely. Every one points at a real anchor on this page.
# HERO_IMAGE_NOTE - why the hero uses services/website_development
# ---------------------------------------------------------------
# Three earlier candidates were rejected after inspecting the artwork at
# full resolution:
#   * corporate_website_design - a boardroom analytics wall. Reads as
#     business intelligence, not website work.
#   * local_services_website - a laptop whose screen carries the legible
#     invented company name "Growvance". A visitor could take that for a
#     DeepAbi client or a delivered project.
#   * landing_page - its screen carries a "trusted by" strip of REAL
#     trademarks (Google, Microsoft, airbnb, HubSpot, Slack). Worse than an
#     invented name, because it implies partnerships that do not exist.
#     That asset is STILL USED by the Landing Pages block further down this
#     page, so those logos remain on the page - flagged for replacement.
#
# business_websites is a full website screenshot whose every brand element
# is self-evidently a placeholder: "Company Solutions", hello@company.com,
# +1 (805) 1234-5678. No real trademark appears anywhere in it. It is also
# used by the Business Websites block below; showing it twice is deliberate
# and preferred over any of the misleading options above.

# (icon, full label, short label for phones, anchor). Six groups cover all
# nine on-page sections, including the e-commerce section the old pill row
# omitted entirely. Every one points at a real anchor on this page.
#
# Two labels per entry so the row can go to two columns on a phone without
# wrapping: at 390px a column is ~175px, and "Maintenance & Support" needs
# ~195px, so the full labels would break onto two lines. Only one of the two
# is ever rendered (the other is display:none, so it is out of the
# accessibility tree as well), and each link keeps an aria-label carrying the
# full wording - so the short text is always a subset of the accessible name,
# which is what WCAG "Label in Name" requires for voice control.
HIGHLIGHTS = [
    ("fa-solid fa-building", "Business &amp; Corporate", "Business", "#business-websites"),
    ("fa-solid fa-cart-shopping", "E-commerce Stores", "E-commerce", "#ecommerce"),
    ("fa-solid fa-rocket", "Landing Pages", "Landing Pages", "#landing-pages"),
    ("fa-solid fa-images", "Portfolio Sites", "Portfolio", "#portfolio-websites"),
    ("fa-solid fa-magnifying-glass-chart", "SEO &amp; Performance", "SEO", "#seo"),
    ("fa-solid fa-screwdriver-wrench", "Maintenance &amp; Support", "Maintenance", "#website-maintenance"),
]
_highlights = "\n          ".join(
    f'<li><a href="{href}" aria-label="{full}">'
    f'<i class="{icon}" aria-hidden="true"></i>'
    f'<span class="hl-full">{full}</span>'
    f'<span class="hl-short">{short}</span></a></li>'
    for icon, full, short, href in HIGHLIGHTS)
_ongoing = ongoing_support(
    "A website is not finished at launch: content changes, browsers move, and "
    "the security patches underneath it keep arriving.")

body = f'''
  <!-- Redesigned service-page hero. Uses an existing project image for now. -->
  <div class="page-header page-header-gradient services-hero">
    <div class="hero-bg" aria-hidden="true">
      <div class="mesh-blob blob-1"></div>
      <div class="mesh-blob blob-2"></div>
    </div>
    <div class="container services-hero-grid">
      <div>
        <nav class="wd-breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <i class="fa-solid fa-chevron-right" aria-hidden="true"></i>
          <a href="services.html">Services</a>
          <i class="fa-solid fa-chevron-right" aria-hidden="true"></i>
          <span aria-current="page">Website Development</span>
        </nav>
        <span class="eyebrow gold">Website Development</span>
        <h1>Websites Built to Be Found, Used and Trusted</h1>
        <!-- The lede was one long paragraph that ran to nine lines on a phone
             and buried the service areas at the end of it. Split in two: the
             offer reads as a short scannable sentence, and the locations keep
             their exact wording on a quieter line below, so the local SEO
             signal survives without dominating the hero. -->
        <p>A business website has to load quickly, be straightforward to use, and make the next step obvious. We build responsive sites and online stores on clean, standards-based foundations &mdash; semantic structure, accessible markup, efficient images and sensible metadata &mdash; so the site is technically sound from the first visit.</p>
        <p class="wd-hero-local"><i class="fa-solid fa-location-dot" aria-hidden="true"></i>Based in Mogappair, Chennai &mdash; building websites for businesses there, elsewhere in India and overseas.</p>
        <ul class="wd-highlights">
          {_highlights}
        </ul>
        <div class="services-hero-actions">
          <a href="contact.html" class="btn btn-accent btn-lg">Start a Website Project <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
          <a href="#website-development" class="btn btn-secondary btn-lg services-hero-btn-outline">Explore Website Services</a>
        </div>
      </div>
      <!-- Hero artwork: see HERO_IMAGE_NOTE in this builder. -->
      <div class="services-hero-visual">
        <div class="hero-visual-glow" aria-hidden="true"></div>
        <!-- loading="eager": fully inside the first viewport at every width tested
             (360-1440px, top 196-247px) and the largest contentful paint from 768px up.
             Not fetchpriority="high". -->
        {picture("website_development", "Illustration of a website being built: a laptop and a monitor showing page layouts and code, with miniature figures working on them", 480, 320, "assets/images/services", loading="eager")}
      </div>
    </div>
  </div>

{_audience}{_problems}  <div class="section">
    <div class="container">

      {service_block(
        "website-development", "01 · Build", "Website Development",
        WD_INTRO, WD_FEATURES,
        "wd_responsive_web_design",
        "Illustration of one site rendered across a laptop, tablet and phone beside its HTML markup and layout wireframes, headed &ldquo;Why Responsive Web Design Is Essential in Modern Web Development&rdquo;",
        "fa-solid fa-code"
      )}

      {service_block(
        "ecommerce", "02 · Sell", "E-commerce &amp; Online Stores",
        "A catalogue customers can browse, a cart they can trust and a checkout that does not lose them on the last step \u2014 with the stock, orders and payments behind it joined up rather than tracked by hand. Which of the capabilities below your store needs is agreed during scoping.",
        ["Product Catalogue &amp; Categories", "Cart &amp; Checkout Flow", "Payment Gateway Integration",
         "Stock and Order Management", "Shipping, Tax &amp; Invoice Setup", "Mobile-First Buying Journey"],
        "wd_ecommerce_online_stores",
        "Illustration headed &ldquo;E-commerce &amp; Online Stores&rdquo;: a laptop showing a product catalogue and search bar, with a shopping trolley, parcels and gift bags in front of it",
        "fa-solid fa-cart-shopping", reverse=True
      )}

      {service_block(
        "landing-pages", "03 · Convert", "Landing Pages",
        "Single-purpose pages engineered around one campaign goal — built to load fast and convert visitors without distraction.",
        ["Conversion-Focused Layouts", "A/B Test-Ready Structure", "Fast Mobile Load Times", "Lead Capture Integration", "Analytics Event Tracking", "Copy Written for the Funnel"],
        "wd_landing_pages",
        "Illustration headed &ldquo;Landing Pages &mdash; One page. One clear goal.&rdquo;, showing a single-purpose page with one call-to-action button on a laptop and a phone",
        "fa-solid fa-rocket", reverse=True
      )}

      {service_block(
        "corporate-websites", "04 · Represent", "Corporate Websites",
        "Structured, trust-building sites for organizations with multiple departments, offices, or product lines.",
        ["Multi-Department IA", "Investor &amp; Press Sections", "Careers &amp; Culture Pages", "Multi-Region Content Support", "Brand System Implementation", "Governance-Ready CMS Roles"],
        "wd_corporate_websites",
        "Illustration headed &ldquo;Corporate Websites &mdash; One clear home for every part of your business&rdquo;, showing a desktop monitor with an office-building banner and a grid of department sections",
        "fa-solid fa-building"
      )}

      {service_block(
        "business-websites", "05 · Establish", "Business Websites",
        "A clean, conversion-aware digital presence for service-based and local businesses that need to look credible fast.",
        ["Service &amp; Pricing Pages", "Local SEO Foundations", "Booking / Contact Integration", "Testimonials &amp; Case Studies", "Mobile-First Layouts", "Fast, Low-Maintenance CMS"],
        "wd_business_websites",
        "Illustration headed &ldquo;Business Websites &mdash; A clear online home for your business&rdquo;, showing a shopfront website on a laptop with the same page on a phone beside it",
        "fa-solid fa-store", reverse=True
      )}

      {service_block(
        "portfolio-websites", "06 · Showcase", "Portfolio Websites",
        "Image-forward, fast-loading portfolio sites for studios, agencies, and individual professionals.",
        ["Project Case Study Templates", "Optimized Image Galleries", "Filterable Work Grids", "Personal Brand Styling", "Contact &amp; Inquiry Forms", "Simple Content Updates"],
        # Owner-supplied packaged asset. It depicts a PRINTED A4 portfolio
        # brochure and reads "16 Pages Design" and "A4 Paper Size" - the same
        # artwork already in the project, only recropped to 3:2. It is the
        # wrong medium for a block about portfolio WEBSITES; the alt text says
        # plainly what is shown rather than implying a website.
        "wd_portfolio_websites",
        "Printed A4 portfolio brochure lying on a desk, labelled &ldquo;Project Portfolio&rdquo;, &ldquo;16 Pages Design&rdquo; and &ldquo;A4 Paper Size&rdquo;, used here as a stand-in illustration",
        "fa-solid fa-images"
      )}

      {service_block(
        "website-maintenance", "07 · Support", "Website Maintenance",
        "Launch day is the beginning, not the finish line. We keep your site updated, secure, and running smoothly with proactive, ongoing care.",
        ["Website Updates", "Bug Fixes", "Security Monitoring", "Performance Optimization", "Scheduled Backups", "Content Updates"],
        "website_maintenance", "Website maintenance and monitoring dashboard example", "fa-solid fa-screwdriver-wrench", reverse=True
      )}

      {service_block(
        "seo", "08 · Grow", "SEO",
        "We help your site get found. Technical foundations, on-page optimization, and proper analytics setup so growth is measurable.",
        ["Technical SEO", "On-Page SEO", "Speed Optimization", "Search Console Setup", "Analytics Implementation", "Keyword &amp; Content Strategy"],
        "wd_seo_optimization",
        "Illustration headed &ldquo;SEO Optimization&rdquo;: a laptop surrounded by a target, a magnifying glass, a bar chart, a cloud and a checklist, linked together",
        "fa-solid fa-magnifying-glass-chart"
      )}

      {service_block(
        "performance-optimization", "09 \u00b7 Optimize", "Performance Optimization",
        "Speed is a feature. We tune every layer of your site so pages load fast and score well on the metrics that matter.",
        ["Core Web Vitals", "Image Optimization", "Caching Strategy", "Code-Level Optimization", "CDN &amp; Edge Configuration", "Ongoing Performance Monitoring"],
        # Was "performance_optimization", which has "90% OPTIMIZED" and a gauge
        # needle rendered into the artwork. Next to DeepAbi's own service copy
        # that reads as a measured result, and no such figure has been
        # established. No number-free variant of that asset exists in the
        # project, so this uses an existing image that carries no metric at
        # all; see the note in the delivery report for the artwork to commission.
        "wd_performance_optimization",
        "Illustration headed &ldquo;Performance Optimization&rdquo;: a speed dial on a laptop ringed by four stages labelled Optimize Code, Measure &amp; Monitor, Upgrade Infrastructure and Efficient Algorithms",
        "fa-solid fa-gauge-high",
        reverse=True, cta_label="Discuss Site Speed"
      )}

    </div>
  </div>

  <!-- Migrated from the retired service-detail.html. Same copy and markup,
       with the small eyebrow labels dropped and the legacy FAQ left behind. -->
  <div class="section section-alt">
    <div class="container">
      <div class="section-head center" data-reveal>
        <h2>What you get with a DeepAbi build</h2>
      </div>
      <div class="grid-4" data-reveal>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-gauge-high"></i></div><h3>Built for Speed</h3><p>Performance budgets are set before a single line of code is written.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-mobile-screen"></i></div><h3>Responsive by Default</h3><p>Every page is designed and tested across desktop, tablet, and mobile.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-magnifying-glass-chart"></i></div><h3>SEO-Ready Structure</h3><p>Semantic HTML, a proper heading hierarchy, clean metadata and a sitemap from day one &mdash; the groundwork a search engine needs to read the site.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-universal-access"></i></div><h3>Accessible by Design</h3><p>Keyboard navigation, colour contrast and screen-reader support are built in as standard practice rather than added afterwards.</p></div>
      </div>
    </div>
  </div>

  <div class="section">
    <div class="container">
      <div class="section-head center" data-reveal>
        <h2>How a website development project runs</h2>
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
  </div>

  <div class="section section-alt">
    <div class="container">
      <div class="section-head center" data-reveal>
        <h2>Often paired with Website Development</h2>
      </div>
      <div class="grid-3" data-reveal>
        <a href="#website-maintenance" class="card"><div class="card-icon"><i class="fa-solid fa-screwdriver-wrench"></i></div><h3>Website Maintenance</h3><p>Keep your new site updated, secure, and monitored after launch.</p></a>
        <a href="#seo" class="card"><div class="card-icon"><i class="fa-solid fa-magnifying-glass-chart"></i></div><h3>SEO</h3><p>Make sure your new site can actually be found in search.</p></a>
        <a href="#performance-optimization" class="card"><div class="card-icon"><i class="fa-solid fa-gauge-high"></i></div><h3>Performance Optimization</h3><p>Tune Core Web Vitals for a faster, smoother experience.</p></a>
      </div>
    </div>
  </div>

  <!-- ============ RESPONSIVE DESIGN SHOWCASE ("Built & Tested Across All Devices") ============ -->
  <section class="section section-alt">
    <div class="container">
      <div class="section-head center" data-reveal>
        <!-- <span class="eyebrow gold">Built &amp; Tested Across All Devices</span> -->
        <h2>Built &amp; Tested Across All Devices</h2>
        <p style="margin:0 auto;">Our websites are carefully designed, tested and optimized across desktop, laptop, tablet and mobile devices to deliver a seamless user experience on every screen.</p>
      </div>

{device_showcase}
      <div class="responsive-content" data-reveal>
        <h3 class="responsive-heading">Responsive Website Design</h3>
        <p class="responsive-lede">Whether a visitor lands on a 27-inch monitor or a five-inch phone, the experience is built once and tested everywhere — not bolted on after the fact.</p>
        <div class="rf-grid">
        {rf_html}
        </div>
      </div>
    </div>
  </section>

{_ongoing}{buyer_questions_section}  <div class="section">
    <div class="container">
      <div class="cta-section" data-reveal>
        <h2>Ready to start your website project?</h2>
        <p>Tell us what your business needs and we'll come back with a realistic scope and starting point &mdash; no obligation.</p>
        <a href="contact.html" class="btn btn-accent">Start a Website Project <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>
    </div>
  </div>
'''

page(
    filename="service-website-development.html",
    active="services",
    title="Business Website &amp; E-commerce Development | DeepAbi",
    description="Business, corporate and portfolio websites plus e-commerce stores — built responsive and fast, with the structure search engines and customers both need.",
    extra_keywords="website development company in Chennai, ecommerce website development Chennai, "
                   "online store development Chennai, website developers Chennai, "
                   "corporate website development Chennai, business website development Chennai",
    body=body,
    extra_css='<link rel="stylesheet" href="css/pages/services.css">',
    schema=SCHEMA,
    body_class="hero-dark wd-page",
)
