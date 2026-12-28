#!/usr/bin/env python3
"""Build the DeepAbi site into a clean, deployable dist/ folder.

Run from anywhere:

    python3 scripts/build.py

What it does, in order:

  1. Runs the ten page builders in the order docs/BUILD.md documents. Any
     builder that fails stops the build - a partial site is worse than no
     site, because a stale page looks fine and is silently out of date.
  2. Empties dist/ and copies in only the files a browser asks for: the
     generated HTML, the stylesheets and scripts those pages actually load,
     the images those pages actually reference, and the four public files at
     the root (robots.txt, sitemap.xml, site.webmanifest, favicon.ico if it
     ever moves to the root).
  3. Resolves every local reference in the built pages and fails if one of
     them points at a file that is not in dist/. A broken image found here
     costs nothing; found after deploying it costs a redeploy.

Deliberately NOT copied: .git/, Claude outputs/, reports/, docs/, scripts/,
*.md, *.ps1, LICENSE, and any image that no page references. The exclusion
is by allowlist, not denylist - nothing reaches dist/ unless this script put
it there on purpose, so a new working folder added later cannot leak into a
deployment by being forgotten here.

Why only referenced images: the asset tree carries source and superseded
artwork that no page uses. Shipping it inflates every deployment and
publishes work that was never meant to be public. CSS and JS contain no
url() or asset path of any kind (the build asserts this), so scanning the
HTML and the webmanifest finds every reference there is.

Cloudflare Pages settings this expects:
    Build command:        python3 scripts/build.py
    Build output directory: dist
    Root directory:       /
"""

from __future__ import annotations

import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES_DIR = ROOT / "scripts" / "pages"
DIST = ROOT / "dist"

# The documented build order (docs/BUILD.md). Shared pages first, then the
# pages that depend on the service registry, then the sitemap and robots.
BUILDERS = [
    "build_home",
    "build_about",
    "build_contact",
    "build_projects",
    "build_technologies",
    "build_services",
    "build_website_development",
    "build_service_pages",
    "build_service_detail",
    "build_legal_and_seo",
]

# Public files at the project root that are served as-is. Missing optional
# ones are skipped; missing required ones fail the build.
ROOT_PUBLIC_REQUIRED = ["robots.txt", "sitemap.xml", "site.webmanifest"]
ROOT_PUBLIC_OPTIONAL = ["favicon.ico", "_headers", "_redirects", "_routes.json"]

# Nothing from these may ever appear in dist/. The build copies by allowlist,
# so this list is a second, explicit check rather than the mechanism.
FORBIDDEN_IN_DIST = [
    ".git", "Claude outputs", "reports", "docs", "scripts",
    ".md", ".ps1", ".py", ".zip", ".bak", ".log", "LICENSE",
    ".venv", "__pycache__", "node_modules", ".DS_Store", "Thumbs.db",
]

SITE_HOSTS = ("https://www.deepabi.com", "http://www.deepabi.com",
              "https://deepabi.com", "http://deepabi.com")


def log(msg: str = "") -> None:
    print(msg, flush=True)


def fail(msg: str) -> "None":
    log("")
    log(f"BUILD FAILED: {msg}")
    sys.exit(1)


# ---------------------------------------------------------------------------
# 1. Generate the pages
# ---------------------------------------------------------------------------

def run_builders() -> None:
    log("1/4  Running page builders")
    for name in BUILDERS:
        script = PAGES_DIR / f"{name}.py"
        if not script.exists():
            fail(f"builder missing: {script.relative_to(ROOT)}")
        proc = subprocess.run(
            [sys.executable, script.name],
            cwd=PAGES_DIR, capture_output=True, text=True,
        )
        if proc.returncode != 0:
            log(proc.stdout[-2000:])
            log(proc.stderr[-2000:])
            fail(f"{name}.py exited {proc.returncode}")
        log(f"       ok  {name}")


# ---------------------------------------------------------------------------
# 2. Work out what the built pages actually reference
# ---------------------------------------------------------------------------

ATTR_RE = re.compile(
    r'(?:href|src)\s*=\s*"([^"]+)"|srcset\s*=\s*"([^"]+)"',
    re.I,
)

# content="..." is scanned only on the social-image tags. Scanning every
# content attribute swept up meta descriptions and the keywords list, which
# are prose, not paths - one of them was long enough to blow past the
# filesystem's filename limit when probed with is_file().
OG_IMAGE_RE = re.compile(
    r'<meta[^>]+(?:property|name)\s*=\s*"(?:og:image|twitter:image)[^"]*"'
    r'[^>]*content\s*=\s*"([^"]+)"'
    r'|<meta[^>]+content\s*=\s*"([^"]+)"[^>]*'
    r'(?:property|name)\s*=\s*"(?:og:image|twitter:image)[^"]*"',
    re.I,
)

# A reference has to look like a file before the build will probe the disk
# for it: no spaces, a sane length, and an extension we actually serve.
SERVABLE_EXT = (
    ".html", ".css", ".js", ".xml", ".txt", ".json", ".webmanifest", ".ico",
    ".avif", ".webp", ".png", ".jpg", ".jpeg", ".gif", ".svg",
    ".woff", ".woff2", ".ttf", ".otf", ".eot", ".mp4", ".webm", ".pdf",
)


def to_local(ref: str) -> str | None:
    """Turn one HTML reference into a project-relative path, or None.

    Returns None for anything that is not a local file: external URLs, mail
    and phone links, in-page anchors, protocol-relative URLs and data URIs.
    Absolute links to the site's own domain are mapped back to local paths,
    because og:image and the canonical tags are written that way.
    """
    ref = html.unescape(ref).strip()
    if not ref:
        return None
    for host in SITE_HOSTS:
        if ref.startswith(host):
            ref = ref[len(host):] or "/index.html"
            break
    else:
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", ref) or ref.startswith("//"):
            return None  # http:, mailto:, tel:, data:, protocol-relative
    if ref.startswith("#"):
        return None
    ref = ref.split("#", 1)[0].split("?", 1)[0]
    if not ref:
        return None
    ref = ref.lstrip("/")
    if not ref or ref.endswith("/"):
        return None
    if len(ref) > 180 or any(c in ref for c in ' \t\n"<>|'):
        return None
    if not ref.lower().endswith(SERVABLE_EXT):
        return None
    norm = os.path.normpath(ref).replace("\\", "/")
    if norm.startswith(".."):
        return None  # never reach outside the project
    return norm


def references_in_html(text: str) -> set[str]:
    found: set[str] = set()
    for m in OG_IMAGE_RE.finditer(text):
        local = to_local(m.group(1) or m.group(2) or "")
        if local:
            found.add(local)
    for m in ATTR_RE.finditer(text):
        plain, srcset = m.group(1), m.group(2)
        if plain:
            local = to_local(plain)
            if local:
                found.add(local)
        if srcset:
            for candidate in srcset.split(","):
                url = candidate.strip().split()[0] if candidate.strip() else ""
                local = to_local(url)
                if local:
                    found.add(local)
    return found


def collect() -> tuple[list[str], set[str], set[str]]:
    """Return (page filenames, asset paths, code paths) that must ship."""
    log("")
    log("2/4  Scanning built pages for references")

    pages = sorted(p.name for p in ROOT.glob("*.html"))
    if "index.html" not in pages:
        fail("no index.html was generated")

    # CSS and JS must stay free of asset references for the scan to be
    # complete. If that ever changes, the build says so instead of quietly
    # shipping a page with a missing background image.
    for css in list(ROOT.glob("css/**/*.css")):
        if re.search(r"url\(\s*['\"]?(?!data:)[^)]+\)", css.read_text(encoding="utf-8")):
            fail(f"{css.relative_to(ROOT)} contains a url() reference; "
                 "teach build.py to scan CSS before shipping it")
    for js in list(ROOT.glob("js/**/*.js")):
        if "assets/" in js.read_text(encoding="utf-8"):
            fail(f"{js.relative_to(ROOT)} references assets/; "
                 "teach build.py to scan JS before shipping it")

    refs: set[str] = set()
    for name in pages:
        refs |= references_in_html((ROOT / name).read_text(encoding="utf-8"))

    # The webmanifest names icons that no page links directly.
    manifest = ROOT / "site.webmanifest"
    if manifest.exists():
        data = json.loads(manifest.read_text(encoding="utf-8"))
        for icon in data.get("icons", []):
            local = to_local(icon.get("src", ""))
            if local:
                refs.add(local)

    assets = {r for r in refs if r.startswith("assets/")}
    code = {r for r in refs if r.startswith(("css/", "js/"))}
    other = refs - assets - code - set(pages)
    # Anything else that exists on disk and is not a page: keep it only if it
    # is one of the known root public files. Everything else is ignored (it
    # is almost always a meta value that merely looked like a path).
    for o in sorted(other):
        if (ROOT / o).is_file() and o not in ROOT_PUBLIC_REQUIRED + ROOT_PUBLIC_OPTIONAL:
            log(f"       note: ignoring non-public reference {o}")

    log(f"       {len(pages)} pages, {len(code)} css/js, {len(assets)} images referenced")
    return pages, assets, code


# ---------------------------------------------------------------------------
# 3. Assemble dist/
# ---------------------------------------------------------------------------

def copy_in(rel: str) -> None:
    src, dst = ROOT / rel, DIST / rel
    if not src.is_file():
        fail(f"referenced file does not exist: {rel}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def assemble(pages: list[str], assets: set[str], code: set[str]) -> None:
    log("")
    log("3/4  Assembling dist/")
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    for name in pages:
        copy_in(name)
    for rel in sorted(code) + sorted(assets):
        copy_in(rel)

    for name in ROOT_PUBLIC_REQUIRED:
        if not (ROOT / name).is_file():
            fail(f"required public file missing: {name}")
        copy_in(name)
    for name in ROOT_PUBLIC_OPTIONAL:
        if (ROOT / name).is_file():
            copy_in(name)

    n = sum(1 for _ in DIST.rglob("*") if _.is_file())
    size = sum(f.stat().st_size for f in DIST.rglob("*") if f.is_file())
    log(f"       {n} files, {size / 1_048_576:.2f} MiB")


# ---------------------------------------------------------------------------
# 4. Verify
# ---------------------------------------------------------------------------

def verify(pages: list[str]) -> None:
    log("")
    log("4/4  Verifying dist/")
    problems: list[str] = []

    if not (DIST / "index.html").is_file():
        problems.append("dist/index.html is missing")

    # Every page that exists in the project must have shipped, including the
    # redirect stubs and the noindex pages. Dropping one changes a published
    # URL into a 404.
    for name in pages:
        if not (DIST / name).is_file():
            problems.append(f"page not copied: {name}")

    # No internal working file may be present.
    for f in DIST.rglob("*"):
        rel = f.relative_to(DIST).as_posix()
        for bad in FORBIDDEN_IN_DIST:
            if rel.endswith(bad) or f".{bad}/" in f"/{rel}/" or f"/{bad}/" in f"/{rel}/":
                problems.append(f"internal file in dist: {rel}")

    # Every local reference inside dist must resolve inside dist.
    checked = 0
    for page in DIST.glob("*.html"):
        for ref in references_in_html(page.read_text(encoding="utf-8")):
            if ref.startswith(("assets/", "css/", "js/")) or ref.endswith(
                    (".html", ".xml", ".txt", ".webmanifest", ".ico")):
                checked += 1
                if not (DIST / ref).is_file():
                    problems.append(f"{page.name} -> missing {ref}")

    if problems:
        for p in sorted(set(problems))[:40]:
            log(f"       {p}")
        fail(f"{len(set(problems))} problem(s) found")

    log(f"       index.html present, {len(pages)} pages, "
        f"{checked} local references all resolve, no internal files")


def main() -> None:
    log(f"DeepAbi site build - {ROOT}")
    run_builders()
    pages, assets, code = collect()
    assemble(pages, assets, code)
    verify(pages)
    log("")
    log(f"Build OK. Deploy the contents of: {DIST}")


if __name__ == "__main__":
    main()
