import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_site import (page, picture, SERVICE_REGISTRY, WEBSITE_ONLY_MODE,
                        EMAIL, EMAIL_SECONDARY, PHONE_1_DISPLAY, PHONE_1_TEL,
                        PHONE_2_DISPLAY, PHONE_2_TEL, WHATSAPP_URL)

SCHEMA = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.deepabi.com/"},
    {"@type": "ListItem", "position": 2, "name": "Contact", "item": "https://www.deepabi.com/contact.html"}
  ]
}
</script>'''

# The selector offers only what is publicly on sale. The full set of
# service labels stays in SERVICE_REGISTRY (scripts/build_site.py) and the
# website breakdown stays in WEBSITE_ENQUIRY_OPTIONS below, so restoring a
# service restores its option automatically.
WEBSITE_ENQUIRY_OPTIONS = [
    "Website Development",
    "Landing Page",
    "Corporate / Business Website",
    "Portfolio Website",
    "Website Maintenance",
    "Website SEO",
    "Website Performance Optimization",
    "Other Website Enquiry",
]

if WEBSITE_ONLY_MODE:
    _options = WEBSITE_ENQUIRY_OPTIONS
else:
    # Several registry entries deliberately share a contact label (both the
    # website and web-application services route to "Website or Web
    # Application"), so duplicates are removed while keeping registry order.
    _seen = set()
    _options = []
    for _s in SERVICE_REGISTRY:
        if not _s["public"] or _s["contact"] in _seen:
            continue
        _seen.add(_s["contact"])
        _options.append(_s["contact"])
    _options.append("Not sure &mdash; help me scope it")

service_options = "\n".join(
    ['                <option value="" disabled selected>Select a service</option>'] +
    ['                <option>%s</option>' % o for o in _options])

# The response-time card states a commitment that has not been confirmed, so it
# is held here rather than deleted; restoring it is a one-line change once the
# commitment is confirmed. The former "Free Consultation - 30-minute scoping
# call, no obligation" card has been removed outright rather than held, because
# it advertised an offer DeepAbi has not confirmed; a neutral "Project
# Enquiries" card below now occupies that slot and promises nothing. While the flag is False the markup is simply
# not emitted - the info column is a stack of rows, so the remaining rows close
# up and no empty space is left behind.
SHOW_UNCONFIRMED_COMMITMENT_CARDS = False

UNCONFIRMED_COMMITMENT_CARDS = """          <div class="contact-info-row">
            <div class="ic"><i class="fa-solid fa-clock" aria-hidden="true"></i></div>
            <div><h2 class="contact-info-title">Response Time</h2><p>Within 1 business day</p></div>
          </div>
"""

unconfirmed_cards = UNCONFIRMED_COMMITMENT_CARDS if SHOW_UNCONFIRMED_COMMITMENT_CARDS else ""

body = f'''
  <div class="page-header ph-split" id="contact-hero">
    <!-- The decorative mesh-blob backdrop was removed here. .hero-bg /
         .mesh-blob are defined only in css/pages/home.css and
         css/pages/services.css, neither of which this page loads, so the
         markup rendered three empty, style-less divs and nothing else.
         To bring the effect back, move those rules into css/common.css
         rather than re-adding the markup here. -->
    <div class="container ph-split-grid">
      <div class="ph-copy">
        <span class="eyebrow cyan">Contact</span>
        <h1>Let&rsquo;s Build Your <span class="ph-grad">Digital Future</span></h1>
        <p>Tell us what you would like to build, automate, connect or improve.</p>
        <div class="ph-actions">
          <a href="#contactForm" class="btn btn-accent">Start Your Project <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
          <a href="https://wa.me/918946097125" class="btn btn-secondary" target="_blank" rel="noopener noreferrer">
            <i class="fa-brands fa-whatsapp" aria-hidden="true"></i> Chat on WhatsApp</a>
        </div>
      </div>
      <div class="ph-art">
        <!-- Decorative only. The image depicts a form; the real, working form
             is further down this page. aria-hidden keeps assistive technology
             from announcing illustrated field labels as if they were inputs. -->
        {picture("deepabi-contact-hero-art", "", 1400, 933,
                 "assets/images/contact", css_class="ph-art-img ph-art-decor", eager=True)}
      </div>
      <ul class="ph-contact-methods">
        <li><i class="fa-solid fa-envelope" aria-hidden="true"></i>
          <a href="mailto:hello@deepabi.com">hello@deepabi.com</a></li>
        <li><i class="fa-solid fa-phone" aria-hidden="true"></i>
          <a href="tel:+918946097125">+91 89460 97125</a></li>
        <li><i class="fa-brands fa-whatsapp" aria-hidden="true"></i>
          <a href="https://wa.me/918946097125" target="_blank" rel="noopener noreferrer">Chat on WhatsApp</a></li>
      </ul>
    </div>
  </div>

  <div class="section" style="padding-bottom:0;">
    <div class="container contact-grid">
      <div data-reveal>
        <form id="contactForm" novalidate>
          <div class="form-row">
            <div class="form-field">
              <label for="cf-name">Name</label>
              <input type="text" id="cf-name" name="name" placeholder="Your full name" required autocomplete="name">
            </div>
            <div class="form-field">
              <label for="cf-email">Email</label>
              <input type="email" id="cf-email" name="email" placeholder="you@company.com" required autocomplete="email">
            </div>
          </div>
          <div class="form-row">
            <div class="form-field">
              <label for="cf-phone">Phone</label>
              <input inputmode="tel" type="tel" id="cf-phone" name="phone" placeholder="Phone number with country code" autocomplete="tel">
            </div>
            <div class="form-field">
              <label for="cf-service">Service Required</label>
              <select id="cf-service" name="service" required>
{service_options}
              </select>
            </div>
          </div>
          <div class="form-field">
            <label for="cf-message">Message</label>
            <textarea id="cf-message" name="message" rows="5" placeholder="What would you like to build, automate, connect or improve?" required></textarea>
          </div>
          <button type="submit" class="btn btn-accent" style="width:100%;">Compose Enquiry Email <i class="fa-solid fa-paper-plane" aria-hidden="true"></i></button>
          <p class="form-note">This opens your own email app with the details filled in, addressed to <a href="mailto:{EMAIL}">{EMAIL}</a> &mdash; nothing is sent until you send it. Prefer to skip the form? Email, call or WhatsApp us directly using the details alongside.</p>
          <p class="form-note">We use what you send only to answer your enquiry, and we don't share your details with third parties.</p>
        </form>
      </div>

      <div data-reveal>
        <div class="contact-info-card">
          <div class="contact-info-row">
            <div class="ic"><i class="fa-solid fa-location-dot" aria-hidden="true"></i></div>
            <div><h2 class="contact-info-title">Office</h2><p>Mogappair, Chennai - 37,<br>Tamil Nadu, India</p><p>This is where we are based. We take on projects from businesses across Chennai, elsewhere in India and overseas, worked remotely with agreed check-ins.</p><p><a class="inline-link" href="services.html">See everything we build, connect and support</a></p></div>
          </div>
          <div class="contact-info-row">
            <div class="ic"><i class="fa-solid fa-envelope" aria-hidden="true"></i></div>
            <div><h2 class="contact-info-title">Email</h2><a href="mailto:{EMAIL}">{EMAIL}</a><br><span class="contact-email-role">Technical</span> <a href="mailto:{EMAIL_SECONDARY}">{EMAIL_SECONDARY}</a></div>
          </div>
          <div class="contact-info-row">
            <div class="ic"><i class="fa-solid fa-phone" aria-hidden="true"></i></div>
            <div><h2 class="contact-info-title">Phone</h2><a href="tel:{PHONE_1_TEL}">{PHONE_1_DISPLAY}</a><br><a href="tel:{PHONE_2_TEL}">{PHONE_2_DISPLAY}</a></div>
          </div>
          <div class="contact-info-row">
            <div class="ic"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i></div>
            <div><h2 class="contact-info-title">WhatsApp</h2><a href="{WHATSAPP_URL}" target="_blank" rel="noopener noreferrer">Chat with us</a></div>
          </div>
{unconfirmed_cards}
          <div class="contact-info-row">
            <div class="ic"><i class="fa-solid fa-comments" aria-hidden="true"></i></div>
            <div><h2 class="contact-info-title">Project Enquiries</h2><p>Tell us what the work involves and we will talk through scope, approach and what it would take.</p></div>
          </div>
          <div class="contact-info-row">
            <div class="ic"><i class="fa-solid fa-share-nodes" aria-hidden="true"></i></div>
            <div>
              <h2 class="contact-info-title">Follow Us</h2>
              <div class="footer-social" style="margin-top:10px;">
                <a href="https://www.instagram.com/deepabi_innovations/" target="_blank" rel="noopener noreferrer" aria-label="DeepAbi Innovations on Instagram"><i class="fa-brands fa-instagram" aria-hidden="true"></i></a>
                <a href="https://www.facebook.com/profile.php?id=61593491164948" target="_blank" rel="noopener noreferrer" aria-label="DeepAbi Innovations on Facebook"><i class="fa-brands fa-facebook-f" aria-hidden="true"></i></a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- ============ FULL-WIDTH MAP ============ -->
  <div class="section">
    <div class="container">
      <div class="map-section" data-reveal>
        <div class="map-embed">
          <!-- Fallback behind the iframe. A blocked, failed or third-party
               restricted Google Maps embed previously left a 574px empty
               panel; the address and a direct link now sit underneath, so the
               area always carries something useful. The iframe paints over
               this when it does load. -->
          <div class="map-fallback">
            <i class="fa-solid fa-location-dot" aria-hidden="true"></i>
            <strong>Mogappair, Chennai &ndash; 37</strong>
            <span>Tamil Nadu, India</span>
          </div>
          <iframe
            src="https://www.google.com/maps?q=Mogappair,+Chennai,+Tamil+Nadu,+India&output=embed"
            title="DeepAbi location on Google Maps — Mogappair, Chennai, Tamil Nadu"
            loading="lazy"
            referrerpolicy="no-referrer-when-downgrade"
            allowfullscreen
          ></iframe>
        </div>
          <p class="map-actions">
            <a class="btn btn-secondary map-link"
               href="https://www.google.com/maps/search/?api=1&amp;query=Mogappair%2C+Chennai%2C+Tamil+Nadu%2C+India"
               target="_blank" rel="noopener noreferrer">
              <i class="fa-solid fa-map-location-dot" aria-hidden="true"></i>
              Open in Google Maps
              <span class="sr-only">(opens in a new tab)</span>
            </a>
          </p>
      </div>
    </div>
  </div>
'''

page(
    # drives the small-screen rule that hides the duplicate floating
    # contact launcher over this page's own form controls
    body_class="page-contact hero-dark",
    filename="contact.html",
    active="contact",
    title="Contact DeepAbi Innovations | Software Company in Chennai",
    description="Talk to DeepAbi about a website, store, business software, app or automation project. Based in Mogappair, Chennai; open to work across India and overseas.",
    extra_keywords="contact software company Chennai, website development enquiry Chennai, "
                   "software developers Mogappair, hire software developers Chennai",
    body=body,
    extra_css='<link rel="stylesheet" href="css/pages/contact.css">',
    extra_js='<script src="js/pages/contact.js"></script>',
    schema=SCHEMA,
)
