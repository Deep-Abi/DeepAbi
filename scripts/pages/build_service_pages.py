"""The seven dedicated service pages (everything except Website Development,
which has its own builder because it carries migrated legacy content).

Shared shell, service-specific content
--------------------------------------
Every page uses the same components as service-website-development.html —
the gradient hero, `.service-block` alternating rows, a `.card` grid of
deliverables, `.process-track`, a `.card` grid of related services — so the
seven read as one family without being seven copies. What differs per page is
all of the substance: solution types, deliverables, process steps, related
services, CTA wording, SEO and imagery.

The three supporting sections are deliberately NOT parallel across services.
Each carries its own heading, its own lead sentence, and as many cards as that
service actually needs — `deliverables_cols` and `related_cols` switch a grid
between three and four columns, so a five- or six-card section is laid out
properly rather than padded to four. The Website Development page keeps its
own wording ("What you get with a DeepAbi build" and friends); nothing here
restates it with the service name swapped in.

Related-service cards say WHY the two connect, in one sentence, and are only
listed where that reason is real.

No eyebrow labels above the deliverables / process / related headings, per
the current content direction, and no FAQ sections.

TEMPORARY IMAGERY
-----------------
Every image below is an existing project asset re-used as a stand-in. The
mapping lives in the `hero_img` / `blocks` entries of each SERVICE dict —
replacing one later means changing that (name, folder) pair and its alt text,
nothing else. No new files were generated or downloaded.

Truthfulness
------------
Copy describes what can be built and the business need it serves. No
completed products, client names, results, certifications, team size or
experience are claimed anywhere.
"""
import sys
import os
import re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_site import (page, picture, SITE_URL, is_service_public,
                        who_it_helps, problems_addressed, ongoing_support,
                        audience_showcase, before_after, concept_sections,
                        app_overview, audience_architecture, example_apps,
                        problem_solution_cards,
                        saas_audience, saas_transformation, saas_concepts,
                        im_audience, im_problems, im_products,
                        aa_audience, aa_problems, aa_products, aa_roles,
                        cis_sections, cm_sections, buyer_questions)
from service_data import BY_SLUG as SERVICE_FACTS

CSS = '<link rel="stylesheet" href="css/pages/services.css">'


# ---------------------------------------------------------------------------
# Shared building blocks
# ---------------------------------------------------------------------------
def breadcrumb(name):
    return f'''<nav class="wd-breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <i class="fa-solid fa-chevron-right" aria-hidden="true"></i>
          <a href="services.html">Services</a>
          <i class="fa-solid fa-chevron-right" aria-hidden="true"></i>
          <span aria-current="page">{name}</span>
        </nav>'''



# The dotted connector that runs behind the four process-stage badges. An
# inline SVG rather than an image: it inherits the palette, costs no request
# and scales with the track. preserveAspectRatio="none" stretches it to the
# track's width, which is why the dots are drawn as a round-capped dashed
# stroke (a tiny amount of horizontal distortion, invisible at these sizes)
# and why the section's CSS hides it below 1024px, where the stages stack.
# Decorative: the <ol> and the printed 01-04 carry the sequence.
CP_CONNECTOR = (
    '<svg class="cp-line" viewBox="0 0 1000 60" preserveAspectRatio="none"\n'
    '               aria-hidden="true" focusable="false">\n'
    '            <defs>\n'
    '              <linearGradient id="cpLine" x1="0" y1="0" x2="1" y2="0">\n'
    '                <stop offset="0" stop-color="#00D9C8"></stop>\n'
    '                <stop offset="1" stop-color="#8B5CF6"></stop>\n'
    '              </linearGradient>\n'
    '            </defs>\n'
    '            <path d="M125 30 C 200 12, 300 12, 375 30 C 450 48, 550 48, 625 30 '
    'C 700 12, 800 12, 875 30"\n'
    '                  fill="none" stroke="url(#cpLine)" stroke-width="5"\n'
    '                  stroke-linecap="round" stroke-dasharray="0 15"></path>\n'
    '            <circle cx="250" cy="16" r="5" fill="#FFB000"></circle>\n'
    '            <circle cx="500" cy="44" r="5" fill="#FFB000"></circle>\n'
    '            <circle cx="750" cy="16" r="5" fill="#FFB000"></circle>\n'
    '          </svg>')


# PURPOSE_BUILT_TOOL_VISUAL, the CSS-drawn operations screen, was removed
# with the "Systems built for one specific job" card that was its only
# user. Its .pbt-* styles went from css/pages/services.css at the same
# time.
def service_block(anchor, eyebrow, title, desc, items, image_name, image_alt, icon,
                  folder="assets/images/services", reverse=False, visual_html=None):
    """Same component the Website Development page uses.

    `visual_html` substitutes a CSS-drawn illustration for the <picture>, for a
    block that has no suitable photograph or artwork. Passing it means
    image_name/image_alt are ignored."""
    order_class = " reverse" if reverse else ""
    items_html = "\n".join(
        f'            <div class="service-list-item"><i class="fa-solid fa-check" aria-hidden="true"></i>{i}</div>'
        for i in items)
    return f'''
      <div class="service-block{order_class}" id="{anchor}" data-reveal>
        <div class="service-visual-wrap">
          <div class="service-visual">
            {visual_html or picture(image_name, image_alt, 560, 373, folder)}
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
          <a href="contact.html" class="service-learn-more">{'{cta}'} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
        </div>
      </div>'''


def cards(items, cols=4):
    body = "\n".join(
        f'        <div class="card"><div class="card-icon"><i class="{icon}"></i></div><h3>{t}</h3><p>{d}</p></div>'
        for icon, t, d in items)
    return f'      <div class="grid-{cols}" data-reveal>\n{body}\n      </div>'


def related(items, cols=3):
    body = "\n".join(
        f'        <a href="{href}" class="card"><div class="card-icon"><i class="{icon}"></i></div><h3>{t}</h3><p>{d}</p></a>'
        for icon, t, d, href in items)
    return f'      <div class="grid-{cols}" data-reveal>\n{body}\n      </div>'


def head(h2, lead=None):
    """Centred section heading, with an optional single lead sentence.

    No eyebrow label: the headings on these pages say what the section is,
    so a category label above them would only repeat it.
    """
    p = f'\n        <p>{lead}</p>' if lead else ''
    return f'''      <div class="section-head center" data-reveal>
        <h2>{h2}</h2>{p}
      </div>'''


def process(steps):
    body = "\n".join(
        f'        <div class="process-step"><div class="process-dot"><i class="{icon}" aria-hidden="true"></i>'
        f'<span class="process-num">{i:02d}</span></div><h3>{t}</h3><p>{d}</p></div>'
        for i, (icon, t, d) in enumerate(steps, start=1))
    return f'      <div class="process-track" data-reveal>\n{body}\n      </div>'


def schema(name, desc, slug):
    return f'''<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "{name}",
  "name": "{name}",
  "description": "{desc}",
  "provider": {{"@type": "Organization", "name": "DeepAbi Innovations", "url": "{SITE_URL}"}},
  "areaServed": [
    {{"@type": "Place", "name": "Mogappair, Chennai"}},
    {{"@type": "City", "name": "Chennai"}},
    {{"@type": "AdministrativeArea", "name": "Tamil Nadu"}},
    {{"@type": "Country", "name": "India"}}
  ]
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{"@type": "ListItem", "position": 1, "name": "Home", "item": "{SITE_URL}/"}},
    {{"@type": "ListItem", "position": 2, "name": "Services", "item": "{SITE_URL}/services.html"}},
    {{"@type": "ListItem", "position": 3, "name": "{name}", "item": "{SITE_URL}/service-{slug}.html"}}
  ]
}}
</script>'''


# ---------------------------------------------------------------------------
# Per-service content
# ---------------------------------------------------------------------------
SERVICES = [
{
 "slug": "complete-it-services",
 "name": "Complete IT Services",
 "plain": "Complete IT Services",
 "h1": "Ongoing IT Support Within an Agreed Scope",
 "lede": "A standing arrangement rather than a one-off project. We work alongside your internal team, or take agreed day-to-day responsibility for the systems your business runs on. What we own, what stays with you, and how work is raised are written down before the service starts.",
 "hero_img": ("complete_it_services", "assets/images/services",
 "Illustration of an end-to-end IT service: linked platforms for planning, design, build, testing and delivery, each with miniature figures at work", (480, 320)),
 "cta_primary": "Discuss a Partnership",
 "hero_cta_anchor": "who-this-is-for",
 "cis": {
   "who_h2": "Who this is for",
   "who_lede": "For businesses that need dependable, ongoing IT ownership \u2014 alongside an "
               "internal team or as their primary IT partner.",
   "audience": [
     ("growing_companies", "Growing companies",
      "Scaling teams and systems that need a reliable, long-term IT partner."),
     ("internal_it_teams", "Lean internal IT teams",
      "In-house IT teams that want extra capacity, broader expertise, and ongoing "
      "operational support."),
     ("multi_system_operations", "Multi-system operations",
      "Businesses running multiple applications, platforms, or locations that need "
      "unified IT management."),
     ("one_it_partner", "Businesses needing one IT partner",
      "Organizations that prefer a single, long-term partner to own and coordinate "
      "their ongoing IT needs."),
   ],
   "who_img": ("collaborative_it_team",
               "Photograph of a DeepAbi engineer talking through a shared IT operations "
               "board with a client team around a meeting table"),

   "pr_h2": "Problems this addresses",
   "pr_lede": "The recurring difficulties of running IT without one accountable owner, "
              "and what an ongoing partnership puts in their place.",
   "pairs": [
     ("unclear_ownership", "Unclear ownership", "accountable_team", "One accountable team"),
     ("recurring_issues", "Recurring issues", "ongoing_maintenance", "Ongoing maintenance"),
     ("scattered_vendors", "Scattered vendors", "coordinated_support", "Coordinated support"),
     ("unplanned_changes", "Unplanned changes", "shared_priorities", "Shared priorities"),
   ],
   "status_title": "Shared Operations Dashboard",
   "status_note": "A long-term, collaborative IT service.",
   "status_img": ("shared_operations_status",
                  "Shared operations dashboard showing progress against IT operations, "
                  "systems and apps, support and resolution, change and release, and the "
                  "joint IT roadmap"),

   "do_h2": "What we do for your business",
   "do_lede": "Three standing responsibilities, agreed with you and reviewed as your "
              "business changes.",
   "do": [
     ("Support your people",
      "Day-to-day help for the people who rely on your systems, with each request "
      "owned by someone and tracked to a result.",
      ["Requests logged and assigned", "Access, accounts and devices",
       "Issues resolved and recorded", "A clear route for questions"]),
     ("Run your systems",
      "Keeping the applications, platforms and services your business depends on "
      "healthy, updated and documented.",
      ["Monitoring and routine maintenance", "Updates and patching",
       "Backups and recovery checks", "Documentation kept current"]),
     ("Improve and coordinate",
      "Practical improvements and the coordination of vendors and changes, so the "
      "estate moves forward instead of only being kept alive.",
      ["Planned, scheduled changes", "Vendor and licence coordination",
       "Practical improvement work", "A roadmap agreed with you"]),
   ],

   "modes_h2": "Choose how we work together",
   "modes_lede": "Two ways to run the partnership. Both are ongoing services, and the "
                 "split of work is agreed with you in writing before anything starts.",
   "modes": [
     ("co", "Co-managed IT",
      "DeepAbi and your internal IT team share agreed work.",
      [("DeepAbi", ""), ("Your IT team", "")],
      "co_managed_it_team",
      "Illustration of a DeepAbi engineer and two members of a client's IT team "
      "working together at a shared dashboard",
      471, 210),
     ("full", "Fully managed IT",
      "DeepAbi owns agreed day-to-day IT operations while you set priorities.",
      [("DeepAbi", "runs IT operations"), ("You", "set priorities")],
      "fully_managed_it_team",
      "Illustration of a DeepAbi engineer running day-to-day IT operations at a "
      "dashboard while the client reviews priorities",
      448, 210),
   ],

   "runs_h2": "How the partnership runs",
   "runs_lede": "A continuous, collaborative service that keeps your IT running, "
                "improving and aligned with your business.",
   "runs_note": "Ongoing service, not a one-off project",
   "cycle_img": ("partnership_cycle",
                 "The partnership cycle: prioritize the right work, support requests and "
                 "keep things running, make practical improvements, then review progress "
                 "and agree next steps"),
   "tickets_img": ("shared_ticket_dashboard",
                   "Shared ticket dashboard listing current requests with their owner and "
                   "status"),

   "start_h2": "How we get started",
   "start_lede": "Four steps from first conversation to an ongoing service.",
   "start": [
     ("understand_setup", "Understand your setup",
      "We look at the systems, tools and suppliers you run today."),
     ("agree_responsibilities", "Agree responsibilities",
      "We write down what we own, what you own, and how work is raised."),
     ("set_priorities", "Set priorities",
      "We agree what matters first and how progress will be measured."),
     ("begin_support", "Begin ongoing support",
      "The service starts, and the cycle of prioritise, support, improve and review runs."),
   ],

   "see_h2": "What you can see",
   "see_lede": "A clear, shared view of your IT service, so you always know what\u2019s "
               "happening and what\u2019s next.",
   "see_img": ("it_operations_dashboard",
               "IT operations dashboard showing current requests by state, their owners, "
               "overall status, changes this period, system health and next priorities"),
   "see": [
     ("requests_and_owners", "Requests and owners"),
     ("progress_and_decisions", "Progress and decisions"),
     ("system_health_changes", "System health and changes"),
     ("upcoming_priorities", "Upcoming priorities"),
   ],
 },
 "blocks": [],
 "deliverables_h2": "What the arrangement gives you",
 "deliverables_p": "The practical difference between one partner and several suppliers.",
 "deliverables": [
   ("fa-solid fa-user-tie", "One Person to Ask", "A single point of contact for anything technology-related, rather than working out which supplier owns a problem before it can be fixed."),
   ("fa-solid fa-route", "No Handover Gaps", "Scope, design, build and support are the same team, so nothing is lost in translation between a designer, a developer and a support desk."),
   ("fa-solid fa-file-lines", "Documents You Keep", "Scope, designs, test plans and system documentation belong to you and stay useful if the arrangement ever ends."),
   ("fa-solid fa-arrows-rotate", "Steady Improvement", "Because the same team stays with the system, the next change builds on what exists instead of starting again."),
 ],
 "process_h2": "How a partnership usually starts",
 "process_p": "Scaled to the business &mdash; the first stages are weeks, not quarters.",
 "process": [
   ("fa-solid fa-comments", "Talk", "Where the friction is"),
   ("fa-solid fa-magnifying-glass", "Review", "What you run today"),
   ("fa-solid fa-sitemap", "Plan", "Order &amp; priorities"),
   ("fa-solid fa-hammer", "Deliver", "First phase live"),
   ("fa-solid fa-gauge-high", "Run", "Ongoing care"),
   ("fa-solid fa-arrows-rotate", "Review", "What is next"),
 ],
 "related_h2": "What a partnership usually draws on",
 "related_p": "These are the services most often delivered inside this arrangement.",
 "related": [
   ("fa-solid fa-code", "Custom Business Software", "Most partnerships involve building at least one system around how the business actually works.", "service-custom-software.html"),
   ("fa-solid fa-diagram-project", "Integration &amp; Modernisation", "Connecting what you already run is usually the first thing worth doing, before anything new is built.", "service-integrations.html"),
   ("fa-solid fa-cloud", "Cloud &amp; Maintenance", "The running side of the arrangement: hosting, updates and support once systems are live.", "service-software-maintenance.html"),
 ],
 "cta_h2": "Let\u2019s talk about your IT setup",
 "cta_p": "Tell us how your IT runs today \u2014 the systems, the suppliers and who looks after them \u2014 and we will set out how an ongoing partnership would work.",
 "seo_title": "Managed IT Services &amp; Ongoing IT Support | DeepAbi",
 "seo_desc": "An ongoing IT partnership \u2014 working alongside your internal team, or taking agreed day-to-day responsibility for the systems your business runs on.",
 "keywords": "complete IT services Chennai, IT partner Chennai, IT services company Chennai, managed IT services Chennai, technology partner for business",
},
{
 "slug": "web-applications",
 "name": "Web Applications",
 "plain": "Web Applications",
 "h1": "Web Applications That Run Your Daily Operations",
 "lede": "Software your team opens in a browser to do the work of the business — record, check, approve, report. Nothing to install, and it works from an office computer, a laptop at home or a phone on site.",
 "hero_img": ("application_development", "assets/images/services",
 "Illustration of an application development cycle: a phone screen, an app launching, a testing checklist and a developer at a desk linked in a loop", (480, 320)),
 "cta_primary": "Discuss Your Web Application",
 # The "Not a website, and not a subscription product" intro section and the
 # four alternating service blocks were removed at the owner's request: the
 # application overview, "Who this is for", the example applications and
 # "Problems this addresses" now carry this page. Both are gone from the
 # data, so neither returns on a rebuild.
 #
 # With no blocks, the hero's secondary button has no first block to jump
 # to, so it names its own target instead of pointing at a dead anchor.
 "hero_cta_anchor": "deliverables",
 # ---- Application Development sections --------------------------------------
 # Transcribed from the two approved reference sheets. Rendered by
 # app_overview(), audience_architecture(), example_apps() and
 # problem_solution_cards() in build_site.py.
 #
 # These sections are this page's own. The Custom Business Software page has a
 # different job - eight planned product concepts - and its .pc-* renderers
 # must not be reused here, nor these there.
 #
 # NOTHING HERE IS A DELIVERED PROJECT. The example applications are things
 # that could be built, not a portfolio: the "Illustrative examples" chip and
 # the lede under the heading both say so, and the problems band repeats it.
 # The artwork is a set of mockups; the text inside them (an invoice number,
 # a customer name, a stock count) is sample content belonging to the picture,
 # not a DeepAbi customer or a DeepAbi result. Keep those disclosures if the
 # copy is ever reworked.
 #
 # Three small wording changes from the reference sheets, all deliberate:
 #   "every dlay"            -> "every day"          (typo in the sheet)
 #   "away from desk"        -> "away from their desk" (reads as written)
 #   "fulfillment"           -> "fulfilment"         (matches the rest of the site)
#   "personalized"          -> "personalised"       (matches the rest of the site)
 "ad_folder": "assets/images/services/applications",
 "ad_overview": {
   "eyebrow": "Application Development",
   "heading": "An application is where the work happens",
   "lede": "We design and build tailored applications that turn your everyday work into a clear, step-by-step flow &mdash; from request to completion &mdash; so things move faster, are easier to manage, and stay in one place.",
   "image": ("application_request_workflow",
             "Mockup of an application handling a customer request: a sidebar of requests, tasks, approvals and reports, a four-step row reading submit, assign, approve and complete, and a request record showing its progress",
             640, 328),
   "in_short": "people submit a request, it&rsquo;s assigned to the right person, it&rsquo;s approved, and it&rsquo;s completed &mdash; all in one application.",
 },
 "ad_audience": {
   "audience_heading": "Who this is for",
   "audience": [
     ("spreadsheet_icon", "Outgrowing spreadsheets"),
     ("disconnected_tools_icon", "Working across disconnected tools"),
     ("repeat_process_icon", "Repeating the same process every day"),
     ("customer_requests_icon", "Handling customer requests manually"),
   ],
   "architecture_heading": "Application architecture",
   "architecture_note": "(at a glance)",
   "architecture": ("application_architecture",
                    "Diagram of an application's parts: people and customer input on one side, the application itself holding workflows, data, users and reports in the middle, and a database, connected tools and reporting output on the other side",
                    640, 320),
 },
 "ad_examples": {
   "examples_heading": "Examples of applications we could build",
   "examples_chip": "Illustrative examples",
   "examples_lede": "Four applications of a kind we could build for a business like yours. They are illustrations of what is possible, not products we sell or work already delivered for a customer.",
   "examples": [
     ("restaurant_booking_app", "Restaurant booking system",
      "Let customers check availability, make reservations, and let your team manage bookings, tables, and special requests in one place.", 480, 320),
     ("distributor_stock_app", "Distributor stock and orders",
      "Keep track of inventory, receive orders from your customers, and manage fulfilment from a single, up-to-date system.", 480, 320),
     ("service_request_app", "Service request portal",
      "Let people report issues or request services, track the status, and get updates without back-and-forth emails.", 480, 246),
     ("customer_invoice_app", "Customer and invoice workspace",
      "Keep customer details, invoices, and payment status together so your team can manage accounts, billing, and follow-ups with ease.", 480, 246),
   ],
 },
 "ad_problems": {
   "problems_heading": "Problems this addresses",
   "problems_lede": "Illustrative application experiences, not completed customer projects.",
   "problems": [
     ("application_onboarding", "Users abandon a complex signup.",
      "Guided onboarding and account creation.", 480, 526),
     ("application_on_the_go", "People cannot complete a task away from their desk.",
      "Intuitive mobile app experience.", 480, 320),
     ("application_cross_device", "Users lose progress when moving between devices.",
      "Seamless cross-device continuation.", 480, 272),
     ("application_search_navigation", "Users struggle to find content or services.",
      "Searchable, personalised app navigation.", 480, 720),
   ],
 },
 "blocks": [],
 "deliverables_h2": "Bring your daily operations into one system",
 "deliverables_p": "The practical difference a web application makes to a working day.",
 "deliverables": [
   ("fa-solid fa-database", "One Record, Not Five Copies", "An order lives in one place. Sales, accounts and dispatch read the same record, so nobody reconciles a spreadsheet against an email thread."),
   ("fa-solid fa-user-shield", "People See What They Should", "A supervisor approves, a technician updates, a client sees only their own job. Permissions are set per role rather than trusted to convention."),
   ("fa-solid fa-gauge", "The Current Position, on Screen", "Open jobs, pending approvals, this week's numbers — the question &ldquo;where is that?&rdquo; gets answered by looking, not by asking."),
   ("fa-solid fa-arrows-turn-right", "Steps That Hand Themselves On", "When one stage finishes the next person is notified and the record moves. The workflow is in the system, not in somebody's memory."),
 ],
 "process_h2": "From business workflow to working application",
 "process_p": "We start from how the work happens now, not from a feature list.",
 "process": [
   ("fa-solid fa-sitemap", "Map", "The workflow today"),
   ("fa-solid fa-clipboard-list", "Define", "Roles &amp; records"),
   ("fa-solid fa-pen-ruler", "Interface", "Screens per role"),
   ("fa-solid fa-database", "Data Layer", "Database &amp; APIs"),
   ("fa-solid fa-code", "Build", "In usable stages"),
   ("fa-solid fa-vial", "Test", "Your real cases"),
   ("fa-solid fa-users", "Roll Out", "Migrate &amp; train"),
 ],
 "related_h2": "Connect your application to the wider business",
 "related_p": "An application is rarely the whole answer. These are the three that most often sit next to it.",
 "related": [
   ("fa-solid fa-code", "Custom Software", "When the requirement reaches past the browser \u2014 a desktop tool at a counter, or a scheduled job moving data overnight \u2014 it is scoped as one custom system rather than two disconnected builds.", "service-custom-software.html"),
   ("fa-solid fa-robot", "AI &amp; Automation", "Once the work is in one system, the repeated steps inside it become visible: routing an enquiry, chasing an approval, compiling the same weekly report.", "service-ai-automation.html"),
   ("fa-solid fa-screwdriver-wrench", "Software Maintenance", "A live application accumulates real use, new edge cases and dependency updates. Ongoing support keeps a small issue from becoming a rebuild.", "service-software-maintenance.html"),
 ],
 "cta_h2": "Tell us how the work happens today",
 "cta_p": "Describe the process you want to replace or improve. We will come back with a realistic scope and a sensible first phase.",
 "seo_title": "Web Application Development | DeepAbi Innovations",
 "seo_desc": "Browser-based business applications: customer portals, dashboards, booking and inventory systems, built to connect with the tools you already run.",
 "keywords": "web application development Chennai, Android app development Chennai, custom web application Chennai, business dashboard development, android business app development",
},
{
 "slug": "mobile-applications",
 "name": "Mobile Applications",
 "plain": "Mobile Applications",
 "h1": "Mobile Applications for Customers and Field Teams",
 "lede": "Apps that put a service in your customers' hands, or give staff working away from a desk the tools they need on the device already in their pocket.",
 "hero_img": ("mobile_portrait", "assets/images/projects",
              "Illustration of a business application running on a mobile phone"),
 "cta_primary": "Discuss Your Mobile App",
 "intro_h2": "When a mobile app is worth building",
 "intro": [
   "A mobile app earns its place when people use a service repeatedly, when they need it away from a desk, or when the phone itself makes the job easier — its camera, its location, its ability to notify someone. If none of those apply, a well-built responsive website often serves better and costs less to run.",
   "We will say which of those we think applies to your idea before any development starts.",
 ],
 "blocks": [
   ("customer-apps", "01 · Serve", "Customer-facing applications",
    "The app your customers download: browse what you offer, order or book, pay, and see what is happening with their request afterwards.",
    ["Ordering and booking apps", "Service and account apps",
     "Product and catalogue browsing", "Customer accounts and history",
     "Push notifications and reminders", "Payment gateway integration where required"],
    "deepabi-mobile", "assets/images/home",
    "Illustration of a customer-facing mobile app screen", "fa-solid fa-mobile-button", False),
   ("field-apps", "02 · Equip", "Field-service and staff applications",
    "For teams who work away from an office — job lists, updates, photos and sign-offs captured where the work actually happens rather than typed up afterwards.",
    ["Field-service and job apps", "Staff and employee tools",
     "Photo and form capture on site", "Location features where the task needs them",
     "Offline capture with later sync", "Role-based access for staff"],
    "tablet_portrait", "assets/images/projects",
    "Illustration of a staff application shown on a tablet", "fa-solid fa-list-check", True),
   ("platforms-backend", "03 · Build", "Android, iOS and the system behind them",
    "Which platforms you need, and the backend that keeps the app, your website and your internal systems telling the same story.",
    ["Android applications", "iOS applications",
     "Cross-platform applications", "Backend and API integration",
     "Shared accounts with your web systems", "Release and store submission support"],
    "web_application_development", "assets/images/projects",
    "Illustration of a mobile application connected to backend services", "fa-solid fa-server", False),
 ],
 "deliverables_h2": "Put your services in your customers' hands",
 "deliverables_p": "What people should actually be able to do once the app is on the phone.",
 "deliverables": [
   ("fa-solid fa-right-to-bracket", "Sign In Once, Stay Signed In", "One account across your app and your web system, so a customer's history, addresses and saved details are already there."),
   ("fa-solid fa-bell", "Notifications Worth Keeping On", "An order is out for delivery, a job is assigned, a booking is tomorrow. Tied to real events, so the app does not get muted."),
   ("fa-solid fa-camera", "The Phone's Own Abilities", "Camera for proof of delivery, location for the nearest branch, saved documents for offline reference \u2014 used where the task needs them, not for show."),
   ("fa-solid fa-signal", "Usable on a Weak Signal", "Where staff work in basements, warehouses or on the road, entries are captured on the device and synced when the connection returns."),
   ("fa-solid fa-list-check", "Tools for Staff, Not Just Customers", "The same app family can carry a private side for your team \u2014 today's jobs, status updates, sign-offs at the door."),
   ("fa-solid fa-mobile-screen-button", "Comfortable One-Handed", "Reachable controls and readable text on a small screen, checked on real handsets rather than a desktop preview."),
 ],
 "deliverables_cols": 3,
 "process_h2": "From app concept to device-ready release",
 "process_p": "The stages between an idea and something installable, including the parts the app stores require.",
 "process": [
   ("fa-solid fa-route", "Journeys", "What users do"),
   ("fa-solid fa-mobile-screen", "Platforms", "Android, iOS or both"),
   ("fa-solid fa-pen-ruler", "Design", "Screens &amp; navigation"),
   ("fa-solid fa-code", "Build", "App &amp; backend"),
   ("fa-solid fa-vials", "Device Test", "Real handsets &amp; OS versions"),
   ("fa-solid fa-store", "Release", "Store listing &amp; submission"),
   ("fa-solid fa-arrows-rotate", "Post-Release", "Fixes &amp; OS updates"),
 ],
 "related_h2": "Support your app beyond the screen",
 "related_p": "Most of a mobile product is not the app. These are the parts that sit behind it.",
 "related": [
   ("fa-solid fa-table-columns", "Web Applications", "The back office you use to run the app \u2014 view orders, assign jobs, update the catalogue, answer a customer. Usually built alongside the app, sharing one database.", "service-web-applications.html"),
   ("fa-solid fa-code", "Custom Software", "The backend that holds accounts, business rules and data. Where the same logic has to serve an app, a website and an internal system, it is designed once.", "service-custom-software.html"),
   ("fa-solid fa-screwdriver-wrench", "Software Maintenance", "Android and iOS release new versions every year and can drop older ones. An unmaintained app eventually stops being accepted by the stores.", "service-software-maintenance.html"),
 ],
 "cta_h2": "Tell us what the app needs to do",
 "cta_p": "Describe who would use it and what they would do with it. We will tell you honestly whether an app is the right answer.",
 "seo_title": "Mobile App Development in Chennai | DeepAbi Innovations",
 "seo_desc": "Android app development in Chennai — apps for customer ordering, bookings, field service and staff workflows, built to work with the systems a business already runs.",
 "keywords": "Android app development Chennai, mobile app development Chennai, mobile application development company Chennai, business android app Chennai",
},
{
 "slug": "desktop-applications",
 "name": "Desktop Applications",
 "plain": "Desktop Applications",
 "h1": "Desktop Software Built for the Work in Front of You",
 "lede": "Applications installed on the computers your team already uses — for billing at a counter, processing files in bulk, or any job that has to keep working when the internet does not.",
 "hero_img": ("desktop", "assets/images/projects",
              "Illustration of business software running on a desktop computer"),
 "cta_primary": "Discuss Your Desktop Tool",
 "intro_h2": "Why a desktop application, and not a website",
 "intro": [
   "Three reasons usually decide it. The work needs local files — reading a folder of documents, writing to a specific drive. It needs hardware — a receipt printer, a scanner, a card reader. Or it simply has to keep running when the connection drops, at a counter or on a shop floor.",
   "Where none of those apply, a browser-based system is usually the better long-term choice, and we will say so.",
 ],
 "blocks": [
   ("business-tools", "01 · Operate", "Business and administration tools",
    "The daily operational software a business runs on — entering, checking and printing, fast, with a keyboard, by someone who does it a hundred times a day.",
    ["Windows business applications", "Billing and counter software",
     "Inventory and stock tools", "Internal administration tools",
     "Keyboard-first, high-speed entry", "Local printing and receipts"],
    "deepabi-desktop", "assets/images/home",
    "Illustration of a Windows business application interface", "fa-solid fa-window-restore", False),
   ("data-tools", "02 · Process", "Data, file and reporting utilities",
    "The repetitive computer work nobody enjoys: renaming, converting, merging, extracting, checking and compiling the same report every week.",
    ["Data-processing utilities", "File and document workflows",
     "Bulk conversion and extraction", "Scheduled and on-demand reports",
     "Validation before data is saved", "Import and export with existing spreadsheets"],
    "performance_optimization", "assets/images/services",
    "Illustration of a data processing and reporting utility", "fa-solid fa-file-arrow-down", True),
   ("offline-integration", "03 · Connect", "Offline, hybrid and integrated setups",
    "Software that works on its own machine but does not stay on an island — syncing when a connection is available, or talking to equipment and systems you already own.",
    ["Offline and hybrid applications", "Sync when a connection returns",
     "Integration with existing systems", "Device and peripheral integration where technically appropriate",
     "Multi-machine shared data", "Installer and update support"],
    "technology-stack-network", "assets/images/technology",
    "Illustration of desktop software integrating with other systems", "fa-solid fa-network-wired", False),
 ],
 "deliverables_h2": "Tools built for the work on your desktop",
 "deliverables_p": "What a desktop application can do that a browser tab cannot.",
 "deliverables": [
   ("fa-solid fa-folder-open", "Works Directly With Your Files", "Reads a folder, writes to a drive, produces the output beside the source \u2014 no uploading and downloading to get a job done."),
   ("fa-solid fa-keyboard", "Built for Repetition", "Keyboard shortcuts, tab order and defaults arranged around the few actions someone performs a hundred times a day."),
   ("fa-solid fa-plug", "Talks to Attached Devices", "Receipt printers, barcode scanners, weighing scales, card readers \u2014 connected where the hardware supports it, confirmed before we commit to it."),
   ("fa-solid fa-wifi", "Keeps Going Without a Connection", "At a counter or on a shop floor, work continues through an outage and reconciles afterwards rather than stopping."),
 ],
 "process_h2": "Designed around your working environment",
 "process_p": "Which machines, which Windows versions, which hardware \u2014 settled before the build, because they shape it.",
 "process": [
   ("fa-solid fa-desktop", "Environment", "Machines, OS &amp; hardware"),
   ("fa-solid fa-sitemap", "Workflow", "The task, step by step"),
   ("fa-solid fa-pen-ruler", "Design", "Screens &amp; shortcuts"),
   ("fa-solid fa-code", "Build", "In usable stages"),
   ("fa-solid fa-box-open", "Install Test", "On your own machines"),
   ("fa-solid fa-graduation-cap", "Deploy", "Roll out &amp; train"),
   ("fa-solid fa-arrows-rotate", "Updates", "Ship fixes later"),
 ],
 "related_h2": "Link desktop work with your other systems",
 "related_p": "Installed software should not be an island. These are the usual ways it joins the rest of the business.",
 "related": [
   ("fa-solid fa-code", "Custom Software", "The integration work itself \u2014 pushing counter sales into accounts, pulling the price list down, keeping one machine's records in step with another's.", "service-custom-software.html"),
   ("fa-solid fa-table-columns", "Web Applications", "When head office needs to see what the desktop tools are recording, a browser system holds the shared data and the reporting the branches sync into.", "service-web-applications.html"),
   ("fa-solid fa-screwdriver-wrench", "Software Maintenance", "Windows updates, replaced hardware and new machines all reach installed software eventually. Upkeep covers the installer as well as the application.", "service-software-maintenance.html"),
 ],
 "cta_h2": "Tell us about the job it has to do",
 "cta_p": "Describe the task, the files or hardware involved, and who uses it. We will scope a tool that fits the way that work actually runs.",
 "seo_title": "Desktop Application Development in Chennai | DeepAbi",
 "seo_desc": "Desktop application development in Chennai — Windows business tools, billing and inventory software, data-processing utilities and offline-capable applications.",
 "keywords": "desktop application development Chennai, desktop software development Chennai, Windows application development Chennai, billing software development",
},
{
 "slug": "custom-software",
 "name": "Custom Software",
 "plain": "Custom Software",
 "h1": "Software Shaped Around How Your Business Works",
 "lede": "When no off-the-shelf product fits the way you actually operate, the software should be built around the process — not the process bent around the software. This is custom business software, known in the UK as bespoke software: a system built for work that currently lives in spreadsheets, email threads and someone\u2019s head.",
 "hero_img": ("custom_business_software", "assets/images/services",
 "Illustration of software built to order: miniature builders arranging coloured blocks into a board on a desktop screen", (480, 320)),
 "cta_primary": "Discuss Your Requirement",
 "intro_h2": "Custom describes the fit, not the platform",
 "intro": [
   "Web, mobile and desktop describe <em>how people reach</em> software. Custom describes <em>how closely it fits</em> your business. A custom solution can be any one of those, or several working together — a browser system for the office, a phone app for the field, and a scheduled job moving data between them.",
   "It is worth it when the gap is costing real time: the same information entered twice, a workaround everyone has learned to live with, a process that only one person fully understands. Where a standard product genuinely fits, we will tell you to buy it.",
 ],
 # The three cards that stood here - "Systems built for one specific job",
 # "Integration between existing systems" and "Modernising software you
 # already have" - were removed. The eight Planned Concept sections below
 # cover the same ground in far more detail, so the cards were a thinner
 # duplicate of the page's main content. Empty, not deleted: every other
 # service page still uses "blocks", and build() omits the whole wrapper
 # section when the list is empty rather than leaving its padding behind.
 "blocks": [],
 # "blocks" normally supplies the hero's secondary link target. With no
 # blocks, this page names its own: the deliverables section, which is the
 # honest match for a button reading "See What We Build". It deliberately
 # does NOT point at the concept band - those are planned, not built.
 "hero_cta_anchor": "deliverables",
 "deliverables_h2": "Software that fits the way your business works",
 "deliverables_p": "Built for one job in one business, rather than configured until it nearly fits.",
 "deliverables": [
   ("fa-solid fa-crosshairs", "One Job, Done Properly", "A tool for the thing your business actually does \u2014 how you quote, how you schedule, how you check \u2014 rather than a general product with three quarters of it switched off."),
   ("fa-solid fa-scale-balanced", "Your Rules, Encoded", "Pricing bands, approval limits, who may override what: the conditions your team currently applies from experience become rules the system applies consistently."),
   ("fa-solid fa-file-lines", "The Fields You Actually Track", "Records carry the information your work depends on, and reporting counts what you measure \u2014 not the nearest approximation a standard product allows."),
   ("fa-solid fa-arrows-up-down-left-right", "Changes When You Do", "A new branch, a new service line, a changed regulation. The structure is meant to absorb these rather than force a fresh procurement."),
 ],
 # ---- Process section -------------------------------------------------------
 # This page's process is built as HTML and CSS from twelve individual
 # approved illustrations (see _process_track below), not as one wide graphic.
 # The previous single 1900x828 PNG/AVIF/WebP carried the heading, the four
 # steps and the comparison as pixels: it could not reflow, its ~23px body copy
 # was unreadable on a phone, and the text was invisible to search engines and
 # screen readers. Every word here is now markup; the images are decorative and
 # carry alt="".
 #
 # "process_after_hero" keeps the section in the slot directly below the hero
 # and omits the overview row and the lower process slot, so the process
 # appears exactly once on the page.
 "process_after_hero": True,
 "process_style": "track",
 "process_img_folder": "assets/images/services/custom_business_software",
 # Kept visible, not decorative: it is what stops the comparison below being
 # read as a completed client project.
 "process_eyebrow": "Illustrative process",
 "process_h2_sr": "How your custom software takes shape",
 # (number, title, description, illustration name)
 "process_steps": [
   ("01", "Show us your process",
    "Walk us through a real task: where it starts, who handles it, which tools they use, and where work gets delayed.",
    "show_us_your_process"),
   ("02", "We map the workflow",
    "We turn those steps into a clear plan for screens, roles, approvals, data, and the tools that need to connect.",
    "map_the_workflow"),
   ("03", "We build and test",
    "We create a focused first version, test it with real scenarios, and refine it with your feedback.",
    "build_and_test"),
   ("04", "Your team uses it",
    "Your team works from one shared system. We help with launch, support, and improvements as needs change.",
    "your_team_uses_it"),
 ],
 # (row label, [(icon name, text), ...]). The arrows between the cells are
 # drawn in CSS and are decorative; the cells are an ordered list, so the
 # sequence reaches a screen reader without them.
 "process_example": (
   ("Today", [
     ("today_enquiry_in_chat", "Enquiry in chat"),
     ("today_order_copied_to_spreadsheet", "Order copied to spreadsheet"),
     ("today_approval_by_message", "Approval by message"),
     ("today_delivery_update_sent_manually", "Delivery update sent manually"),
   ]),
   ("With a custom tool", [
     ("custom_tool_order_entered_once", "Order entered once"),
     ("custom_tool_approval_routed_automatically", "Approval routed automatically"),
     ("custom_tool_live_order_status", "Live order status"),
     ("custom_tool_customer_update", "Customer update from the same system"),
   ]),
 ),
 # ---- Planned concept sections ----------------------------------------------
 # Eight illustrated concepts, rendered by concept_sections(). Each has one
 # main illustration, three feature icons and (bar the CRM) four flow icons
 # from assets/images/services/custom_business_software_concepts.
 #
 # Copy, visual hierarchy and per-concept treatment are transcribed from the
 # approved reference sheets. They are deliberately NOT uniform: "tag",
 # "align", "rule", "feats" and "example_label" carry the differences the
 # references show. Flattening them into one card style would undo what was
 # approved.
 #
 # NONE OF THESE HAS BEEN BUILT. No client is named, no result claimed, no
 # metric quoted. Every concept prints a "Planned concept" label and the
 # closing line "Illustrative interface; working model planned."; the band's
 # lede says it again in full. "link" points at the enquiry page, never at a
 # demo - there is no working model to link to. Add a real link only when one
 # exists.
 #
 # The illustrations are mockups of imaginary screens. Names and figures in
 # them (sites on a route, properties in a portfolio, numbers on a dashboard)
 # are placeholder content belonging to the artwork, not DeepAbi customers or
 # DeepAbi results.
 "concepts_h2": "Custom Business Software Concepts",
 "concepts_p": "Eight systems we have designed and illustrated. None of them is built: they are here to show the kind of thing custom software covers and to start a conversation, not as products you can buy or try today.",
 "concepts_folder": "assets/images/services/custom_business_software_concepts",
 "concepts": [
   {
     "slug": "custom-crm",
     "name": "Custom CRM",
     "tag": "plain", "rule": "none", "feats": "check",
     "headline": "Keep every customer conversation moving",
     "desc": "Bring leads, contacts, deals and follow-ups into one place. Give your team a clear view of every opportunity and the next action to take.",
     "image": ("custom_crm_main_image",
               "Mockup of a custom CRM: a sales pipeline board with stages from new leads through to won, a list of leads showing source, stage and next follow-up, and a customer history panel",
               700, 350),
     "features": [
       ("custom_crm_track_leads", "Track leads", " &mdash; See where each enquiry came from and who owns it."),
       ("custom_crm_manage_pipeline", "Manage the pipeline", " &mdash; Move deals through stages that reflect your sales process."),
       ("custom_crm_follow_up", "Never miss a follow-up", " &mdash; Keep notes, tasks and customer history together."),
     ],
     # The reference shows the example as a sentence only, with no step chips,
     # so the four custom_crm_flow_* icons are unused for this concept.
     "example_label": "Example:",
     "example": "A new enquiry becomes an assigned lead, a scheduled follow-up and a visible deal.",
     "link": ("Explore CRM concept", "contact.html"),
   },
   {
     "slug": "field-service-management",
     "name": "Field Service Management",
     "tag": "lavender", "rule": "none", "feats": "tile",
     "headline": "Keep every field job on track",
     "desc": "Assign work to the right technician and follow each visit from booking to completion. Keep customer details, equipment records and service history together.",
     "image": ("field_service_management_main_image",
               "Mockup of a field service system: a day schedule listing jobs per technician, a map showing each technician's route, and a phone screen with a job checklist and equipment details",
               600, 300),
     "features": [
       ("field_service_management_schedule_jobs", "Schedule jobs", " &mdash; See availability and assign visits clearly."),
       ("field_service_management_update_from_field", "Update from the field", " &mdash; Record progress and notes during each job."),
       ("field_service_management_service_history", "Keep service history", " &mdash; Find past work and equipment details in one place."),
     ],
     "example_label": "Example:",
     "example": "A repair request becomes a scheduled visit, a technician update and a completed service record.",
     "flow": [
       ("field_service_management_flow_repair_request", "Repair request"),
       ("field_service_management_flow_scheduled_visit", "Scheduled visit"),
       ("field_service_management_flow_technician_update", "Technician update <span>(from the field)</span>"),
       ("field_service_management_flow_completed_service_record", "Completed service record", "gold"),
     ],
     "link": ("Explore Field Service concept", "contact.html"),
   },
   {
     "slug": "inventory-order-management",
     "name": "Inventory &amp; Order Management",
     "tag": "gold", "rule": "cyan", "feats": "soft",
     "headline": "Know what is in stock and where every order stands",
     "desc": "Bring stock, purchasing and customer orders into one clear system. Reduce manual updates and see what needs attention before it delays fulfilment.",
     "image": ("inventory_order_management_main_image",
               "Mockup of an inventory system: labelled warehouse shelving being scanned, beside order details, a stock reservation list and a low-stock alert with a replenishment prompt",
               700, 350),
     "features": [
       ("inventory_order_management_track_stock", "Track stock", " &mdash; See quantities and locations in one place."),
       ("inventory_order_management_manage_orders", "Manage orders", " &mdash; Follow each order from placement to delivery."),
       ("inventory_order_management_plan_replenishment", "Plan replenishment", " &mdash; Spot items that are running low."),
     ],
     "flow": [
       ("inventory_order_management_flow_customer_order", "Customer order"),
       ("inventory_order_management_flow_stock_reserved", "Stock reserved"),
       ("inventory_order_management_flow_low_stock_alert", "Low-stock alert", "alert"),
       ("inventory_order_management_flow_dispatch_update", "Dispatch update", "gold"),
     ],
   },
   {
     "slug": "booking-scheduling",
     "name": "Booking &amp; Scheduling",
     "tag": "gold", "align": "center", "rule": "gold", "feats": "card",
     "headline": "Make appointments easy to arrange and manage",
     "desc": "Let customers request available times while your team manages the schedule in one place. Avoid double bookings and keep everyone informed when plans change.",
     "image": ("booking_scheduling_main_image",
               "Mockup of a booking system: a phone screen for choosing a service, date and time, a booking confirmation, and a weekly staff schedule with the new appointment placed on it",
               700, 358),
     "features": [
       ("booking_scheduling_show_availability", "Show availability", "Offer times that are actually open."),
       ("booking_scheduling_manage_appointments", "Manage appointments", "Assign people, services and locations."),
       ("booking_scheduling_send_reminders", "Send reminders", "Keep customers and staff up to date."),
     ],
     "flow": [
       ("booking_scheduling_flow_choose_service", "Choose service"),
       ("booking_scheduling_flow_pick_time", "Pick time"),
       ("booking_scheduling_flow_confirm_booking", "Confirm booking"),
       ("booking_scheduling_flow_receive_reminder", "Receive reminder", "gold"),
     ],
   },
   {
     "slug": "client-partner-portals",
     "name": "Client &amp; Partner Portals",
     "tag": "gold", "rule": "gradient", "feats": "card",
     "headline": "Give clients one clear place to work with you",
     "desc": "Let clients and partners submit requests, exchange files and check progress securely. Keep conversations and documents connected to the work they belong to.",
     "image": ("client_partner_portals_main_image",
               "Mockup of a client portal: a client-facing form for submitting a request with file attachments and a status timeline, beside the internal screen where the team reviews it and replies",
               700, 350),
     "features": [
       ("client_partner_portals_collect_requests", "Collect requests", "Capture the right details from the start."),
       ("client_partner_portals_share_files", "Share files", "Keep documents with the related request."),
       ("client_partner_portals_show_progress", "Show progress", "Let clients see updates without chasing by email."),
     ],
     "example_label": "Example:",
     "flow": [
       ("client_partner_portals_flow_client_submits_request", "Client submits request"),
       ("client_partner_portals_flow_team_reviews", "Team reviews"),
       ("client_partner_portals_flow_status_changes", "Status changes", "gold"),
       ("client_partner_portals_flow_client_sees_update", "Client sees update"),
     ],
   },
   {
     "slug": "project-workflow-management",
     "name": "Project &amp; Workflow Management",
     "tag": "violet", "align": "center", "rule": "tri", "feats": "card",
     "headline": "Make every step and approval visible",
     "desc": "Organize tasks, owners, deadlines and approvals around the way your team actually works. Everyone can see what is next and where progress is waiting.",
     "image": ("project_workflow_management_main_image",
               "Mockup of a project board: columns for to do, in progress, waiting for approval and done, each card showing its owner and date, with an approval step awaiting sign-off",
               600, 300),
     "features": [
       ("project_workflow_management_plan_work", "Plan work", "Put tasks and owners in one shared view."),
       ("project_workflow_management_route_approvals", "Route approvals", "Send decisions to the right person."),
       ("project_workflow_management_track_progress", "Track progress", "See what is moving and what is blocked."),
     ],
     "example_label": "Example",
     "flow": [
       ("project_workflow_management_flow_task_created", "Task created"),
       ("project_workflow_management_flow_work_assigned", "Work assigned"),
       ("project_workflow_management_flow_approval_requested", "Approval requested"),
       ("project_workflow_management_flow_completed", "Completed"),
     ],
   },
   {
     "slug": "property-management",
     "name": "Property Management",
     "tag": "violet", "rule": "violet", "feats": "card",
     "headline": "Keep properties, tenants and maintenance together",
     # The reference sheet renders "open" as "opem" and "Manager" as
     # "Hanager". Both are artefacts of that mockup's text rendering, not
     # approved copy, so the live text is spelled correctly.
     "desc": "Manage property records, tenant details and service requests in one place. See what is open, who is responsible and when work is complete.",
     "image": ("property_management_main_image",
               "Mockup of a property management system: a portfolio of properties with their unit counts and occupancy, and a conversation thread following one maintenance request from report to completion",
               800, 341),
     "features": [
       ("property_management_organize_properties", "Organize properties", "Keep locations and unit details clear."),
       ("property_management_handle_requests", "Handle requests", "Assign maintenance and follow its status."),
       ("property_management_update_tenants", "Update tenants", "Share progress without scattered messages."),
     ],
     "flow": [
       ("property_management_flow_tenant_reports_issue", "Tenant reports issue"),
       ("property_management_flow_manager_assigns_repair", "Manager assigns repair"),
       ("property_management_flow_work_completed", "Work completed", "gold"),
       ("property_management_flow_tenant_updated", "Tenant updated"),
     ],
   },
   {
     "slug": "reporting-dashboards",
     "name": "Reporting Dashboards",
     "tag": "violet", "rule": "cyan", "feats": "soft",
     "headline": "Turn scattered numbers into a clear picture",
     "desc": "Bring the figures your team relies on into one place. Follow activity, compare trends and spot issues without combining several spreadsheets each week.",
     "image": ("reporting_dashboards_main_image",
               "Mockup of a reporting dashboard: filters for date range and team, summary tiles, a trend chart, a status breakdown and a regional activity chart",
               600, 400),
     "features": [
       ("reporting_dashboards_choose_metrics", "Choose your metrics", " &mdash; Focus on the numbers that matter to your business."),
       ("reporting_dashboards_see_trends", "See trends", " &mdash; Understand changes over time."),
       ("reporting_dashboards_share_updates", "Share updates", " &mdash; Give teams the same current view."),
     ],
     "flow": [
       ("reporting_dashboards_flow_data_from_tools", "Data from tools"),
       ("reporting_dashboards_flow_shared_dashboard", "Shared dashboard"),
       ("reporting_dashboards_flow_clear_report", "Clear report"),
       ("reporting_dashboards_flow_better_decision", "Better next decision", "gold"),
     ],
   },
 ],
 "related_h2": "Choose the right form for your solution",
 "related_p": "&ldquo;Custom&rdquo; describes the fit, not the platform. A single requirement often uses more than one of these.",
 "related": [
   ("fa-solid fa-table-columns", "Web Applications", "The usual choice: no installation, reachable from any office or home machine, and the easiest to update once it is live.", "service-web-applications.html"),
   ("fa-solid fa-mobile-screen", "Application Development", "Added when part of the process happens away from a desk \u2014 a delivery confirmed, a reading taken, a customer served on site. Covered as web and Android application work.", "service-web-applications.html"),
   ("fa-solid fa-code", "Custom Business Software", "Chosen when local files, attached hardware or working through an outage decide it, typically at a counter or on a floor. Scoped as custom software rather than a separate product.", "service-custom-software.html"),
   ("fa-solid fa-robot", "AI &amp; Automation", "Often the highest-value component rather than the whole system: the step in the middle that stops being done by hand.", "service-ai-automation.html"),
 ],
 "related_cols": 4,
 "cta_h2": "Describe the process you want to fix",
 "cta_p": "Tell us where the time goes today. We will map it with you and propose the smallest first phase that makes a real difference.",
 "seo_title": "Custom &amp; Bespoke Business Software Development | DeepAbi",
 "seo_desc": "Custom business software built around your process — workflow and approval tools, internal systems, and modernisation of software you already run.",
 "keywords": "custom software development Chennai, custom software company Chennai, bespoke software development Chennai, business system integration Chennai",
},
{
 "slug": "saas-products",
 "name": "SaaS Products",
 "plain": "SaaS Products",
 "h1": "Building SaaS Products for Founders and Businesses",
 "lede": "Software delivered as an ongoing online product — customers sign up, get their own account and data, and pay for continued access. We build these for clients; the product is yours.",
 "hero_img": ("saas_product_development", "assets/images/services",
 "Illustration of a subscription software product: a tiered platform with a dashboard, user accounts and cloud services being connected by miniature figures", (480, 320)),
 "cta_primary": "Discuss Your SaaS Idea",
 # The "What makes something a SaaS product" intro section and the three
 # service blocks below it were removed at the owner's request. The
 # illustrated "Who this is for", the transformation band and the four
 # planned concepts now carry this page, and the shared chip row and card
 # grid are suppressed in build() because those two sections replace them.
 #
 # With no blocks, the hero's secondary button has no first block to jump
 # to, so it names its own target instead of pointing at a dead anchor.
 "hero_cta_anchor": "deliverables",
 # ---- SaaS & Product Development sections -----------------------------------
 # Transcribed from the two approved reference sheets. Rendered by
 # saas_audience(), saas_transformation() and saas_concepts() in build_site.py.
 #
 # Asset names carry their group folder because this page's artwork is nested
 # one level deeper than the usual <fmt>/<name> layout.
 #
 # NOTHING HERE IS A LAUNCHED PRODUCT. The four concept mockups are drawings
 # of products DeepAbi plans to build, not software anyone can buy today and
 # not work delivered for a customer. The heading lede says so and every row
 # carries a "Planned concept" tag; keep both. The sample content inside the
 # mockups - Acme Co., Brightworks, Crest Ltd., the candidate names, the
 # $49/month plan - belongs to the picture, and is not a DeepAbi customer,
 # price or result.
 "sp_folder": "assets/images/services/saas_product_development",
 "sp_audience": {
   "heading": "Who this is for",
   "lede": "Teams and businesses that want to turn an idea, service, or need into a real, scalable product with a SaaS approach.",
   "items": [
     ("audience/saas_product_idea", "Turn a product idea into a real solution", 400, 399),
     ("audience/saas_service_to_product", "Package an existing service as an app", 400, 386),
     ("audience/saas_mvp_validation", "Build and validate a product MVP", 400, 366),
     ("audience/saas_multi_tenant", "Launch a multi-tenant SaaS product", 400, 344),
   ],
 },
 "sp_transformation": {
   "heading": "Problems this addresses",
   "lede": "Turn common product challenges into clear, practical outcomes through a focused, step-by-step transformation.",
   "note": "Example situations, not completed customer projects.",
   "steps": [
     ("From idea to product",
      "transformation/saas_product_idea_note", "Product idea", 240, 187,
      "transformation/saas_launchable_product_screen", "Launchable SaaS", 240, 189),
     ("From manual to self-service",
      "transformation/saas_manual_service_papers", "Manual service", 240, 233,
      "transformation/saas_customer_self_service_screen", "Customer self-service", 240, 192),
     ("From one need to a product",
      "transformation/saas_industry_building", "One industry need", 240, 219,
      "transformation/saas_repeatable_product_stack", "Repeatable product", 240, 250),
     ("From uncertainty to validation",
      "transformation/saas_uncertain_demand_note", "Uncertain demand", 240, 233,
      "transformation/saas_first_release_screen", "Testable first release", 240, 171),
   ],
 },
 "sp_concepts": {
   "heading": "Planned SaaS product concepts",
   "lede": "Illustrative concepts; working models planned. These are products we intend to build, not software available to buy today and not projects delivered for a customer.",
   "tag": "Planned concept",
   "concepts": [
     ("concepts/saas_ai_support_mockup", "icons/saas_ai_support_icon",
      "AI Customer Support Hub",
      "A multi-organization support desk with a shared inbox, knowledge base, AI response suggestions, and human handoff.",
      900, 246, 112, 102),
     ("concepts/saas_hiring_mockup", "icons/saas_hiring_icon",
      "Hiring &amp; Applicant Tracking",
      "A complete hiring platform with a branded jobs portal, candidate stages, interviews, and team notes for many hiring businesses.",
      900, 228, 112, 83),
     ("concepts/saas_learning_mockup", "icons/saas_learning_icon",
      "Learning &amp; Training Platform",
      "A learning platform with course authoring, learner progress, assessments, and certificates for training providers and employers.",
      900, 245, 112, 87),
     ("concepts/saas_billing_mockup", "icons/saas_billing_icon",
      "Subscription Billing &amp; Customer Portal",
      "A subscription management platform with plans, recurring invoices, payment status, and self-service account changes for subscription businesses.",
      900, 236, 112, 81),
   ],
 },
 "blocks": [],
 "deliverables_h2": "Turn a product idea into an ongoing online service",
 "deliverables_p": "The machinery a product needs before it can take its first paying customer.",
 "deliverables": [
   ("fa-solid fa-door-open", "Sign-Up Without You in the Room", "A new customer creates an account, gets into the product and reaches something useful on their own. Onboarding is part of the product, not a support call."),
   ("fa-solid fa-building-user", "A Workspace Per Customer", "Each organisation gets its own space, its own members and its own data, kept separate by design rather than by a filter someone remembers to apply."),
   ("fa-solid fa-credit-card", "Plans, Payment and Changes", "Tiers, sign-up, upgrades, downgrades and cancellations \u2014 including what a customer keeps access to when a payment fails."),
   ("fa-solid fa-user-shield", "Roles Inside Each Account", "Owners, admins and ordinary members, so your customers can invite their own team without you administering it for them."),
   ("fa-solid fa-sliders", "A Back Office for You", "Your own view of accounts, plans and usage \u2014 so support can answer a question and you can see how the product is being used."),
 ],
 "deliverables_cols": 3,
 "process_h2": "Validate, launch and improve your product",
 "process_p": "A first version in front of real users early, then improved on what they actually do.",
 "process": [
   ("fa-solid fa-lightbulb", "Shape", "The core problem"),
   ("fa-solid fa-scissors", "MVP Scope", "What ships first"),
   ("fa-solid fa-pen-ruler", "Product Design", "Flows &amp; interface"),
   ("fa-solid fa-code", "Build", "First release"),
   ("fa-solid fa-vial", "Test", "Accounts, roles &amp; billing"),
   ("fa-solid fa-rocket", "Launch", "First real customers"),
   ("fa-solid fa-chart-line", "Improve", "Iterate on real use"),
 ],
 "related_h2": "Build the services around your SaaS product",
 "related_p": "A product is more than its web interface. These are the pieces founders usually need next.",
 "related": [
   ("fa-solid fa-mobile-screen", "Application Development", "A companion app when customers need the product away from a desk \u2014 sharing the same accounts and data rather than running as a separate product.", "service-web-applications.html"),
   ("fa-solid fa-code", "Custom Software", "The integrations customers ask for during sales calls: importing their existing data, or connecting your product to the tools they already run.", "service-custom-software.html"),
   ("fa-solid fa-robot", "AI &amp; Automation", "Both inside the product as a feature, and behind it \u2014 onboarding sequences, usage alerts and the manual steps your own team repeats per customer.", "service-ai-automation.html"),
   ("fa-solid fa-screwdriver-wrench", "Software Maintenance", "A live product with paying customers cannot go unattended: uptime, security patching and fixes are continuous rather than occasional.", "service-software-maintenance.html"),
 ],
 "related_cols": 4,
 "cta_h2": "Tell us about the product you want to build",
 "cta_p": "Describe who would pay for it and what it does for them. We will help shape a first version worth putting in front of users.",
 "seo_title": "SaaS Product &amp; MVP Development | DeepAbi Innovations",
 "seo_desc": "SaaS product development for founders and businesses: MVPs, multi-tenant workspaces, roles and admin, and subscription and billing integration.",
 "keywords": "SaaS development Chennai, SaaS application development Chennai, SaaS MVP development, subscription software development Chennai",
},
{
 "slug": "ai-automation",
 "name": "AI &amp; Automation",
 "plain": "AI and Automation",
 "h1": "Automation and AI for the Work That Repeats",
 "lede": "Most businesses lose hours a week to work nobody chose to do — copying details between systems, compiling the same report, answering the same question. This is about removing those hours.",
 "hero_img": ("ai_automation", "assets/images/services",
 "Illustration of automated workflows: a humanoid robot at the centre of linked screens showing data moving between connected systems", (480, 320)),
 "cta_primary": "Plan Your Automation",
 # The "Automation and AI do different jobs" section. This replaced the old
 # intro, which paired two paragraphs with a generic stock photograph of a
 # laptop; the approved design states the three roles explicitly, each with
 # its own diagram. Rendered by aa_roles() in build_site.py.
 #
 # The package also ships create_task, send_update, move_data, document and
 # uncertain icons. They are not used here because the three illustrations
 # already draw those same items with their labels baked in, so placing them
 # again beside the picture would repeat the artwork.
 "aa_roles": {
   "heading": "Automation and AI do different jobs",
   "lede": "Use simple rules for repeatable work. Add AI where information needs interpretation. Keep people involved when judgment matters.",
   "cards": [
     {"icon": "icons/rules_gear_icon",
      "title": "Automation follows rules",
      "text": "Move data, create tasks and send updates from predictable triggers.",
      "image": "illustrations/rules_automation_illustration",
      "alt": "Diagram of rule-based automation: a spreadsheet and a submitted form pass through a rules step, which creates a task, sends an update and moves data",
      "w": 1100, "h": 462},
     {"icon": "icons/ai_spark_icon",
      "title": "AI interprets information",
      "text": "Read varied documents and messages, then flag uncertainty.",
      "image": "illustrations/ai_interpretation_illustration",
      "alt": "Diagram of AI interpretation: an invoice, a PDF and an email pass through an AI step that labels them as invoice or contract, and marks the rest uncertain",
      "w": 1100, "h": 488},
     {"icon": "icons/people_review_icon",
      "title": "People approve important actions",
      "text": "Review exceptions and decisions before they affect the business.",
      "image": "illustrations/human_approval_illustration",
      "alt": "Diagram of human approval: a person at a screen working through a review queue of items needing review, decisions and exceptions, with reject and approve controls",
      "w": 1100, "h": 571},
   ],
 },
 # ---- AI & Automation sections ----------------------------------------------
 # Transcribed from the two approved reference sheets. Rendered by
 # aa_audience(), aa_problems() and aa_products() in build_site.py.
 #
 # Asset names carry their group folder because this page's artwork is nested
 # one level deeper than the usual <fmt>/<name> layout.
 #
 # NOTHING HERE IS A LAUNCHED PRODUCT. The five concepts are products DeepAbi
 # could build, not software anyone can buy and not work delivered for a
 # customer. The heading lede says so and every card carries a "Planned
 # concept" tag; keep both. Sample content inside the mockups - Acme Co.,
 # ORD-1042, INV-7821.pdf, the reviewer names, the run counts - belongs to the
 # picture and is not a DeepAbi customer, figure or result.
 "aa_folder": "assets/images/services/ai_and_automation",
 "aa_audience": {
   "heading": "Who this is for",
   "lede": "For teams repeating the same data entry, handoffs and updates across spreadsheets and disconnected tools.",
   "trigger_label": "Trigger",
   "automation_label": "Automation",
   "result_label": "Result",
   # Each row: audience icon, label, the three stage texts, then the three
   # stage icons. The stage icon filenames name their own row and stage, so
   # the pairing below is the one the package intends.
   "items": [
     ("icons/spreadsheet_teams_icon", "Spreadsheet-heavy teams",
      "Form or order arrives", "Check and add data automatically",
      "Excel or Sheets stays current.",
      "icons/spreadsheet_trigger_form_order",
      "icons/spreadsheet_automation_check_add",
      "icons/spreadsheet_result_current_sheet"),
     ("icons/repeated_admin_icon", "Teams doing repeat admin work",
      "Request arrives", "Create tasks, route approval and send reminders",
      "Nothing gets missed.",
      "icons/admin_trigger_request",
      "icons/admin_automation_route_tasks",
      "icons/admin_result_nothing_missed"),
     ("icons/disconnected_tools_icon", "Businesses using disconnected tools",
      "Record changes in one app", "Sync the right fields automatically",
      "CRM, accounts and reports agree.",
      "icons/tools_trigger_record_change",
      "icons/tools_automation_sync_fields",
      "icons/tools_result_agreed_records"),
     ("icons/document_teams_icon", "Teams handling many documents",
      "Invoice or PDF arrives", "Extract fields with AI, flag uncertainty",
      "Person reviews before posting.",
      "icons/documents_trigger_invoice_pdf",
      "icons/documents_automation_extract_ai",
      "icons/documents_result_human_review"),
   ],
   "figure": ("illustrations/automation_ai_hub",
              "Illustration of an automation hub: spreadsheet, task, app and invoice inputs feeding a central AI system, which passes uncertain items to a person for human review",
              1100, 546),
 },
 "aa_problems": {
   "heading": "Problems this addresses",
   "lede": "Requests arrive in the tools you already use. The automation captures each one, applies your rules, routes it, and leaves a visible record.",
   # Three panels across the width: the situation now, the hub that changes it,
   # and the result. Each panel's interface image already carries its own small
   # UI text, so the live HTML beside it says something different rather than
   # repeating what the picture shows.
   "panels": [
     {"kind": "before",
      "title": "Before",
      "text": "Requests land in email, forms and spreadsheets. Each one is "
              "copied over by hand, and nobody can see where it has got to.",
      "image": "illustrations/before_request_cards",
      "alt": "Three stacked request cards - an email, a form and a spreadsheet - "
             "representing requests arriving separately in different tools",
      "w": 228, "h": 261},
     {"kind": "hub",
      "title": "Automation hub",
      "text": "One place captures every request, applies your business rules "
              "and decides where it should go next.",
      "image": "illustrations/automation_hub_interface",
      "alt": "Mockup of an automation hub: a request inbox beside panels for "
             "rules, the routing decision and AI assistance",
      "w": 574, "h": 278},
     {"kind": "after",
      "title": "After",
      "text": "Every request has an owner, a next step and a visible status.",
      "image": "illustrations/after_tasks_interface",
      "alt": "Mockup of a task board listing each request with its owner and "
             "status, above confirmations that the outcome was recorded",
      "w": 504, "h": 274},
   ],
   "steps_heading": "What happens to a request",
   "steps_lede": "The same five steps run every time, whichever tool the request arrives in.",
   "steps": [
     ("icons/receive", "Receive",
      "A request arrives from the tools you already use: an email, a form or a spreadsheet."),
     ("icons/capture_details", "Capture details",
      "Collect and extract key details, for example from an email, form or invoice."),
     ("icons/apply_rules_ai", "Apply rules + optional AI",
      "Apply your business rules, with AI assistance to interpret, classify and check details."),
     ("icons/review_or_act", "Review or act",
      "Uncertain or sensitive items go to a person. Routine, permitted items are actioned automatically."),
     ("icons/update_systems", "Update every system",
      "The right tool is updated, the owner is notified, and each step is recorded."),
   ],
   "closing": "Automation handles routine work. AI helps interpret. People stay in control.",
 },
 "aa_products": {
   "heading": "Automation products we could build",
   "lede": "Practical automation concepts tailored to real business workflows. None of them is a finished product you can buy today, and none is work delivered for a customer.",
   "tag": "Planned concept",
   "products": [
     {"image": "illustrations/spreadsheet_automation_hub",
      "alt": "Mockup of a spreadsheet automation hub: an incoming orders sheet with validation and sync status per row, synced with Google Sheets and a scheduled weekly report",
      "icon": "icons/spreadsheet_product_icon",
      "title": "Spreadsheet Automation Hub",
      "desc": "Bring data from forms, orders and files into one controlled spreadsheet workflow. Check entries, update Excel or Google Sheets and prepare recurring reports automatically.",
      "chips": [("fa-solid fa-file-import", "Import &amp; validate"),
                ("fa-solid fa-right-left", "Sync spreadsheets"),
                ("fa-solid fa-calendar-days", "Scheduled reports")],
      "w": 1100, "h": 367},
     {"image": "illustrations/document_processing_hub",
      "alt": "Mockup of a document processing hub: a list of invoices with extracted key fields and a confidence score for each, and a review queue of three items",
      "icon": "icons/document_processing_icon",
      "title": "Document Processing Hub",
      "desc": "Capture key details from invoices and documents, then send uncertain items to a person before approved data moves onward.",
      "chips": [("fa-solid fa-wand-magic-sparkles", "Extract fields"),
                ("fa-solid fa-user-check", "Review exceptions"),
                ("fa-solid fa-paper-plane", "Send approved data")],
      "w": 1100, "h": 507},
     {"image": "illustrations/workflow_approval_engine",
      "alt": "Mockup of a workflow and approvals tool: a purchase request in approval, with a routing rules tab and an approval queue showing finance and manager approvals and their due dates",
      "icon": "icons/workflow_approval_icon",
      "title": "Workflow &amp; Approval Engine",
      "desc": "Turn repeat requests into assigned tasks, approvals and reminders so each step has an owner and a visible status.",
      "chips": [("fa-solid fa-diagram-project", "Route requests"),
                ("fa-solid fa-circle-check", "Manage approvals"),
                ("fa-solid fa-bell", "Track every step")],
      "w": 1100, "h": 538},
     {"image": "illustrations/app_sync_integration_hub",
      "alt": "Mockup of an app sync dashboard: CRM, accounting, store and spreadsheet all showing as connected, above a log of sync runs with record counts and results",
      "icon": "icons/app_sync_icon",
      "title": "App Sync &amp; Integration Hub",
      "desc": "Keep selected records aligned across the tools a team already uses, with clear logs when a connection needs attention.",
      "chips": [("fa-solid fa-link", "Connect tools"),
                ("fa-solid fa-table-cells", "Map fields"),
                ("fa-solid fa-chart-simple", "Monitor syncs")],
      "w": 1100, "h": 588},
     {"image": "illustrations/multi_company_automation_platform",
      "alt": "Mockup of a multi-company automation platform: reusable automation templates beside a company switcher and a workspace panel showing users, automations and monthly usage",
      "icon": "icons/multi_company_icon",
      "title": "Multi-company Automation Platform",
      "desc": "Offer a repeatable workflow to several client businesses while keeping each company&rsquo;s data, users and rules separate.",
      "chips": [("fa-solid fa-layer-group", "Reusable templates"),
                ("fa-solid fa-building", "Separate workspaces"),
                ("fa-solid fa-chart-simple", "Usage overview")],
      "w": 1100, "h": 527},
   ],
 },
 # The three service blocks ("Workflow and data automation", "Document and
 # information processing", "AI assistants on your own information") were
 # removed at the owner's request.
 #
 # The hero's secondary button names its own target, because there are no
 # blocks left for it to jump to.
 "hero_cta_anchor": "deliverables",
 "blocks": [],
 "deliverables_h2": "Reduce the work your team repeats every day",
 "deliverables_p": "Four ordinary examples of work that usually does not need a person doing it by hand.",
 "deliverables": [
   ("fa-solid fa-inbox", "Enquiry Routing", "An enquiry arrives by form, email or WhatsApp. It is logged, categorised, assigned to the right person and acknowledged \u2014 without anyone watching an inbox."),
   ("fa-solid fa-file-invoice", "Document Processing", "Supplier invoices, delivery notes, filled-in forms. The details are extracted and put where they belong, with anything uncertain flagged for a person to check."),
   ("fa-solid fa-chart-column", "Recurring Reports", "The Monday figures that someone currently assembles from three systems, compiled on schedule and sent to the people who need them."),
   ("fa-solid fa-right-left", "Keeping Systems in Step", "A customer's details change in one tool and follow into the others, so nobody types the same address into three places."),
 ],
 "process_h2": "Map the task, test the automation, keep control",
 "process_p": "Automation is only useful if you can trust it, which means knowing what it does when something is unusual.",
 "process": [
   ("fa-solid fa-magnifying-glass", "Assess", "How the task runs now"),
   ("fa-solid fa-scale-balanced", "Choose", "Fixed rules or AI"),
   ("fa-solid fa-plug", "Integrate", "Connect the tools involved"),
   ("fa-solid fa-triangle-exclamation", "Exceptions", "Define the unusual cases"),
   ("fa-solid fa-user-check", "Human Review", "Approval before it commits"),
   ("fa-solid fa-play", "Run", "One workflow, in real use"),
   ("fa-solid fa-heart-pulse", "Monitor", "Alerts when it fails"),
 ],
 "related_h2": "Make automation work with your existing tools",
 "related_p": "Automation has to plug into something. These are what it usually plugs into.",
 "related": [
   ("fa-solid fa-table-columns", "Web Applications", "Where an automated step usually lives \u2014 the system holding the records it reads, updates and routes between people.", "service-web-applications.html"),
   ("fa-solid fa-code", "Custom Software", "When the tools in the chain have no usable connection between them, the bridge has to be built before anything can be automated across it.", "service-custom-software.html"),
   ("fa-solid fa-screwdriver-wrench", "Software Maintenance", "Automations depend on other people's systems. When a connected tool changes its interface, something silently stops \u2014 monitoring is how you find out.", "service-software-maintenance.html"),
 ],
 "cta_h2": "Tell us which task eats the most time",
 "cta_p": "Name one job your team repeats every week. We will tell you whether it can be automated, how, and whether it is worth doing.",
 "seo_title": "AI &amp; Business Process Automation | DeepAbi Innovations",
 "seo_desc": "Automate repeating work: enquiry routing, document processing, data synchronisation and AI-assisted checks, with people kept in control of decisions.",
 "keywords": "business automation Chennai, AI solutions Chennai, workflow automation Chennai, document processing automation, AI assistant development Chennai",
},
{
 "slug": "integrations",
 "name": "Integrations &amp; Modernisation",
 "plain": "Integrations and Software Modernisation",
 "h1": "Connect What You Run. Improve What You Already Own.",
 "lede": "Most businesses do not need another system. They need the ones they already pay for to talk to each other \u2014 and the software they already depend on to stop holding them back.",
 # Illustrative only. The artwork carries a readable AWS logo under "Cloud
 # Adoption"; AWS is already named in the DeepAbi technology stack, so it
 # reads as a migration target rather than an endorsement.
 "hero_img": ("integration_modernisation", "assets/images/services",
 "Illustration of an IT modernisation sequence: discovery and analysis, strategy and planning, migration and re-architecture, then cloud adoption", (480, 320)),
 "cta_primary": "Discuss an Integration",
 # The "Two problems that usually arrive together" intro and the three
 # service blocks below it were removed at the owner's request. The
 # illustrated "Who this is for", the two flows with their outcomes and
 # the planned product concepts now carry this page, and the shared chip
 # row and card grid are suppressed in build() because those sections
 # replace them.
 #
 # With no blocks, the hero's secondary button has no first block to jump
 # to, so it names its own target instead of pointing at a dead anchor.
 "hero_cta_anchor": "deliverables",
 # ---- Integration & Modernisation sections ----------------------------------
 # Transcribed from the two approved reference sheets. Rendered by
 # im_audience(), im_problems() and im_products() in build_site.py.
 #
 # Asset names carry their group folder because this page's artwork is nested
 # one level deeper than the usual <fmt>/<name> layout.
 #
 # NOTHING HERE IS A LAUNCHED PRODUCT. The five concepts are products DeepAbi
 # could build, not software anyone can buy and not work delivered for a
 # customer. The heading lede says so and every row carries a "Planned
 # concept" tag; keep both. Sample content inside the diagrams - Acme Ltd,
 # order references, the £45,320 balance - belongs to the picture and is not
 # a DeepAbi customer, figure or result.
 "im_folder": "assets/images/services/integration_and_modernisation",
 "im_audience": {
   "heading": "Who this is for",
   "lede": "For businesses that depend on existing software but need their tools and systems to work better together.",
   "items": [
     ("icons/separate_systems_icon", "Businesses using separate systems",
      "Orders, customers and accounts live in different tools."),
     ("icons/older_software_icon", "Teams relying on older software",
      "A useful system has become hard to update or maintain."),
     ("icons/platform_migration_icon", "Companies moving to new platforms",
      "Important data and workflows must survive the transition."),
     ("icons/manual_handoffs_icon", "Growing operations with manual handoffs",
      "Staff re-enter information when one system cannot talk to another."),
   ],
   "figure": ("illustrations/integration_systems_overview",
              "Diagram of an integration layer: CRM, inventory and accounting systems feeding a shared integration layer handling API integration, data mapping and sync, with a legacy system alongside the updated system it feeds",
              800, 521),
 },
 "im_problems": {
   "heading": "Problems this addresses",
   "lede": "Improve the tools your team already relies on, with a clear path from the old system to the new.",
   "flows": [
     ("Connect existing tools", "illustrations/connect_existing_tools",
      "Flow showing CRM, orders and accounting causing duplicate entry, then passing through API and data mapping to produce one trusted, synchronised record",
      800, 115),
     ("Modernise what works", "illustrations/modernise_what_works",
      "Flow showing a legacy system with fragile code and configuration, then careful update, data migration and validation, producing a maintained system",
      800, 104),
   ],
   "outcomes": [
     ("icons/connected_records_icon", "Disconnected data", "Connected records"),
     ("icons/automatic_updates_icon", "Repeated copying", "Automatic updates"),
     ("icons/modern_interface_icon", "Outdated interfaces", "Easier daily use"),
     ("icons/planned_migration_icon", "Risky changes", "Planned migration and testing"),
   ],
 },
 "im_products": {
   "heading": "Integration &amp; modernisation products we could build",
   "lede": "Concepts we could build for a business like yours. None of them is a finished product you can buy today, and none is work delivered for a customer.",
   "tag": "Planned concept",
   # Legacy System Bridge is deliberately absent: its illustration carries
   # "DeepAbi API Bridge" as the product brand inside something the page must
   # present as an unbuilt concept. The owner is supplying corrected artwork.
   # To restore it, drop this tuple back in third position:
   #   ("illustrations/legacy_system_bridge",
   #    "Diagram of a legacy system passing data through an API bridge that "
   #    "provides a secure connection and format conversion, into a modern system",
   #    "Legacy System Bridge",
   #    "Let older software share data with newer tools while valuable core "
   #    "functions stay in place. Modernise in manageable steps.",
   #    [("fa-solid fa-lock", "Secure API"),
   #     ("fa-solid fa-right-left", "Format conversion"),
   #     ("fa-solid fa-layer-group", "Gradual upgrade")], 640, 102),
   "products": [
     ("illustrations/store_accounting_connector",
      "Diagram of an online store's orders, refunds and payments mapped into an accounting ledger, with one payment held in an error queue for review",
      "Store-to-Accounting Connector",
      "Move store orders, refunds and payments into accounting without repeated exports. Review exceptions before records are posted.",
      [("fa-solid fa-cube", "Order &amp; refund sync"),
       ("fa-solid fa-diagram-project", "Field mapping"),
       ("fa-solid fa-triangle-exclamation", "Exception review")], 560, 105),
     ("illustrations/crm_erp_sync_kit",
      "Diagram of a CRM record and an ERP record kept in step, with a field mapping panel and a two-way sync health panel between them",
      "CRM-to-ERP Sync Kit",
      "Keep customer, product and order information consistent between sales and operations systems. See exactly what changed and when.",
      [("fa-solid fa-user", "Customer data"),
       ("fa-solid fa-cube", "Product records"),
       ("fa-solid fa-clock-rotate-left", "Sync history")], 560, 88),
     ("illustrations/data_migration_workbench",
      "Diagram of an old system database passing through a migration workbench that maps fields, validates data and reconciles results, into a new target platform",
      "Data Migration Workbench",
      "Prepare and move data from an older system to a new one. Find missing, duplicate or changed records before the switch.",
      [("fa-solid fa-table-cells", "Map fields"),
       ("fa-solid fa-circle-check", "Validate records"),
       ("fa-solid fa-scale-balanced", "Reconcile totals")], 560, 95),
     ("illustrations/integration_health_monitor",
      "Diagram of a connected systems panel listing five connected systems beside a log of integration runs from the last 24 hours, one of which failed and is flagged for review",
      "Integration Health Monitor",
      "Track whether data is moving correctly between systems. Diagnose failures and retry safely from one place.",
      [("fa-solid fa-clock-rotate-left", "Run history"),
       ("fa-solid fa-triangle-exclamation", "Alerts"),
       ("fa-solid fa-rotate", "Safe retries")], 800, 178),
   ],
 },
 "blocks": [],
 "deliverables_h2": "Stop paying people to move data by hand",
 "deliverables_p": "The work that turns a set of disconnected tools into something that behaves like one system.",
 "deliverables": [
   ("fa-solid fa-diagram-project", "Entered Once, Not Three Times", "A new order, enquiry or customer is captured in one place and appears in the others \u2014 so the copy-paste step between tools stops being somebody's job."),
   ("fa-solid fa-id-card", "One Version of a Record", "Where the same customer exists in several tools under slightly different names, one system becomes the source of truth and the rest follow it."),
   ("fa-solid fa-plug-circle-check", "Honest Feasibility First", "What is possible depends on what each system exposes. We check for an API, an export or database access before anything is promised \u2014 and say so when a connection cannot be built."),
   ("fa-solid fa-triangle-exclamation", "Visible Failures", "Syncs break: a service goes down, a field changes, a record is rejected. Failures are logged and surfaced rather than passing silently and being found a month later."),
   ("fa-solid fa-arrows-rotate", "Smallest Change That Works", "Modernisation starts with an assessment, not a rewrite. Often an upgrade, a replaced module or a hosting change removes the constraint at a fraction of the cost."),
   ("fa-solid fa-file-lines", "Documented Handover", "What was connected, how it is configured and what to check when something looks wrong \u2014 written down, so the knowledge is not only in our heads."),
 ],
 "deliverables_cols": 3,
 "process_h2": "Check what is possible, then connect it carefully",
 "process_p": "Data work is where integrations succeed or fail, so it gets its own step rather than being assumed.",
 "process": [
   ("fa-solid fa-magnifying-glass", "Audit", "What each system exposes"),
   ("fa-solid fa-sitemap", "Map", "Fields &amp; matching"),
   ("fa-solid fa-broom", "Clean", "Duplicates &amp; gaps"),
   ("fa-solid fa-code", "Build", "Connection &amp; error handling"),
   ("fa-solid fa-vial", "Rehearse", "Test on copied data"),
   ("fa-solid fa-right-left", "Cut Over", "With a way back"),
   ("fa-solid fa-heart-pulse", "Monitor", "Watch the first weeks"),
 ],
 "related_h2": "Where integration work usually leads",
 "related_p": "Connecting tools often exposes the next question \u2014 whether a step should be automated, or whether the process needs a system of its own.",
 "related": [
   ("fa-solid fa-robot", "AI &amp; Business Automation", "Once systems are connected, the repetitive steps between them \u2014 sorting, routing, extracting, summarising \u2014 become candidates for automation.", "service-ai-automation.html"),
   ("fa-solid fa-code", "Custom Business Software", "When the integration keeps propping up a process that no tool really fits, the honest answer is a system built around that process.", "service-custom-software.html"),
   ("fa-solid fa-screwdriver-wrench", "Maintenance &amp; Support", "Connections need looking after. APIs change, credentials expire, volumes grow \u2014 ongoing support keeps a sync from quietly failing.", "service-software-maintenance.html"),
   ("fa-solid fa-table-columns", "Web Applications", "When several connected tools are really one workflow, a single browser-based system can replace the lot.", "service-web-applications.html"),
 ],
 "related_cols": 4,
 "cta_h2": "Tell us which systems need to talk",
 "cta_p": "Name the tools involved and what gets retyped between them. We will check what each one exposes and tell you what is realistically connectable.",
 "seo_title": "System Integration &amp; Software Modernisation | DeepAbi",
 "seo_desc": "Connect business systems, integrate APIs, migrate and consolidate data, and modernise software you already depend on.",
 "keywords": "system integration Chennai, API integration Chennai, software modernisation Chennai, data migration Chennai, legacy software upgrade Chennai",
},
{
 "slug": "software-maintenance",
 "name": "Software Maintenance",
 "plain": "Software Maintenance",
 "h1": "Keeping Software Reliable, Secure and Improving",
 "lede": "Launch is the start. Browsers update, devices change, security issues surface and your own requirements move — maintenance is what keeps software useful through all of it.",
 "hero_img": ("cloud_maintenance", "assets/images/services",
 "Illustration of cloud hosting and maintenance: miniature engineers servicing server racks cabled to a glowing cloud", (480, 320)),
 "cta_primary": "Discuss Ongoing Support",
 "hero_cta_anchor": "who-this-is-for",
 "cm": {
   "illustrative": "Illustrative dashboard. Dates, statuses and figures are examples, not customer data.",

   "who_h2": "Who this is for",
   "who_lede": "For businesses whose cloud estate is already live and needs someone to keep "
               "looking after it, week after week.",
   "audience": [
     ("multiple_cloud_services", "Running several cloud services",
      "Hosting, storage, databases and SaaS spread across more than one provider, with "
      "no single place they are reviewed."),
     ("local_server_migration", "Moved off local servers",
      "Recently migrated from on-premise kit and still working out what routine care "
      "now looks like."),
     ("cloud_applications", "Live cloud applications",
      "Applications your business and customers rely on every day, where quiet "
      "degradation matters as much as outages."),
     ("routine_upkeep", "No routine upkeep in place",
      "Updates, backup checks and capacity reviews happen when someone remembers, "
      "rather than on a schedule."),
   ],
   "who_img": ("cloud_operations_illustration",
               "Illustration of a cloud environment under active maintenance, with "
               "connected services, monitoring and engineers at work"),

   "pr_h2": "Problems this addresses",
   "pr_lede": "What tends to go wrong when a cloud estate has no standing owner, and what "
              "ongoing maintenance puts in its place.",
   "problem_icon": "problem_warning",
   "pairs": [
     ("No clear view of health", "health_monitoring", "Health monitoring"),
     ("Backups never verified", "recovery_readiness", "Recovery readiness"),
     ("Updates done reactively", "planned_maintenance", "Planned maintenance"),
     ("Cloud spend unexplained", "cost_visibility", "Cost visibility"),
   ],
   "strip_img": ("cloud_status_strip",
                 "Status strip summarising cloud applications, backups, open alerts and "
                 "recent change history"),

   "manage_h2": "What we manage and maintain",
   "manage_lede": "Six standing areas of care, agreed with you and reviewed as your estate "
                  "changes.",
   "manage": [
     ("cloud_environments", "Cloud environments",
      "The accounts, networks and resources your services run on, kept tidy and documented.",
      ["Resource and account review", "Configuration kept current",
       "Environment documentation", "Provider settings and limits"]),
     ("applications_hosting", "Applications and hosting",
      "The hosting behind your websites and applications, including the routine updates "
      "they need to stay healthy.",
      ["Runtime and dependency updates", "Domains and certificates",
       "Deployment and rollback checks", "Performance review"]),
     ("backups_recovery", "Backups and recovery",
      "Backups that are scheduled, checked and shown to restore, rather than assumed "
      "to be working.",
      ["Scheduled backups", "Restore checks on a routine",
       "Retention agreed with you", "Findings reported, not buried"]),
     ("security_access", "Security and access",
      "Who can reach what, and keeping the patching and access review that goes with it.",
      ["Access and permission review", "Security patching",
       "Credential and key hygiene", "Changes recorded"]),
     ("monitoring_alerts", "Monitoring and alerts",
      "Checks on the things that matter to your business, with alerts routed to a person "
      "during agreed hours.",
      ["Agreed health checks", "Alerts routed to an owner",
       "Noise reduced over time", "Findings reviewed with you"]),
     ("cost_capacity", "Cost and capacity",
      "Keeping cloud spend explainable and capacity matched to what you actually use.",
      ["Spend reviewed against usage", "Idle resources identified",
       "Capacity and scaling advice", "Changes proposed, not imposed"]),
   ],

   "cycle_h2": "How the work continues",
   "cycle_lede": "Maintenance runs as a loop rather than a queue of tickets. Each pass "
                 "leaves the estate a little better documented than the last.",
   "cycle": [
     ("observe", "Observe", "Watch the agreed checks and see how the estate is behaving."),
     ("maintain", "Maintain", "Carry out the scheduled updates, backups and reviews."),
     ("respond", "Respond", "Pick up what the checks raise, and agree what to do about it."),
     ("improve", "Improve", "Make the small changes that reduce the next month's noise."),
   ],
   "ops_img": ("cloud_operations_dashboard",
               "Cloud operations dashboard showing service health, recent checks and the "
               "items currently open"),

   "seq_h2": "When something needs attention",
   "seq_lede": "A worked example of how one flagged item moves from a check to a recorded "
               "outcome. Nothing that changes your environment happens without your "
               "agreement.",
   "example_icon": "backup_check_alert",
   "example_title": "Example: a backup check is flagged",
   "example_text": "An overnight backup check completes but reports a warning. "
                   "It is picked up as an open item rather than left in a log.",
   "approval_label": "Your approval needed",
   "sequence": [
     ("detect", "Detect",
      "The scheduled check raises the warning and it becomes an open item with an owner.",
      False),
     ("investigate", "Investigate",
      "We establish what actually failed, what is affected and what the options are.",
      False),
     ("agree_action", "Agree action",
      "We set out the options and the trade-offs, and you decide which to take.",
      True),
     ("resolve", "Resolve",
      "The agreed fix is carried out and the check is run again to confirm the result.",
      False),
     ("record_review", "Record and review",
      "The cause, the action and the outcome are written down and picked up at the "
      "next review.",
      False),
   ],

   "see_h2": "What stays visible to you",
   "see_lede": "One shared view of the estate, so the state of your cloud is never "
               "something you have to ask for.",
   "see": [
     ("working_status", "What is working",
      "The checks that passed, and when they last ran."),
     ("attention_status", "What needs attention",
      "Open items, what they affect, and who holds them."),
     ("plan_changes", "Planned changes",
      "Scheduled maintenance and updates, before they happen."),
     ("review_completed", "Completed work",
      "What was done, when, and what it changed."),
   ],
   "maint_img": ("cloud_maintenance_dashboard",
                 "Cloud and maintenance dashboard showing system health, backup checks, "
                 "open issues, planned maintenance, recent changes and an activity timeline"),

   "start_h2": "How we start",
   "start_lede": "Four steps from first look to a maintenance routine that runs.",
   "start": [
     ("review_environment", "Review the environment",
      "We look at what you run today, where it runs, and what is already in place."),
     ("agree_scope", "Agree the scope",
      "We write down which systems are covered, what we own, and what stays with you."),
     ("set_maintenance_routines", "Set maintenance routines",
      "Checks, updates, backup verification and reviews are put on a schedule."),
     ("begin_ongoing_care", "Begin ongoing care",
      "The routine starts, and the observe, maintain, respond and improve loop runs."),
   ],
 },
 "blocks": [],
 "deliverables_h2": "Keep your software reliable as your business changes",
 "deliverables_p": "The work that keeps something built last year still working properly this year.",
 "deliverables": [
   ("fa-solid fa-bug", "Faults Fixed at the Cause", "Something is reported, reproduced and traced to why it happens \u2014 rather than patched at the surface and reported again next month."),
   ("fa-solid fa-rotate", "Compatibility Kept Current", "Browsers, phone operating systems and Windows all move. So do the libraries underneath your software. Keeping up is steady work, not an emergency."),
   ("fa-solid fa-shield-halved", "Security Patched, Not Deferred", "Known vulnerabilities in dependencies are applied and tested as they appear, and backups are verified rather than assumed."),
   ("fa-solid fa-gauge-high", "Performance as Data Grows", "A system that was quick with a thousand records is not automatically quick with a hundred thousand. Queries and indexes are tuned as volume builds."),
   ("fa-solid fa-circle-plus", "Small Improvements Worth Making", "Real use exposes the field everyone wants added and the screen that takes three clicks too many. These go in as ordinary maintenance work."),
 ],
 "deliverables_cols": 3,
 "process_h2": "Assess, prioritize, improve and monitor",
 "process_p": "Including for software somebody else built, where the code is in a reviewable state.",
 "process": [
   ("fa-solid fa-clipboard-check", "Assess", "Review what exists"),
   ("fa-solid fa-file-contract", "Agree Scope", "Coverage &amp; response"),
   ("fa-solid fa-list-ol", "Prioritise", "What matters first"),
   ("fa-solid fa-screwdriver-wrench", "Change", "Fix &amp; improve"),
   ("fa-solid fa-vial", "Test", "Before anything goes live"),
   ("fa-solid fa-heart-pulse", "Monitor", "Watch the result"),
   ("fa-solid fa-comments", "Review", "Check in periodically"),
 ],
 "related_h2": "When maintenance needs a larger next step",
 "related_p": "Most requests stay maintenance work. Occasionally one is genuinely a project \u2014 and it is worth saying so rather than stretching a support arrangement around it.",
 "related": [
   ("fa-solid fa-code", "Custom Software", "When a request is a new capability rather than a fix \u2014 a module the system never had \u2014 it is scoped and quoted as a piece of work, not absorbed quietly.", "service-custom-software.html"),
   ("fa-solid fa-table-columns", "Web Applications", "When a process has outgrown the spreadsheets and manual steps that maintenance keeps propping up, the honest answer is a system for it.", "service-web-applications.html"),
   ("fa-solid fa-mobile-screen", "Application Development", "When customers or field staff need the software away from a desk, and the current site is being stretched to cover a job it was not built for.", "service-web-applications.html"),
   ("fa-solid fa-code", "Custom Business Software", "When local files, attached hardware or working through an outage have become requirements that a browser-based system cannot meet.", "service-custom-software.html"),
 ],
 "related_cols": 4,
 "cta_h2": "Let\u2019s talk about your cloud setup",
 "cta_p": "Tell us what you run in the cloud today and who looks after it, and we will set out what ongoing maintenance would cover.",
 "seo_title": "Cloud Hosting &amp; Software Maintenance | DeepAbi Innovations",
 "seo_desc": "Ongoing care for software that is already live: hosting and certificates, security updates, monitoring, backup checks and planned improvements.",
 "keywords": "cloud hosting Chennai, software maintenance Chennai, website maintenance Chennai, application support Chennai, website hosting and support Chennai",
},
]


def build(s):
    intro = "\n        ".join(f"<p>{p}</p>" for p in s.get("intro", []))
    # The three shared sections. Audience and problem copy comes from
    # service_data.py; a service with no entry there simply omits those two
    # sections rather than showing an empty heading.
    _facts = SERVICE_FACTS.get(s["slug"], {})
    # icon_folder is set only for services with approved per-item icons; the
    # helpers ignore it when the data carries no icon names, so the other
    # service pages render exactly as before.
    _icons = _facts.get("icon_folder")
    # A service may opt into the showcase layout for these two sections. Those
    # renderers return complete top-level sections, so they are emitted beside
    # the other sections rather than nested inside the blocks container, and
    # _who/_problems are left empty so the old chip row and card grid are not
    # also printed - the content would otherwise appear twice.
    _showcase = _facts.get("sections_style") == "showcase"
    if _showcase:
        _who = _problems = ""
        _showcase_html = (
            audience_showcase(_facts.get("audience"),
                              _facts.get("audience_figure"), _icons)
            + before_after(_facts.get("before_after"), _icons))
        # The showcase sections carry their own vertical padding, and the last
        # of them is a tinted band, so the blocks below need their normal top
        # padding rather than butting up against the band's edge.
        _blocks_pad = ""
    else:
        _showcase_html = ""
        _blocks_pad = ' style="padding-top:0;"'
        _who = who_it_helps(_facts.get("audience"), icon_folder=_icons)
        _problems = problems_addressed(_facts.get("use_cases"), icon_folder=_icons)
    # Application Development and SaaS & Product Development each supply
    # their own "Who this is for" and "Problems this addresses" from approved
    # reference sheets, so the shared chip row and card grid are suppressed on
    # those two pages - printing both would state the same two things twice in
    # two different styles.
    _aa_folder = s.get("aa_folder")
    _aa_roles = aa_roles(s.get("aa_roles"), _aa_folder)
    _aa_audience = aa_audience(s.get("aa_audience"), _aa_folder)
    _aa_problems = aa_problems(s.get("aa_problems"), _aa_folder)
    _cis = cis_sections(s.get("cis"),
                        "assets/images/services/complete_it_services")
    _cm = cm_sections(s.get("cm"),
                      "assets/images/services/cloud_and_maintenance")
    _aa_products = aa_products(s.get("aa_products"), _aa_folder)

    _im_folder = s.get("im_folder")
    _im_audience = im_audience(s.get("im_audience"), _im_folder)
    _im_problems = im_problems(s.get("im_problems"), _im_folder)
    _im_products = im_products(s.get("im_products"), _im_folder)

    _sp_folder = s.get("sp_folder")
    _sp_audience = saas_audience(s.get("sp_audience"), _sp_folder)
    _sp_transformation = saas_transformation(s.get("sp_transformation"), _sp_folder)
    _sp_concepts = saas_concepts(s.get("sp_concepts"), _sp_folder)

    _ad_folder = s.get("ad_folder")
    _ad_overview = app_overview(s.get("ad_overview"), _ad_folder)
    _ad_audience = audience_architecture(s.get("ad_audience"), _ad_folder)
    _ad_examples = example_apps(s.get("ad_examples"), _ad_folder)
    _ad_problems = problem_solution_cards(s.get("ad_problems"), _ad_folder)
    # Pages with their own bespoke audience/problem sections suppress the
    # shared blocks, or the headings render twice. _cis and _cm were missing
    # here, which duplicated both headings on Cloud & Maintenance.
    if _ad_audience or _sp_audience or _im_audience or _aa_audience or _cis or _cm:
        _who = ""
    if _ad_problems or _sp_transformation or _im_problems or _aa_problems or _cis or _cm:
        _problems = ""
    # The planned-concept band. Only the Custom Software page carries one; the
    # helper returns "" for every other service, so nothing changes there.
    _concepts = concept_sections(
        s.get("concepts"), s.get("concepts_folder"),
        s.get("concepts_h2"), s.get("concepts_p"))
    # Buyer questions: present only for the slugs in BUYER_QUESTIONS, so a
    # service without a distinct practical concern gets no block at all.
    _bq = buyer_questions(BUYER_QUESTIONS.get(s["slug"], []))
    _ongoing = ongoing_support(SUPPORT_LINE.get(
        s["slug"], "Software needs attention after launch, whatever it was built for."))
    # A page may express its process either as the standard icon track lower
    # down, or - with "process_style": "track" - as the full four-stage
    # showcase built by _process_track() below.
    #
    # "process_after_hero" promotes that section into the slot directly below
    # the hero, replacing the intro/overview row. A page using it drops the
    # overview row and the lower process section entirely, so the process
    # appears exactly once.
    _after_hero = bool(s.get("process_after_hero"))

    def _process_track(eager):
        """The four-stage process, built as markup from individual artwork.

        Every word a visitor reads here - the eyebrow, the heading, the step
        numbers, the stage titles and descriptions, the TODAY / WITH A CUSTOM
        TOOL labels and the eight comparison cells - is real HTML. The twelve
        images are decorative (alt="") and sit beside the text they illustrate,
        so the section reflows, scales with the reader's font size, is
        selectable and indexable, and needs no second mobile rendering.

        This replaced a single 1900x828 graphic that carried all of that as
        pixels. That artwork could not be made readable on a phone without
        sideways panning, and none of its text existed in the document.

        The dotted connector between the stage badges is a decorative SVG. It
        is hidden below 1024px, where the stages stack and a horizontal
        connector would mean nothing.

        `eager` marks the first stage illustration as in-viewport when the
        section sits directly below the hero: it loads in the normal batch
        rather than being deferred, without claiming hero fetch priority.
        """
        folder = s["process_img_folder"]
        steps = []
        for i, (num, title, body, art) in enumerate(s["process_steps"]):
            pic = picture(art, "", 800, 533, folder, css_class="cp-stage-art",
                          loading=("eager" if (eager and i == 0) else "lazy"),
                          skip_formats=("jpg", "jpeg"))
            steps.append(
                '          <li class="cp-stage">\n'
                '            <span class="cp-stage-ico" aria-hidden="true">%s</span>\n'
                '            <span class="cp-stage-num" aria-hidden="true">%s</span>\n'
                '            <h3>%s</h3>\n'
                '            <p>%s</p>\n'
                '          </li>' % (pic, num, title, body))
        steps = "\n".join(steps)

        def _row(cls, label, cells):
            items = []
            for ic, txt in cells:
                pic = picture(ic, "", 160, 160, folder, css_class="cp-cell-art",
                              skip_formats=("jpg", "jpeg"))
                items.append(
                    '              <li class="cp-cell">\n'
                    '                <span class="cp-cell-ico" aria-hidden="true">%s</span>\n'
                    '                <span class="cp-cell-text">%s</span>\n'
                    '              </li>' % (pic, txt))
            return ('          <div class="cp-row %s">\n'
                    '            <p class="cp-row-label">%s</p>\n'
                    '            <ol class="cp-flow">\n%s\n'
                    '            </ol>\n'
                    '          </div>' % (cls, label, "\n".join(items)))

        today, better = s["process_example"]
        return (
            '      <div class="cp-block" data-reveal>\n'
            '        <div class="cp-head">\n'
            '          <p class="cp-eyebrow"><span>%s</span></p>\n'
            '          <h2>%s</h2>\n'
            '        </div>\n'
            '        <div class="cp-track">\n'
            '%s\n'
            '          <ol class="cp-stages">\n%s\n'
            '          </ol>\n'
            '        </div>\n'
            '        <div class="cp-compare">\n%s\n%s\n'
            '        </div>\n'
            '      </div>' % (
                s["process_eyebrow"], s["process_h2_sr"],
                CP_CONNECTOR, steps,
                _row("cp-today", today[0], today[1]),
                _row("cp-better", better[0], better[1])))

    # Slot 1: directly below the hero.
    if _after_hero:
        _overview_section = f'''  <div class="section cp-section">
    <div class="container">
{_process_track(True)}
    </div>
  </div>'''
    elif s.get("intro_h2") and (s.get("intro_img") or s["blocks"]):
        # The illustration normally comes from the first service block, so the
        # section cannot outlive them - unless the page names its own image
        # with "intro_img", which lets the intro stay when the blocks are
        # removed. A page with neither is left with no wrapper at all rather
        # than an empty .section, which would still print its vertical padding
        # and leave a visible gap.
        if s.get("intro_img"):
            _intro_name, _intro_folder, _intro_alt = s["intro_img"]
        else:
            _intro_name = s["blocks"][0][5]
            _intro_folder = s["blocks"][0][6]
            _intro_alt = s["blocks"][0][7]
        _overview_section = f'''  <div class="section">
    <div class="container detail-overview" data-reveal>
      <div>
        <h2 style="font-size:28px; margin-bottom:16px;">{s["intro_h2"]}</h2>
        {intro}
      </div>
      <div class="img-frame">
        {picture(_intro_name, _intro_alt, 560, 425, _intro_folder)}
      </div>
    </div>
  </div>'''
    else:
        _overview_section = ""

    # Slot 2: the usual process position, lower down. Omitted whole (not left as
    # an empty section, which would still print its vertical padding) when the
    # graphic has been promoted above.
    if _after_hero:
        _process_section_html = ""
    else:
        if s.get("process_style") == "track":
            _body = _process_track(False)
        else:
            _body = head(s["process_h2"], s.get("process_p")) + "\n" + process(s["process"])
        _process_section_html = f'''
  <div class="section">
    <div class="container">
{_body}
    </div>
  </div>
'''
    _hero = s["hero_img"]
    img, folder, alt = _hero[:3]
    hero_w, hero_h = _hero[3] if len(_hero) > 3 else (480, 400)
    blocks = "\n".join(
        service_block(a, e, t, d, items, im, ia, ic, folder=f, reverse=r,
                      visual_html=(_v[0] if _v else None)).replace("{cta}", s["cta_primary"])
        for a, e, t, d, items, im, f, ia, ic, r, *_v in s["blocks"])
    # The hero's secondary button normally jumps to the first block. A page
    # with no blocks must name its own target, or the link would point at an
    # anchor that is not on the page.
    _hero_anchor = s.get("hero_cta_anchor") or s["blocks"][0][0]
    # That wrapper holds the audience/problems sections and the blocks. When a
    # page has none of the three it is dropped whole: an empty .section still
    # prints its vertical padding, which is the gap this removal must not
    # leave behind.
    if _who or _problems or blocks:
        _blocks_section = f'''  <div class="section"{_blocks_pad}>
    <div class="container">
{_who}{_problems}
{blocks}
    </div>
  </div>
'''
    else:
        _blocks_section = ""

    # The deliverables band is normally tinted, and normally follows the
    # untinted blocks section. On a page whose blocks have been removed it can
    # end up directly after another tinted section, and two tinted sections in
    # a row merge into one flat band roughly 170px tall - which reads as the
    # hole left by whatever used to sit between them. So the tint is decided
    # by what actually precedes it rather than hardcoded.
    def _ends_tinted(html):
        opened = re.findall(r'<div class="section([^"]*)"', html)
        return bool(opened) and "section-alt" in opened[-1]

    _deliverables_cls = "section" if _ends_tinted(
        _ad_overview + _overview_section + _ad_audience + _ad_examples
        + _ad_problems + _sp_audience + _sp_transformation + _sp_concepts
        + _im_audience + _im_problems + _im_products
        + _aa_roles + _aa_audience + _aa_problems + _aa_products
        + _showcase_html + _blocks_section + _concepts
    ) else "section section-alt"

    body = f'''
  <div class="page-header page-header-gradient services-hero">
    <div class="hero-bg" aria-hidden="true">
      <div class="mesh-blob blob-1"></div>
      <div class="mesh-blob blob-2"></div>
    </div>
    <div class="container services-hero-grid">
      <div>
        {breadcrumb(s["name"])}
        <span class="eyebrow gold">{s["name"]}</span>
        <h1>{s["h1"]}</h1>
        <p>{s["lede"]}</p>
        <div class="services-hero-actions">
          <a href="contact.html" class="btn btn-accent btn-lg">{s["cta_primary"]} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
          <a href="#{_hero_anchor}" class="btn btn-secondary btn-lg services-hero-btn-outline">See What We Build</a>
        </div>
      </div>
      <div class="services-hero-visual">
        <div class="hero-visual-glow" aria-hidden="true"></div>
        {picture(img, alt, hero_w, hero_h, folder, eager=True)}
      </div>
    </div>
  </div>

{_ad_overview}{_overview_section}

{_ad_audience}{_ad_examples}{_ad_problems}{_sp_audience}{_sp_transformation}{_sp_concepts}{_im_audience}{_im_problems}{_im_products}{_aa_roles}{_aa_audience}{_aa_problems}{_aa_products}{_cis}{_cm}{_showcase_html}{_blocks_section}
{_concepts}  <div class="{_deliverables_cls}" id="deliverables">
    <div class="container">
{head(s["deliverables_h2"], s.get("deliverables_p"))}
{cards(s["deliverables"], s.get("deliverables_cols", 4))}
    </div>
  </div>

{_process_section_html}

  <div class="section section-alt">
    <div class="container">
{head(s["related_h2"], s.get("related_p"))}
{related(s["related"], s.get("related_cols", 3))}
    </div>
  </div>

{_ongoing}{_bq}  <div class="section">
    <div class="container">
      <div class="cta-section" data-reveal>
        <h2>{s["cta_h2"]}</h2>
        <p>{s["cta_p"]}</p>
        <a href="contact.html" class="btn btn-accent">{s["cta_primary"]} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      </div>
    </div>
  </div>
'''

    page(
        filename=f'service-{s["slug"]}.html',
        active="services",
        title=s["seo_title"],
        description=s["seo_desc"],
        extra_keywords=s["keywords"],
        body=body,
        extra_css=CSS + '\n<link rel="stylesheet" href="css/pages/service-detail.css">',
        schema=schema(s["plain"], s["seo_desc"].replace("&amp;", "and"), s["slug"]),
        body_class="hero-dark",
        # A service hidden from the public site keeps its page and its URL,
        # but asks search engines not to list it. "follow" is kept and
        # robots.txt still allows the page, so the directive can be read.
        noindex=not is_service_public(s["slug"]),
    )


# ---------------------------------------------------------------------------
# Buyer questions, per service page.
#
# Rules these answers follow, and must keep following:
#   * No promise about an outcome, a ranking, a response time, an uptime
#     figure or a price. Describe how the work is done, not what it achieves.
#   * No claim of clients, offices or delivered projects outside what the
#     Projects page already evidences.
#   * Each page answers a concern that is distinct to it. A question that
#     would read the same on three pages belongs on none of them.
#   * No FAQPage structured data. These are page content.
# A service absent from this table simply gets no question block.
# ---------------------------------------------------------------------------
BUYER_QUESTIONS = {
 "custom-software": [
  ("How is this different from buying off-the-shelf software?",
   "A product is built around assumptions about how work is done. That fits when your process matches those assumptions and becomes expensive in workarounds when it does not. Custom software is worth considering when the mismatch is the problem &mdash; when the real process lives in spreadsheets, email threads and what one person remembers."),
  ("We only have spreadsheets and email. Is that enough to start from?",
   "Those are the specification. The columns people added, the files they keep separately and the steps they do by hand describe the process more accurately than a document written afterwards. Scoping usually starts by going through them."),
  ("What happens to the data we already hold?",
   "Where existing records need to move into the new system, that migration is assessed and scoped in its own right rather than left to the end &mdash; what moves, what is archived, and what has to be cleaned first. Not every project needs it. When one does, the existing data is usually messier than anyone expects."),
  ("Are the concepts shown on this page working products?",
   "No. The eight sections on this page are illustrative concepts that show how an interface for that kind of work could be organised. They are not launched products and not client deliveries. The one delivered client project on this site is on the Projects page."),
 ],
 "ai-automation": [
  ("Will this replace the people doing the work now?",
   "That is not how these are scoped. Automation handles the routine, repetitive part &mdash; the retyping, the routing, the status updates. AI helps interpret what came in. Decisions that matter stay with people, and a review step is built in where the outcome needs judgement."),
  ("Do you need our data to train a model?",
   "Usually not. Most of the work on this page is rules applied to information you already receive, with a language model used only to read or classify it where that genuinely helps. Whether anything is trained, and on what, is a decision made explicitly during scoping rather than assumed."),
  ("What happens when the automation gets something wrong?",
   "Scoping covers the failure case as well as the normal one: what the system does when it cannot decide, who is told, and where the request goes instead. An automation without a defined fallback moves a problem rather than solving it."),
 ],
 "integrations": [
  ("Do we have to replace the systems we already run?",
   "Often not. Integration work connects what you already use so information moves between those systems instead of being retyped, and for most systems that is enough. Whether one can stay depends on its condition and what it allows: software that cannot expose its data, or is no longer supported, may need replacing. That is assessed before the work is quoted."),
  ("What if a system has no API?",
   "That is common with older software, and it changes the approach rather than ruling the work out. Scheduled file exchange, database-level access or a scripted export are all routes. Which is appropriate depends on what the system allows and how current the data has to be, so it is assessed before the work is quoted."),
  ("Who looks after the connection once it is running?",
   "A connection is not a one-off build, so who watches it is decided before it goes live. That means agreeing what counts as a failure, how it is noticed, who is told and how quickly it is looked at. Those terms sit in a support arrangement rather than being left to whoever notices first."),
 ],
 "saas-products": [
  ("What is the difference between an MVP and a first release?",
   "An MVP exists to test whether the problem and the proposed solution match, with the smallest build that answers that honestly. A first release is built to be used continuously and has to account for accounts, billing, support and the cost of changing things later. Deciding which one you are building, and saying so, avoids a first release that was quietly scoped as a prototype."),
  ("How do you handle multiple customers on one platform?",
   "Keeping each customer's data separated is an architectural decision taken at the start, not a feature added later, because changing it afterwards touches everything. The approach is set out during scoping along with what it means for onboarding and for support."),
  ("Are the products shown on this page live services?",
   "No. They are design concepts, included to show how a product of that kind can be structured and what decisions it forces early. Nothing on this page is a running service or work delivered for a client. The one project DeepAbi has delivered and launched is on the Projects page."),
 ],
 "complete-it-services": [
  ("Is this the same as hiring staff or using contractors?",
   "No. It is a standing arrangement for defined day-to-day responsibilities, which are written down before the service starts. We work alongside an internal team or take agreed areas on, but the scope is the agreement rather than a number of hours or seats."),
  ("What is inside the scope, and what is not?",
   "That is settled in writing at the outset and is specific to the arrangement &mdash; which systems are covered, which requests are handled, and what is treated as a separate project. Anything outside the agreed scope is quoted as its own piece of work rather than absorbed quietly."),
  ("Do you provide round-the-clock cover?",
   "Not as a blanket offer. Coverage hours and how urgent issues are handled are agreed per arrangement, because committing to cover that has not been staffed and tested is a promise that fails exactly when it matters."),
 ],
 "software-maintenance": [
  ("What does maintenance cover, and what is charged separately?",
   "It covers fixes, dependency and security updates, performance work and small improvements. Larger pieces of work &mdash; a new module, a redesign, a significant change in how something behaves &mdash; are scoped and quoted on their own, so routine upkeep and new development do not get confused with each other."),
  ("Do you offer monitoring and an uptime guarantee?",
   "Monitoring is set up where it is useful and is part of what gets agreed. An uptime figure is not offered as a blanket guarantee: it depends on the hosting, the application and what has actually been provisioned, so stating a number before any of that is known would be meaningless."),
  ("Can you take over software somebody else built?",
   "Often, yes, but it starts with reading the code, dependencies and deployment setup rather than with a quote. What that review finds decides whether the sensible next step is maintenance, targeted repair work or a staged replacement."),
 ],
}

SUPPORT_LINE = {
 "ai-automation": "An automation is only useful while it keeps running: the systems it touches change, and the rules it follows need revisiting as the business does.",
 "custom-software": "A system built for your process needs to keep pace with it \u2014 real use always exposes the field everyone wants and the step that takes one click too many.",
 "integrations": "Connections need looking after more than most software: APIs change, credentials expire and volumes grow until a sync that worked quietly starts failing quietly.",
 "web-applications": "Browser-based systems sit on dependencies that move constantly, and the data behind them grows in ways the first version did not anticipate.",
 "mobile-applications": "Mobile platforms move on a schedule of their own: operating system releases and store requirements arrive whether or not the app is being changed.",
 "desktop-applications": "Installed software has to keep working through operating system updates, driver changes and the hardware it talks to being replaced.",
 "saas-products": "A platform serving many customers needs steady attention to performance, security and the upgrades that keep it supportable.",
 "software-maintenance": "This page is the support arrangement itself \u2014 what follows describes how it is scoped.",
}

for _s in SERVICES:
    build(_s)
