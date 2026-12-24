"""Measure the transparent padding around the artwork in a folder of PNGs.

Why this exists
---------------
Several of the supplied service illustrations sit on a canvas much larger than
the drawing itself - the Application Development icons use as little as 32% of
their canvas width. Sizing the <img> box therefore does NOT size the picture a
visitor sees: a 46px icon box was showing roughly 15px of actual artwork.

This script prints the scale/translate triple needed to frame the artwork
inside its box: scale so the drawing meets the box on its tighter axis, then
translate so an off-centre drawing is recentred. Only fully transparent pixels
are ever clipped - no interface text is cropped and nothing is stretched,
because the scale is uniform on both axes.

Run it whenever the artwork in a folder is replaced, and paste the output into
the _AD_ART table in scripts/build_site.py.

    python scripts/measure_art_bounds.py assets/images/services/applications/png

Requires Pillow. Nothing in the normal site build does - the build reads the
pre-measured table instead, so the site can be rebuilt with the standard
library alone.
"""
import os
import sys


def bounds(path):
    from PIL import Image
    im = Image.open(path).convert("RGBA")
    w, h = im.size
    box = im.split()[-1].getbbox()
    if box is None:
        return None
    x0, y0, x1, y1 = box
    aw, ah = x1 - x0, y1 - y0
    # Uniform scale so the drawing meets the box on whichever axis is tighter.
    scale = 1.0 / max(aw / w, ah / h)
    # Recentre: the drawing's midpoint, as a share of the image box.
    tx = -((x0 + x1) / 2 - w / 2) / w * 100
    ty = -((y0 + y1) / 2 - h / 2) / h * 100
    return w, h, aw, ah, scale, tx, ty


def main(folder):
    for name in sorted(os.listdir(folder)):
        if not name.lower().endswith(".png"):
            continue
        got = bounds(os.path.join(folder, name))
        if got is None:
            continue
        w, h, aw, ah, scale, tx, ty = got
        if scale < 1.02 and abs(tx) < 1 and abs(ty) < 1:
            continue  # already fills its canvas; no framing needed
        print(
            '    "%s": (%.3f, %.2f, %.2f),  # art %dx%d of %dx%d'
            % (name[:-4], scale, tx, ty, aw, ah, w, h)
        )


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
