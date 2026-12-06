"""Draws every SVG file of the PitCrew brand kit "Witness Mark". Run build.py, not this file."""
import math
from lib import *

L = dict(paper='#F1EEE6', sheet='#FBFAF6', ink='#17191C', steel='#5E646B', rule='#D3CEC1',
         seal='#E0421C', sealtext='#B5330F', blue='#1F4FA8', brass='#8A6508')
D = dict(paper='#121416', sheet='#1B1E21', ink='#ECE8DE', steel='#9AA0A6', rule='#343A40',
         seal='#FF5A2E', sealtext='#FF7A55', blue='#86ABF7', brass='#E0B44A')

def P(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)
def pts(l): return ' '.join('%s %s' % (fmt(x), fmt(y)) for x, y in l)
def hexd(cx, cy, r):
    p = [P(cx, cy, r, 60 * k) for k in range(6)]
    return 'M%s %s' % (fmt(p[0][0]), fmt(p[0][1])) + ''.join('L%s %s' % (fmt(x), fmt(y)) for x, y in p[1:]) + 'z'
def circ(cx, cy, r):
    return 'M%s %sa%s %s 0 1 0 %s 0a%s %s 0 1 0 %s 0z' % (fmt(cx - r), fmt(cy), fmt(r), fmt(r), fmt(2 * r), fmt(r), fmt(r), fmt(-2 * r))
def stripe(cx, cy, r0, r1, w, deg=-30):
    a = math.radians(deg); dx, dy = math.cos(a), math.sin(a); nx, ny = -dy * w / 2, dx * w / 2
    p = [(cx + dx * r0 + nx, cy + dy * r0 + ny), (cx + dx * r1 + nx, cy + dy * r1 + ny),
         (cx + dx * r1 - nx, cy + dy * r1 - ny), (cx + dx * r0 - nx, cy + dy * r0 - ny)]
    return 'M%s %s' % (fmt(p[0][0]), fmt(p[0][1])) + ''.join('L%s %s' % (fmt(x), fmt(y)) for x, y in p[1:]) + 'z'

# ---------- the mark (64 grid) ----------
NUT = hexd(31, 34, 25) + circ(31, 34, 9)
STRIPE = stripe(31, 34, 9, 34.5, 7)
NUT_S = hexd(31, 34, 25) + circ(31, 34, 10)      # small sizes: larger bore, wider stripe
STRIPE_S = stripe(31, 34, 10, 34.5, 9.5)
def mark_inner(ink, seal, small=False):
    return '<path fill-rule="evenodd" fill="%s" d="%s"/><path fill="%s" d="%s"/>' % (ink, NUT_S if small else NUT, seal, STRIPE_S if small else STRIPE)
def mark_mono_inner(ink, uid='m'):
    cut = stripe(31, 34, 0, 26, 7 + 5)
    return ('<mask id="%s"><rect width="64" height="64" fill="#fff"/><path d="%s" fill="#000"/></mask>'
            '<path fill-rule="evenodd" fill="%s" d="%s" mask="url(#%s)"/><path fill="%s" d="%s"/>') % (uid, cut, ink, NUT, uid, ink, STRIPE)

# tile mark: favicon, avatar. The nut sits on its own tile, the stripe is wide and runs to the tile edge.
T_NUT = hexd(28, 36, 21) + circ(28, 36, 8.5)
T_STRIPE = stripe(28, 36, 8.5, 37, 12)
def tile_inner(c, rx=7):
    return ('<rect width="64" height="64" rx="%s" fill="%s"/><path fill-rule="evenodd" fill="%s" d="%s"/><path fill="%s" d="%s"/>'
            % (rx, c['paper'], c['ink'], T_NUT, c['seal'], T_STRIPE))
WM_SIZE = 58
WM = text_path('bss800', 'PitCrew', WM_SIZE, 0, 0, 0.012)
WM_W = text_width('bss800', 'PitCrew', WM_SIZE, 0.012)
WM_CAP = cap_height('bss800', WM_SIZE)
WS_SIZE = 56
WS = text_path('bsd800', 'PitCrew', WS_SIZE, 0, 0, 0.02)
WS_W = text_width('bsd800', 'PitCrew', WS_SIZE, 0.02)
WS_CAP = cap_height('bsd800', WS_SIZE)
def lockup_small(inner, ink):
    x = 64 + 12; y = 34 + WS_CAP / 2
    return x + WS_W + 2, '%s<path fill="%s" transform="translate(%s %s)" d="%s"/>' % (inner, ink, fmt(x), fmt(y), WS)
def lockup(inner, ink, w_extra=0):
    x = 64 + 12
    y = 34 + WM_CAP / 2
    W = x + WM_W + 2
    return W, '%s<path fill="%s" transform="translate(%s %s)" d="%s"/>' % (inner, ink, fmt(x), fmt(y), WM)
def svg(w, h, body, vb=None, extra=''):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" width="%s" height="%s"%s>%s</svg>\n' % (vb or '0 0 %s %s' % (fmt(w), fmt(h)), fmt(w), fmt(h), extra, body)

# ---------- icons (24 grid, stroke 1.5, butt caps, mitre joins, no fills) ----------
HEX24 = hexd(12, 12, 9.5)
ICONS = {
 'undercut': '<path d="M2.5 8.5h8.5"/><path d="M2.5 15.5h6c5 0 8-3.5 10.5-9"/><path d="M13.8 6.2l5.4.1.1 5.4"/>',
 'garage': '<path d="M3 21.5V9.5l9-5.5 9 5.5v12"/><path d="M7 21.5V13h10v8.5"/><path d="M7 15.8h10M7 18.6h10"/>',
 'laps': '<circle cx="12" cy="13.5" r="7.75"/><path d="M9.5 2.75h5M12 2.75v3M12 13.5V9M18.2 7.3l1.6-1.6"/>',
 'stewards': '<path d="M5 22V2.5"/><path d="M5 4h14.5l-3.5 4.5 3.5 4.5H5"/>',
 'sectors': '<path d="M2.75 12h18.5"/><path d="M2.75 7v10M8.25 7v10M16.5 7v10M21.25 7v10"/>',
 'telemetry': '<path d="M2 12h4.5l2.5-7.5 5 15 2.5-7.5H22"/>',
 'nosync': '<ellipse cx="12" cy="6" rx="7.25" ry="3"/><path d="M4.75 6v12c0 1.65 3.25 3 7.25 3s7.25-1.35 7.25-3V6"/><path d="M2.5 20.5l19-13"/>',
 'runner-probe': '<path d="M6.5 6.5h11v11h-11z"/><path d="M9.5 2.5v4M14.5 2.5v4M9.5 17.5v4M14.5 17.5v4M2.5 9.5h4M2.5 14.5h4M17.5 9.5h4M17.5 14.5h4"/><circle cx="12" cy="12" r="1.75"/>',
 'install': '<path d="M12 2.5v13"/><path d="M6.5 10.5l5.5 5.5 5.5-5.5"/><path d="M3.5 17v4.25h17V17"/>',
 'github-action': '<path d="%s"/><path d="M10 8.25v7.5L16.25 12z"/>' % HEX24,
 'safety': '<path d="M12 2.5l8 3v6.25c0 4.75-3.25 8.25-8 9.75-4.75-1.5-8-5-8-9.75V5.5z"/><path d="M8.25 11.75l2.75 2.75 4.75-5.5"/>',
 'benchmarks': '<path d="M3.25 17.5a8.75 8.75 0 0 1 17.5 0"/><path d="M12 17.5l4.5-6.5"/><path d="M2 20.75h20"/><path d="M12 8.75v2.25M5.9 11.4l1.6 1.6"/>',
 'results': '<path d="M2 21.25h20"/><path d="M4.5 21.25V4.5h3.5v16.75"/><path d="M10.25 21.25V10h3.5v11.25"/><path d="M16 21.25V15h3.5v6.25"/>',
 'recipes': '<path d="M5 2.5h9.5l4.5 4.5v14.5H5z"/><path d="M14.5 2.5V7H19"/><path d="M8.25 11.25h7.5M8.25 14.5h7.5M8.25 17.75h4"/>',
 'torque': '<path d="%s"/><circle cx="12" cy="12" r="3.5"/><path d="M15 10.25l7-4"/>' % hexd(12, 12, 9),
 'wheel-gun': '<path d="M2.5 6.5h11.5v6.5H2.5z"/><path d="M14 8.25h3.5v3H14"/><path d="M17.5 7h4v5.5h-4z"/><path d="M5.5 13l-1 8.5h4.75l1-8.5"/><path d="M10.25 13v2.75h2.5"/>',
 'cache': '<rect x="4" y="3" width="16" height="5" rx="2.5"/><rect x="4" y="9.5" width="16" height="5" rx="2.5"/><rect x="4" y="16" width="16" height="5" rx="2.5"/>',
 'pit-box': '<path d="M3 8.5V3h5.5M15.5 3H21v5.5M21 15.5V21h-5.5M8.5 21H3v-5.5"/><circle cx="12" cy="12" r="1.75"/>',
 'brew': '<path d="M4.5 6.5h11v14.75h-11z"/><path d="M15.5 9.5h4v8h-4"/><path d="M4.5 10.5h11"/><path d="M8 13.5v4.5M12 13.5v4.5"/><path d="M7 6.5V3.5h6v3"/>',
 'search': '<circle cx="10.5" cy="10.5" r="6.75"/><path d="M15.5 15.5l6 6"/>',
 'menu': '<path d="M3 6.5h18M3 12h18M3 17.5h18"/>',
 'note': '<circle cx="12" cy="12" r="9.25"/><path d="M12 11v6M12 7v2"/>',
 'caution': '<path d="M12 3L2.5 20.5h19z"/><path d="M12 10v5M12 16.75v1.75"/>',
 'docs': '<path d="M12 6.25C10 4.75 7.5 4 3 4v14.5c4.5 0 7 .75 9 2.25 2-1.5 4.5-2.25 9-2.25V4c-4.5 0-7 .75-9 2.25z"/><path d="M12 6.25v14.5"/>',
}
ICON_ORDER = ['undercut', 'garage', 'laps', 'stewards', 'sectors', 'telemetry', 'nosync', 'runner-probe', 'install',
              'github-action', 'safety', 'benchmarks', 'results', 'recipes', 'torque', 'wheel-gun', 'cache', 'docs', 'pit-box', 'brew', 'search', 'menu', 'note', 'caution']
ICON_ATTR = 'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="butt" stroke-linejoin="miter"'
def icon_svg(name, w=1.5, px=24):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="%d" height="%d" %s>%s</svg>\n' % (px, px, ICON_ATTR.replace('1.5', str(w)), ICONS[name])

# ---------- GitHub banners ----------
# name, icon, part label, description (the same text as the repository description)
REPOS = [
 ('pit', 'wheel-gun', 'PC-01', 'Make CI jobs faster and measure them. One static binary for any CI system or shell.'),
 ('action', 'github-action', 'PC-02', 'GitHub Action that installs pit and runs it in a workflow.'),
 ('libnosync', 'nosync', 'PC-03', 'Library that skips fsync calls in CI jobs where data loss is safe.'),
 ('runner-probe', 'runner-probe', 'PC-04', 'Reads facts about a CI runner: CPU, disks, file system, clock.'),
 ('docs', 'docs', 'PC-05', 'Source of the PitCrew docs site, pitcrew-ci.dev.'),
 ('bench', 'benchmarks', 'PC-06', 'Public benchmarks of CI speed-ups, each with a run id.'),
 ('homebrew-tap', 'brew', 'PC-07', 'Homebrew tap for pit.'),
]
TAGLINE = 'Faster CI jobs in any CI system or shell.'
def T(fn, text, size, x, y, fill, track=0.0, anchor='start'):
    return '<path fill="%s" d="%s"/>' % (fill, text_path(fn, text, size, x, y, track, anchor))
def corners(x, y, w, h, L, sw, col):
    d = 'M%s %sV%sH%sM%s %sH%sV%sM%s %sV%sH%sM%s %sH%sV%s' % tuple(fmt(v) for v in (
        x, y + L, y, x + L, x + w - L, y, x + w, y + L, x + w, y + h - L, y + h, x + w - L, x + L, y + h, x, y + h - L))
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (d, col, fmt(sw))
def frame(w, h, c, inset=14):
    b = '<rect width="%d" height="%d" rx="12" fill="%s"/>' % (w, h, c['paper'])
    b += '<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="1.5"/>' % (inset, inset, w - 2 * inset, h - 2 * inset, c['rule'])
    return b
def plate(x, y, s, icon, c, scale):
    off = (s - 24 * scale) / 2
    b = '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (fmt(x), fmt(y), fmt(s), fmt(s), c['sheet'])
    b += corners(x, y, s, s, s * 0.17, max(3, s / 56), c['ink'])
    b += '<g transform="translate(%s %s) scale(%s)" fill="none" stroke="%s" stroke-width="1.5" stroke-linejoin="miter">%s</g>' % (fmt(x + off), fmt(y + off), fmt(scale), c['ink'], ICONS[icon])
    return b
def partbar(x, y, n, c, sw=30, sh=14, gap=6):
    """7-part bar: part n of 07."""
    b = ''
    for i in range(7):
        on = (i + 1 == n)
        b += '<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="2"/>' % (
            fmt(x + i * (sw + gap)), fmt(y), sw, sh, c['seal'] if on else 'none', c['seal'] if on else c['steel'])
    return b
def trace(x, y, w, h, c, sw=3):
    """Step-down trace: the job time before and after a change. A sign, not a chart."""
    xs = [0, .34, .34, .68, .68, 1]; ys = [0, 0, .55, .55, 1, 1]
    d = 'M' + ' L'.join('%s %s' % (fmt(x + a * w), fmt(y + b_ * h)) for a, b_ in zip(xs, ys))
    b = '<path d="M%s %sH%s" stroke="%s" stroke-width="%s" stroke-dasharray="%s %s" fill="none"/>' % (fmt(x), fmt(y), fmt(x + w), c['steel'], fmt(sw / 2), fmt(sw * 1.5), fmt(sw * 1.5))
    b += '<path d="%s" stroke="%s" stroke-width="%s" fill="none" stroke-linejoin="miter"/>' % (d, c['ink'], fmt(sw))
    b += '<path fill="%s" d="%s"/>' % (c['seal'], stripe(x + w + sw * 3.2, y + h - sw * .2, -sw * 3.4, sw * 3.4, sw * 2, -60))
    return b
def fit(fn, text, size, maxw, track=0.0):
    w = text_width(fn, text, size, track)
    return size if w <= maxw else size * maxw / w
def wrap2(fn, text, size, maxw):
    """Return the text as one line, or as two lines when one line is wider than maxw."""
    if text_width(fn, text, size) <= maxw: return [text]
    words = text.split(' ')
    cuts = [k for k in range(1, len(words)) if text_width(fn, ' '.join(words[:k]), size) <= maxw
            and text_width(fn, ' '.join(words[k:]), size) <= maxw]
    assert cuts, 'the text does not fit in two lines: ' + text
    ends = [k for k in cuts if words[k - 1].endswith('.')]   # prefer a break after a sentence
    k = ends[-1] if ends else cuts[-1]
    return [' '.join(words[:k]), ' '.join(words[k:])]
def banner_repo(name, icon, part, desc, c):
    W, H = 1280, 320
    n = int(part[-2:])
    b = frame(W, H, c)
    b += plate(48, 48, 224, icon, c, 6.5)
    b += T('mono500', 'PART %s OF 07' % part, 22, 312, 88, c['steel'], 0.1)
    b += partbar(990, 70, n, c)
    s = fit('bss800', name, 128, 740, 0.01)
    b += T('bss800', name, s, 308, 208, c['ink'], 0.01)
    lines = wrap2('plex400', desc, 27, 770)
    if len(lines) == 1:
        b += T('plex400', desc, 27, 312, 258, c['steel'])
    else:   # two lines: a smaller size, so that the first line stays clear of the name
        for i, ln in enumerate(lines):
            b += T('plex400', ln, 24, 312, 257 + 30 * i, c['steel'])
    b += '<g transform="translate(1100 118) scale(2.05)">%s</g>' % mark_inner(c['ink'], c['seal'])
    return svg(W, H, b, extra=' role="img" aria-label="pitcrew-ci/%s: %s"' % (name, desc))
def banner_org(c):
    W, H = 1280, 360
    b = frame(W, H, c)
    b += '<g transform="translate(64 84) scale(2.9)">%s</g>' % mark_inner(c['ink'], c['seal'])
    b += T('bss800', 'PitCrew', 168, 286, 216, c['ink'], 0.012)
    b += T('plex400', TAGLINE, fit('plex400', TAGLINE, 32, 556), 292, 276, c['steel'])
    x0, y0, w, rh = 884, 66, 340, 57
    b += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="2"/>' % (x0, y0, w, rh * 3, c['sheet'], c['ink'])
    rows = [('ORG', 'pitcrew-ci'), ('SITE', 'pitcrew-ci.dev'), ('PARTS', 'PC-01 to PC-07')]
    for i, (k, v) in enumerate(rows):
        y = y0 + rh * i
        if i: b += '<path d="M%d %dh%d" stroke="%s" stroke-width="1.5"/>' % (x0, y, w, c['ink'])
        b += T('mono500', k, 14, x0 + 16, y + 35, c['steel'], 0.1)
        b += T('mono500', v, 18, x0 + 96, y + 36, c['ink'])
    b += '<path d="M%d %dv%d" stroke="%s" stroke-width="1.5"/>' % (x0 + 82, y0, rh * 3, c['ink'])
    b += trace(x0 + 4, y0 + rh * 3 + 28, 150, 34, c, 3)
    b += T('mono500', 'MEASURED', 14, x0 + w, y0 + rh * 3 + 66, c['steel'], 0.1, 'end')
    return svg(W, H, b, extra=' role="img" aria-label="PitCrew: %s"' % TAGLINE)
def social_repo(name, icon, part, desc, c, template=False):
    W, H = 1280, 640
    n = int(part[-2:])
    b = '<rect width="%d" height="%d" fill="%s"/>' % (W, H, c['paper'])
    b += corners(44, 44, 1192, 552, 56, 6, c['ink'])
    b += plate(100, 100, 236, icon, c, 7)
    b += T('mono500', 'PART %s OF 07' % part, 24, 384, 134, c['steel'], 0.1)
    if n: b += partbar(928, 114, n, c, 30, 16, 6)
    s = fit('bss800', name, 210, 796, 0.01)
    b += T('bss800', name, s, 378, 318, c['ink'], 0.01)
    lines = wrap2('plex400', desc, 36, 1076)
    for i, ln in enumerate(lines):
        b += T('plex400', ln, 36, 104, (420 if len(lines) == 1 else 398) + 46 * i, c['ink'])
    b += '<path d="M100 468h1080" stroke="%s" stroke-width="2"/>' % c['ink']
    b += '<g transform="translate(100 488)">%s</g>' % mark_inner(c['ink'], c['seal'])
    b += '<path fill="%s" transform="translate(176 %s)" d="%s"/>' % (c['ink'], fmt(522 + WM_CAP / 2), WM)
    b += trace(1040, 502, 110, 34, c, 3)
    if template:
        g = c['seal']
        b += '<rect x="72" y="72" width="1136" height="496" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="10 6"/>' % g
        b += T('mono500', 'SAFE AREA: KEEP TEXT INSIDE THE BROKEN LINE', 15, 1198, 92, g, 0.06, 'end')
    return svg(W, H, b, extra=' role="img" aria-label="pitcrew-ci/%s"' % name)
def social_site(c):
    W, H = 1200, 630
    b = '<rect width="%d" height="%d" fill="%s"/>' % (W, H, c['paper'])
    b += corners(40, 40, 1120, 550, 52, 6, c['ink'])
    b += '<g transform="translate(84 80) scale(1.25)">%s</g>' % mark_inner(c['ink'], c['seal'])
    b += '<path fill="%s" transform="translate(180 %s) scale(1.25)" d="%s"/>' % (c['ink'], fmt(122.5 + WM_CAP * 1.25 / 2), WM)
    b += trace(950, 100, 130, 40, c, 3.5)
    b += T('bsd800', 'FASTER CI JOBS', 104, 82, 286, c['ink'], 0.005)
    b += T('bsd800', 'IN ANY CI SYSTEM', 104, 82, 384, c['ink'], 0.005)
    b += T('mono500', 'MEASURED ON GITHUB-HOSTED RUNNERS', 15, 1116, 408, c['steel'], 0.08, 'end')
    b += '<path d="M84 424h1032" stroke="%s" stroke-width="2"/>' % c['ink']
    cols = [('45–51 %', 'job time cut: pit garage in a step', 'against a default services: entry'), ('37–61 %', 'total time cut:', 'node_modules restored'), ('62.5 %', 'test step cut (Python 3.12):', 'coverage with sys.monitoring')]
    for i, (n, l1, l2) in enumerate(cols):
        x = 84 + i * 352
        b += '<path fill="%s" d="%s"/>' % (c['seal'], stripe(x + 10, 482, -17, 17, 7, -60))
        b += T('bsd800', n, 66, x + 34, 506, c['ink'], 0.005)
        b += T('plex400', l1, 20, x + 2, 540, c['steel'])
        b += T('plex400', l2, 20, x + 2, 566, c['steel'])
    return svg(W, H, b, extra=' role="img" aria-label="PitCrew: %s"' % TAGLINE)

def build_assets():
    for n in ICON_ORDER:
        write('icons/%s.svg' % n, icon_svg(n))
        write('icons/16/%s.svg' % n, icon_svg(n, 2, 16))
    for c, suf in ((L, ''), (D, '-dark')):
        # The bare mark has no ground of its own. Use the dark file on a dark ground.
        write('logo-mark%s.svg' % suf, svg(64, 64, mark_inner(c['ink'], c['seal'])))
        W, body = lockup(mark_inner(c['ink'], c['seal']), c['ink'])
        write('logo%s.svg' % suf, svg(W, 64, body, extra=' role="img" aria-label="PitCrew"'))
        W, body = lockup_small(mark_inner(c['ink'], c['seal'], True), c['ink'])
        write('logo-small%s.svg' % suf, svg(W, 64, body, extra=' role="img" aria-label="PitCrew"'))
    W, body = lockup(mark_mono_inner('currentColor'), 'currentColor')
    write('logo-mono.svg', svg(W, 64, body, extra=' role="img" aria-label="PitCrew"'))
    fav = ('<style>.t{fill:%s}.n{fill:%s}.s{fill:%s}@media (prefers-color-scheme:dark){.t{fill:%s}.n{fill:%s}.s{fill:%s}}</style>'
           '<rect class="t" width="64" height="64" rx="7"/><path class="n" fill-rule="evenodd" d="%s"/><path class="s" d="%s"/>') % (
           L['paper'], L['ink'], L['seal'], D['paper'], D['ink'], D['seal'], T_NUT, T_STRIPE)
    write('favicon.svg', svg(64, 64, fav))
    # Avatar: the dark mark of the banners on the dark ground, centred on its bounding box
    # (nut x 6..56, stripe tip x 62.6; y 12.3..55.7), scaled to leave a margin on all sides.
    av = '<rect width="64" height="64" fill="%s"/><g transform="translate(%s %s) scale(0.8)">%s</g>' % (
        D['paper'], fmt(32 - 34.3 * 0.8), fmt(32 - 34 * 0.8), mark_inner(D['ink'], D['seal']))
    write('avatar.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="500" height="500">%s</svg>\n' % av)
    for (name, icon, part, desc) in REPOS:
        write('banners/banner-%s.svg' % name, banner_repo(name, icon, part, desc, L))
        write('banners/banner-%s-dark.svg' % name, banner_repo(name, icon, part, desc, D))
        write('social/social-%s.svg' % name, social_repo(name, icon, part, desc, L))
    write('banners/banner-org.svg', banner_org(L)); write('banners/banner-org-dark.svg', banner_org(D))
    write('social/social-template.svg', social_repo('repo-name', 'pit-box', 'PC-00', 'One line that says what the repository does.', L, True))
    write('social-card.svg', social_site(L))

# PNG files: (output, source SVG, width, height). build.py draws them with CairoSVG.
PNG_TARGETS = [('avatar.png', 'avatar.svg', 500, 500), ('social-card.png', 'social-card.svg', 1200, 630)]
PNG_TARGETS += [('social/social-%s.png' % r[0], 'social/social-%s.svg' % r[0], 1280, 640) for r in REPOS]
