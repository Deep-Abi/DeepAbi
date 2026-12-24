"""Retired URL stubs.

Some URLs have been superseded but must not simply vanish: existing links,
bookmarks and any indexed copy should land on the page that replaced them
rather than on a 404. This script overwrites each retired file with a small
redirect stub.

Retired pages are deliberately NOT built through build_site.page(): they need
no nav, footer, CSS or JS, and they must not be indexed. Each emits a bare
document with noindex, a canonical pointing at the real page, a meta refresh,
a visible link for anyone with JavaScript and refresh disabled, and a
scripted replace() so the old URL does not pile up in browser history.

Retired pages are also kept out of sitemap.xml (see build_legal_and_seo.py) -
a stub should be followed, not advertised.

The files cannot be deleted from here; deletion is done by hand on the
server/repo. Overwriting them with a stub is the safe equivalent, and is
better for SEO than removing them while inbound links may still exist.

(The module keeps its original name: it began as the builder for the single
service-detail.html stub and is now the builder for all of them.)
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# (retired file, destination file, <title>, link text)
RETIRED = [
    ("service-detail.html",
     "service-website-development.html",
     "Website Development | DeepAbi Innovations",
     "Website Development"),

    # "Consulting, Design & QA" was renamed and repositioned as "Complete IT
    # Services". The registry slug changed with it, so build_service_pages.py
    # began writing service-complete-it-services.html and stopped touching this
    # file - leaving a page that nothing linked to, that was absent from the
    # sitemap, and that still declared "index, follow" with a self-canonical.
    # Indexed on its own it would have competed with the page that replaced it
    # while advertising a service name no longer offered.
    ("service-consulting-design-qa.html",
     "service-complete-it-services.html",
     "Complete IT Services | DeepAbi Innovations",
     "Complete IT Services"),
]

STUB = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<meta name="robots" content="noindex, follow" />
<link rel="canonical" href="https://www.deepabi.com/{target}" />
<meta http-equiv="refresh" content="0; url={target}" />
<link rel="icon" type="image/png" sizes="32x32" href="assets/images/logos/favicon-32.png" />
<style>
  body {{ margin:0; min-height:100vh; display:flex; align-items:center; justify-content:center;
         font-family:system-ui,-apple-system,'Segoe UI',sans-serif; background:#F8FAFC; color:#111827; }}
  .r {{ text-align:center; padding:32px; }}
  a {{ color:#5B21B6; font-weight:600; }}
</style>
</head>
<body>
  <div class="r">
    <p>This page has moved.</p>
    <p><a href="{target}">Continue to {label}</a></p>
  </div>
  <script>window.location.replace("{target}");</script>
</body>
</html>
'''

for filename, target, title, label in RETIRED:
    # A stub is only meaningful if the page it points at actually exists.
    # Writing one that redirects to a 404 would be worse than leaving the old
    # page in place, so fail loudly instead.
    destination = os.path.join(ROOT, target)
    if not os.path.exists(destination):
        raise FileNotFoundError(
            f"{filename} would redirect to {target}, which does not exist. "
            f"Build the destination page first.")

    with open(os.path.join(ROOT, filename), "w", encoding="utf-8") as f:
        f.write(STUB.format(target=target, title=title, label=label))
    print(f"{filename} -> redirect stub -> {target}")
