import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_site import page, picture, WEBSITE_ONLY_MODE, MISSION, VISION_HEADLINE, TAGLINE_THIRD, ABOUT_MISSION_PARAGRAPH, ABOUT_VISION_PARAGRAPH

SCHEMA = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.deepabi.com/"},
    {"@type": "ListItem", "position": 2, "name": "About", "item": "https://www.deepabi.com/about.html"}
  ]
}
</script>'''

# Who we are stays the same; what we say we currently build follows the
# service registry. The journey timeline below is deliberately untouched -
# it describes direction, not an offer, and is marked "Next"/"Future Vision".
if WEBSITE_ONLY_MODE:
    studio_intro = ("DeepAbi is a digital product and engineering studio. We build websites for "
                    "businesses that need a technology partner they can actually reach "
                    "&mdash; not a ticketing queue.")
else:
    studio_intro = ("DeepAbi is an AI, custom software and IT solutions company. We build "
                    "business software, automate repetitive work, connect the tools a company "
                    "already runs, and maintain the websites and applications it depends on "
                    "\u2014 for businesses that want a technology partner they can actually "
                    "reach, not a ticketing queue.")

# The "Who We Are" illustration is temporarily hidden.
#
# The artwork itself has statistics rendered into the image - "50+ Experts",
# "100+ Projects Delivered", "30+ Happy Clients", "5+ Years of Excellence" -
# none of which has been verified. Because they are pixels rather than text, no
# content audit catches them, so the image is withheld until it can be replaced
# with artwork that makes no unverified claim.
#
# Nothing is destroyed: the asset stays on disk at assets/images/about/<fmt>/
# team-collaboration.<fmt>, and its full picture() configuration - name, alt
# text, dimensions, folder - is preserved below. Set the flag to True to bring
# it back exactly as it was. No replacement artwork has been generated and no
# substitute numbers have been invented.
# ---------------------------------------------------------------------------
# Unconfirmed claims, held back until the facts are confirmed.
#
# Each original line is preserved verbatim below so it can be restored by
# flipping one flag - nothing has to be rewritten from memory. None of the
# replacements invent anything: they restate wording already approved elsewhere
# on the site, or simply drop the unconfirmed clause.

# "small and senior" describes staffing that has not been confirmed. Held back
# in both places it appeared.
SHOW_TEAM_COMPOSITION_CLAIM = False
TEAM_CLAIM_PARAGRAPH = ('        <p>We keep our team small and senior on purpose. Every project is led by '
                        'people who write the code and make the design decisions, which means fewer '
                        'handoffs, faster iteration, and a lot less lost in translation.</p>')
PARTNER_LEDE_WITH_CLAIM = ("We keep teams small and senior, communicate directly, and stay invested "
                           "in your project long after launch.")
# Same sentence with the staffing clause removed. What remains is exactly what
# the three cards underneath it already say.
PARTNER_LEDE_NEUTRAL = ("We communicate directly and stay invested in your project long after launch.")

team_claim_paragraph = TEAM_CLAIM_PARAGRAPH if SHOW_TEAM_COMPOSITION_CLAIM else ""
partner_lede = PARTNER_LEDE_WITH_CLAIM if SHOW_TEAM_COMPOSITION_CLAIM else PARTNER_LEDE_NEUTRAL

# The Current Stage entry claimed delivery of web applications - not a public
# service while only Website Development is - and asserted an existing client
# base ("for early clients"), which has not been confirmed. The replacement
# names only the services this site actually offers, in the Services page's own
# approved wording, and makes no claim about clients.
SHOW_UNCONFIRMED_CURRENT_STAGE_CLAIM = False
CURRENT_STAGE_WITH_CLAIM = ("Building our foundation — delivering websites, web applications, "
                            "maintenance, and SEO for early clients with hands-on attention to "
                            "every project.")
CURRENT_STAGE_NEUTRAL = ("Building our foundation — focused on website development, with the "
                         "maintenance and performance work that keeps sites working well "
                         "after launch.")
current_stage_text = (CURRENT_STAGE_WITH_CLAIM if SHOW_UNCONFIRMED_CURRENT_STAGE_CLAIM
                      else CURRENT_STAGE_NEUTRAL)

# NOTE: the "Who We Are" text/image block this flag controlled was replaced by
# the Project Journey section further down. The flag, the picture() call and the
# layout variables below are retained unchanged so the original block can be
# reinstated verbatim if wanted, but nothing currently renders them.
SHOW_WHO_WE_ARE_IMAGE = False

WHO_WE_ARE_IMAGE = picture(
    "team-collaboration",
    "Abstract illustration representing a collaborative technology team workspace",
    640, 434, "assets/images/about")

if SHOW_WHO_WE_ARE_IMAGE:
    who_we_are_visual = '      <div class="img-frame">\n        ' + WHO_WE_ARE_IMAGE + '\n      </div>\n'
    about_intro_class = "container about-intro"
else:
    # With the image column gone the section would be a single grid cell
    # spanning the full container, which makes the paragraphs too wide to read.
    # The modifier narrows and centres the remaining text column instead of
    # leaving an empty half.
    who_we_are_visual = ""
    about_intro_class = "container about-intro about-intro-text-only"

# ---------------------------------------------------------------------------
# Project journey - the five stages a DeepAbi project moves through.
#
# Each tuple is (slug, title, description, alt text, intrinsic width, intrinsic
# height). The artwork lives at assets/images/about/<fmt>/deepabi-journey-
# <slug>.<fmt> in AVIF, WebP and PNG; picture() emits the sources that exist and
# falls back to PNG. Dimensions are the real intrinsic sizes - "discover" is
# square while the other four are 3:2 - so the browser reserves the right box
# and nothing is stretched. The stage numbers, headings, descriptions and the
# connecting path are HTML/CSS/SVG, not baked into the images.
JOURNEY = [
    ("discover", "Discover",
     "Understand the business, its users, and the way work is done today.",
     "Notebook, checklist and magnifying glass representing a discovery phase",
     800, 800),
    ("design", "Design",
     "Plan the experience and the system around those needs.",
     "Browser layout being drawn with a pencil and colour swatches",
     800, 533),
    ("build", "Build",
     "Develop the solution and connect it to the tools around it.",
     "Laptop showing code beside linked component blocks",
     800, 533),
    ("launch", "Launch",
     "Test it, refine what needs refining, and release it.",
     "Dashboard with a completed check mark and a rocket lifting off",
     800, 533),
    ("improve", "Improve",
     "Maintain and support it, and keep evolving it as the business changes.",
     "Laptop showing a rising chart inside a continuous cycle arrow",
     800, 533),
]

_stage_rows = []
for _n, (_slug, _title, _desc, _alt, _w, _h) in enumerate(JOURNEY, 1):
    _img = picture(f"deepabi-journey-{_slug}", _alt, _w, _h,
                   "assets/images/about", css_class="pj-art")
    _stage_rows.append(
        f'          <li class="pj-stage pj-stage-{_n}">\n'
        f'            <div class="pj-media">{_img}</div>\n'
        f'            <span class="pj-node" aria-hidden="true">{_n:02d}</span>\n'
        f'            <div class="pj-copy">\n'
        # The badge carries the number visually; repeating "Step N" as text
        # beside it reads as clutter. It stays in the heading for screen
        # readers, where the badge (aria-hidden) says nothing.
        f'              <h3 class="pj-title">'
        f'<span class="sr-only">Step {_n}: </span>{_title}</h3>\n'
        f'              <p class="pj-desc">{_desc}</p>\n'
        f'            </div>\n'
        f'          </li>\n')
journey_stages = "".join(_stage_rows)

body = f'''
  <div class="page-header ph-split ab-hero" id="about-hero">
    <!-- The decorative mesh-blob backdrop was removed here. .hero-bg /
         .mesh-blob are defined only in css/pages/home.css and
         css/pages/services.css, neither of which this page loads, so the
         markup rendered three empty, style-less divs and nothing else.
         To bring the effect back, move those rules into css/common.css
         rather than re-adding the markup here. -->
    <div class="container ph-split-grid">
      <div class="ph-copy">
        <span class="eyebrow cyan">About DeepAbi</span>
        <p class="ab-label">Who we are</p>
        <h1>Engineers and designers, working as <span class="ph-grad">one team</span></h1>
        <p>We build AI, custom software and connected business tools &mdash; and stay close after launch.</p>
        <p class="ab-location"><i class="fa-solid fa-location-dot" aria-hidden="true"></i> Based in Chennai. Working with businesses across the city.</p>
        <div class="ph-actions">
          <a href="contact.html" class="btn btn-accent">Discuss Your Project <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
          <a href="services.html" class="btn btn-secondary">Explore Services</a>
        </div>
      </div>
      <div class="ph-art">
        {picture("deepabi-about-illustration",
                 "Three linked interface panels representing design, data and connected systems",
                 742, 481, "assets/images/about", css_class="ph-art-img", eager=True)}
      </div>
      <ul class="ab-pillars">
        <li><i class="fa-solid fa-code ab-pillar-icon" aria-hidden="true"></i>
          <div><h2 class="ab-pillar-title">Build</h2><p>Create the right software for your business.</p></div></li>
        <li><i class="fa-solid fa-layer-group ab-pillar-icon" aria-hidden="true"></i>
          <div><h2 class="ab-pillar-title">Connect</h2><p>Bring your tools and processes together.</p></div></li>
        <li><i class="fa-solid fa-headset ab-pillar-icon" aria-hidden="true"></i>
          <div><h2 class="ab-pillar-title">Support</h2><p>Stay with you after launch to keep things running smoothly.</p></div></li>
      </ul>
    </div>
  </div>

  <!-- HOW WE WORK / PROJECT JOURNEY -->
  <div class="section pj-section">
    <div class="container">
      <div class="section-head center pj-head" data-reveal>
        <!-- <span class="eyebrow">How we work</span> -->
        <h2>The project journey</h2>
        <p>{studio_intro}</p>
{team_claim_paragraph}
      </div>

      <div class="pj-track" data-reveal>
        <svg class="pj-path" viewBox="0 0 1000 68" preserveAspectRatio="none"
             aria-hidden="true" focusable="false">
          <defs>
            <linearGradient id="pjGrad" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0%" stop-color="#00D9C8"/>
              <stop offset="52%" stop-color="#8B5CF6"/>
              <stop offset="100%" stop-color="#00D9C8"/>
            </linearGradient>
          </defs>
          <path d="M100,62 C 150,62 250,6 300,6 C 350,6 450,62 500,62 C 550,62 650,6 700,6 C 750,6 850,62 900,62"
                fill="none" stroke="url(#pjGrad)" stroke-width="2.5"
                stroke-linecap="round" stroke-dasharray="1 9"
                vector-effect="non-scaling-stroke"/>
          <circle cx="200" cy="30" r="3.5" fill="#FFB000" vector-effect="non-scaling-stroke"/>
          <circle cx="400" cy="38" r="3.5" fill="#FFB000" vector-effect="non-scaling-stroke"/>
          <circle cx="600" cy="30" r="3.5" fill="#FFB000" vector-effect="non-scaling-stroke"/>
          <circle cx="800" cy="38" r="3.5" fill="#FFB000" vector-effect="non-scaling-stroke"/>
        </svg>

        <ol class="pj-stages">
{journey_stages}        </ol>
      </div>
    </div>
  </div>

  <div class="section section-alt">
    <div class="container" data-reveal>
      <div class="section-head center">
        <!-- <span class="eyebrow">What Drives Us</span> -->
        <h2>Mission &amp; Vision</h2>
      </div>
      <div class="mv-grid">
        <div class="mv-card">
          <div class="mv-image">
            {picture("deepabi_mission", "Illustration of paperwork on a desk giving way to a digital workflow &mdash; document, schedule and approval steps &mdash; on a laptop and tablet", 380, 253, "assets/images/about")}
          </div>
          <h3 class="mv-heading">Mission</h3>
          <p class="mv-catchline">{MISSION}</p>
          <p class="mv-paragraph">{ABOUT_MISSION_PARAGRAPH}</p>
        </div>
        <div class="mv-card">
          <div class="mv-image">
            {picture("deepabi_vision", "Illustration of a lit pathway of small businesses &mdash; a shop, a warehouse and a cafe &mdash; leading towards a sunrise, with a team at work alongside", 380, 253, "assets/images/about")}
          </div>
          <h3 class="mv-heading">Vision</h3>
          <p class="mv-catchline">{VISION_HEADLINE}</p>
          <p class="mv-paragraph">{ABOUT_VISION_PARAGRAPH}</p>
        </div>
      </div>
    </div>
  </div>

  <!-- CORE VALUES -->
  <div class="section">
    <div class="container">
      <div class="section-head center" data-reveal>
        <!-- <span class="eyebrow">Core Values</span> -->
        <h2>What guides our work</h2>
      </div>
      <div class="grid-4" data-reveal>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-lightbulb" aria-hidden="true"></i></div><h3>Innovation</h3><p>We look for better ways to solve problems, not just familiar ones.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-eye" aria-hidden="true"></i></div><h3>Transparency</h3><p>Clear timelines, honest updates, and no surprises in scope or cost.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-code" aria-hidden="true"></i></div><h3>Engineering Excellence</h3><p>Every deliverable is held to a standard we'd put our own name on.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-graduation-cap" aria-hidden="true"></i></div><h3>Continuous Learning</h3><p>We refine our process and skills with every project we deliver.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-handshake" aria-hidden="true"></i></div><h3>Long-Term Relationships</h3><p>We aim to be the team you call for years, not just one project.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-shield-halved" aria-hidden="true"></i></div><h3>Security</h3><p>Security is treated as a foundation, not an afterthought.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-medal" aria-hidden="true"></i></div><h3>Quality</h3><p>We would rather ship later than ship something we're not proud of.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-heart" aria-hidden="true"></i></div><h3>Customer First</h3><p>Decisions are weighed against what actually serves the client.</p></div>
      </div>
    </div>
  </div>

  <!-- OUR PROCESS -->
  <div class="section section-alt">
    <div class="container">
      <div class="section-head center" data-reveal>
        <!-- <span class="eyebrow cyan">Our Process</span> -->
        <h2>How every DeepAbi project runs</h2>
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

  <!-- JOURNEY / TIMELINE -->
  <div class="section">
    <div class="container">
      <div class="section-head center" data-reveal>
        <!-- <span class="eyebrow">Our Journey</span> -->
        <h2>Where we are, and where we're headed</h2>
      </div>
      <div class="vtimeline" data-reveal>
        <div class="vtimeline-item">
          <div class="vtimeline-dot"></div>
          <span class="stage-pill now">Current Stage</span>
          <h3>Startup</h3>
          <p>{current_stage_text}</p>
        </div>
        <div class="vtimeline-item">
          <div class="vtimeline-dot"></div>
          <span class="stage-pill next">Now</span>
          <h3>AI &amp; Automation</h3>
          <p>AI and workflow automation are part of what we build today &mdash; document handling, routing and routine reporting, with a person reviewing the decisions that matter.</p>
        </div>
        <div class="vtimeline-item future">
          <div class="vtimeline-dot"></div>
          <span class="stage-pill future">Future Vision</span>
          <h3>Enterprise Software</h3>
          <p>Growing into a full enterprise software partner, supporting larger, more complex digital transformation projects.</p>
        </div>
      </div>
    </div>
  </div>

  <!-- WHY DEEPABI -->
  <div class="section section-alt">
    <div class="container">
      <div class="section-head center" data-reveal>
        <!-- <span class="eyebrow cyan">Why DeepAbi</span> -->
        <h2>A partner, not just a vendor</h2>
        <p style="margin:0 auto;">{partner_lede}</p>
      </div>
      <div class="grid-3" data-reveal>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-comments" aria-hidden="true"></i></div><h3>Direct Communication</h3><p>You work directly with the people building your project — no account-manager layers.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-file-invoice-dollar" aria-hidden="true"></i></div><h3>Clear Pricing</h3><p>Scope and pricing are agreed in writing before work begins, and changes are quoted separately rather than absorbed.</p></div>
        <div class="card"><div class="card-icon"><i class="fa-solid fa-arrows-rotate" aria-hidden="true"></i></div><h3>Built to Evolve</h3><p>We build systems that are easy to extend as your business changes.</p></div>
      </div>
    </div>
  </div>

  <div class="section">
    <div class="container">
      <div class="cta-section" data-reveal>
        <h2>Let's build your next chapter together</h2>
        <!-- The "within one business day" commitment was removed from the Contact page
             in Phase 3 because the response time has not been confirmed. This copy of it
             was missed at the time; removed here for the same reason. Restore it only
             once the actual response time is agreed. -->
        <p>Tell us about your project and the support you need.</p>
        <a href="contact.html" class="btn btn-accent">Start Your Project <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>
    </div>
  </div>
'''

page(
    filename="about.html",
    active="about",
    title="About DeepAbi Innovations | Software Development Company",
    description="The mission, values and project journey behind DeepAbi Innovations — a Chennai company building websites, e-commerce, business software, apps and AI automation.",
    extra_keywords="about DeepAbi Innovations, software company Chennai about us, "
                   "how we work software development Chennai, Chennai software development process",
    body=body,
    extra_css='<link rel="stylesheet" href="css/pages/about.css">',
    body_class="hero-dark",
    schema=SCHEMA,
)
