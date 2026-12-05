#!/usr/bin/env python3
"""Builds the PitCrew brand kit: every SVG file and every PNG file in brand/.

  python3 brand/build/build.py              write the files into brand/
  python3 brand/build/build.py --out DIR    write the files into DIR
  python3 brand/build/build.py --check      build into a temporary folder and compare with brand/

Needs: Python 3, fontTools, CairoSVG for the PNG files, Pillow for --check.
"""
import argparse, os, sys, tempfile

sys.dont_write_bytecode = True
import lib
import assets

BRAND = os.path.dirname(lib.HERE)
# --check limits for a PNG file. Two versions of the cairo library can draw different edge pixels.
PNG_MEAN_LIMIT = 1.0       # mean difference of a channel value, scale 0 to 255
PNG_PIXEL_LIMIT = 0.01     # largest part of the pixels with a channel difference above 32

def render_png(out, rel_png, rel_svg, w, h):
    """Draw one SVG file as a PNG file of w x h pixels with CairoSVG."""
    import cairosvg
    dst = os.path.join(out, rel_png)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    cairosvg.svg2png(url=os.path.join(out, rel_svg), write_to=dst, output_width=w, output_height=h)

def build(out, png=True):
    """Write all files into out. Return the relative paths of the SVG files and of the PNG files."""
    lib.OUT = out
    lib.WRITTEN.clear()
    assets.build_assets()
    svgs = sorted(lib.WRITTEN)
    pngs = []
    if png:
        for rel_png, rel_svg, w, h in assets.PNG_TARGETS:
            render_png(out, rel_png, rel_svg, w, h)
            pngs.append(rel_png)
    return svgs, sorted(pngs)

def committed_files():
    """The SVG and PNG files in brand/, without the build folder."""
    found = []
    for root, dirs, files in os.walk(BRAND):
        if os.path.abspath(root) == lib.HERE:
            dirs[:] = []
            continue
        for f in files:
            if f.endswith(('.svg', '.png')):
                found.append(os.path.relpath(os.path.join(root, f), BRAND).replace(os.sep, '/'))
    return sorted(found)

def png_diff(a, b):
    """Return an error text, or None when the two PNG files agree within the limits."""
    from PIL import Image, ImageChops
    ia, ib = Image.open(a).convert('RGB'), Image.open(b).convert('RGB')
    if ia.size != ib.size:
        return 'size %dx%d, committed %dx%d' % (ia.size + ib.size)
    diff = ImageChops.difference(ia, ib)
    n = ia.size[0] * ia.size[1]
    hist = diff.histogram()
    mean = sum(v * (i % 256) for i, v in enumerate(hist)) / (3.0 * n)
    r, g, b = diff.split()
    far = sum(ImageChops.lighter(ImageChops.lighter(r, g), b).histogram()[33:]) / float(n)
    if mean > PNG_MEAN_LIMIT or far > PNG_PIXEL_LIMIT:
        return 'pixel difference: mean %.3f (limit %.1f), far pixels %.4f (limit %.2f)' % (mean, PNG_MEAN_LIMIT, far, PNG_PIXEL_LIMIT)
    return None

def check(png=True):
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        svgs, pngs = build(tmp, png)
        for rel in svgs:
            old = os.path.join(BRAND, rel)
            if not os.path.exists(old):
                errors.append('%s: not in brand/' % rel)
            elif open(old, 'rb').read() != open(os.path.join(tmp, rel), 'rb').read():
                errors.append('%s: bytes differ from the new build' % rel)
        for rel in pngs:
            old = os.path.join(BRAND, rel)
            if not os.path.exists(old):
                errors.append('%s: not in brand/' % rel)
                continue
            e = png_diff(os.path.join(tmp, rel), old)
            if e: errors.append('%s: %s' % (rel, e))
        made = set(svgs) | set(r[0] for r in assets.PNG_TARGETS)
        for rel in committed_files():
            if rel not in made:
                errors.append('%s: the generator does not make this file' % rel)
    for e in errors: print('DIFF ' + e)
    if errors:
        print('FAIL: %d of %d files differ. Run build.py and commit the result.' % (len(errors), len(svgs) + len(pngs)))
        return 1
    note = '' if png else ', PNG files not checked'
    print('PASS: %d SVG files equal byte for byte, %d PNG files within the pixel limits%s' % (len(svgs), len(pngs), note))
    return 0

def main():
    ap = argparse.ArgumentParser(description='Build the PitCrew brand kit.')
    ap.add_argument('--out', metavar='DIR', help='write the files into DIR (default: the brand folder)')
    ap.add_argument('--check', action='store_true', help='build into a temporary folder and compare with the brand folder')
    ap.add_argument('--no-png', action='store_true', help='do not draw or check the PNG files (CairoSVG not needed)')
    a = ap.parse_args()
    if a.check:
        if a.out: ap.error('--check does not take --out')
        return check(not a.no_png)
    out = os.path.abspath(a.out) if a.out else BRAND
    svgs, pngs = build(out, not a.no_png)
    print('wrote %d SVG files and %d PNG files into %s' % (len(svgs), len(pngs), a.out or 'the brand folder'))
    return 0

if __name__ == '__main__':
    sys.exit(main())
