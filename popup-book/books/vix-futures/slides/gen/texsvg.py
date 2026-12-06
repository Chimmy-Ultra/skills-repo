"""TeX -> SVG (MathJax 3 via /tmp/mj/tex2svg.js). Glyphs are paths; CJK text inside \\text{} is turned
into paths from Noto Sans CJK TC, so no <text> remains. width/height equal the viewBox."""
import json, os, re, subprocess, hashlib, itertools
from fontTools.ttLib import TTCollection
from fontTools.pens.svgPathPen import SVGPathPen

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = f'{HERE}/.texcache.json'
INK = '#2B2622'
_cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
_ctr = itertools.count()
_font = None


def font():
    global _font
    if _font is None:
        col = TTCollection('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
        for f in col.fonts:
            if 'TC' in f['name'].getDebugName(1):
                _font = f; break
    return _font


def glyph(ch):
    f = font(); cmap = f.getBestCmap(); gs = f.getGlyphSet()
    g = cmap.get(ord(ch))
    if g is None:
        raise ValueError(f'no glyph for {ch!r}')
    pen = SVGPathPen(gs); gs[g].draw(pen)
    return pen.getCommands(), f['head'].unitsPerEm


def fix_text(svg):
    def rep(m):
        attrs, ch = m.group(1), m.group(2)
        tr = re.search(r'transform="([^"]*)"', attrs)
        tr = tr.group(1) if tr else ''
        tr = tr.replace('scale(1,-1)', '').strip()
        fs = float(re.search(r'font-size="([\d.]+)px"', attrs).group(1))
        out = []
        x = 0
        for c in ch:
            d, upm = glyph(c)
            k = fs / upm
            out.append(f'<path transform="{tr} translate({x:.0f},0) scale({k:.4f})" d="{d}"/>')
            x += fs
        return ''.join(out)
    return re.sub(r'<text([^>]*)>([^<]*)</text>', rep, svg)


def unnest(svg):
    """MathJax draws stretchy pieces as nested <svg> viewports. Turn each into a clipped <g> so the only
    <svg> left is the outer one (whose width/height equal its viewBox)."""
    head_end = svg.index('>') + 1
    head, body = svg[:head_end], svg[head_end:]
    n = itertools.count()
    pat = re.compile(r'<svg ([^>]*)>(.*?)</svg>', re.S)
    def rep(m):
        at = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        w, h = float(at['width']), float(at['height'])
        x, y = float(at.get('x', 0)), float(at.get('y', 0))
        a, b, c, d = map(float, at['viewBox'].split())
        i = next(n)
        sx, sy = w / c, h / d
        return (f'<g transform="translate({x:g},{y:g})"><clipPath id="MJX-clip{i}"><rect width="{w:g}" height="{h:g}"/></clipPath>'
                f'<g clip-path="url(#MJX-clip{i})"><g transform="scale({sx:g},{sy:g}) translate({-a:g},{-b:g})">{m.group(2)}</g></g></g>')
    body2 = pat.sub(rep, body)
    assert body2.count('<svg') == 0, 'nested svg left'
    return head + body2


def _key(tex, px):
    return hashlib.md5(f'{tex}|{px}'.encode()).hexdigest()


def render(items):
    """items: list of (tex, px). Returns list of dicts {svg, w, h} (svg without unique ids yet)."""
    todo = [(t, p) for t, p in items if _key(t, p) not in _cache]
    if todo:
        out = json.loads(subprocess.run(['node', '/tmp/mj/tex2svg.js'], input=json.dumps([[t, p, 'x'] for t, p in todo]),
                                        capture_output=True, text=True, check=True).stdout)
        for (t, p), s in zip(todo, out):
            if 'data-mjx-error' in s or 'merror' in s:
                raise ValueError('MathJax error in: ' + t)
            s = unnest(fix_text(s)).replace('currentColor', INK)
            assert '<text' not in s
            w, h = re.search(r'width="([\d.]+)" height="([\d.]+)"', s).groups()
            _cache[_key(t, p)] = {'svg': s, 'w': float(w), 'h': float(h)}
        json.dump(_cache, open(CACHE, 'w'))
    return [dict(_cache[_key(t, p)]) for t, p in items]


CA, CB, CC, CX = '#B25E4C', '#A97A1F', '#71866A', '#A39684'
PALETTES = {'normal': {'ca': CA, 'cb': CB, 'cc': CC, 'cx': CX},
            'light': {'ca': '#E8A08C', 'cb': '#E6C171', 'cc': '#AFC7A3', 'cx': '#9C9184'}}


def expand(tex, palette='normal'):
    """\\ca{..} \\cb{..} \\cc{..} -> \\textcolor; \\cx{..} -> grey \\cancel."""
    pal = PALETTES[palette]
    out, i = [], 0
    while i < len(tex):
        m = re.match(r'\\(ca|cb|cc|cx)\{', tex[i:])
        if m:
            j, d = i + len(m.group(0)), 1
            k = j
            while d:
                d += {'{': 1, '}': -1}.get(tex[k], 0); k += 1
            inner = expand(tex[j:k - 1], palette)
            col = pal[m.group(1)]
            out.append(f'\\textcolor{{{col}}}{{\\cancel{{{inner}}}}}' if m.group(1) == 'cx' else f'\\textcolor{{{col}}}{{{inner}}}')
            i = k
        else:
            out.append(tex[i]); i += 1
    return ''.join(out)


ASSET = {'on': True}
FXDIR = f'{HERE}/fx'
FXMAP_P = f'{HERE}/fxassets.json'
FXMAP = json.load(open(FXMAP_P)) if os.path.exists(FXMAP_P) else {}
PENDING = {}
BASE_PX = 38


def _esc(t):
    return t.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')


def img(tex, px, cls, label, ink, palette):
    """formula as <img> of an uploaded svg asset; one file per (expanded TeX, base colour)"""
    ex = expand(tex, palette)
    col = ink or INK
    key = hashlib.md5(f'{ex}|{col}'.encode()).hexdigest()[:16]
    os.makedirs(FXDIR, exist_ok=True)
    fp = f'{FXDIR}/{key}.svg'
    if not os.path.exists(fp):
        r = render([(ex, BASE_PX)])[0]
        s = r['svg'].replace('MJX-', 'F' + key[:6] + '-')
        if ink: s = s.replace(INK, ink)
        assert 'currentColor' not in s and '<style' not in s and '<text' not in s
        s = re.sub(r'aria-label="[^"]*"', lambda m: 'aria-label="' + re.sub(r'[^\x20-\x7e]', '', _esc(label)) + '"', s, count=1)
        open(fp, 'w').write(s)
    w, h = size(tex, px, palette)
    url = FXMAP.get(key)
    if not url:
        PENDING[key] = fp
        url = f'/fx/{key}.svg'
    return f'<img class="{cls}" src="{url}" alt="{_esc(label)}" style="width:{w:.1f}px;height:{h:.1f}px">', w, h


def svg(tex, px, cls='fx', label=None, ink=None, palette='normal'):
    """One formula: an <img> of an uploaded svg asset (ASSET on), else an inline <svg> with aria-label = TeX source."""
    if ASSET['on']:
        return img(tex, px, cls, label or tex, ink, palette)
    src = tex
    tex = expand(tex, palette)
    label = label or src
    r = render([(tex, px)])[0]
    s = r['svg'].replace('MJX-', f'M{next(_ctr)}x-')
    lab = (label or tex).replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')
    s = re.sub(r'aria-label="[^"]*"', lambda m: f'aria-label="{lab}"', s, count=1)
    s = s.replace('<svg ', f'<svg class="{cls}" ', 1)
    if ink:
        s = s.replace(INK, ink)
    return s, r['w'], r['h']


def size(tex, px, palette='normal'):
    r = render([(expand(tex, palette), px)])[0]
    return r['w'], r['h']
