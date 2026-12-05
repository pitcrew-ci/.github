"""Font and file helpers for the PitCrew brand generator."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)  # build.py changes this for --out and --check
WRITTEN = []                 # relative paths of the files that write() made

FONT_FILES = {
    'bsd700': 'big-shoulders-display/BigShouldersDisplay-Bold.ttf',
    'bsd800': 'big-shoulders-display/BigShouldersDisplay-ExtraBold.ttf',
    'bss800': 'big-shoulders-stencil-display/BigShouldersStencilDisplay-ExtraBold.ttf',
    'plex400': 'ibm-plex-sans/IBMPlexSans-Regular.ttf',
    'plex600': 'ibm-plex-sans/IBMPlexSans-SemiBold.ttf',
    'mono400': 'ibm-plex-mono/IBMPlexMono-Regular.ttf',
    'mono500': 'ibm-plex-mono/IBMPlexMono-Medium.ttf',
}
_fonts = {}
def font(name):
    if name not in _fonts:
        f = TTFont(os.path.join(HERE, 'fonts', FONT_FILES[name]))
        _fonts[name] = (f, f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm)
    return _fonts[name]
def fmt(x):
    s = ('%.1f' % x).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s
def text_width(fname, text, size, track=0.0):
    f, gs, cmap, upm = font(fname)
    w = 0
    for ch in text:
        w += gs[cmap[ord(ch)]].width * size / upm + track * size
    return w - (track * size if text else 0)
def text_path(fname, text, size, x=0, y=0, track=0.0, anchor='start'):
    """Return an SVG path d string. y is the baseline. track is in em."""
    f, gs, cmap, upm = font(fname)
    s = size / upm
    if anchor != 'start':
        w = text_width(fname, text, size, track)
        x = x - w if anchor == 'end' else x - w / 2
    out = []
    for ch in text:
        g = gs[cmap[ord(ch)]]
        pen = SVGPathPen(gs, ntos=fmt)
        g.draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
        d = pen.getCommands()
        if d: out.append(d)
        x += g.width * s + track * size
    return ''.join(out)
def cap_height(fname, size):
    f = font(fname)[0]
    return f['OS/2'].sCapHeight * size / font(fname)[3]
def write(rel, s):
    import lib
    p = os.path.join(lib.OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(s)
    lib.WRITTEN.append(rel)
