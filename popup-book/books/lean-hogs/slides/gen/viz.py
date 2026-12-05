"""Drawing helpers for the hog deck. Every word is an HTML <p> pinned over a drawing; svgs carry no <text>."""
import html as H

# palette (see deck.css)
PAPER = '#F7EFDC'; PAPER2 = '#EDE4D3'; INK = '#2B2622'; BODY = '#4A423B'; MUTED = '#6E6359'
TERRA = '#B25E4C'; TERRA_T = '#9E4E3C'; SAGE = '#71866A'; SAGE_T = '#5B6E55'; OCHRE = '#C2953D'; OCHRE_T = '#8A6A22'
LINE = '#8C7F70'
TINT = {'ochre': '#F1E3C1', 'sage': '#DFE4D3', 'terra': '#F1D9CF', 'paper2': PAPER2}
EDGE = {'ochre': OCHRE, 'sage': SAGE, 'terra': TERRA, 'paper2': LINE}
ANIMAL = {'雞': OCHRE, '豬': TERRA, '牛': SAGE}


def esc(t):
    return H.escape(t, quote=False)


class Host:
    """A position:relative div holding pinned children (max 24)."""

    def __init__(self, w, h, cls='host'):
        self.w, self.h, self.cls, self.kids = w, h, cls, []

    def add(self, s):
        self.kids.append(s)
        return self

    def svg(self, body, aria, w=None, h=None, x=0, y=0):
        w = w or self.w; h = h or self.h
        self.kids.append(f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-label="{H.escape(aria)}">{body}</svg>')
        return self

    def box(self, x, y, w, h, lines, tone='paper2', cls='bx'):
        """lines: list of (text, kind) where kind in ('t','s','n'): title 32, sub 24, number."""
        ps = []
        for t, k in lines:
            ps.append(f'<p class="{ {"t": "bt", "s": "bs", "n": "bn"}[k] }">{t}</p>')
        self.kids.append(f'<div class="{cls} tone-{tone}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{"".join(ps)}</div>')
        return self

    def lab(self, x, y, w, text, cls='lb'):
        self.kids.append(f'<p class="{cls}" style="left:{x}px;top:{y}px;width:{w}px">{text}</p>')
        return self

    def conn(self, x1, y1, x2, y2, route='straight', head='end', color=LINE, width=3, dashed=False):
        r = '' if route == 'straight' else f' route="{route}"'
        hd = '' if head == 'end' else f' head="{head}"'
        st = f'color:{color};border-width:{width}px' + (';border-style:dashed' if dashed else '')
        self.kids.append(f'<x-connector x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{r}{hd} style="{st}"></x-connector>')
        return self

    def html(self):
        assert len(self.kids) <= 24, f'{len(self.kids)} pinned children'
        return f'<div class="{self.cls}" style="width:{self.w}px;height:{self.h}px">{"".join(self.kids)}</div>'
