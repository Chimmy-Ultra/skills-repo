"""Figures for the VIX deck. Every number comes from data/*.json or the content file.
SVGs carry no <text>; every word is a <p> pinned over the drawing (<= 24 children per host).
FIGS maps a slide id to a function(slide) -> html. PARTS: chart/narrative slides whose 文 is split
over several slides (list of bullet counts per slide)."""
import json, os, re, math, html as H
from rich import sym, esc
import texsvg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = '#F7EFDC'; PAPER2 = '#EDE4D3'; INK = '#2B2622'; BODY = '#4A423B'; MUTED = '#6E6359'
LINE = '#8C7F70'; HAIR = '#D6C9B3'
TERRA = '#B25E4C'; SAGE = '#71866A'; OCHRE = '#C2953D'; SLATE = '#5E7385'


def D(name):
    return json.load(open(f'{ROOT}/data/{name}.json'))


class Host:
    def __init__(self, w, h):
        self.w, self.h, self.kids = w, h, []

    def svg(self, body, aria):
        self.kids.insert(0, f'<svg style="position:absolute;left:0;top:0" width="{self.w}" height="{self.h}" '
                            f'viewBox="0 0 {self.w} {self.h}" aria-label="{H.escape(aria)}">{body}</svg>')

    def lab(self, x, y, w, text, cls=''):
        self.kids.append(f'<p class="lb {cls}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px">{text}</p>')

    def raw(self, s):
        self.kids.append(s)

    def html(self):
        assert len(self.kids) <= 24, len(self.kids)
        assert all(len(k) < 52000 for k in self.kids if k.startswith('<svg'))
        return f'<div class="host" style="width:{self.w}px;height:{self.h}px">{"".join(self.kids)}</div>'


class Plot:
    """Axes box inside a Host. x/y ranges in data units."""

    def __init__(self, host, l, t, r, b, xr, yr):
        self.h, self.l, self.t, self.r, self.b = host, l, t, r, b
        self.xr, self.yr = xr, yr
        self.body = []

    def X(self, x):
        return self.l + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.r - self.l)

    def Y(self, y):
        return self.b - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.b - self.t)

    def line(self, xs, ys, color=INK, w=3, dash=None, op=1):
        pts = ' '.join(f'{self.X(x):.1f},{self.Y(y):.1f}' for x, y in zip(xs, ys))
        d = f' stroke-dasharray="{dash}"' if dash else ''
        o = f' stroke-opacity="{op}"' if op < 1 else ''
        self.body.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"{d}{o}/>')

    def axes(self, xt=(), yt=(), xfmt=str, yfmt=str, grid=True):
        b = self.body
        for y in yt:
            if grid:
                b.append(f'<line x1="{self.l}" y1="{self.Y(y):.1f}" x2="{self.r}" y2="{self.Y(y):.1f}" stroke="{HAIR}" stroke-width="1.5"/>')
            self.h.lab(self.l - 96, self.Y(y) - 16, 84, yfmt(y), 'r ax')
        b.append(f'<line x1="{self.l}" y1="{self.b}" x2="{self.r}" y2="{self.b}" stroke="{LINE}" stroke-width="2"/>')
        for x in xt:
            b.append(f'<line x1="{self.X(x):.1f}" y1="{self.b}" x2="{self.X(x):.1f}" y2="{self.b + 8}" stroke="{LINE}" stroke-width="2"/>')
            lx = min(self.X(x) - 50, self.h.w - 100)
            self.h.lab(lx, self.b + 10, 100, xfmt(x), 'r ax' if lx < self.X(x) - 50 else 'c ax')

    def dot(self, x, y, r=7, color=TERRA, stroke=None):
        s = f' stroke="{stroke}" stroke-width="2"' if stroke else ''
        self.body.append(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{r}" fill="{color}"{s}/>')

    def vline(self, x, color=LINE, dash='6 6', y0=None, y1=None):
        y0 = self.b if y0 is None else self.Y(y0); y1 = self.t if y1 is None else self.Y(y1)
        self.body.append(f'<line x1="{self.X(x):.1f}" y1="{y0:.1f}" x2="{self.X(x):.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"/>')

    def done(self, aria):
        self.h.svg(''.join(self.body), aria)


def swatch(color, dash=None, w=4, kind='line'):
    if kind == 'dot':
        return f'<svg width="22" height="22" viewBox="0 0 22 22" aria-label=""><circle cx="11" cy="11" r="9" fill="{color}"/></svg>'
    if kind == 'box':
        return f'<svg width="28" height="22" viewBox="0 0 28 22" aria-label=""><rect x="0" y="2" width="28" height="18" rx="3" fill="{color}"/></svg>'
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<svg width="48" height="20" viewBox="0 0 48 20" aria-label=""><line x1="2" y1="10" x2="46" y2="10" stroke="{color}" stroke-width="{w}"{d}/></svg>'


def legend(items):
    """items: list of (swatch_html, label_html)"""
    return '<div class="legend">' + ''.join(f'<div class="lgi">{s}<p class="lgt">{t}</p></div>' for s, t in items) + '</div>'


def fig_lines(s):
    return [l.strip() for l in s['fig']]


# ---------------- chapter 0 ----------------
def f_c0_1(s):
    L = fig_lines(s)
    keys = re.search(r'（(.+?)）', L[0]).group(1).split('／')
    cards = []
    for l in L[1:]:
        m = re.match(r'^\d+\.\s*(.+)$', l)
        if not m:
            continue
        vals = m.group(1).split('／')
        rows = ''.join(f'<p class="ck">{esc(k)}</p><p class="{"cv1" if i == 0 else "cv2"}">{sym(v)}</p>'
                       for i, (k, v) in enumerate(zip(keys, vals)))
        cards.append(f'<div class="card c3">{rows}</div>')
    return f'<div class="cards row3">{"".join(cards)}</div>'


def p_smile(w, h):
    d = D('c3_strip_contrib')
    K = d['strikes']; v = [x * 100 for x in d['vol']]
    host = Host(w, h)
    p = Plot(host, 96, 20, w - 20, h - 48, (3000, 6000), (0, 70))
    p.axes(xt=(3000, 4000, 5000, 6000), yt=(0, 20, 40, 60), yfmt=lambda y: f'{y}%')
    p.line(K, v, TERRA, 4)
    sel = [i for i in range(0, len(K), 8)]
    for i in sel:
        p.dot(K[i], v[i], 6, TERRA)
    p.done('隱含波動率對履約價的示意曲線，左高右低')
    host.lab(p.X(3900), p.Y(56), 330, '每個履約價一個數字', 'terra')
    return host.html()


def p_gamma(w, h, big=False):
    d = D('c1_dollar_gamma')
    S, g = d['S'], d['dollar_gamma']
    host = Host(w, h)
    p = Plot(host, 96 if big else 72, 30, w - 24, h - 48, (50, 150), (0, 440))
    p.axes(xt=(50, 70, 100, 130, 150) if big else (50, 100, 150), yt=(0, 100, 200, 300, 400) if big else (0, 200, 400))
    p.line(S, g, SAGE, 4)
    return host, p


def f_c0_2(s):
    left = p_smile(450, 400)
    host, p = p_gamma(450, 400)
    p.vline(100)
    p.done('一口選擇權的變異數曝險對股價的鐘形曲線，峰在履約價 100')
    host.lab(p.X(113), p.Y(420), 130, '股價走遠，曝險消失', 'sage')
    right = host.html()
    return (f'<div class="row2"><div class="pane"><p class="sub2">隱含波動率對履約價</p><p class="tag">示意圖</p>{left}'
            f'<p class="cap">橫軸：履約價（遠期價 5000）</p></div>'
            f'<div class="pane"><p class="sub2">變異數曝險對股價</p><p class="tag ghost">履約價 100</p>{right}'
            f'<p class="cap">橫軸：股價（履約價 100）</p></div></div>')


def f_c0_3(s):
    pts = re.findall(r'(\d{4}) ([^、。]+)', s['fig'][0])
    n = len(pts); w, h = 760, 560
    host = Host(w, h)
    step = (h - 60) / (n - 1)
    body = [f'<line x1="150" y1="30" x2="150" y2="{30 + step * (n - 1):.0f}" stroke="{LINE}" stroke-width="3"/>']
    for i, (y, t) in enumerate(pts):
        cy = 30 + step * i
        hl = y in ('2003', '2004')
        body.append(f'<circle cx="150" cy="{cy:.0f}" r="{13 if hl else 10}" fill="{TERRA if hl else PAPER}" stroke="{TERRA}" stroke-width="3"/>')
        host.lab(0, cy - 26, 120, y, 'r yr')
        host.lab(190, cy - 22, 560, esc(t), 'ev')
    host.svg(''.join(body), '時間軸：' + '、'.join(f'{y} {t}' for y, t in pts))
    return host.html()


def f_c0_4(s):
    rows = [ [c.strip() for c in l.strip().strip('|').split('|')] for l in s['fig'] if l.strip().startswith('|')]
    rows = [r for r in rows if not all(re.fullmatch(r':?-+:?', c) for c in r if c)]
    head = ''.join(f'<th>{sym(c)}</th>' for c in rows[0])
    body = ''.join('<tr>' + ''.join(f'<td>{sym(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
    return f'<table class="ctb"><tr>{head}</tr>{body}</table>'


# ---------------- chapter 1 ----------------
def f_c1_3(s):
    host, p = p_gamma(960, 540, big=True)
    p.vline(100); 
    d = D('c1_dollar_gamma'); S, g = d['S'], d['dollar_gamma']
    gi = {round(x): y for x, y in zip(S, g)}
    p.dot(100, gi[100], 9, TERRA); p.dot(70, gi[70], 8, INK); p.dot(130, gi[130], 8, INK)
    p.done('金額 Gamma 對股價的曲線，履約價 100、三個月、波動率 20%；峰在 S=100，S=70 和 S=130 幾乎為 0')
    host.lab(p.X(100) + 22, p.Y(gi[100]) - 2, 180, '曝險最大', 'terra')
    host.lab(p.X(70) - 100, p.Y(gi[70]) - 84, 200, '幾乎沒有曝險', 'c ink')
    host.lab(p.X(130) - 100, p.Y(gi[130]) - 84, 200, '幾乎沒有曝險', 'c ink')
    host.lab(p.X(150) - 160, p.t - 10, 160, '橫軸：股價 S', 'r ax')
    return (f'<div class="pane"><p class="sub2">金額 Gamma（½ΓS² 中的 ΓS²）</p>{host.html()}'
            f'<p class="cap">履約價 100、三個月、波動率 20%</p></div>')





# ---------------- chapter 2 ----------------
def f_c2_2(s):
    d = D('c2_strip_flat')
    S = d['S']
    host = Host(960, 540)
    p = Plot(host, 96, 20, 940, 492, (60, 140), (0, 1.15))
    p.axes(xt=(60, 80, 100, 120, 140), yt=(0, 0.5, 1.0), yfmt=lambda y: f'{y:.1f}')
    for k in d['show_strikes']:
        p.line(S, d['bumps'][str(k)], SAGE, 2.5)
    p.line(S, d['total'], TERRA, 5)
    p.done('七座小山（履約價 70 到 130，每座乘上 1/K²）和它們加總起來的平線，高度 1')
    for k in d['show_strikes']:
        pk = max(d['bumps'][str(k)])
        host.lab(p.X(k) - 40, p.Y(pk) - 34, 80, f'{k}', 'c sage')
    host.lab(p.X(60) + 12, p.Y(1.0) - 40, 300, '總和（所有履約價）', 'terra')
    return (f'<div class="pane"><p class="sub2">乘上 1/K² 的金額 Gamma</p>{host.html()}'
            f'<p class="cap">橫軸：股價 S；小山上的數字是履約價</p></div>')


# ---------------- chapter 3 ----------------
def f_c3_5(s):
    d = D('c3_strip_contrib')
    names = re.findall(r'([^：、]+?) (\d+\.\d)%', s['fig'][0])
    vals = list(d['buckets'].values())
    assert len(names) == len(vals) == 6
    for (n, v), x in zip(names, vals):
        assert abs(float(v) - x * 100) < 0.051, (n, v, x)
    host = Host(960, 480)
    base, top, l, r = 370, 40, 40, 940
    slot = (r - l) / 6; bw = 96; mx = 40.0
    body = [f'<line x1="{l}" y1="{base}" x2="{r}" y2="{base}" stroke="{LINE}" stroke-width="2"/>']
    for i, ((n, v), x) in enumerate(zip(names, vals)):
        cx = l + slot * (i + 0.5); hgt = x * 100 / mx * (base - top)
        col = TERRA if '賣權' in n else SAGE
        body.append(f'<rect x="{cx - bw / 2:.1f}" y="{base - hgt:.1f}" width="{bw}" height="{hgt:.1f}" rx="3" fill="{col}"/>')
        host.lab(cx - 70, base - hgt - 40, 140, f'{v}%', 'c ink')
        host.lab(cx - 74, base + 12, 148, esc(n), 'c')
    host.svg(''.join(body), '六段履約價對 VIX² 的貢獻比例：' + '、'.join(f'{n} {v}%' for n, v in names))
    leg = legend([(swatch(TERRA, kind='box'), '賣權'), (swatch(SAGE, kind='box'), '買權')])
    return (f'<div class="pane"><div class="hrow"><p class="sub2">每段履約價占 VIX² 的比例</p><p class="tag">示意圖</p></div>'
            f'{host.html()}{leg}<p class="cap">履約價以相對遠期價的百分比分段</p></div>')


# ---------------- chapter 4 ----------------
def f_c4_3(s):
    w, h = 560, 470
    host = Host(w, h)
    p = Plot(host, 40, 30, w - 20, h - 50, (0, 10), (0, 3.4))
    xs = [i / 20 for i in range(0, 201)]
    p.axes(xt=(), yt=(), grid=False)
    p.line(xs, [math.sqrt(x) for x in xs], INK, 3.5)
    x1, x2 = 0.0, 9.0; xm = (x1 + x2) / 2
    p.body.append(f'<line x1="{p.X(x1):.1f}" y1="{p.Y(0):.1f}" x2="{p.X(x2):.1f}" y2="{p.Y(3):.1f}" stroke="{LINE}" stroke-width="2.5" stroke-dasharray="8 6"/>')
    p.vline(xm, HAIR, '4 6', 0, 3.2)
    p.dot(x1, 0, 8, INK); p.dot(x2, 3, 8, INK)
    p.dot(xm, math.sqrt(xm), 9, TERRA); p.dot(xm, 1.5, 9, SAGE)
    gx = p.X(xm) + 26
    p.body.append(f'<path d="M{gx - 8},{p.Y(math.sqrt(xm)):.1f} h8 V{p.Y(1.5):.1f} h-8" fill="none" stroke="{OCHRE}" stroke-width="3"/>')
    p.done('√x 的凹曲線：曲線上兩點的連線在曲線下方，先平均再開根號比先開根號再平均高，差距是 Jensen 缺口')
    host.lab(p.X(xm) - 250, p.Y(math.sqrt(xm)) - 46, 240, '先平均再開根號', 'r terra')
    host.lab(p.X(xm) + 14, p.Y(1.5) + 18, 220, '先開根號再平均', 'sage')
    host.lab(gx + 8, (p.Y(math.sqrt(xm)) + p.Y(1.5)) / 2 - 18, 170, 'Jensen 缺口', 'ochre')
    host.lab(p.X(9.6) - 40, p.Y(2.95) + 4, 80, '√x', 'c ink')
    host.lab(p.X(xm) - 60, p.b + 8, 120, '平均', 'c ax')
    return host.html()


def f_c4_5(s):
    g, _, _ = texsvg.svg(r'F = S\,e^{(r+c)T}', 34)
    v, _, _ = texsvg.svg(r'F_t = E^{\mathbb Q}_t[\mathrm{VIX}_T]', 34)
    def pane(name, ftx, broken, lab):
        host = Host(380, 210)
        col = SAGE if not broken else TERRA
        body = [f'<rect x="2" y="60" width="120" height="70" rx="6" fill="{PAPER2}" stroke="{LINE}" stroke-width="2"/>',
                f'<rect x="258" y="60" width="120" height="70" rx="6" fill="{PAPER2}" stroke="{LINE}" stroke-width="2"/>']
        if broken:
            body += [f'<line x1="126" y1="95" x2="178" y2="95" stroke="{col}" stroke-width="3"/>',
                     f'<line x1="200" y1="95" x2="244" y2="95" stroke="{col}" stroke-width="3"/>',
                     f'<path d="M244,86 L256,95 L244,104 Z" fill="{col}"/>',
                     f'<line x1="180" y1="82" x2="190" y2="108" stroke="{col}" stroke-width="3"/>',
                     f'<line x1="190" y1="82" x2="200" y2="108" stroke="{col}" stroke-width="3"/>']
        else:
            body += [f'<line x1="126" y1="95" x2="244" y2="95" stroke="{col}" stroke-width="3"/>',
                     f'<path d="M244,86 L256,95 L244,104 Z" fill="{col}"/>']
        host.svg(''.join(body), f'{name}：現貨到期貨' + ('，箭頭斷掉' if broken else ''))
        host.lab(2, 76, 120, '現貨', 'c ink'); host.lab(258, 76, 120, '期貨', 'c ink')
        host.lab(0, 140, 380, lab, 'c ' + ('terra' if broken else 'sage'))
        return (f'<div class="pane"><p class="sub2">{name}</p>{host.html()}<div class="fxw">{ftx}</div></div>')
    top = (f'<div class="row2">{pane("黃金", g, False, "買現貨、存起來、賣期貨")}'
           f'{pane("VIX", v, True, "現貨買不到")}</div>')
    vals = [('現貨', 38.57), ('近月', 32.10), ('次月', 30.39)]
    bars = ''.join(f'<div class="hb"><p class="hbn">{n}</p><div class="hbb" style="width:{x / 40 * 560:.0f}px"></div>'
                   f'<p class="hbv">{x:.2f}</p></div>' for n, x in vals)
    return (f'<div class="panes">{top}<div class="pane"><p class="sub2">2024 年 8 月 5 日收盤</p>{bars}</div></div>')


# ---------------- chapter 5 ----------------
def f_c5_1(s):
    d = D('c5_ou_curves')
    t = d['tau_years']
    host = Host(560, 400)
    p = Plot(host, 80, 20, 540, 352, (0, 1), (10, 42))
    p.axes(xt=(0, 0.5, 1), yt=(10, 20, 30, 40), xfmt=lambda x: f'{x:g}')
    p.body.append(f'<line x1="{p.l}" y1="{p.Y(20):.1f}" x2="{p.r}" y2="{p.Y(20):.1f}" stroke="{INK}" stroke-width="2" stroke-dasharray="8 6"/>')
    cols = {'12': SLATE, '16': SAGE, '25': OCHRE, '40': TERRA}
    for k, ys in d['curves'].items():
        p.line(t, ys, cols[k], 3.5)
    p.done('均值回歸模型的期貨曲線：現貨 12、16 時曲線往上，25、40 時往下，都回到 θ = 20')
    host.lab(p.X(1) - 140, p.Y(20) - 36, 140, 'θ = 20', 'r ink')
    leg = legend([(swatch(cols[k], w=3.5), f'現貨 {k}') for k in d['curves']])
    return (f'<div class="hrow"><p class="sub2">κ = 4</p><p class="tag">示意圖</p></div>{host.html()}'
            f'<p class="cap">橫軸：距到期的時間（年）</p>{leg}')


def fit_fns():
    return [(r'e^{-0.0716t}', lambda t: math.exp(-0.0716 * t), SLATE, '10 7'),
            (r'(1+t/1.80)^{-0.563}', lambda t: (1 + t / 1.80) ** -0.563, OCHRE, '3 6'),
            (r'0.698\,e^{-0.265t}+0.302\,e^{-0.0119t}', lambda t: 0.698 * math.exp(-0.265 * t) + 0.302 * math.exp(-0.0119 * t), SAGE, None)]


def f_c5_3(s):
    d = D('c5_events')
    host = Host(960, 470)
    p = Plot(host, 96, 16, 940, 426, (0, 120), (-0.7, 1.05))
    p.axes(xt=(0, 20, 40, 60, 80, 100, 120), yt=(-0.5, 0, 0.5, 1.0), yfmt=lambda y: f'{y:g}')
    T = list(range(121))
    for e in d['events']:
        p.line(T, e['ex'], LINE, 1.5, op=0.45)
    names = ['單一指數', '冪律', '兩個指數相加']
    for (tx, f, col, dash), nm in zip(fit_fns(), names):
        p.line(T, [f(t) for t in T], col, 3, dash)
    p.line(T, d['median_ex'], TERRA, 5)
    p.done('12 次 VIX 飆高之後超出平常水準的比例（細線），中位數（粗線）和三條擬合線')
    host.lab(p.X(120) - 330, p.t, 330, '縱軸：超出平常水準的比例（高點 = 1）', 'r ax')
    items = [(swatch(LINE, w=2), '12 次事件'), (swatch(TERRA, w=5), '中位數')]
    for (tx, f, col, dash), nm in zip(fit_fns(), names):
        sv, _, _ = texsvg.svg(tx, 26, cls='ifx')
        items.append((swatch(col, dash, 3), f'{nm}</p>{sv}<p class="lgt">'))
    return (f'<div class="pane">{host.html()}<p class="cap">橫軸：高點之後的交易日</p>{legend(items)}</div>')


def f_c5_4(s):
    d = D('c5_events')
    ev = d['events']
    rows = s['data'][1:]
    assert [r[0] for r in rows] == [e['date'] for e in ev]
    for r, e in zip(rows, ev):
        for v, k in zip(r[1:], ('pre', 'f2', 'f1', 'spot')):
            assert abs(float(v) - e[k]) < 0.06, (r, k, e[k])
    host = Host(790, 520)
    l, r_, top, rh = 20, 770, 10, 38
    p = Plot(host, l, top, r_, top + rh * 12, (0, 90), (0, 12))
    body = []
    for x in (0, 20, 40, 60, 80):
        body.append(f'<line x1="{p.X(x):.1f}" y1="{top}" x2="{p.X(x):.1f}" y2="{top + rh * 12}" stroke="{HAIR}" stroke-width="1.5"/>')
        host.lab(p.X(x) - 40, top + rh * 12 + 8, 80, str(x), 'c ax')
    cols = [('pre', LINE), ('f2', SAGE), ('f1', OCHRE), ('spot', TERRA)]
    for i, (rw, e) in enumerate(zip(rows, ev)):
        cy = top + rh * (i + 0.5)
        vals = [float(v) for v in rw[1:]]
        body.append(f'<line x1="{p.X(min(vals)):.1f}" y1="{cy:.1f}" x2="{p.X(max(vals)):.1f}" y2="{cy:.1f}" stroke="{LINE}" stroke-width="2"/>')
        for v, (k, c) in zip(vals, cols):
            body.append(f'<circle cx="{p.X(v):.1f}" cy="{cy:.1f}" r="9" fill="{c}"/>')
    host.svg(''.join(body), '12 次飆高當天的平常水準、次月期貨、近月期貨和現貨')
    for i, rw in enumerate(rows):
        pass
    datecol = ''.join(f'<p class="dt">{rw[0]}</p>' for rw in rows)
    leg = legend([(swatch(c, kind='dot'), n) for (k, c), n in zip(cols, ['平常水準', '次月期貨', '近月期貨', '現貨'])])
    return (f'<div class="pane">{leg}<div class="dprow"><div class="dcol">{datecol}</div>{host.html()}</div>'
            f'<p class="cap">橫軸：VIX 點數</p></div>')


def f_c5_6(s):
    d = D('c5_events')
    host = Host(960, 470)
    p = Plot(host, 96, 16, 940, 426, (0, 120), (0, 1.05))
    p.axes(xt=(0, 20, 40, 60, 80, 100, 120), yt=(0, 0.5, 1.0), yfmt=lambda y: f'{y:g}')
    T = [i / 2 for i in range(241)]
    fast = lambda t: 0.698 * math.exp(-0.265 * t)
    slow = lambda t: 0.302 * math.exp(-0.0119 * t)
    p.line(list(range(121)), d['median_ex'], LINE, 3)
    p.line(T, [fast(t) for t in T], TERRA, 3.5, '10 7')
    p.line(T, [slow(t) for t in T], SAGE, 3.5, '10 7')
    p.line(T, [fast(t) + slow(t) for t in T], INK, 3.5)
    p.vline(2.6, TERRA, '4 5', 0, 1.0); p.vline(58, SAGE, '4 5', 0, 1.0)
    p.done('中位數路徑和雙指數擬合的兩個成分：快的半衰期 2.6 天，慢的 58 天')
    host.lab(p.X(2.6) + 10, p.Y(0.98), 240, '半衰期 2.6 天', 'terra')
    host.lab(p.X(58) + 10, p.Y(0.6), 200, '半衰期 58 天', 'sage')
    a, _, _ = texsvg.svg(r'0.698\,e^{-0.265t}', 26, cls='ifx')
    b, _, _ = texsvg.svg(r'0.302\,e^{-0.0119t}', 26, cls='ifx')
    items = [(swatch(LINE, w=3), '中位數路徑'), (swatch(TERRA, '10 7', 3.5), f'快的成分</p>{a}<p class="lgt">'),
             (swatch(SAGE, '10 7', 3.5), f'慢的成分</p>{b}<p class="lgt">'), (swatch(INK, w=3.5), '兩者的和')]
    return (f'<div class="pane">{host.html()}<p class="cap">橫軸：高點之後的交易日；縱軸：超出平常水準的比例</p>{legend(items)}</div>')


FIGS = {'c0-1': f_c0_1, 'c0-2': f_c0_2, 'c0-3': f_c0_3, 'c0-4': f_c0_4, 'c1-3': f_c1_3, 'c2-2': f_c2_2,
        'c3-5': f_c3_5, 'c4-3': f_c4_3, 'c4-5': f_c4_5, 'c5-1': f_c5_1, 'c5-3': f_c5_3, 'c5-4': f_c5_4, 'c5-6': f_c5_6}
PARTS = {'c5-3': [3, 3], 'c5-4': [2, 2]}
TXTW = {'c0-1': 560, 'c0-2': 620, 'c4-5': 760}


# ======================= part 2 =======================
ASSETS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets.json')))
WHITE = '#FBF8F1'


def quotes(t):
    return re.findall(r'「([^」]+)」', t)


def box(x, y, w, h, inner, tone='paper2'):
    return f'<div class="bx tone-{tone}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>'


def bars_grouped(groups, series, w, h, ymax, yt, values=False, fmt='{:.3f}', l=80, gap_ratio=0.28, aria=''):
    """series: list of (name, color, values). Returns host html."""
    host = Host(w, h)
    p = Plot(host, l, 20, w - 10, h - 46, (0, len(groups)), (0, ymax))
    p.axes(yt=yt, yfmt=lambda y: f'{y:g}')
    n = len(series)
    gw = (p.r - p.l) / len(groups)
    bw = gw * (1 - gap_ratio) / n
    for gi, g in enumerate(groups):
        x0 = p.l + gi * gw + gw * gap_ratio / 2
        for si, (nm, col, vals) in enumerate(series):
            v = vals[gi]
            x = x0 + si * bw
            p.body.append(f'<rect x="{x + 2:.1f}" y="{p.Y(v):.1f}" width="{bw - 4:.1f}" height="{p.b - p.Y(v):.1f}" fill="{col}"/>')
            if values:
                host.lab(x - 20, p.Y(v) - 32, bw + 40, fmt.format(v), 'c ink sm')
        host.lab(x0 - 10, p.b + 8, gw * (1 - gap_ratio) + 20, str(g), 'c ax')
    p.done(aria)
    return host.html()


def f_c6_1(s):
    L = ' '.join(s['fig'])
    items = quotes(L)
    refs = re.search(r'對應的頁：(.+?)。', L).group(1).split('、')
    w, bh, gap = 700, 68, 26
    host = Host(w, len(items) * bh + (len(items) - 1) * gap)
    body = []
    for i, (t, r) in enumerate(zip(items, refs)):
        y = i * (bh + gap)
        host.raw(box(0, y, 520, bh, f'<p class="bt c">{esc(t)}</p>', 'terra' if i in (2, 5) else 'paper2'))
        pg = re.sub(r'(c\d+-\d+)', lambda m: '第 {{PAGE:' + m.group(1) + '}} 頁', r).replace(' 到 ', '–')
        host.lab(540, y + bh / 2 - 17, 160, pg, 'ax')
        if i:
            body.append(f'<line x1="260" y1="{y - gap + 2}" x2="260" y2="{y - 10}" stroke="{LINE}" stroke-width="3"/>'
                        f'<path d="M251,{y - 12} L260,{y - 1} L269,{y - 12} Z" fill="{LINE}"/>')
    host.svg(''.join(body), '流程：' + ' → '.join(items))
    return host.html()


def f_c7_5(s):
    d = D('zl_curves')
    host = Host(560, 420)
    p = Plot(host, 80, 20, 540, 372, (0, 250), (10, 42))
    p.axes(xt=(0, 125, 250), yt=(10, 20, 30, 40))
    for k, col in (('calm', SAGE), ('stress', TERRA)):
        xs = [0] + [a for a, b in d[k]]
        ys = [15.63 if k == 'calm' else 40.0] + [b for a, b in d[k]]
        p.line([a for a, b in d[k]], [b for a, b in d[k]], col, 3.5)
    p.done('Zhu–Lian 公式算出的期貨曲線：現貨 15.63 往上走，現貨 40 往下走')
    host.lab(p.X(250) - 200, p.Y(d['calm'][-1][1]) + 10, 200, '現貨 15.63', 'r sage')
    host.lab(p.X(250) - 200, p.Y(d['stress'][-1][1]) - 42, 200, '現貨 40', 'r terra')
    return (f'{host.html()}<p class="cap">橫軸：到期天數；縱軸：期貨價格</p>'
            f'<p class="cap">參數取論文 Table II 的 SV 欄</p>')


def f_c8_1(s):
    rows = D('zl_convexity')['rows']
    sv = [r[0] for r in rows]
    host = Host(960, 430)
    p = Plot(host, 96, 20, 940, 384, (0.1, 1.0), (8, 22))
    p.axes(xt=(0.1, 0.4, 0.7, 1.0), yt=(10, 14, 18, 22), xfmt=lambda x: f'{x:g}')
    p.line(sv, [r[2] for r in rows], LINE, 2)
    p.line(sv, [r[3] for r in rows], SLATE, 3.5, '10 7')
    p.line(sv, [r[1] for r in rows], TERRA, 5)
    p.vline(0.3856, INK, '4 5')
    p.done('期貨價格對 σ_V：精確值、二階近似、遠期變異數開根號')
    host.lab(p.X(0.3856) + 10, p.Y(13.2), 200, '論文的估計值', 'ink')
    leg = legend([(swatch(TERRA, w=5), '精確值'), (swatch(SLATE, '10 7', 3.5), '二階近似'),
                  (swatch(LINE, w=2), '遠期變異數開根號（20.575）')])
    return f'<div class="pane">{host.html()}<p class="cap">橫軸：σ<sub>V</sub>（波動率的波動率）；縱軸：期貨價格</p>{leg}</div>'


def md_table(lines, cls='ctb'):
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines if l.strip().startswith('|')]
    rows = [r for r in rows if not all(re.fullmatch(r':?-+:?', c) for c in r if c)]
    head = ''.join(f'<th>{sym(c)}</th>' for c in rows[0])
    body = ''.join('<tr>' + ''.join(f'<td>{sym(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
    return f'<table class="{cls}"><tr>{head}</tr>{body}</table>'


def f_c8_2(s):
    return f'<div class="pane"><p class="sub2">論文 Table II</p>{md_table(s["fig"])}</div>'


def f_c8_3(s):
    d = D('zl_table4')
    ser = [('SV', LINE, d['RMSE']['SV']), ('SVJ', SLATE, d['RMSE']['SVJ']), ('SVVJ', OCHRE, d['RMSE']['SVVJ']), ('SVJJ', TERRA, d['RMSE']['SVJJ'])]
    h = bars_grouped(d['buckets'], ser, 960, 480, 3.6, (0, 1, 2, 3), values=True, aria='四個模型在三個天期組的均方根誤差')
    leg = legend([(swatch(c, kind='box'), n) for n, c, _ in ser])
    return f'<div class="pane"><p class="sub2">均方根誤差（VIX 點數）</p>{h}{leg}</div>'


def f_c8_4(s):
    q = quotes(' '.join(s['fig']))
    cols = [(q[0], q[1:4], 'sage'), (q[4], q[5:8], 'terra')]
    out = ''
    for head, items, tone in cols:
        cards = ''.join(f'<div class="card tone-{tone}"><p class="cv1">{esc(t)}</p></div>' for t in items)
        out += f'<div class="pane c3"><p class="sub2">{esc(head)}</p><div class="cards">{cards}</div></div>'
    return f'<div class="row2">{out}</div>'


def imgcard(name, alt, w):
    from PIL import Image
    iw, ih = Image.open(f'{ROOT}/img/{name}').size
    h = round(w * ih / iw)
    return f'<div class="imgcard"><img src="{ASSETS[name]}" alt="{H.escape(alt)}" style="width:{w}px;height:{h}px;object-fit:contain"></div>'


def f_c8_5(s):
    return imgcard('zhu_vix_compare.png', '論文 SV 參數定價 2018 年 11 月以後近月 VIX 期貨的結果（課堂報告第 18 頁的圖）', 960)


def f_c9_1(s):
    d = D('pa_oos_ladder')['weighted']
    names = [('一個因子', 'one_state'), ('兩個狀態', 'two_state_tied'), ('三個狀態', 'three_state'), ('兩個因子', 'two_factor')]
    host = Host(780, 460)
    p = Plot(host, 80, 30, 770, 400, (0, 4), (0, 2.6))
    p.axes(yt=(0, 1, 2), yfmt=lambda y: f'{y:g}')
    for i, (n, k) in enumerate(names):
        v = d[k]; x = p.X(i + 0.5)
        p.body.append(f'<rect x="{x - 60:.1f}" y="{p.Y(v):.1f}" width="120" height="{p.b - p.Y(v):.1f}" fill="{TERRA if k == "two_factor" else SAGE}"/>')
        host.lab(x - 70, p.Y(v) - 38, 140, f'{v:.2f}', 'c ink')
        host.lab(x - 80, p.b + 8, 160, n, 'c')
    p.done('四種模型的樣本外均方根誤差：' + '、'.join(f'{n} {d[k]:.2f}' for n, k in names))
    return f'<div class="pane"><p class="sub2">樣本外均方根誤差（VIX 點數）</p>{host.html()}</div>'


def f_c9_3(s):
    d = D('pa_example_curve')
    host = Host(960, 260)
    p = Plot(host, 80, 30, 870, 210, (0, 6), (24, 33))
    p.axes(yt=(25, 29, 33), yfmt=lambda y: f'{y:g}')
    xs = list(range(7))
    p.line(xs, d['values'], INK, 3)
    for i, v in enumerate(d['values']):
        p.dot(i, v, 8, TERRA if i == 5 else INK)
        host.lab(p.X(i) - 60, p.b + 8, 120, d['labels'][i], 'c ax')
    p.done('2020 年 6 月 3 日的期貨曲線，第 5 個月份隆起')
    host.lab(p.X(5) - 120, p.Y(31.2) - 40, 240, '2020 年 10 月合約', 'c terra')
    tbl = md_table(s['fig'], 'ctb sm')
    return f'<div class="pane"><p class="sub2">2020 年 6 月 3 日的曲線</p>{host.html()}{tbl}</div>'


def f_c10_3(s):
    d = D('pa_loadings')
    t = d['tau_years']
    host = Host(960, 300)
    p = Plot(host, 80, 20, 930, 254, (0, 1), (0, 1.05))
    p.axes(xt=(0, 0.25, 0.5, 0.75, 1), yt=(0, 0.5, 1.0), xfmt=lambda x: f'{x:g}', yfmt=lambda y: f'{y:g}')
    p.line(t, d['B'], SAGE, 4); p.line(t, d['C'], TERRA, 4)
    pk = d['C_peak_tau_days'] / 365
    p.dot(pk, d['C_peak'], 9, TERRA)
    p.done('兩個載荷 B(τ) 和 C(τ)：B 快速衰減，C 先升後降，在 0.36 年達到 0.76')
    host.lab(p.X(pk) - 100, p.Y(d['C_peak']) - 42, 200, '0.36 年，0.76', 'c terra')
    host.lab(p.X(0.05), p.Y(0.55), 200, 'B(τ)：現貨', 'sage')
    host.lab(p.X(0.75), p.Y(0.62) , 200, 'C(τ)：中樞', 'terra')
    h2 = Host(960, 170)
    q = Plot(h2, 80, 16, 930, 126, (0, 1), (18, 30))
    q.axes(xt=(0, 0.5, 1), yt=(20, 25, 30), xfmt=lambda x: f'{x:g}', yfmt=lambda y: f'{y:g}')
    ex = d['example_curve_S20_theta30']
    q.line(t, ex, INK, 3.5)
    im = max(range(len(ex)), key=lambda i: ex[i])
    q.done('S=20、θ=30 時的示範曲線，先升後降')
    h2.lab(q.X(t[im]) - 60, q.Y(ex[im]) - 40, 120, '隆起', 'c ink')
    return (f'<div class="pane"><p class="sub2">載荷</p>{h.html() if False else host.html()}'
            f'<p class="sub2">示範曲線（S<sub>t</sub> = 20、θ<sub>t</sub> = 30）</p>{h2.html()}<p class="cap">橫軸：到期時間（年）</p></div>')


def f_c10_5(s):
    d = D('pa_oos_ladder')
    ser = [('一個狀態', HAIR, d['one_state']), ('兩個狀態', LINE, d['two_state_tied']),
           ('三個狀態', SLATE, d['three_state']), ('兩因子', TERRA, d['two_factor'])]
    h = bars_grouped(d['years'], ser, 960, 480, 3.0, (0, 1, 2, 3), aria='5 個測試年度、四種模型的樣本外誤差')
    leg = legend([(swatch(c, kind='box'), n) for n, c, _ in ser])
    return f'<div class="pane"><p class="sub2">樣本外均方根誤差（VIX 點數），依測試年度</p>{h}{leg}</div>'


def f_c10_6(s):
    L = ' '.join(s['fig'])
    m = re.findall(r'欄「([^」]+)」：([^。]+)。', L)
    banner = re.search(r'橫幅：「([^」]+)」', L).group(1)
    out = ''
    for (head, items), tone in zip(m, ('paper2', 'sage')):
        cards = ''.join(f'<div class="card tone-{tone}"><p class="cv2">{sym(t)}</p></div>' for t in items.split('、'))
        out += f'<div class="pane c3"><p class="sub2">{sym(head)}</p><div class="cards">{cards}</div></div>'
    return f'<div class="panes"><div class="row2">{out}</div><p class="banner">{sym(banner)}</p></div>'


def f_c11_1(s):
    d = D('nov_window_dec2017')
    days = d['days']
    cnt = {k: sum(1 for x in days if x['kind'] == k) for k in ('交易日', '週末', '休市')}
    line = re.search(r'「(\d+ 個交易日、\d+ 個週末日、\d+ 個休市日)」', ' '.join(s['fig'])).group(1)
    assert line == f'{cnt["交易日"]} 個交易日、{cnt["週末"]} 個週末日、{cnt["休市"]} 個休市日', (line, cnt)
    fill = {'交易日': 'cal-t', '週末': 'cal-w', '休市': 'cal-h'}
    rows = ''
    for r in range(2):
        cells = ''
        for i in range(15):
            k = r * 15 + i; x = days[k]
            show = k in (0, 29) or x['kind'] == '休市'
            md = f'{int(x["date"][5:7])}/{int(x["date"][8:10])}'
            cells += (f'<div class="calc"><p class="cwd">{x["weekday"]}</p><div class="cbox {fill[x["kind"]]}"></div>'
                      f'<p class="cdt">{md if show else "&#160;"}</p></div>')
        rows += f'<div class="calrow">{cells}</div>'
    leg = legend([(f'<div class="cbox sm cal-t"></div>', '交易日'), (f'<div class="cbox sm cal-w"></div>', '週末'),
                  (f'<div class="cbox sm cal-h"></div>', '休市日')])
    return (f'<div class="pane"><p class="sub2">{esc(d["contract"])}的結算窗口（{d["window"].replace("-", "/").replace("/", "-")}）</p>'
            f'{rows}{leg}<p class="cap ink2">{line}</p></div>')


def f_c11_3(s):
    return imgcard('nov_fig2_holiday_by_rank.png', '11 月報告圖 2：A 圖是休市日效應按合約排序分開估計；B 圖是現貨 VIX 星期一到星期五的平均日變化和日曆模型算出的值', 1000)


def f_c11_4(s):
    return imgcard('nov_fig1_example_curves.png', '11 月報告圖 1：2024 年 7 月 17 日和 2017 年 11 月 14 日的期貨曲線，灰線是沒有日曆的三因子模型，藍線加了日曆', 1000)


def f_c11_6(s):
    d = D('nov_params')
    hl = d['half_lives_Q_days']
    names = [('快', 'fast'), ('中', 'mid'), ('慢', 'slow')]
    bars = ''.join(f'<div class="hb"><p class="hbn">{n}</p><div class="hbb" style="width:{hl[k] / 503 * 600:.0f}px;background:{c}"></div>'
                   f'<p class="hbv">{hl[k]} 天</p></div>' for (n, k), c in zip(names, (TERRA, OCHRE, SAGE)))
    sq = lambda v, lab, col: (f'<div class="wq"><div class="wqb" style="width:{round(200 * math.sqrt(v))}px;height:{round(200 * math.sqrt(v))}px;background:{col}"></div>'
                              f'<p class="wqv">{lab}</p></div>')
    sqs = (sq(1.0, '交易日 1', HAIR) + sq(d['w_hol'], f'平日休市 {d["w_hol"]:.2f}', TERRA) + sq(d['w_wk'], f'週末日 {d["w_wk"]:.2f}', SLATE))
    return (f'<div class="panes"><div class="pane"><p class="sub2">三個半衰期（日曆天）</p>{bars}</div>'
            f'<div class="pane"><p class="sub2">日曆權重（面積照比例）</p><div class="wqrow">{sqs}</div></div></div>')


def f_c11_7(s):
    d = D('nov_oos')
    ser = [('Paper A 的模型', LINE, d['old']), ('三因子', SLATE, d['log3']), ('三因子加日曆', TERRA, d['log3c'])]
    h = bars_grouped([str(y)[2:] and str(y) for y in d['years']], ser, 840, 420, 1.6, (0, 0.5, 1.0, 1.5), l=70, aria='10 個測試年度、三個模型的樣本外誤差')
    p = d['pooled_spot_update']
    nums = [('Paper A', p['old']), ('三因子', p['log3']), ('加日曆', p['log3c']), ('大選隨價格更新', p['log3ce'])]
    big = ''.join(f'<div class="bn"><p class="bnv">{v:.3f}</p><p class="bnl">{n}</p></div>' for n, v in nums)
    leg = legend([(swatch(c, kind='box'), n) for n, c, _ in ser])
    return f'<div class="pane"><div class="bnrow">{big}</div>{h}{leg}<p class="cap">縱軸：誤差（VIX 點數）；橫軸：測試年度</p></div>'


def f_c11_8(s):
    d = D('nov_params')['shape_two_turns_pct']
    vals = [('原始價格', d['raw']), ('除掉日曆之後', d['calendar_fixed']), ('再除掉大選狀態之後', d['calendar_plus_election_state'])]
    bars = ''.join(f'<div class="hb"><p class="hbn2">{n}</p><div class="hbb" style="width:{v / 10 * 420:.0f}px"></div><p class="hbv">{v}%</p></div>' for n, v in vals)
    p = D('nov_oos')['pooled_spot_update']
    big = (f'<div class="bnrow"><div class="bn"><p class="bnv">{p["rw_times_spot_move"]:.3f}</p><p class="bnl">最笨的基準的誤差</p></div>'
           f'<div class="bn"><p class="bnv mute">{p["log3c"]:.3f}</p><p class="bnl">三因子加日曆</p></div></div>')
    return f'<div class="panes"><div class="pane"><p class="sub2">曲線轉折兩次以上的日子</p>{bars}</div>{big}</div>'


def custom_c12_1(ch, s, C):
    tbl = md_table(s['fig'], 'ftb')
    return [(s['id'], f'<section id="{s["id"]}" class="content full">{C.title_block(s["title"])}'
                      f'{"".join(C.para(t, "bd") for t in s["text"])}{tbl}{C.src_line(s)}{C.foot(ch["name"])}{C.notes(s["terms"])}</section>')]


def custom_c12_2(ch, s, C):
    pts = re.findall(r'(\d+(?:\.\d+)?)（([^）]+)）', s['fig'][0])
    host = Host(1664, 200)
    lo, hi = math.log10(1), math.log10(300)
    X = lambda v: 40 + (math.log10(v) - lo) / (hi - lo) * 1584
    body = [f'<line x1="40" y1="100" x2="1624" y2="100" stroke="{LINE}" stroke-width="3"/>']
    for t in (1, 3, 10, 30, 100, 300):
        body.append(f'<line x1="{X(t):.1f}" y1="92" x2="{X(t):.1f}" y2="108" stroke="{LINE}" stroke-width="2"/>')
    cols = [TERRA, OCHRE, SAGE]
    for (v, lab), c in zip(pts, cols):
        body.append(f'<circle cx="{X(float(v)):.1f}" cy="100" r="13" fill="{c}"/>')
        host.lab(X(float(v)) - 100, 40, 200, v, 'c big')
        host.lab(min(max(X(float(v)) - 160, 0), 1664 - 320), 122, 320, esc(lab), 'c ink')
    for t in (1, 300):
        host.lab(X(t) - 40, 122, 80, str(t), 'c ax')
    host.svg(''.join(body), '對數刻度的時間軸（1 到 300 個交易日）：' + '、'.join(f'{v}（{l}）' for v, l in pts))
    k = 3
    c1 = ''.join(C.para(t, 'bd') for t in s['text'][:k]); c2 = ''.join(C.para(t, 'bd') for t in s['text'][k:])
    return [(s['id'], f'<section id="{s["id"]}" class="content axisl dense">{C.title_block(s["title"])}'
                      f'<div class="pane">{host.html()}<p class="cap">橫軸：交易日（對數刻度，1 到 300）</p></div>'
                      f'<div class="row"><div class="txt col2">{c1}</div><div class="txt col2">{c2}</div></div>'
                      f'{C.src_line(s)}{C.foot(ch["name"])}{C.notes(s["terms"])}</section>')]


def closing_slide(cl):
    title = next(l.split('：', 1)[1] for l in cl['lines'] if l.startswith('標題：'))
    items = [re.match(r'^\d+\.\s*(.+?)（(.+?)）$', l.strip()).groups() for l in cl['lines'] if re.match(r'^\s*\d+\.', l)]
    bw, bh, gx, gy = 340, 120, 68, 120
    host = Host(1664, 2 * bh + gy + 50)
    body = []
    for i, (t, c) in enumerate(items):
        r, k = divmod(i, 4)
        x = k * (bw + gx); y = r * (bh + gy)
        host.raw(box(x, y, bw, bh, f'<p class="bt c">{esc(t)}</p>', 'terra' if i in (4, 7) else 'paper2'))
        host.lab(x, y + bh + 8, bw, esc(c), 'c ax')
        if k < 3:
            body.append(f'<line x1="{x + bw + 6}" y1="{y + bh / 2}" x2="{x + bw + gx - 14}" y2="{y + bh / 2}" stroke="{LINE}" stroke-width="3"/>'
                        f'<path d="M{x + bw + gx - 16},{y + bh / 2 - 9} L{x + bw + gx - 4},{y + bh / 2} L{x + bw + gx - 16},{y + bh / 2 + 9} Z" fill="{LINE}"/>')
    # row wrap arrow: from box 4 bottom down-left to box 5 top
    x4 = 3 * (bw + gx) + bw / 2; y4 = bh + 40; x5 = bw / 2; y5 = bh + gy - 8
    body.append(f'<polyline points="{x4},{y4} {x4},{bh + gy / 2 + 20} {x5},{bh + gy / 2 + 20} {x5},{y5 - 10}" fill="none" stroke="{LINE}" stroke-width="3"/>'
                f'<path d="M{x5 - 9},{y5 - 12} L{x5},{y5} L{x5 + 9},{y5 - 12} Z" fill="{LINE}"/>')
    host.svg(''.join(body), '鏈：' + ' → '.join(t for t, c in items))
    return f'<section id="closing" class="closing">{TB(title)}<div class="chainwrap">{host.html()}</div></section>'


def TB(t):
    return f'<div class="th"><h2 class="ttl">{sym(t)}</h2><hr class="rule"></div>'


FIGS.update({'c6-1': f_c6_1, 'c7-5': f_c7_5, 'c8-1': f_c8_1, 'c8-2': f_c8_2, 'c8-3': f_c8_3, 'c8-4': f_c8_4,
             'c8-5': f_c8_5, 'c9-1': f_c9_1, 'c9-3': f_c9_3, 'c10-3': f_c10_3, 'c10-5': f_c10_5, 'c10-6': f_c10_6,
             'c11-1': f_c11_1, 'c11-3': f_c11_3, 'c11-4': f_c11_4, 'c11-6': f_c11_6, 'c11-7': f_c11_7, 'c11-8': f_c11_8,
             'c12-1': None, 'c12-2': None})
CUSTOM = {'c12-1': custom_c12_1, 'c12-2': custom_c12_2}
IMGSLIDES = {'c8-5', 'c11-3', 'c11-4'}
PARTS.update({'c11-3': [3, 3]})
TXTW.update({'c6-1': 860})
VISW = {'c11-7': 840, 'c11-8': 760}
