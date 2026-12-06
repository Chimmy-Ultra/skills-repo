"""Running text -> HTML: subscripts for simple symbols, $...$ as inline MathJax SVG, backticks dropped."""
import re, html
import texsvg

SUB = re.compile(r'(?<![A-Za-z])(VIX|[A-Za-z]|[σκθτΔΓΘμρ])_(\{([^}]*)\}|[A-Za-z0-9]+)')


def esc(t):
    return html.escape(t, quote=False)


GREEK = 'σκθτΔΓΘμρφλεηδωπ'


SUBS = dict(zip('0123456789+-=()aehijklmnoprstuvxβγρφχ', '₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓᵦᵧᵨᵩᵪ'))
SUPS = dict(zip('0123456789+-=()in', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁱⁿ'))


def _arg(t, i):
    """read a sub/superscript argument starting at t[i]; returns (content, next index)"""
    if i < len(t) and t[i] == '{':
        d, j = 1, i + 1
        while j < len(t) and d:
            d += {'{': 1, '}': -1}.get(t[j], 0); j += 1
        return t[i + 1:j - 1], j
    j = i
    while j < len(t) and (t[j].isascii() and t[j].isalnum() or t[j] in GREEK):
        j += 1
    return t[i:j], j


def _conv(t):
    out, i = [], 0
    while i < len(t):
        c = t[i]
        if c in '_^' and i > 0 and out and (t[i - 1].isalnum() or t[i - 1] in GREEK + '}'):
            arg, j = _arg(t, i + 1)
            if arg:
                # italicise a single latin base letter
                prev = out[-1]
                if len(prev) == 1 and prev.isascii() and prev.isalpha():
                    k = len(out) - 2
                    if k < 0 or not (out[k].isascii() and out[k].isalpha() and len(out[k]) == 1) or (k - 1 < 0 or not out[k - 1].isalpha()):
                        out[-1] = f'<i>{prev}</i>'
                tag = 'sub' if c == '_' else 'sup'
                tbl = SUBS if tag == 'sub' else SUPS
                if all(ch in tbl for ch in arg):
                    out.append(''.join(tbl[ch] for ch in arg))
                else:
                    out.append(_conv(arg))
                i = j
                continue
        out.append(esc(c))
        i += 1
    return ''.join(out)


def sym(t):
    """escape + sub/superscripts: VIX_T² -> VIX<sub>T</sub>²; K_0 -> <i>K</i><sub>0</sub>; e^{φV_T} -> e<sup>φV<sub>T</sub></sup>.
    Text inside backticks is kept literally (backticks dropped)."""
    parts = t.split('`')
    return ''.join(esc(p) if k % 2 else _conv(p) for k, p in enumerate(parts))


def has_tex(t):
    return '$' in t


def para(t, cls, px=30, prefix=''):
    """A paragraph. Text with $...$ becomes a wrapping flex row of <p> pieces and inline formula SVGs."""
    if not has_tex(t):
        return f'<p class="{cls}">{prefix}{sym(t)}</p>'
    parts = re.split(r'\$([^$]+)\$', t)
    kids = []
    for i, p in enumerate(parts):
        if i % 2:
            s, w, h = texsvg.svg(p, px, cls='ifx')
            kids.append(s)
        elif p.strip() or (i == 0 and prefix):
            kids.append(f'<p class="{cls}">{prefix if i == 0 else ""}{sym(p.strip())}</p>')
    return f'<div class="ilrow">{"".join(kids)}</div>'


def imath(tex, px=28, palette='normal', ink=None):
    """inline formula: an <svg> sitting on the text baseline"""
    sv, w, h = texsvg.svg(tex, px, cls='im', palette=palette, ink=ink)
    m = re.search(r'scale\(([\d.]+)\) translate\(([-\d.]+),([-\d.]+)\)', sv)
    k, ty = float(m.group(1)), float(m.group(3))
    depth = h - ty * k
    return sv.replace('<svg ', f'<svg style="vertical-align:{-depth:.1f}px" ', 1)


def mtext(t, px=28, palette='normal', ink=None):
    """running text with $...$ typeset inline (no sub/sup markup)"""
    parts = re.split(r'\$([^$]+)\$', t)
    return ''.join(imath(p, px, palette, ink) if i % 2 else esc(p).replace('`', '') for i, p in enumerate(parts))


UPRIGHT = {'ln', 'log', 'exp'}
GCAPS = set('ΔΓΘΠΣ')


def umath(m):
    """plain-Unicode math: letter runs in <i>, except ln/log/exp and Δ Γ Θ Π Σ"""
    out = []
    for tok in re.findall(r'[A-Za-zα-ωΑ-Ω]+|[^A-Za-zα-ωΑ-Ω]+', m):
        if re.match(r'[A-Za-zα-ωΑ-Ω]', tok):
            if tok in UPRIGHT:
                out.append(esc(tok))
            else:
                # split off upright Greek capitals
                for part in re.findall(r'[ΔΓΘΠΣ]|[^ΔΓΘΠΣ]+', tok):
                    out.append(esc(part) if part in GCAPS else f'<i>{esc(part)}</i>')
        else:
            out.append(esc(tok))
    return ''.join(out)


def utext(t, color=None):
    """running text; $...$ is plain Unicode math. Optional colour for the math parts."""
    parts = re.split(r'\$([^$]+)\$', t.replace('`', ''))
    res = []
    for i, p in enumerate(parts):
        if i % 2:
            u = umath(p)
            res.append(f'<span style="color:{color}">{u}</span>' if color else u)
        else:
            res.append(esc(p))
    return ''.join(res)
