"""Version-2 slides: dark chapter opener, blackboard derivation (手上有 / 行 / 得到 / 白話) with a figure card,
and 圖解 slides. Figure functions for v2 chapters live in FIGS2 (slide id -> function(slide, w, h) -> html)."""
import json, os, re, math, html as H
from rich import esc, utext
mtext = lambda t, px=0: utext(t)
import texsvg
from texsvg import CA, CB, CC, CX
from charts import ASSETS, swatch, Host, Plot, INK, BODY, MUTED, LINE, HAIR, PAPER

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FX, HAVE, GOT = 38, 32, 42
LEFT, GAP = 930, 56
RIGHT = 1664 - LEFT - GAP        # 678
CARD_IN = RIGHT - 56 - 2         # inner width of the figure card
GREYL = '#C9BFB0'


def D(p):
    return json.load(open(f'{ROOT}/data/{p}.json'))


BROKEN2 = []


def _splits(tex):
    """candidate break points at '+' / '=' whose enclosing groups are only colour macros"""
    out, stack, lr, i, par = [], [], 0, 0, 0
    while i < len(tex):
        m = re.match(r'\\(ca|cb|cc|cx)\{', tex[i:])
        if m:
            stack.append(m.group(0)); i += len(m.group(0)); continue
        if tex.startswith('\\left', i): lr += 1; i += 5; continue
        if tex.startswith('\\right', i): lr -= 1; i += 6; continue
        c = tex[i]
        if c == '\\': i += 2; continue
        if c == '{': stack.append('{')
        elif c == '}': stack.pop()
        elif c in '([': par += 1
        elif c in ')]': par -= 1
        elif c in '+=-' and lr == 0 and par == 0 and i > 0 and tex[i - 1] not in '^_' and all(x != '{' for x in stack) \
                and (c != '-' or tex[:i].rstrip()[-1:] not in '({[=,'):
            out.append((i, list(stack)))
        i += 1
    return out


def fx(tex, px, maxw, palette='normal', ink=None):
    w, h = texsvg.size(tex, px, palette)
    if w <= maxw:
        return texsvg.svg(tex, px, palette=palette, ink=ink)[0]
    px2 = math.floor(px * maxw / w * 10) / 10
    if px2 >= 34:
        return texsvg.svg(tex, px2, palette=palette, ink=ink)[0]
    best = None
    for i, st in _splits(tex):
        l1 = tex[:i] + '}' * len(st)
        l2 = '\\qquad {} ' + ''.join(st) + tex[i:]
        m = max(texsvg.size(l1, px, palette)[0], texsvg.size(l2, px, palette)[0])
        nxt = re.sub(r'^[+\-=]\s*(\\c[abcx]\{)?\s*', '', tex[i:])
        pen = 0 if nxt.startswith('\\int') else 1
        fits = px * maxw / m >= 30
        sc = (0 if fits else 1, pen if fits else 0, m)
        if best is None or sc < best[0]:
            best = (sc, l1, l2)
    assert best, ('formula too wide', tex)
    sc, l1, l2 = best
    m = max(texsvg.size(l1, px, palette)[0], texsvg.size(l2, px, palette)[0])
    p3 = min(px, math.floor(px * maxw / m * 10) / 10)
    assert p3 >= 30, ('formula too wide even broken', tex)
    BROKEN2.append(tex)
    a = texsvg.svg(l1, p3, palette=palette, ink=ink, label=tex)[0]
    b = texsvg.svg(l2, p3, palette=palette, ink=ink, label=tex + ' (continued)')[0]
    return f'<div class="fx2">{a}{b}</div>'


def notes(terms):
    if not terms:
        return ''
    def plain(z):
        z = re.sub(r'\$([^$]+)\$', lambda m: m.group(1).replace('\\Theta', 'Θ').replace('\\Gamma', 'Γ').replace('\\Delta', 'Δ'), z)
        return z
    return '<aside>' + '<br>'.join(['專有名詞'] + [esc(f'{en}｜{plain(zh)}') for en, zh in terms]) + '</aside>'


def title_block(t):
    return f'<div class="th"><h2 class="ttl">{mtext(t, 60)}</h2><hr class="rule"></div>'


def foot(chname):
    return f'<div class="foot"><p class="fl">{esc(chname)}</p><p class="pg"></p></div>'


def src_line(s):
    return f'<p class="src">來源：{esc(s["src"])}</p>' if s['src'] else ''


# ---------------- opener ----------------
def opener(ch):
    if not ch['goal_tex']:
        return (f'<section id="ch{ch["n"]}" class="opener2">'
                f'<p class="ey2">第 {ch["n"]} 章</p><h1 class="opn2">{esc(ch["name"])}</h1>'
                f'<p class="opq2">{esc(ch["q"])}</p>'
                + (f'<div class="endpt"><p class="oneline">{utext(ch["oneline"])}</p></div>' if ch.get('oneline') else '') + '</section>')
    goal = fx(ch['goal_tex'], 72, 1500, palette='light', ink='#F7EFDC')
    chips = ''
    for tex, mean in ch['legend']:
        mm = re.match(r'\\(c[abc])', tex)
        col = texsvg.PALETTES['light'][mm.group(1)] if mm else '#9C9184'
        sym_svg = texsvg.svg(tex, 34, palette='light', ink='#F7EFDC')[0]
        chips += (f'<div class="chip"><div class="sw" style="background:{col}"></div>'
                  f'<div class="chs">{sym_svg}</div><p class="chipt">{esc(mean)}</p></div>')
    return (f'<section id="ch{ch["n"]}" class="opener2">'
            f'<p class="ey2">第 {ch["n"]} 章</p><h1 class="opn2">{esc(ch["name"])}</h1>'
            f'<p class="opq2">{esc(ch["q"])}</p>'
            f'<div class="endpt"><p class="eplab">這一章要到達的式子</p><div class="epf">{goal}</div>'
            f'<div class="chips">{chips}</div></div></section>')


# ---------------- derivation ----------------
def line_html(ln):
    forms = ''.join(f'<div class="lf">{fx(t, FX, LEFT - 76)}</div>' for t in ln['tex'])
    return (f'<div class="ln"><p class="lnn">{ln["n"]}</p><div class="lnb">'
            f'<p class="pill">{mtext(ln["act"], 26)}</p>{forms}'
            f'<p class="why">{mtext(ln["why"], 27)}</p></div></div>')


def have_html(texs):
    fs = ''.join(f'<div class="hvf">{fx(t, HAVE, LEFT - 60)}</div>' for t in texs)
    return f'<div class="have"><p class="hvl">手上有</p>{fs}</div>'


def deriv(ch, s, parts=None):
    lines = s['lines']
    parts = parts or [len(lines)]
    fig = FIGS2[s['id']]
    out, k = [], 0
    for pi, c in enumerate(parts):
        first, last = pi == 0, pi == len(parts) - 1
        sid = s['id'] if first else f'{s["id"]}-{pi + 1}'
        title = s['title'] if first else s['title'] + '（續）'
        have = s['have'] if first else s['have'] + lines[k - 1]['tex'][-1:]
        body = (have_html(have) if have else '') + ''.join(line_html(l) for l in lines[k:k + c])
        k += c
        if last and s['got']:
            body += '<div class="got"><p class="gtl">得到</p>' + ''.join(f'<div class="gtf">{fx(t, GOT, LEFT - 60)}</div>' for t in s['got']) + '</div>'
        if last and s['plain']:
            body += f'<div class="plain"><p class="pll">白話</p><p class="plt">{mtext(s["plain"], 29)}</p></div>'
        out.append((sid, f'<section id="{sid}" class="content d2">{title_block(title)}'
                         f'<div class="cols"><div class="lcol">{body}</div><div class="rcol">{fig(s)}</div></div>'
                         f'{src_line(s)}{foot(ch["name"])}{notes(s["terms"])}</section>'))
    return out


PARTS2 = {'c11-12': [3, 2], 'c11-13': [2, 2], 'c12-2': [3, 2]}


WIDEPIC = {'c11-6': ('nov_fig2_holiday_by_rank.png', '11 月報告圖 2：A 是休市日的效應按合約月份分開估計，B 是現貨 VIX 星期一到星期五的平均日變化和日曆模型的值'),
           'c11-7': ('nov_fig1_example_curves.png', '11 月報告圖 1：2024 年 7 月 17 日和 2017 年 11 月 14 日的期貨曲線')}


def widepic(ch, s):
    """picture across the full width, text below in two columns; more （續） slides as needed"""
    from PIL import Image
    name, alt = WIDEPIC[s['id']]
    iw, ih = Image.open(f'{ROOT}/img/{name}').size
    w = 1500; h = round(w * ih / iw)
    if h > 470:
        h = 470; w = round(h * iw / ih)
    cap = quotes(s['fig'])
    capp = f'<p class="cdc3">{utext(cap[0])}</p>' if cap else ''
    pic = (f'<div class="wpic"><div class="imgcard2"><img src="{ASSETS[name]}" alt="{H.escape(alt)}" '
           f'style="width:{w}px;height:{h}px;object-fit:contain"></div>{capp}</div>')
    free = 792 - 95 - 20 - (h + 10) - (36 if cap else 0) - 20 - 40
    maxl = max(2, int(free // 44))
    def lines(t):
        return math.ceil(len(t) * 28 / 790 * 1.05)
    # pack bullets: two columns per slide, each up to maxl lines
    slides_, cur, col, used = [], [[]], 0, 0
    for t in s['text']:
        L = lines(t)
        if used and used + L > maxl:
            col += 1; used = 0
            if col == 2:
                slides_.append(cur); cur, col = [[]], 0
            else:
                cur.append([])
        cur[-1].append(t); used += L
    slides_.append(cur)
    out = []
    for pi, cols in enumerate(slides_):
        sid = s['id'] if pi == 0 else f'{s["id"]}-{pi + 1}'
        title = s['title'] if pi == 0 else s['title'] + '（續）'
        cs = ''.join('<div class="wcol">' + ''.join(f'<p class="bd2">{utext(t)}</p>' for t in c) + '</div>' for c in cols)
        out.append((sid, f'<section id="{sid}" class="content f2 wp">{title_block(title)}{pic}<div class="wcols">{cs}</div>'
                         f'{src_line(s)}{foot(ch["name"])}{notes(s["terms"])}</section>'))
    return out


def figslide(ch, s):
    if s['id'] in CUSTOM2:
        return CUSTOM2[s['id']](ch, s)
    if s['id'] in WIDEPIC:
        return widepic(ch, s)
    parts = PARTS2.get(s['id'], [len(s['text'])])
    out, k = [], 0
    for pi, c in enumerate(parts):
        sid = s['id'] if pi == 0 else f'{s["id"]}-{pi + 1}'
        title = s['title'] if pi == 0 else s['title'] + '（續）'
        txt = s['text'][k:k + c]; k += c
        ps = ''.join(f'<p class="bd2">{mtext(t, 30)}</p>' for t in txt)
        dense = ' dense2' if sum(len(t) for t in txt) > 175 else ''
        if s['id'] in PICSLIDES:
            dense += ' pic'
        out.append((sid, f'<section id="{sid}" class="content f2{dense}">{title_block(title)}'
                         f'<div class="cols"><div class="tcol">{ps}</div><div class="rcol wide">{FIGS2[s["id"]](s)}</div></div>'
                         f'{src_line(s)}{foot(ch["name"])}{notes(s["terms"])}</section>'))
    return out


# ---------------- figure helpers ----------------
def card(inner, head='', cap=''):
    h = f'<p class="cdh">{mtext(head, 26)}</p>' if head else ''
    c = f'<p class="cdc">{mtext(cap, 24)}</p>' if cap else ''
    return f'<div class="fcard">{h}{inner}{c}</div>'


def lab(host, x, y, w, t, cls='', px=24):
    host.kids.append(f'<p class="lb {cls}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px">{mtext(t, px)}</p>')


def seg(p, x, y0, y1, col, w=5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    p.body.append(f'<line x1="{p.X(x):.1f}" y1="{p.Y(y0):.1f}" x2="{p.X(x):.1f}" y2="{p.Y(y1):.1f}" stroke="{col}" stroke-width="{w}"{d}/>')


def clipline(p, xs, ys, col, w, dash=None):
    pts = [(x, y) for x, y in zip(xs, ys) if p.xr[0] <= x <= p.xr[1] and p.yr[0] <= y <= p.yr[1]]
    p.line([a for a, b in pts], [b for a, b in pts], col, w, dash)


def curve_fig(s, W, Hh, stage):
    """stage 1: c1-1 (full range); 2: c1-2 zoom; 3: c1-3 zoom + theta"""
    d = D('v2/c1_curve')
    S, P, T, P3 = d['S'], d['price'], d['tangent'], d['price_3_weeks_later']
    at = lambda arr, x: arr[S.index(float(x))]
    host = Host(W, Hh)
    if stage == 1:
        p = Plot(host, 70, 40, W - 20, Hh - 60, (80, 120), (-2, 21))
        p.axes(xt=(80, 90, 100, 110, 120), yt=(0, 10, 20), grid=False)
    else:
        p = Plot(host, 70, 20, W - 20, Hh - 80, (96, 112), (1, 13))
        p.axes(xt=(96, 100, 104, 108, 112), yt=(2, 6, 10), grid=False)
    clipline(p, S, T, LINE, 2)
    if stage in (1, 3):
        clipline(p, S, P3, CB, 2.5, '9 7')
    clipline(p, S, P, INK, 3)
    x0, y0 = 100, d['C0']
    if stage == 1:
        for x in (90, 110):
            seg(p, x, at(T, x), at(P, x), CA, 6)
        # sink arrow at S=100
        ya, yb = y0 + 2.6, at(P3, 100)
        p.body.append(f'<line x1="{p.X(x0):.1f}" y1="{p.Y(ya):.1f}" x2="{p.X(x0):.1f}" y2="{p.Y(yb) - 9:.1f}" stroke="{CB}" stroke-width="2.5"/>'
                      f'<path d="M{p.X(x0) - 7:.1f},{p.Y(yb) - 11:.1f} L{p.X(x0):.1f},{p.Y(yb):.1f} L{p.X(x0) + 7:.1f},{p.Y(yb) - 11:.1f} Z" fill="{CB}"/>')
        p.dot(x0, y0, 8, INK)
        p.done('買權價格曲線、S=100 的切線和三週後的曲線；S=90 和 S=110 處曲線高過切線')
        lab(host, p.X(90) - 90, p.Y(at(P, 90)) - 74, 180, '曲線高過切線', 'c terra2')
        lab(host, p.X(110) + 14, p.Y(at(P, 110)) + 4, 170, '曲線高過切線', 'terra2')
        lab(host, p.X(x0) - 250, p.Y(ya) - 40, 270, '三週後，曲線下沉', 'r ochre2')
        lab(host, p.X(x0) + 12, p.Y(y0) + 6, 100, '現在', 'ink')
        lab(host, p.X(114) - 200, p.Y(18.6), 200, '價格曲線', 'r ink')
        lab(host, p.X(120) - 220, p.Y(at(T, 118)) + 30, 200, '切線', 'r ax')
        lab(host, p.X(80) + 10, p.Y(19), 320, '虛線：三週後的價格曲線', 'ochre2')
        lab(host, p.X(120) - 270, p.b + 48, 200, '股價 S', 'r ax')
        lab(host, 0, 0, 120, '價格', 'ax')
        return host.html()
    x1 = 108
    yt, yp = at(T, x1), at(P, x1)
    seg(p, x1, y0, yt, LINE, 5)
    seg(p, x1, yt, yp, CA, 6)
    p.body.append(f'<line x1="{p.X(x0):.1f}" y1="{p.Y(y0):.1f}" x2="{p.X(x1):.1f}" y2="{p.Y(y0):.1f}" stroke="{HAIR}" stroke-width="2" stroke-dasharray="4 5"/>')
    # dS bracket under the axis
    yb = p.b + 44
    p.body.append(f'<path d="M{p.X(x0):.1f},{yb - 10} V{yb} H{p.X(x1):.1f} V{yb - 10}" fill="none" stroke="{INK}" stroke-width="2"/>')
    p.dot(x0, y0, 8, INK)
    if stage == 3:
        y3 = at(P3, 100)
        seg(p, x0, y0, y3, CB, 6)
        # strike the grey segment
        ym = (y0 + yt) / 2
        p.body.append(f'<line x1="{p.X(x1) - 16:.1f}" y1="{p.Y(ym) + 16:.1f}" x2="{p.X(x1) + 16:.1f}" y2="{p.Y(ym) - 16:.1f}" stroke="{CX}" stroke-width="3"/>')
    p.done('放大的價格曲線和切線；股價從 100 走到 108，垂直線分成股票抵掉的一段和選擇權多漲的一段')
    lab(host, (p.X(x0) + p.X(x1)) / 2 - 40, yb + 2, 80, '$dS$', 'c')
    if stage == 2:
        lab(host, p.X(x1) + 12, p.Y(6.9), p.r - p.X(x1) - 4, '股票抵掉的：$Δ dS$', 'ax')
        lab(host, p.X(x1) - 340, p.Y(10.9), 340, '選擇權多漲的。下一頁算它', 'r terra2')
    else:
        lab(host, p.X(x1) + 14, p.Y(6.9), p.r - p.X(x1) - 4, '$Δ dS$', 'ax', 28)
        lab(host, p.X(x1) - 240, p.Y(11.3), 236, '$½ Γ (dS)²$', 'r terra2', 28)
        lab(host, p.X(x0) + 12, p.Y(3.4), 160, '$Θ dt$', 'ochre2', 28)
        lab(host, p.X(112) - 240, p.Y(3.2), 236, '虛線：三週後', 'r ochre2')
    lab(host, p.X(x0) - 110, p.Y(y0) - 40, 100, '現在', 'r ink')
    lab(host, p.X(112) - 90, p.Y(at(T, 112)) + 8, 86, '切線', 'r ax')
    return host.html()


def f_c1_1(s):
    W = 1664 - 600 - GAP - 58
    return card(curve_fig(s, W, 560, 1), cap='買權，履約價 100，三個月到期，波動率 20%')


def f_c1_2(s):
    return card(curve_fig(s, CARD_IN, 500, 2), head='放大：股價從 100 走到 108', cap='步長故意畫大，圖才看得清楚')


def f_c1_3(s):
    return card(curve_fig(s, CARD_IN, 500, 3), head='同一張放大圖，加上三週後的曲線', cap='$Δ dS$ 和股票部位抵銷')


def f_c1_4(s):
    d = D('v2/c1_returns')
    days, r, q = d['days'], d['ret_pct'], d['sq_pct2']
    W = CARD_IN; host = Host(W, 540)
    pa = Plot(host, 70, 40, W - 10, 230, (0.5, 20.5), (-2.2, 2.2))
    pb = Plot(host, 70, 310, W - 10, 500, (0.5, 20.5), (0, 4.5))
    bw = (pa.r - pa.l) / 20 * 0.62
    body = []
    for x, a, b in zip(days, r, q):
        X = pa.X(x)
        y0, y1 = sorted([pa.Y(0), pa.Y(a)])
        body.append(f'<rect x="{X - bw / 2:.1f}" y="{y0:.1f}" width="{bw:.1f}" height="{max(y1 - y0, 1):.1f}" fill="{INK}"/>')
        body.append(f'<rect x="{X - bw / 2:.1f}" y="{pb.Y(b):.1f}" width="{bw:.1f}" height="{max(pb.Y(0) - pb.Y(b), 1):.1f}" fill="{CA}"/>')
    body.append(f'<line x1="{pa.l}" y1="{pa.Y(0):.1f}" x2="{pa.r}" y2="{pa.Y(0):.1f}" stroke="{LINE}" stroke-width="2"/>')
    body.append(f'<line x1="{pb.l}" y1="{pb.Y(0):.1f}" x2="{pb.r}" y2="{pb.Y(0):.1f}" stroke="{LINE}" stroke-width="2"/>')
    host.svg(''.join(body), '20 天的日報酬率（有正有負）和它的平方（全部是正的）')
    lab(host, 70, 0, 500, '每天的報酬率：有正有負', 'ink')
    lab(host, 70, 266, 500, '平方之後：全部是正的', 'terra2')
    for y, t in ((2, '+2%'), (-2, '−2%'), (0, '0')):
        lab(host, 0, pa.Y(y) - 16, 60, t, 'r ax')
    for y, t in ((4, '4'), (0, '0')):
        lab(host, 0, pb.Y(y) - 16, 60, t, 'r ax')
    for x in (1, 5, 10, 15, 20):
        lab(host, pb.X(x) - 30, pb.b + 6, 60, str(x), 'c ax')
    return card(host.html(), cap='橫軸：第 1 到 20 天（模擬）；下排單位是 %²')


def f_c1_5(s):
    d = D('v2/c1_parabola')
    x, y = d['move_pct'], d['pnl']
    W = CARD_IN; host = Host(W, 520)
    p = Plot(host, 90, 40, W - 20, 450, (-3, 3), (-0.07, 0.16))
    p.axes(xt=(-3, -1.5, 0, 1.5, 3), yt=(0, 0.1), xfmt=lambda v: f'{v:+g}%' if v else '0', yfmt=lambda v: f'{v:g}', grid=False)
    p.body.append(f'<line x1="{p.l}" y1="{p.Y(0):.1f}" x2="{p.r}" y2="{p.Y(0):.1f}" stroke="{LINE}" stroke-width="2"/>')
    pos, neg, cur, sign = [], [], [], None
    segs = []
    for a, b in zip(x, y):
        sg = b >= 0
        if sign is None or sg == sign:
            cur.append((a, b))
        else:
            segs.append((sign, cur)); cur = [cur[-1], (a, b)]
        sign = sg
    segs.append((sign, cur))
    for sg, pts in segs:
        p.line([a for a, b in pts], [b for a, b in pts], CA if sg else CB, 3.5)
    be = d['breakeven_pct']
    p.dot(-be, 0, 8, INK); p.dot(be, 0, 8, INK)
    p.dot(0, min(y), 8, CB)
    lx, ly = p.X(0) - 165, p.Y(0.118)
    lab(host, lx, ly, 330, '打平：一天動 1.26%', 'c')
    for sg in (-1, 1):
        p.body.append(f'<line x1="{p.X(0) + sg * 60:.1f}" y1="{ly + 40:.1f}" x2="{p.X(sg * be) - sg * 4:.1f}" y2="{p.Y(0) - 8:.1f}" stroke="{LINE}" stroke-width="1.5"/>')
    p.done('避險後一天的損益對股價一天的變動：拋物線，打平點在 ±1.26%')
    lab(host, p.X(0) - 170, p.Y(min(y)) + 12, 340, '股價沒動：付一天的租金', 'c ochre2')
    lab(host, p.r - 360, p.b + 32, 300, '股價一天動了多少', 'r ax')
    lab(host, 0, 0, 260, '一天的損益', 'ax')
    return card(host.html(), cap='履約價 100、三個月到期、隱含波動率 20%')


def f_c1_6(s):
    d = D('v2/c1_daily_var')
    v, iv = d['realized_var_annualized'], d['implied_var']
    n_above = sum(1 for a in v if a > iv)
    assert n_above == 15, n_above
    W = CARD_IN; host = Host(W, 520)
    p = Plot(host, 80, 80, W - 10, 480, (0.5, 60.5), (0, max(v) * 1.02))
    p.axes(yt=(0, 0.04, 0.1, 0.2) if max(v) > 0.2 else (0, 0.04, 0.1), yfmt=lambda a: f'{a:g}', grid=False)
    bw = (p.r - p.l) / 60 * 0.7
    for i, a in enumerate(v):
        X = p.X(i + 1)
        p.body.append(f'<rect x="{X - bw / 2:.1f}" y="{p.Y(a):.1f}" width="{bw:.1f}" height="{max(p.Y(0) - p.Y(a), 0.5):.1f}" fill="{CA if a > iv else GREYL}"/>')
    p.body.append(f'<line x1="{p.l}" y1="{p.Y(iv):.1f}" x2="{p.r}" y2="{p.Y(iv):.1f}" stroke="{CB}" stroke-width="3"/>')
    for x in (1, 20, 40, 60):
        lab(host, p.X(x) - 30, p.b + 6, 60, str(x), 'c ax')
    p.body.append(f'<line x1="{p.r - 300}" y1="62" x2="{p.r - 250}" y2="62" stroke="{CB}" stroke-width="3"/>')
    p.done('60 天每天的實際變異數（年化），水平線是隱含變異數 0.04；15 天高過這條線')
    lab(host, p.r - 240, 44, 240, '你付的：隱含變異數', 'ochre2')
    lab(host, 0, 0, 520, '60 天裡有 15 天高過這條線', 'terra2')
    return card(host.html(), cap='模擬的 60 天；縱軸：每天的實際變異數（年化）')


def f_c1_7(s):
    d = D('c1_dollar_gamma')
    S, g = d['S'], d['dollar_gamma']
    W = 1664 - 600 - GAP - 58
    host = Host(W, 500)
    p = Plot(host, 90, 30, W - 20, 440, (50, 150), (0, 480))
    p.axes(xt=(50, 70, 100, 130, 150), yt=(0, 200, 400), grid=False)
    pts = ' '.join(f'{p.X(a):.1f},{p.Y(b):.1f}' for a, b in zip(S, g))
    p.body.append(f'<polygon points="{p.X(S[0]):.1f},{p.Y(0):.1f} {pts} {p.X(S[-1]):.1f},{p.Y(0):.1f}" fill="{CC}" fill-opacity="0.18"/>')
    p.line(S, g, CC, 3.5)
    gi = {round(a): b for a, b in zip(S, g)}
    p.dot(100, gi[100], 8, CC); p.dot(70, gi[70], 8, INK); p.dot(130, gi[130], 8, INK)
    p.done('金額 Gamma 對股價：峰在履約價 100，S=70 和 S=130 幾乎為 0')
    lab(host, p.X(100) - 110, p.Y(gi[100]) - 44, 220, '這裡收得到', 'c sage2')
    lab(host, p.l, p.Y(110), 220, '這裡幾乎收不到', 'ink')
    lab(host, p.r - 220, p.Y(110), 220, '這裡幾乎收不到', 'r ink')
    lab(host, p.r - 270, p.b + 48, 200, '股價 S', 'r ax')
    return card(host.html(), head='金額 Gamma $½ Γ S²$', cap='履約價 100、三個月到期、波動率 20%')


FIGS2 = {'c1-1': f_c1_1, 'c1-2': f_c1_2, 'c1-3': f_c1_3, 'c1-4': f_c1_4, 'c1-5': f_c1_5, 'c1-6': f_c1_6, 'c1-7': f_c1_7}


# ======================= chapter 2 =======================
WIDE = 1664 - 600 - GAP - 58     # inner width of a 圖解 card
GREYM = '#B9AE9C'


def pk(xs, ys):
    i = max(range(len(ys)), key=lambda k: ys[k]); return xs[i], ys[i]


def f_c2_1(s):
    d = D('v2/c2_bumps_raw'); S = d['S']
    host = Host(WIDE, 540)
    ymax = max(max(v) for k, v in d['bumps'].items() if 60 <= int(k)) 
    peaks = []
    for k, v in d['bumps'].items():
        # peak inside the window near the strike
        idx = [i for i, x in enumerate(S) if abs(x - int(k)) <= 15]
        i = max(idx, key=lambda j: v[j]); peaks.append((int(k), S[i], v[i]))
    top = max(p[2] for p in peaks) * 1.15
    p = Plot(host, 80, 30, WIDE - 20, 480, (60, 140), (0, top))
    p.axes(xt=(60, 80, 100, 120, 140), yt=(), grid=False)
    for k, v in d['bumps'].items():
        clipline(p, S, v, INK, 2)
    p.line([a for _, a, _ in peaks], [b for _, _, b in peaks], CA, 2.5, '9 7')
    p.done('七個履約價的金額 Gamma 小山，履約價越高山越高')
    for k, x, y in peaks:
        lab(host, p.X(x) - 40, p.Y(y) - 36, 80, str(k), 'c ink')
    lab(host, p.X(60) + 10, p.Y(top * 0.95), 380, '履約價越高，山越高', 'terra2')
    lab(host, p.r - 270, p.b + 48, 200, '股價 S', 'r ax')
    return card(host.html(), cap='沒有加權的金額 Gamma，三個月、波動率 20%')


def f_c2_2(s):
    d = D('v2/c2_g')
    host = Host(CARD_IN, 470)
    p = Plot(host, 70, 30, CARD_IN - 20, 410, (0.6, 1.6), (0, max(d['g']) * 1.15))
    p.axes(xt=(0.6, 1.0, 1.6), yt=(), xfmt=lambda v: f'{v:g}', grid=False)
    p.vline(1.0, LINE, '5 5')
    p.line(d['x'], d['g'], CC, 3.5)
    p.done('所有小山共用的形狀 g(x)，峰在 x = 1')
    lab(host, p.X(1.0) + 10, p.t, 260, '股價等於履約價', 'ax')
    lab(host, p.r - 200, p.b + 48, 130, '$x$ = S/K', 'r ax')
    return card(host.html(), head='所有小山共用的形狀 $g(x)$', cap='三個月、波動率 20%')


def totals_fig(which, labels_end):
    d = D('v2/c2_totals'); S = d['S']; T = d['total_by_power']
    host = Host(CARD_IN, 480)
    p = Plot(host, 70, 30, CARD_IN - 120, 420, (60, 140), (0, 2.1))
    p.axes(xt=(60, 100, 140), yt=(0, 1, 2), yfmt=lambda v: f'{v:g}', grid=False)
    for k in which:
        col, w = (CC, 4) if (k == '2' and len(which) > 1) else ((CA, 3.5) if len(which) == 1 else (GREYM, 2.5))
        p.line(S, T[k], col, w)
    p.done('整串選擇權的總曝險對股價')
    for k, t in labels_end:
        cls = 'sage2' if k == '2' else ('terra2' if len(which) == 1 else 'ax')
        lab(host, p.r + 8, p.Y(T[k][-1]) - 16, 110, t, cls)
    lab(host, p.r - 270, p.b + 48, 200, '股價 S', 'r ax')
    lab(host, 0, 0, 300, '總曝險（S = 100 時是 1）', 'ax')
    return host


def f_c2_3(s):
    host = totals_fig(['0'], [('0', '$w$ = 1')])
    lab(host, 90, 40, 250, '每個履約價都拿一口：總曝險跟著 $S²$ 走', 'terra2')
    return card(host.html())


def f_c2_4(s):
    host = totals_fig(['0', '1', '2'], [('0', '$w$ = 1'), ('1', '$w$ = 1/K'), ('2', '$w$ = 1/K²')])
    return card(host.html(), head='三種權重的總曝險')


def f_c2_5(s):
    d = D('c2_strip_flat'); S = d['S']
    host = Host(WIDE, 520)
    p = Plot(host, 80, 30, WIDE - 20, 460, (60, 140), (0, 1.15))
    p.axes(xt=(60, 80, 100, 120, 140), yt=(0, 0.5, 1.0), yfmt=lambda v: f'{v:g}', grid=False)
    for k in d['show_strikes']:
        p.line(S, d['bumps'][str(k)], INK, 2)
    p.line(S, d['total'], CC, 4.5)
    p.done('七座乘上 1/K² 的小山和它們的總和（水平線，高度 1）')
    for k in d['show_strikes']:
        x, y = pk(S, d['bumps'][str(k)])
        lab(host, p.X(x) - 40, p.Y(y) - 34, 80, str(k), 'c ink')
    lab(host, p.X(60) + 12, p.Y(1.0) - 40, 320, '總和（所有履約價）', 'sage2')
    lab(host, p.r - 270, p.b + 48, 200, '股價 S', 'r ax')
    return card(host.html(), head='乘上 $1/K²$ 之後')


def kinks_base(W, Hh, xr=(60, 150)):
    d = D('v2/c2_kinks'); S = d['S']
    host = Host(W, Hh)
    p = Plot(host, 80, 30, W - 20, Hh - 80, xr, (-0.005, 0.125))
    p.axes(xt=(60, 80, 100, 120, 150), yt=(0, 0.05, 0.1), yfmt=lambda v: f'{v:g}', grid=False)
    return d, S, host, p


def f_c2_6(s):
    d, S, host, p = kinks_base(CARD_IN, 480)
    p.vline(100, LINE, '5 5')
    p.line(S, d['strip_dK20'], GREYM, 2.5)
    for k in range(60, 151, 20):
        if k in S: p.dot(k, d['strip_dK20'][S.index(float(k))], 5, GREYM)
    p.line(S, d['strip_dK5'], INK, 2)
    p.line(S, d['smooth'], CC, 4)
    p.done('權重 1/K² 的選擇權組合的到期報酬：每 20 點、每 5 點的折線和平滑曲線')
    lab(host, p.X(100) - 110, p.t, 100, '賣權', 'r ax')
    lab(host, p.X(100) + 10, p.t, 100, '買權', 'ax')
    lab(host, p.X(104), p.Y(0.122), p.r - p.X(104), '履約價排得越密，折線越接近曲線', 'ink')
    lab(host, p.r - 290, p.b + 48, 220, '到期股價', 'r ax')
    return card(host.html(), cap='淺灰：每隔 20 點；墨色：每隔 5 點；綠：平滑曲線')


def f_c2_7(s):
    d, S, host, p = kinks_base(CARD_IN, 480)
    p.line(S, d['smooth'], CC, 4)
    p.dot(100, 0, 8, CC)
    p.done('碗形的到期報酬曲線，碗底在 S₀ = 100')
    lab(host, p.X(100) - 150, p.Y(0) - 46, 300, '股價沒動：報酬是 0', 'c ink')
    lab(host, p.X(78), p.Y(0.085), 110, '往哪邊走都是正的', 'sage2')
    lab(host, p.X(122) - 110, p.Y(0.085), 110, '往哪邊走都是正的', 'r sage2')
    lab(host, p.r - 290, p.b + 48, 220, '到期股價', 'r ax')
    return card(host.html())


def f_c2_8(s):
    d = D('v2/c2_ln'); S = d['S']
    host = Host(CARD_IN, 480)
    p = Plot(host, 80, 30, CARD_IN - 20, 420, (70, 135), (-0.4, 0.4))
    p.axes(xt=(70, 85, 100, 120, 135), yt=(-0.3, 0, 0.3), yfmt=lambda v: f'{v:g}', grid=False)
    p.line(S, d['tangent'], CB, 2.5)
    p.line(S, d['lnS'], CC, 4)
    for x in (85, 120):
        i = S.index(float(x)); seg(p, x, d['lnS'][i], d['tangent'][i], CA, 6)
    p.done('ln(S/100) 和它在 S = 100 的切線；曲線在切線下方')
    i85, i120 = S.index(85.0), S.index(120.0)
    lab(host, p.X(85) - 10, p.Y(-0.2), 170, '$½ (dS/S)²$', 'terra2')
    lab(host, p.X(120) - 190, p.Y(0.29), 170, '$½ (dS/S)²$', 'r terra2')
    lab(host, p.X(103), p.Y(-0.04), 200, '對數報酬', 'sage2')
    lab(host, p.X(70) + 6, p.Y(0.33), 300, '報酬率 $dS/S$', 'ochre2')
    lab(host, p.r - 270, p.b + 48, 200, '股價 S', 'r ax')
    return card(host.html(), cap='曲線永遠在切線下方。這張圖是第 1 章那張圖上下顛倒')


def boxp(x, y, w, h, t, border=None, fill=None, cls='bxt'):
    st = f'left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-color:{border or LINE};background:{fill or "#FFFBF2"}'
    return f'<div class="bx2" style="{st}"><p class="{cls}">{utext(t)}</p></div>'


def arrow(x1, y1, x2, y2, col=LINE):
    ang = math.atan2(y2 - y1, x2 - x1); a = 11
    p1 = (x2 - a * math.cos(ang - 0.45), y2 - a * math.sin(ang - 0.45)); p2 = (x2 - a * math.cos(ang + 0.45), y2 - a * math.sin(ang + 0.45))
    return (f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2 - 6 * math.cos(ang):.0f}" y2="{y2 - 6 * math.sin(ang):.0f}" stroke="{col}" stroke-width="2.5"/>'
            f'<path d="M{x2:.0f},{y2:.0f} L{p1[0]:.0f},{p1[1]:.0f} L{p2[0]:.0f},{p2[1]:.0f} Z" fill="{col}"/>')


def f_c2_9(s):
    W, Hh = CARD_IN, 480
    host = Host(W, Hh)
    host.kids.append(boxp(0, 30, 290, 150, '每天持有價值 1 元的股票', CB))
    host.kids.append(boxp(0, 290, 290, 170, '放空一口對數合約，也就是一串 $1/K²$ 的選擇權', CC))
    host.kids.append(boxp(400, 170, W - 400, 140, '累積的變異數', CA, '#F3E1D9'))
    host.svg(arrow(290, 105, 400, 220) + arrow(290, 375, 400, 260), '流程：股票部位和對數合約空單相減再乘 2，得到累積的變異數')
    lab(host, 400, 320, W - 400, '相減，再乘 2', 'c ink')
    return card(host.html(), head='兩條腿，一個結果')


def f_c2_10(s):
    q = re.findall(r'「([^」]+)」', s['fig'])
    left_t, right_t = q[0], q[4]
    items_l, items_r = q[1:4], q[5:6]
    def col(title, items, ok):
        rows = ''.join(f'<div class="ckr"><div class="ckc {"ok" if ok else "no"}"><p class="ckm">{"✓" if ok else "✕"}</p></div><p class="ckt">{esc(t)}</p></div>' for t in items)
        return f'<div class="ckcol"><p class="sub3">{esc(title)}</p>{rows}</div>'
    return card(f'<div class="ckwrap">{col(left_t, items_l, False)}{col(right_t, items_r, True)}</div>')


def f_c2_11(s):
    d = D('v2/c2_jump_error')
    x, e = d['x_pct'], d['error_pct']
    host = Host(CARD_IN, 480)
    p = Plot(host, 80, 30, CARD_IN - 20, 420, (-25, 25), (-9, 9))
    p.axes(xt=(-20, -10, 0, 10, 20), yt=(-6, 0, 6), xfmt=lambda v: f'{v:+g}%' if v else '0', yfmt=lambda v: f'{v:+g}%' if v else '0', grid=False)
    p.body.append(f'<line x1="{p.l}" y1="{p.Y(0):.1f}" x2="{p.r}" y2="{p.Y(0):.1f}" stroke="{LINE}" stroke-width="1.5"/>')
    neg = [(a, b) for a, b in zip(x, e) if b <= 0]; pos = [(a, b) for a, b in zip(x, e) if b >= 0]
    p.line([a for a, b in pos], [b for a, b in pos], GREYM, 3)
    p.line([a for a, b in neg], [b for a, b in neg], CB, 3.5)
    for k in ('-5', '-10', '-20'):
        p.dot(float(k), d['marks'][k], 7, CB)
        lab(host, p.X(float(k)) + 10, p.Y(d['marks'][k]) + 4, 120, f'{d["marks"][k]:.2f}%', 'ochre2')
    p.done('一步的對數報酬和複製組合多拿或少拿的比例')
    lab(host, p.r - 330, p.b + 48, 260, '這一步的對數報酬 $x$', 'r ax')
    lab(host, 0, 0, 380, '拿到的比真正的變異數多或少', 'ax')
    return card(host.html())


def f_c2_12(s):
    tb = s['fig'][s['fig'].index('|'):]
    rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in re.split(r'\|\s+\|', tb)]
    rows = [r for r in rows if not all(re.fullmatch(r':?-+:?', c) for c in r if c)]
    head = ''.join(f'<th>{esc(c)}</th>' for c in rows[0])
    body = ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
    return card(f'<table class="t2"><tr>{head}</tr>{body}</table>', head='一步的報酬，和複製組合拿到的')


# ======================= chapter 3 =======================
def f_c3_1(s):
    q = re.findall(r'「([^」]+)」', s['fig'])
    steps = q[:5]; end = q[5]
    refs = re.search(r'頁碼：(.+?)。', s['fig']).group(1).split('、')
    refs = refs + [''] * (5 - len(refs))
    W = WIDE; host = Host(W, 520)
    bw, bh = 200, 96
    pos = [(0, 40), (250, 40), (500, 40), (0, 300), (250, 300)]
    body = ''
    for i, ((x, y), t) in enumerate(zip(pos, steps)):
        host.kids.append(boxp(x, y, bw, bh, t))
        r = refs[i - 1] if i else ''
        if r:
            pg = re.sub(r'(c\d+-\d+)', lambda m: '第 {{PAGE:' + m.group(1) + '}} 頁', r).replace(' 到 ', '–')
            lab(host, x, y + bh + 8, bw, pg, 'c ax')
    body += arrow(200, 88, 250, 88) + arrow(450, 88, 500, 88)
    body += f'<polyline points="700,88 740,88 740,232 100,232 100,290" fill="none" stroke="{LINE}" stroke-width="2.5"/>' + arrow(100, 280, 100, 300)
    body += arrow(200, 348, 250, 348) + arrow(450, 348, 530, 348)
    body += f'<circle cx="610" cy="348" r="78" fill="{CC}" fill-opacity="0.25" stroke="{CC}" stroke-width="2.5"/>'
    host.svg(body, '流程：' + ' → '.join(steps) + ' → ' + end)
    lab(host, 532, 330, 156, end, 'c sage2', 30)
    return card(host.html(), head='這一章的四步')


def f_c3_2(s):
    d = D('v2/c2_ln'); S = d['S']; L = d['lnS']
    host = Host(CARD_IN, 480)
    p = Plot(host, 80, 30, CARD_IN - 20, 410, (70, 135), (-0.36, 0.3))
    p.axes(xt=(75, 100, 125), yt=(-0.3, 0, 0.2), yfmt=lambda v: f'{v:g}', grid=False)
    p.line(S, L, INK, 3.5)
    a, b = L[S.index(75.0)], L[S.index(125.0)]
    p.line([75, 125], [a, b], CB, 2.5)
    p.dot(75, a, 7, CB); p.dot(125, b, 7, CB)
    mid = (a + b) / 2
    seg(p, 100, mid, 0, CC, 6)
    p.done('對數曲線和連接 S=75、S=125 的弦；弦在 S=100 的高度 −0.032 低於曲線的 0')
    lab(host, p.X(100) + 14, p.Y(-0.08), CARD_IN - p.X(100) - 24, '期望值低於 0 的這一段，就是預期累積變異數的一半', 'sage2')
    lab(host, p.X(71), p.Y(0.27), 200, '弦：−0.032', 'ochre2')
    lab(host, p.r - 400, p.b + 48, 330, '到期股價（遠期價當作 100）', 'r ax')
    return card(host.html(), cap='股價一半機會到 75、一半機會到 125 的例子')


def f_c3_3(s):
    d, S, host, p = kinks_base(CARD_IN, 480)
    sm = d['smooth']
    tan = [0.0] * len(S)
    pts = ' '.join(f'{p.X(a):.1f},{p.Y(b):.1f}' for a, b in zip(S, sm))
    p.body.append(f'<polygon points="{p.X(S[0]):.1f},{p.Y(0):.1f} {pts} {p.X(S[-1]):.1f},{p.Y(0):.1f}" fill="{CA}" fill-opacity="0.16"/>')
    p.line(S, tan, CB, 3)
    p.line(S, sm, INK, 3.5)
    p.vline(100, LINE, '5 5')
    p.done('彎的報酬曲線 f 和它在 K₀ 的切線；兩者之間的區域是彎曲的部分（示意圖）')
    lab(host, p.X(100) + 8, p.t, 70, '$K₀$', 'ax')
    lab(host, p.X(124), p.Y(0) - 38, p.r - p.X(124), '現金加期貨', 'ochre2')
    lab(host, p.X(104), p.Y(0.115), p.r - p.X(104), '彎曲的部分：下一頁把它變成選擇權', 'terra2')
    lab(host, p.r - 290, p.b + 48, 220, '到期股價', 'r ax')
    return card(host.html(), cap='示意圖')


def f_c3_4(s):
    W = CARD_IN; host = Host(W, 480)
    l, b, r, t = 80, 420, W - 150, 40
    body = (f'<polygon points="{l},{b} {r},{b} {r},{t}" fill="{CA}" fill-opacity="0.16" stroke="{CA}" stroke-width="2"/>'
            f'<line x1="{l}" y1="{b}" x2="{r + 10}" y2="{b}" stroke="{LINE}" stroke-width="2"/>'
            f'<line x1="{l}" y1="{b}" x2="{l}" y2="{t - 10}" stroke="{LINE}" stroke-width="2"/>')
    # vertical lines (fixed u) on the left half
    for f in (0.2, 0.32, 0.44):
        x = l + (r - l) * f; ytop = b - (b - t) * f
        body += f'<line x1="{x:.0f}" y1="{b}" x2="{x:.0f}" y2="{ytop:.0f}" stroke="{INK}" stroke-width="2"/>'
    # horizontal lines (fixed K) on the upper part
    for f in (0.62, 0.74, 0.86):
        y = b - (b - t) * f; x0 = l + (r - l) * f
        body += f'<line x1="{x0:.0f}" y1="{y:.0f}" x2="{r}" y2="{y:.0f}" stroke="{CA}" stroke-width="2.5" stroke-dasharray="8 5"/>'
    host.svg(body, '積分區域：K 不超過 u 的三角形；垂直線是固定 u 對 K 積，水平線是固定 K 對 u 積')
    lab(host, l + 40, b + 40, W - l - 40, '原本：固定 $u$，對 $K$ 積', 'ink')
    ym = b - (b - t) * 0.74
    lab(host, l + 4, ym - 60, (r - l) * 0.74 - 10, '交換後：固定 $K$，對 $u$ 積', 'r terra2')
    lab(host, r + 10, ym - 16, W - r - 10, '到期股價減 $K$', 'terra2')
    lab(host, r - 120, b + 10, 120, '$u$', 'r ax')
    lab(host, 0, t - 30, 70, '$K$', 'r ax')
    lab(host, l - 40, b + 10, 80, '$K₀$', 'c ax')
    return card(host.html(), cap='示意圖：兩軸都從 $K₀$ 到到期股價')


def f_c3_5(s):
    d = D('v2/c3_strip')['fine']
    K, y = d['K'], [v * 1e7 for v in d['Q_over_K2']]
    host = Host(CARD_IN, 480)
    p = Plot(host, 80, 30, CARD_IN - 20, 420, (3800, 5500), (0, max(y) * 1.15))
    p.axes(xt=(4000, 4500, 5000, 5500), yt=(), grid=False)
    pts = ' '.join(f'{p.X(a):.1f},{p.Y(b):.1f}' for a, b in zip(K, y))
    p.body.append(f'<polygon points="{p.X(K[0]):.1f},{p.Y(0):.1f} {pts} {p.X(K[-1]):.1f},{p.Y(0):.1f}" fill="{CA}" fill-opacity="0.22"/>')
    p.line(K, y, CA, 3.5)
    p.vline(5000, INK, '5 5')
    p.done('Q(K)/K² 對履約價的曲線，下方面積是方括號裡的積分')
    lab(host, p.X(5000) - 230, p.t, 220, '賣權 $P(K)$', 'r ink')
    lab(host, p.X(5000) + 10, p.t, p.r - p.X(5000) - 10, '買權 $C(K)$', 'ink')
    lab(host, p.X(4500) - 130, p.Y(max(y) * 0.35), 260, '這塊面積就是方括號裡的積分', 'c terra2')
    lab(host, p.r - 270, p.b + 48, 200, '履約價 $K$', 'r ax')
    lab(host, 0, 0, 200, '$Q(K)/K²$', 'ax')
    return card(host.html(), cap='示意的報價，遠期價 5000，30 天')


def f_c3_6(s):
    W = CARD_IN; host = Host(W, 420)
    host.kids.append(boxp(0, 60, W - 150, 150, '一串價外選擇權，權重 $1/K²$', CA, '#F3E1D9'))
    host.kids.append(boxp(W - 130, 60, 130, 150, '修正項', CB, '#F3EAD3'))
    body = f'<path d="M10,240 V258 H{W - 10} V240 M{W / 2:.0f},258 V290" fill="none" stroke="{CC}" stroke-width="3"/>'
    host.svg(body, '組合圖：一串選擇權（大）加修正項（小）合起來是這個到期日的隱含變異數')
    lab(host, 0, 300, W, '$σ²$：這個到期日的隱含變異數', 'c sage2', 30)
    return card(host.html(), cap='方塊的寬度示意兩項的大小差很多')


def f_c3_7(s):
    W = CARD_IN; host = Host(W, 380)
    ticks = [4990, 4995, 5000, 5005, 5010]
    X = lambda k: 40 + (k - 4990) / 20 * (W - 80)
    body = f'<line x1="20" y1="200" x2="{W - 20}" y2="200" stroke="{LINE}" stroke-width="2"/>'
    for k in ticks:
        wdt = 6 if k == 5000 else 2.5
        body += f'<line x1="{X(k):.0f}" y1="180" x2="{X(k):.0f}" y2="220" stroke="{INK}" stroke-width="{wdt}"/>'
        lab(host, X(k) - 50, 228, 100, str(k), 'c ' + ('ink' if k == 5000 else 'ax'))
    fx_ = X(5003)
    body += f'<path d="M{fx_:.0f},196 L{fx_ - 13:.0f},168 L{fx_ + 13:.0f},168 Z" fill="{CB}"/>'
    body += f'<path d="M{X(5000):.0f},150 V140 H{fx_:.0f} V150" fill="none" stroke="{INK}" stroke-width="2"/>'
    host.svg(body, '履約價刻度尺：遠期價 F = 5003 在 5000 和 5005 之間，K₀ = 5000')
    lab(host, fx_ - 60, 270, 200, '$F$ = 5003', 'ochre2')
    lab(host, X(5000) - 40, 96, 180, '$u$ = 3/5000', 'ink')
    lab(host, 0, 300, W, '$K₀$：$F$ 以下的第一個履約價', 'c ink')
    return card(host.html(), cap='示意圖')


def f_c3_8(s):
    d = D('v2/c3_strip')
    K, y = d['fine']['K'], [v * 1e7 for v in d['fine']['Q_over_K2']]
    Kc, yc = d['coarse']['K'], [v * 1e7 for v in d['coarse']['Q_over_K2']]
    host = Host(CARD_IN, 480)
    p = Plot(host, 80, 30, CARD_IN - 20, 410, (3800, 5500), (0, max(y) * 1.2))
    p.axes(xt=(4000, 4500, 5000, 5500), yt=(), grid=False)
    for k, v in zip(Kc, yc):
        p.body.append(f'<rect x="{p.X(k - 50):.1f}" y="{p.Y(v):.1f}" width="{p.X(k + 50) - p.X(k - 50):.1f}" height="{p.Y(0) - p.Y(v):.1f}" fill="{CA}" fill-opacity="0.35" stroke="{CA}" stroke-width="1"/>')
    p.line(K, y, INK, 2)
    kk = 4500; vv = yc[Kc.index(kk)]
    yb = p.b + 50
    p.body.append(f'<path d="M{p.X(kk - 50):.1f},{yb - 10} V{yb} H{p.X(kk + 50):.1f} V{yb - 10}" fill="none" stroke="{INK}" stroke-width="2"/>')
    p.done('Q/K² 的平滑曲線和每 100 點一格的長方形')
    lab(host, p.X(kk) - 100, yb + 2, 200, '一格的寬度', 'c ink')
    lab(host, p.X(kk) - 140, p.Y(vv) - 36, 120, '$Q/K²$', 'r terra2')
    lab(host, p.r - 200, p.t, 190, '履約價 $K$', 'r ax')
    return card(host.html(), cap='這裡每 100 點畫一格，長方形才看得清楚。實際的間距是 5 點')


def f_c3_9(s):
    d = D('v3' if False else 'v2/c3_interp')
    x, y = d['days'], [v * 1000 for v in d['total_var']]
    host = Host(CARD_IN, 470)
    p = Plot(host, 80, 30, CARD_IN - 30, 410, (20, 40), (1.5, 5.5))
    p.axes(xt=(20, 23, 30, 37, 40), yt=(2, 3, 4, 5), yfmt=lambda v: f'{v / 1000:g}', grid=False)
    p.line([x[0], x[2]], [y[0], y[2]], INK, 3)
    p.vline(30, LINE, '6 5', 1.5, y[1])
    p.dot(x[0], y[0], 8, INK); p.dot(x[2], y[2], 8, INK); p.dot(30, y[1], 10, CC)
    p.done('總變異數 Tσ² 對剩餘天數：23 天和 37 天兩點連線，30 天的值是內插')
    lab(host, p.X(23) + 12, p.Y(y[0]) + 4, 200, '23 天：18%', 'ink')
    lab(host, p.X(37) - 100, p.Y(y[2]) + 14, 200, '37 天：22%', 'c ink')
    lab(host, p.X(30) + 14, p.Y(y[1]) + 6, 260, '30 天的總變異數', 'sage2')
    lab(host, p.r - 270, p.b + 48, 200, '剩餘天數', 'r ax')
    lab(host, 0, 0, 260, '總變異數 $Tσ²$', 'ax')
    return card(host.html())


def f_c3_10(s):
    d = D('c3_strip_contrib')
    names = re.findall(r'([^：、]+?) (\d+\.\d)%', s['fig'])
    vals = list(d['buckets'].values())
    assert len(names) == len(vals) == 6
    for (n, v), x in zip(names, vals):
        assert abs(float(v) - x * 100) < 0.051
    W = WIDE; host = Host(W, 520)
    base, top, l, r = 400, 60, 20, W - 10
    slot = (r - l) / 6; bw = 96; mx = 40.0
    body = f'<line x1="{l}" y1="{base}" x2="{r}" y2="{base}" stroke="{LINE}" stroke-width="2"/>'
    for i, ((n, v), x) in enumerate(zip(names, vals)):
        cx = l + slot * (i + 0.5); hgt = x * 100 / mx * (base - top)
        col = CA if '賣權' in n else CC
        body += f'<rect x="{cx - bw / 2:.1f}" y="{base - hgt:.1f}" width="{bw}" height="{hgt:.1f}" rx="3" fill="{col}"/>'
        lab(host, cx - 70, base - hgt - 40, 140, f'{v}%', 'c ink')
        lab(host, cx - 74, base + 12, 148, n, 'c')
    host.svg(body, '六段履約價對 VIX² 的貢獻比例：' + '、'.join(f'{n} {v}%' for n, v in names))
    lab(host, W - 140, 0, 130, '示意圖', 'r terra2')
    lab(host, 0, 0, 400, '■ 賣權　', 'terra2')
    lab(host, 110, 0, 200, '■ 買權', 'sage2')
    return card(host.html(), head='每段履約價占 VIX² 的比例', cap='履約價以相對遠期價的百分比分段')


FIGS2.update({'c2-1': f_c2_1, 'c2-2': f_c2_2, 'c2-3': f_c2_3, 'c2-4': f_c2_4, 'c2-5': f_c2_5, 'c2-6': f_c2_6,
              'c2-7': f_c2_7, 'c2-8': f_c2_8, 'c2-9': f_c2_9, 'c2-10': f_c2_10, 'c2-11': f_c2_11, 'c2-12': f_c2_12,
              'c3-1': f_c3_1, 'c3-2': f_c3_2, 'c3-3': f_c3_3, 'c3-4': f_c3_4, 'c3-5': f_c3_5, 'c3-6': f_c3_6,
              'c3-7': f_c3_7, 'c3-8': f_c3_8, 'c3-9': f_c3_9, 'c3-10': f_c3_10})


# ======================= chapter 4 =======================
def f_c4_1(s):
    W = WIDE; host = Host(W, 560)
    def pair(x0, name, broken):
        host.kids.append(boxp(x0, 50, 130, 70, '現貨'))
        host.kids.append(boxp(x0 + 310, 50, 130, 70, '期貨'))
        lab(host, x0, 0, 440, name, 'c ink', 28)
        col = CC if broken else INK
        if broken:
            b = (f'<line x1="{x0 + 136}" y1="85" x2="{x0 + 205}" y2="85" stroke="{col}" stroke-width="3"/>'
                 f'<line x1="{x0 + 200}" y1="70" x2="{x0 + 212}" y2="100" stroke="{col}" stroke-width="3"/>'
                 f'<line x1="{x0 + 226}" y1="70" x2="{x0 + 238}" y2="100" stroke="{col}" stroke-width="3"/>'
                 + arrow(x0 + 233, 85, x0 + 306, 85, col))
        else:
            b = arrow(x0 + 136, 85, x0 + 306, 85, col)
        lab(host, x0, 132, 440, '現貨買不到' if broken else '買現貨、存起來、賣期貨', 'c ' + ('sage2' if broken else 'ink'))
        return b
    body = pair(0, '黃金', False) + pair(W - 440, 'VIX', True)
    vals = [('現貨', 38.57, INK), ('近月期貨', 32.10, CA), ('次月期貨', 30.39, CA)]
    base, top = 520, 260; bw = 150
    body += f'<line x1="40" y1="{base}" x2="{W - 40}" y2="{base}" stroke="{LINE}" stroke-width="2"/>'
    for i, (n, v, c) in enumerate(vals):
        cx = W * (i + 1) / 4; h = v / 40 * (base - top)
        body += f'<rect x="{cx - bw / 2:.0f}" y="{base - h:.0f}" width="{bw}" height="{h:.0f}" fill="{c}"/>'
        lab(host, cx - 80, base - h - 36, 160, f'{v:.2f}', 'c ink')
        lab(host, cx - 100, base + 6, 200, n, 'c')
    host.svg(body, '黃金的現貨和期貨被套利綁住；VIX 的現貨買不到。2024 年 8 月 5 日：現貨 38.57、近月 32.10、次月 30.39')
    lab(host, 0, 210, W, '2024 年 8 月 5 日收盤', 'c ax')
    return card(host.html())


def fan_fig(stage):
    d = D('v2/c4_fan')
    host = Host(CARD_IN, 480)
    p = Plot(host, 70, 30, CARD_IN - (160 if stage == 2 else 20), 420, (0, 60), (8, 32))
    p.axes(xt=(0, 20, 40, 60), yt=(10, 20, 30), grid=False)
    for path in d['paths']:
        p.line(d['days'], path, GREYL, 1.5)
    p.line([0, 60], [20, 20], CA, 4)
    p.dot(0, 20, 8, INK)
    if stage == 2:
        ends = [pp[-1] for pp in d['paths']]
        for e in ends:
            p.dot(60, e, 5, CB)
        lo, hi = min(ends), max(ends)
        x = p.X(60) + 22
        p.body.append(f'<path d="M{x - 8},{p.Y(hi):.0f} H{x} V{p.Y(lo):.0f} H{x - 8}" fill="none" stroke="{CB}" stroke-width="2.5"/>')
    p.done('24 條模擬的期貨價格路徑，都從 20 出發，每一天的平均都是 20')
    lab(host, p.X(0) + 12, p.Y(20) + 6, 150, '今天的價格', 'ink')
    if stage == 1:
        lab(host, p.X(14), p.t - 6, 420, '每一天，所有路徑的平均都是 20', 'terra2')
    else:
        lab(host, p.X(60) + 36, p.t + 80, CARD_IN - p.X(60) - 36, '到期那天的 VIX：有高有低', 'ochre2')
        lab(host, p.X(60) - 260, p.Y(20) - 40, 250, '它們的平均：20', 'r terra2')
    lab(host, p.X(60) - 200, p.b + 48, 200, '天數', 'r ax')
    lab(host, 0, 0, 200, '期貨價格', 'ax')
    return card(host.html(), cap='模擬路徑')


def f_c4_2(s): return fan_fig(1)
def f_c4_3(s): return fan_fig(2)


def f_c4_4(s):
    q = list(dict.fromkeys(re.findall(r'「([^」]+)」', s['fig'])))
    W = CARD_IN; host = Host(W, 460)
    X = [40, 360, W - 60]
    body = f'<line x1="20" y1="230" x2="{W - 20}" y2="230" stroke="{LINE}" stroke-width="2"/>'
    for x in X:
        body += f'<line x1="{x}" y1="220" x2="{x}" y2="240" stroke="{INK}" stroke-width="2.5"/>'
    body += f'<rect x="{X[0]}" y="60" width="{X[2] - X[0]}" height="26" rx="4" fill="{GREYL}"/>'
    body += f'<rect x="{X[0]}" y="150" width="{X[1] - X[0]}" height="26" rx="4" fill="{GREYL}"/>'
    body += f'<rect x="{X[1]}" y="290" width="{X[2] - X[1]}" height="30" rx="4" fill="{CB}"/>'
    host.svg(body, '時間軸：長的一串選擇權減掉短的一串，剩下到期那天的 VIX 量的 30 天')
    for x, t in zip(X, q[:3]):
        xx = min(max(x - 90, 0), W - 180)
        lab(host, xx, 246, 180, t, 'c ink')
    lab(host, X[0], 22, X[2] - X[0], q[3], 'ax')
    lab(host, X[0], 112, X[1] - X[0] + 100, q[4], 'ax')
    lab(host, X[1] - 220, 334, X[2] - X[1] + 220, q[5], 'r ochre2')
    return card(host.html(), cap='示意圖')


def f_c4_5(s):
    d = D('v2/c4_jensen_pic')
    host = Host(CARD_IN, 480)
    p = Plot(host, 70, 30, CARD_IN - 20, 420, (0, 1000), (0, 34))
    p.axes(xt=(0, 100, 500, 900), yt=(0, 10, 20, 30), grid=False)
    p.line(d['x'], d['sqrt'], INK, 3)
    (a, b), (c, e) = d['points']
    p.line([a, c], [b, e], GREYM, 2.5)
    p.dot(a, b, 6, GREYM); p.dot(c, e, 6, GREYM)
    p.vline(500, LINE, '5 5', 0, 30)
    seg(p, 500, d['mean_of_sqrt'], d['sqrt_of_mean'], CC, 6)
    p.dot(500, d['sqrt_of_mean'], 8, CB); p.dot(500, d['mean_of_sqrt'], 8, CA)
    p.done('根號曲線和弦：先平均再開根號 22.36，先開根號再平均 20，差距是缺口')
    lab(host, p.X(500) - 330, p.Y(22.36) - 44, 320, '先平均再開根號：22.36', 'r ochre2')
    lab(host, p.X(500) + 14, p.Y(20) + 6, CARD_IN - p.X(500) - 20, '先開根號再平均：20。這是期貨價格', 'terra2')
    lab(host, p.X(500) - 100, p.Y(21.2) - 2, 86, '缺口', 'r sage2')
    lab(host, p.r - 270, p.b + 48, 200, 'VIX 的平方', 'r ax')
    lab(host, 0, 0, 100, 'VIX', 'ax')
    return card(host.html(), cap='例子：一半機會 VIX 是 10，一半機會是 30')


def f_c4_6(s):
    d = D('v2/c4_taylor')
    host = Host(CARD_IN, 480)
    p = Plot(host, 70, 30, CARD_IN - 20, 420, (0, 1600), (0, 45))
    p.axes(xt=(0, 400, 800, 1200, 1600), yt=(0, 20, 40), grid=False)
    p.vline(400, LINE, '5 5')
    p.line(d['x'], d['sqrt'], INK, 3.5)
    clipline(p, d['x'], d['second_order'], CC, 3, '10 7')
    p.done('根號曲線和在 m = 400 展開的二階拋物線')
    lab(host, p.X(400) + 8, p.b - 40, 260, '展開的中心 $m$', 'ax')
    lab(host, p.X(400) - 150, p.Y(26), 300, '這裡兩條線貼在一起', 'c ink')
    lab(host, p.X(950), p.Y(12), p.r - p.X(950), '離中心遠的地方，拋物線彎得太多', 'sage2')
    lab(host, p.r - 270, p.b + 48, 200, 'VIX 的平方', 'r ax')
    lab(host, 0, 0, 100, 'VIX', 'ax')
    return card(host.html(), cap='墨色：根號；綠色虛線：二階展開')


def f_c4_7(s):
    rows = D('c4_jensen')['rows']
    xs = [r['vol_of_vol'] * 100 for r in rows]
    host = Host(WIDE, 540)
    p = Plot(host, 80, 40, WIDE - 40, 470, (20, 150), (0, 28))
    p.axes(xt=xs, yt=(0, 10, 20), xfmt=lambda v: f'{v:g}%', grid=False)
    ser = [('sqrt_E_X2', CB, None, '遠期變異數開根號'), ('exact', CA, None, '精確的期貨價格'), ('second_order', GREYM, '10 7', '二階近似')]
    for k, col, dash, nm in ser:
        ys = [r[k] for r in rows]
        p.line(xs, ys, col, 3.5, dash)
        for x, y in zip(xs, ys):
            p.dot(x, y, 6, col)
            off = {'sqrt_E_X2': -40, 'exact': 8, 'second_order': 8}[k]
            if k == 'exact':
                if x != xs[-1]: continue
                off = 10
            lab(host, p.X(x) - 50, p.Y(y) + off, 100, f'{y:.2f}', 'c ' + {'sqrt_E_X2': 'ochre2', 'exact': 'terra2', 'second_order': 'ax'}[k])
    p.done('VIX 的波動率越大，遠期變異數開根號越高，二階近似越低，精確的期貨價格都是 20')
    leg = ''.join(f'<div class="lgi">{swatch(c, d_, 3.5)}<p class="lgt">{n}</p></div>' for k, c, d_, n in ser)
    lab(host, p.r - 400, p.b + 44, 400, 'VIX 自己的年化波動率', 'r ax')
    return card(host.html() + f'<div class="legend">{leg}</div>', cap='到期 VIX 是對數常態、期望 20、三個月後到期')


# ======================= chapter 5 =======================
def f_c5_1(s):
    d = D('v2/c5_real_curves')['curves']
    panes = ''
    for (date, c), title in zip(d.items(), ('正價差', '逆價差')):
        host = Host(440, 420)
        lo, hi = min(c['price']), max(c['price'])
        pad = (hi - lo) * 0.18
        p = Plot(host, 20, 50, 420, 360, (0, 230), (lo - pad, hi + pad))
        p.axes(xt=(0, 100, 200), yt=(), grid=False)
        p.line(c['days'], c['price'], INK, 3)
        for x, y in zip(c['days'], c['price']):
            p.dot(x, y, 5, INK)
        p.dot(0, c['spot'], 9, CA)
        p.done(f'{date} 的 VIX 期貨曲線（{title}）')
        lab(host, 0, 0, 440, f'{title}（{date}）', 'c ink', 26)
        lab(host, p.X(0) + 14, p.Y(c['spot']) - (40 if title == '逆價差' else -8), 160, f'現貨 {c["spot"]:.2f}', 'terra2')
        x1, y1 = c['days'][-1], c['price'][-1]
        lab(host, p.X(x1) - 110, p.Y(y1) + (10 if title == '逆價差' else -40), 110, f'{y1:.2f}', 'r ax')
        panes += f'<div>{host.html()}</div>'
    return card(f'<div class="row2">{panes}</div>', cap='橫軸：離到期的日曆天數，第 0 天是現貨；Cboe 結算價')


def f_c5_2(s):
    W = CARD_IN; host = Host(W, 460)
    Y = lambda v: 420 - (v - 5) / 40 * 400
    body = f'<line x1="40" y1="{Y(20):.0f}" x2="{W - 20}" y2="{Y(20):.0f}" stroke="{CB}" stroke-width="3"/>'
    for i, v in enumerate((40, 30, 25, 12, 16)):
        x = 110 + i * 100
        body += arrow(x, Y(v), x, Y(20) + (-8 if v > 20 else 8), CA)
        body += f'<circle cx="{x}" cy="{Y(v):.0f}" r="6" fill="{CA}"/>'
    host.svg(body, '均值回歸：離長期水準越遠，被拉回的箭頭越長')
    lab(host, 40, Y(20) + 8, 220, '長期水準 $θ$', 'ochre2')
    lab(host, 130, Y(44), W - 140, '離得越遠，拉得越用力', 'terra2')
    lab(host, W - 200, 430, 190, '時間', 'r ax')
    return card(host.html(), cap='示意圖')


def f_c5_3(s):
    d = D('c5_ou_curves'); t = d['tau_years']
    host = Host(CARD_IN, 470)
    p = Plot(host, 70, 30, CARD_IN - 20, 410, (0, 1), (10, 42))
    p.axes(xt=(0, 0.5, 1), yt=(10, 20, 30, 40), xfmt=lambda v: f'{v:g}', grid=False)
    p.line([0, 1], [20, 20], CB, 2.5, '9 7')
    for k, ys in d['curves'].items():
        p.line(t, ys, CA if float(k) > 20 else INK, 3)
        lab(host, p.X(0) + 10, p.Y(ys[0]) - (34 if float(k) > 20 else 4), 140, f'現貨 {k}', 'terra2' if float(k) > 20 else 'ink')
    p.done('均值回歸的期貨曲線：現貨 12、16 往上，25、40 往下，都回到 20')
    lab(host, p.r - 150, p.Y(20) + 6, 140, '$θ$ = 20', 'r ochre2')
    lab(host, p.r - 150, 0, 140, '示意圖', 'r terra2')
    lab(host, p.r - 330, p.b + 48, 260, '到期時間（年）', 'r ax')
    lab(host, 0, 0, 200, '期貨價格', 'ax')
    return card(host.html(), cap='θ = 20、κ = 4')


def f_c5_4(s):
    host = Host(CARD_IN, 470)
    p = Plot(host, 70, 30, CARD_IN - 20, 400, (0, 4.2), (0, 1.05))
    p.axes(xt=(), yt=(0, 0.5, 1), yfmt=lambda v: {0: '0', 0.5: '½', 1: '1'}[v], grid=False)
    xs = [i / 50 for i in range(211)]
    p.line(xs, [0.5 ** x for x in xs], CC, 3.5)
    for k, t in ((1, '½'), (2, '¼'), (3, '⅛')):
        p.vline(k, LINE, '4 5', 0, 0.5 ** k)
        p.dot(k, 0.5 ** k, 7, CC)
        lab(host, p.X(k) + 8, p.Y(0.5 ** k) - 34, 60, t, 'sage2', 28)
    yb = p.b + 30
    for k in range(3):
        p.body.append(f'<path d="M{p.X(k) + 3:.0f},{yb - 10} V{yb} H{p.X(k + 1) - 3:.0f} V{yb - 10}" fill="none" stroke="{INK}" stroke-width="2"/>')
        lab(host, p.X(k + 0.5) - 70, yb + 2, 140, '一個半衰期', 'c ink')
    p.done('指數衰減：每過一個半衰期剩一半')
    return card(host.html(), cap='示意圖')


def f_c5_5(s):
    d = D('c5_exp_vs_pow')
    host = Host(CARD_IN, 470)
    p = Plot(host, 70, 30, CARD_IN - 20, 410, (0, 120), (0, 1.05))
    p.axes(xt=(0, 40, 80, 120), yt=(0, 0.25, 0.5, 1), yfmt=lambda v: {0: '0', 0.25: '¼', 0.5: '½', 1: '1'}[v], grid=False)
    for y in (0.5, 0.25):
        p.line([0, 120], [y, y], HAIR, 1.5)
    p.line(d['t'], d['exp'], CC, 3.5)
    p.line(d['t'], d['pow'], INK, 3)
    p.done('指數衰減和冪律衰減的比較')
    lab(host, p.X(30), p.Y(0.85), p.r - p.X(30), '冪律一開始退得快，後面拖得久', 'ink')
    lab(host, p.X(60), p.Y(0.06) - 34, 200, '指數', 'sage2')
    lab(host, p.X(95), p.Y(d['pow'][95]) - 36, 120, '冪律', 'ink')
    lab(host, p.r - 270, p.b + 48, 200, '天數', 'r ax')
    lab(host, 0, 0, 220, '剩下的比例', 'ax')
    return card(host.html())


def ev_base(Hh=500):
    d = D('c5_events')
    host = Host(WIDE, Hh)
    p = Plot(host, 80, 30, WIDE - 20, Hh - 70, (0, 120), (-0.7, 1.05))
    p.axes(xt=(0, 20, 40, 60, 80, 100, 120), yt=(-0.5, 0, 0.5, 1), yfmt=lambda v: f'{v:g}', grid=False)
    lab(host, p.r - 330, p.b + 48, 260, '高點之後的交易日', 'r ax')
    return d, host, p


def f_c5_6(s):
    d, host, p = ev_base()
    for y in (0.5, 0.25):
        p.line([0, 120], [y, y], HAIR, 1.5)
    for e in d['events']:
        p.line(list(range(121)), e['ex'], GREYL, 1.5)
    p.line(list(range(121)), d['median_ex'], CA, 4.5)
    p.done('12 次飆高之後超出平常水準的比例（細線）和中位數（粗線）')
    lab(host, p.X(30), p.Y(0.75), 360, '粗線：12 條的中位數', 'terra2')
    lab(host, 0, 0, 400, '超出平常水準的比例（高點 = 1）', 'ax')
    return card(host.html(), cap='Cboe VIX 歷史資料')


def f_c5_7(s):
    d = D('c5_events'); f = d['fit']
    host = Host(WIDE, 500)
    p = Plot(host, 80, 30, WIDE - 20, 430, (0, 120), (0, 1.05))
    p.axes(xt=(0, 20, 40, 60, 80, 100, 120), yt=(0, 0.5, 1), yfmt=lambda v: f'{v:g}', grid=False)
    T = list(range(121))
    p.line(T, d['median_ex'], CA, 4.5)
    p.line(T, [math.exp(-f['exp_k'] * t) for t in T], GREYM, 2.5, '10 7')
    p.line(T, [(1 + t / f['pow_c']) ** -f['pow_p'] for t in T], INK, 2)
    p.line(T, [f['two_w'] * math.exp(-f['two_k1'] * t) + (1 - f['two_w']) * math.exp(-f['two_k2'] * t) for t in T], CC, 3)
    p.done('中位數路徑和三條擬合線')
    lab(host, p.r - 330, p.b + 48, 260, '高點之後的交易日', 'r ax')
    items = [(swatch(CA, w=4.5), '中位數'), (swatch(GREYM, '10 7', 2.5), '單一指數 0.127'), (swatch(INK, w=2), '冪律 0.045'), (swatch(CC, w=3), '兩個指數相加 0.040')]
    leg = '<div class="legend">' + ''.join(f'<div class="lgi">{a}<p class="lgt">{b}</p></div>' for a, b in items) + '</div>'
    return card(host.html() + leg, cap='圖例裡的數字是均方根誤差')


def f_c5_8(s):
    d = D('c5_events'); ev = d['events']
    host = Host(WIDE - 170, 470)
    p = Plot(host, 10, 10, WIDE - 190, 10 + 36 * 12, (0, 90), (0, 12))
    body = []
    for x in (0, 20, 40, 60, 80):
        body.append(f'<line x1="{p.X(x):.1f}" y1="10" x2="{p.X(x):.1f}" y2="{10 + 36 * 12}" stroke="{HAIR}" stroke-width="1.5"/>')
        lab(host, p.X(x) - 40, 10 + 36 * 12 + 4, 80, str(x), 'c ax')
    cols = [('pre', GREYM), ('f2', CC), ('f1', CB), ('spot', CA)]
    for i, e in enumerate(ev):
        cy = 10 + 36 * (i + 0.5); v = [e[k] for k, _ in cols]
        body.append(f'<line x1="{p.X(min(v)):.1f}" y1="{cy}" x2="{p.X(max(v)):.1f}" y2="{cy}" stroke="{LINE}" stroke-width="1.5"/>')
        for (k, c), x in zip(cols, v):
            body.append(f'<circle cx="{p.X(x):.1f}" cy="{cy}" r="8" fill="{c}"/>')
    host.svg(''.join(body), '12 次飆高當天的平常水準、次月期貨、近月期貨和現貨')
    dates = ''.join(f'<p class="dt2">{e["date"]}</p>' for e in ev)
    leg = '<div class="legend">' + ''.join(f'<div class="lgi">{swatch(c, kind="dot")}<p class="lgt">{n}</p></div>' for (k, c), n in zip(cols, ('平常水準', '次月期貨', '近月期貨', '現貨'))) + '</div>'
    return card(f'{leg}<div class="dprow"><div class="dcol2">{dates}</div>{host.html()}</div>', cap='橫軸：VIX 點數；Cboe 結算價')


def f_c5_9(s):
    W = CARD_IN; host = Host(W, 460)
    p = Plot(host, 60, 30, W - 20, 400, (0, 10), (0, 10))
    xs = [i / 10 for i in range(101)]
    today = [3 + 5 * (1 - math.exp(-x / 3)) for x in xs]
    tom = [y - 2.2 for y in today]
    p.line(xs, today, INK, 3); p.line(xs, tom, GREYM, 3)
    t0, t1 = 6.5, 5.5
    y0 = 3 + 5 * (1 - math.exp(-t0 / 3)); y1 = 3 + 5 * (1 - math.exp(-t1 / 3))
    p.dot(t0, y0, 8, INK)
    p.body.append(arrow(p.X(t0) - 6, p.Y(y0) + 2, p.X(t1), p.Y(y1), CC))
    p.body.append(arrow(p.X(t1), p.Y(y1) + 4, p.X(t1), p.Y(y1 - 2.2), CB))
    p.axes(xt=(), yt=(), grid=False)
    p.done('沿曲線滑一天，再加上曲線移動')
    lab(host, p.X(t0) + 10, p.Y(y0) - 40, 120, '$τ$', 'ink')
    lab(host, p.X(t1) - 300, p.Y(y1) - 70, 290, '沿曲線滑一天', 'r sage2')
    lab(host, p.X(t1) - 150, p.Y(y1 - 1.3) - 16, 138, '曲線移動', 'r ochre2')
    lab(host, p.X(0.1), p.t, 220, '今天的曲線（墨色）', 'ink')
    lab(host, p.X(9.9) - 220, p.Y(tom[-1]) + 8, 220, '明天的曲線', 'r ax')
    lab(host, p.l, p.b + 8, 400, '← 到期　　剩餘天數', 'ax')
    return card(host.html(), cap='示意圖')


def f_c5_10(s):
    q = re.findall(r'「([^」]+)」', s['fig'])
    W = CARD_IN; host = Host(W, 460)
    ys = [70, 200, 360]
    body = f'<line x1="100" y1="30" x2="100" y2="430" stroke="{LINE}" stroke-width="2.5"/>'
    for y in ys:
        body += f'<line x1="80" y1="{y}" x2="260" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    body += f'<path d="M280,{ys[0]} h14 V{ys[1]} h-14" fill="none" stroke="{CB}" stroke-width="3"/>'
    body += f'<path d="M280,{ys[1]} h14 V{ys[2]} h-14" fill="none" stroke="{CC}" stroke-width="3"/>'
    host.svg(body, '期貨價格、實際機率下的預期、最後的結算三條線；上面兩條之間是風險溢價，下面兩條之間是預測誤差')
    for y, t in zip(ys, q[:3]):
        lab(host, 0, y - 40, 300, t, 'c ink')
    lab(host, 310, (ys[0] + ys[1]) / 2 - 18, W - 310, q[3], 'ochre2')
    lab(host, 310, (ys[1] + ys[2]) / 2 - 18, W - 310, q[4], 'sage2')
    return card(host.html(), cap='示意圖')


def f_c5_11(s):
    d = D('c5_events'); f = d['fit']
    host = Host(WIDE, 500)
    p = Plot(host, 80, 30, WIDE - 20, 430, (0, 120), (0, 1.05))
    p.axes(xt=(0, 20, 40, 60, 80, 100, 120), yt=(0, 0.5, 1), yfmt=lambda v: f'{v:g}', grid=False)
    T = [i / 2 for i in range(241)]
    fast = [f['two_w'] * math.exp(-f['two_k1'] * t) for t in T]
    slow = [(1 - f['two_w']) * math.exp(-f['two_k2'] * t) for t in T]
    p.line(list(range(121)), d['median_ex'], INK, 4)
    p.line(T, fast, CA, 3.5); p.line(T, slow, CC, 3.5)
    p.line(T, [a + b for a, b in zip(fast, slow)], GREYM, 2.5, '9 7')
    p.done('中位數路徑和雙指數擬合的兩個成分：快的半衰期 2.6 天，慢的 58 天')
    lab(host, p.X(4), p.Y(0.62), 380, '快的時鐘：半衰期 2.6 天', 'terra2')
    lab(host, p.X(60), p.Y(0.2) - 40, 400, '慢的時鐘：半衰期 58 天', 'sage2')
    lab(host, p.r - 330, p.b + 48, 260, '高點之後的交易日', 'r ax')
    return card(host.html(), cap='墨色：中位數；灰色虛線：兩者的和')


FIGS2.update({'c4-1': f_c4_1, 'c4-2': f_c4_2, 'c4-3': f_c4_3, 'c4-4': f_c4_4, 'c4-5': f_c4_5, 'c4-6': f_c4_6, 'c4-7': f_c4_7,
              'c5-1': f_c5_1, 'c5-2': f_c5_2, 'c5-3': f_c5_3, 'c5-4': f_c5_4, 'c5-5': f_c5_5, 'c5-6': f_c5_6, 'c5-7': f_c5_7,
              'c5-8': f_c5_8, 'c5-9': f_c5_9, 'c5-10': f_c5_10, 'c5-11': f_c5_11})


# ======================= chapters 6-9 =======================
def fig_table(s, cls='t2'):
    rows = [[c.strip() for c in r.strip()[1:-1].split('|')] for r in s['figlines']]
    rows = [r for r in rows if not all(re.fullmatch(r':?-+:?', c) for c in r if c)]
    head = ''.join(f'<th>{utext(c)}</th>' for c in rows[0])
    body = ''.join('<tr>' + ''.join(f'<td>{utext(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
    return f'<table class="{cls}"><tr>{head}</tr>{body}</table>'


def quotes(t):
    return list(dict.fromkeys(re.findall(r'「([^」]+)」', t)))


def flow_grid(items, cols, borders, subs=None, W=WIDE, bw=None, bh=100, gx=60, gy=110, fill=None):
    """boxes in rows of `cols`, arrows between neighbours, wrap arrow between rows"""
    bw = bw or (W - (cols - 1) * gx) // cols
    rows = (len(items) + cols - 1) // cols
    host = Host(W, rows * bh + (rows - 1) * gy + 50)
    body = ''
    for i, t in enumerate(items):
        r, k = divmod(i, cols); x = k * (bw + gx); y = r * (bh + gy)
        host.kids.append(boxp(x, y, bw, bh, t, borders[i], (fill or {}).get(i)))
        if subs and subs[i]:
            lab(host, x, y + bh + 6, bw, subs[i], 'c ax')
        if k < cols - 1 and i < len(items) - 1:
            body += arrow(x + bw + 4, y + bh / 2, x + bw + gx - 4, y + bh / 2)
        elif i < len(items) - 1:
            yb = y + bh + 44
            body += (f'<polyline points="{x + bw / 2},{y + bh + 4} {x + bw / 2},{yb} {bw / 2},{yb}" fill="none" stroke="{LINE}" stroke-width="2.5"/>'
                     + arrow(bw / 2, yb, bw / 2, y + bh + gy - 4))
    host.svg(body, '流程：' + ' → '.join(re.sub(r'\$', '', t) for t in items))
    return host


def f_c6_1(s):
    q = quotes(s['fig'])
    items = q[:6]
    host = flow_grid(items, 3, [CA, CA, CC, CC, CC, CC], subs=['第 6 章', '第 6 章', '第 7 章', '第 7 章', '第 7 章', '第 7 章'], bh=120, gy=120)
    return card(host.html(), head='第 6 到 7 章的路線')


def path_fig(key, col, labs):
    d = D('v2/c6_path')
    y = d[key]
    host = Host(CARD_IN, 470)
    lo, hi = min(y), max(y); pad = (hi - lo) * 0.1
    p = Plot(host, 80, 30, CARD_IN - 20, 410, (0, 252), (lo - pad, hi + pad))
    fmt = (lambda v: f'{v:g}') if key == 'S' else (lambda v: f'{v:.2f}')
    yt = (100, 110) if key == 'S' else (0.0, 0.05, 0.1)
    p.axes(xt=(0, 63, 126, 189, 252), yt=yt, yfmt=fmt, grid=False)
    for jd in d['jump_days']:
        p.vline(jd, CB, '6 5', lo - pad, hi + pad)
    if key == 'V':
        p.line([0, 252], [d['theta']] * 2, LINE, 2, '9 7')
    p.line(d['day'], y, col, 2.5)
    p.done('示意的模擬路徑：' + ('股價' if key == 'S' else '瞬間變異數') + '，三個跳躍日')
    jd = d['jump_days'][1]
    lab(host, p.X(jd) - 310, p.t, 300, labs[0], 'r ochre2')
    if key == 'V':
        lab(host, p.r - 200, p.Y(d['theta']) + 6, 190, '長期水準', 'r ax')
    lab(host, p.r - 270, p.b + 48, 200, '交易日', 'r ax')
    lab(host, 0, 0, 200, '股價' if key == 'S' else '瞬間變異數 $V$', 'ax')
    return host


def f_c6_2(s):
    return card(path_fig('S', INK, ['跳空']).html(), cap='示意的模擬路徑。跳躍的次數和大小故意放大')


def f_c6_3(s):
    return card(path_fig('V', CA, ['和股價同一天跳']).html(), cap='示意的模擬路徑。跳躍的次數和大小故意放大')


def f_c6_4(s):
    return card(fig_table(s), head='四個由簡到繁的模型')


def f_c6_5(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 460)
    body = (f'<rect x="60" y="150" width="140" height="290" fill="{CA}"/>'
            f'<rect x="60" y="40" width="140" height="106" fill="{CB}"/>')
    host.svg(body, '一根長條：VIX 的平方分成連續的部分（下）和跳躍的部分（上）')
    lab(host, 220, 280, W - 220, q[0], 'terra2')
    lab(host, 220, 70, W - 220, q[1], 'ochre2')
    return card(host.html(), head='VIX 的平方', cap='示意圖')


def f_c6_6(s):
    d = D('v2/c6_vix_of_v')
    host = Host(CARD_IN, 470)
    p = Plot(host, 70, 30, CARD_IN - 20, 410, (0, 0.25), (0, 52))
    p.axes(xt=(0, 0.1, 0.2), yt=(0, 20, 40), xfmt=lambda v: f'{v:g}', grid=False)
    p.line(d['V'], d['VIX'], CC, 3.5)
    p.done('VIX 對瞬間變異數 V 的根號曲線')
    lab(host, p.X(0.06), p.Y(14), p.r - p.X(0.06), 'VIX 的平方對 $V$ 是直線，VIX 本身對 $V$ 是一條根號曲線', 'sage2')
    lab(host, p.r - 330, p.b + 48, 260, '瞬間變異數 $V$', 'r ax')
    lab(host, 0, 0, 100, 'VIX', 'ax')
    return card(host.html(), cap='參數取論文 Table II 的 SV 欄')


def f_c7_1(s):
    d = D('v2/c7_density')
    W = CARD_IN; host = Host(W, 520)
    pa = Plot(host, 70, 40, W - 20, 230, (0, 0.16), (0, max(d['density']) * 1.1))
    pb = Plot(host, 70, 300, W - 20, 470, (0, 0.16), (0, 42))
    pts = ' '.join(f'{pa.X(a):.1f},{pa.Y(b):.1f}' for a, b in zip(d['V'], d['density']))
    pa.body.append(f'<polygon points="{pa.X(d["V"][0]):.1f},{pa.Y(0):.1f} {pts} {pa.X(d["V"][-1]):.1f},{pa.Y(0):.1f}" fill="{CA}" fill-opacity="0.18"/>')
    pa.line(d['V'], d['density'], CA, 3)
    pa.body.append(f'<line x1="{pa.l}" y1="{pa.b}" x2="{pa.r}" y2="{pa.b}" stroke="{LINE}" stroke-width="2"/>')
    pb.axes(xt=(0, 0.04, 0.08, 0.12, 0.16), yt=(0, 20, 40), xfmt=lambda v: f'{v:g}', grid=False)
    pb.line(d['V'], d['payoff_vix'], CC, 3)
    host.svg(''.join(pa.body + pb.body), '上：三個月後瞬間變異數的機率密度；下：每個變異數對應的 VIX')
    lab(host, 70, 0, W - 80, '三個月後的變異數可能落在哪裡', 'terra2')
    lab(host, 70, 262, W - 80, '每一個變異數對應的 VIX', 'sage2')
    lab(host, W - 330, pb.b + 48, 310, '三個月後的瞬間變異數', 'r ax')
    return card(host.html(), cap='今天的 VIX 是 15.63，SV 參數。上下兩張共用橫軸')


def f_c7_2(s):
    d = D('v2/c7_identity')
    host = Host(CARD_IN, 470)
    p = Plot(host, 70, 30, CARD_IN - 20, 410, (0, 12), (0, 6))
    p.axes(xt=(0, 3, 6, 9, 12), yt=(0, 2, 4, 6), grid=False)
    for k, col in (('x4', CC), ('x1', INK)):
        pts = [(a, min(b, 6)) for a, b in zip(d['s'], d[k]) if a <= 12]
        P = ' '.join(f'{p.X(a):.1f},{p.Y(b):.1f}' for a, b in pts)
        p.body.append(f'<polygon points="{p.X(pts[0][0]):.1f},{p.Y(0):.1f} {P} {p.X(pts[-1][0]):.1f},{p.Y(0):.1f}" fill="{col}" fill-opacity="0.13"/>')
        clipline(p, d['s'], d[k], col, 3)
    p.done('被積函數 (1−e^(−sx))/s^1.5：x = 1 和 x = 4')
    lab(host, p.X(2.5), p.Y(4.8), p.r - p.X(2.5), '$x$ 變成 4 倍，整塊面積變成 2 倍', 'ink')
    lab(host, p.X(1.2), p.Y(1.6), 160, '$x$ = 4', 'sage2')
    lab(host, p.X(0.3), p.Y(0.6), 160, '$x$ = 1', 'ink')
    lab(host, p.r - 200, p.b + 48, 130, '$s$', 'r ax')
    return card(host.html(), cap='縱軸在 6 截斷')


def f_c7_3(s):
    host = Host(CARD_IN, 440)
    p = Plot(host, 40, 40, CARD_IN - 40, 380, (-3, 3), (0, 1.1))
    z = [i / 20 - 3 for i in range(121)]; y = [math.exp(-v * v) for v in z]
    P = ' '.join(f'{p.X(a):.1f},{p.Y(b):.1f}' for a, b in zip(z, y))
    p.body.append(f'<polygon points="{p.X(-3):.1f},{p.Y(0):.1f} {P} {p.X(3):.1f},{p.Y(0):.1f}" fill="{CC}" fill-opacity="0.22"/>')
    p.line(z, y, CC, 3.5)
    p.axes(xt=(-3, 0, 3), yt=(), grid=False)
    p.done('鐘形曲線 e^(−z²)，面積是 √π')
    lab(host, p.X(0) - 150, p.Y(0.35), 300, '這塊面積是 √π', 'c sage2', 28)
    lab(host, p.r - 100, p.b + 48, 60, '$z$', 'r ax')
    return card(host.html(), cap='示意圖：高度是 $e$ 的 $−z²$ 次方')


def f_c7_4(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 360)
    host.kids.append(boxp(0, 100, 220, 110, q[0], CC))
    host.kids.append(boxp(W - 220, 100, 220, 110, q[3], CA))
    host.svg(arrow(230, 155, W - 230, 155), '平方根的期望經由恆等式變成指數的期望')
    lab(host, 230, 100, W - 460, q[2], 'c ink')
    lab(host, 0, 220, 220, q[1], 'c ax')
    lab(host, W - 220, 220, 220, q[4], 'c ax')
    return card(host.html(), cap='示意圖')


def f_c7_5(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 460)
    host.kids.append(boxp(W - 200, 170, 200, 110, q[0], INK))
    body = ''
    for i, (t, c) in enumerate(zip(q[1:4], (CA, CA, CB))):
        y = 20 + i * 150
        host.kids.append(boxp(0, y, 300, 110, t, c))
        body += arrow(304, y + 55, W - 204, 225)
    host.svg(body, '漂移、隨機擺動、跳躍三項合成 f 的變動')
    return card(host.html(), cap='示意圖')


def f_c7_6(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 460)
    body = ''
    for i, (t, c) in enumerate(zip(q[:3], (CA, CA, CB))):
        host.kids.append(boxp(0, 20 + i * 140, 330, 110, t, c))
    body += f'<path d="M350,30 q20,0 20,20 V200 q0,25 20,25 q-20,0 -20,25 V400 q0,20 -20,20" fill="none" stroke="{INK}" stroke-width="3"/>'
    body += arrow(396, 225, 440, 225)
    host.kids.append(boxp(446, 170, W - 446, 110, q[3], INK))
    host.svg(body, '三個係數 C、D、A 合起來是 f 的指數')
    return card(host.html(), cap='示意圖')


def f_c7_7(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 460)
    host.kids.append(boxp(60, 0, W - 120, 90, q[0], INK))
    bw = (W - 40) // 3
    xs = [i * (bw + 20) for i in range(3)]
    body = ''
    for x, t in zip(xs, q[1:4]):
        host.kids.append(boxp(x, 230, bw, 90, t, CA))
        body += arrow(W / 2, 94, x + bw / 2, 226)
    body += (f'<path d="M{xs[0] + bw / 2},{324} q0,60 {bw + 20},0" fill="none" stroke="{CA}" stroke-width="2.5"/>'
             f'<path d="M{xs[0] + bw / 2},{324} q0,100 {2 * bw + 40},0" fill="none" stroke="{CA}" stroke-width="2.5"/>')
    host.svg(body, '一條偏微分方程拆成 D、C、A 三條方程，先解 D 再代進去')
    lab(host, 0, 410, W, q[4], 'c terra2')
    return card(host.html(), cap='示意圖')


def f_c7_8(s):
    d = D('v2/c7_D'); t = d['tau_years']
    host = Host(CARD_IN, 470)
    p = Plot(host, 80, 30, CARD_IN - 20, 410, (0, 1.5), (-52, 4))
    p.axes(xt=(0, 0.5, 1, 1.5), yt=(-50, -25, 0), xfmt=lambda v: f'{v:g}', grid=False)
    p.line([0, 1.5], [0, 0], LINE, 1.5)
    for k, col in (('-5', '#D9A596'), ('-20', '#C27A68'), ('-50', CA)):
        p.line(t, d['D'][k], col, 3)
        lab(host, p.X(0) + 8, p.Y(float(k)) - (40 if k == '-50' else 6), 140, f'起點 {k.replace("-", "−")}', 'terra2')
    p.done('D 對剩餘時間：三個起點都往 0 靠近')
    lab(host, p.X(0.35), p.Y(-38), p.r - p.X(0.35), '剩餘時間越長，今天的變異數越不重要', 'ink')
    lab(host, p.r - 330, p.b + 48, 260, '剩餘時間（年）', 'r ax')
    lab(host, 0, 0, 100, '$D$', 'ax')
    return card(host.html(), cap='SV 參數')


def f_c7_9(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 420)
    host.kids.append(boxp(120, 40, 200, 90, q[0], CA))
    host.kids.append(boxp(120, 240, 200, 90, q[1], CA))
    body = (f'<line x1="100" y1="185" x2="340" y2="185" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M110,280 C20,250 20,110 110,90" fill="none" stroke="{CA}" stroke-width="2.5"/>' + arrow(100, 96, 116, 88, CA)
            + arrow(360, 185, 440, 185, CA))
    host.svg(body, '分母微分再乘一個常數就是分子；積分之後是對數')
    lab(host, 0, 150, 110, q[2], 'c terra2')
    lab(host, 450, 160, W - 450, q[3], 'terra2')
    return card(host.html(), cap='示意圖')


def f_c7_10(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 400)
    bw = (W - 70) // 3; body = ''
    for i, (t, c) in enumerate(zip(q[:3], (CA, CA, CB))):
        x = i * (bw + 20)
        host.kids.append(boxp(x, 40, bw, 100, t, c))
        body += f'<circle cx="{x + bw - 4}" cy="44" r="18" fill="{CA}"/><path d="M{x + bw - 13},44 l6,7 l12,-14" fill="none" stroke="#FFFBF2" stroke-width="3"/>'
    body += f'<path d="M10,160 V176 H{W - 10} V160 M{W / 2},176 V220" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    host.kids.append(boxp(40, 230, W - 80, 110, q[3], INK))
    host.svg(body, 'D、C、A 都解出來了，f 有公式了')
    return card(host.html(), cap='示意圖')


def f_c7_11(s):
    d = D('zl_curves')
    host = Host(CARD_IN, 470)
    p = Plot(host, 70, 30, CARD_IN - 20, 410, (0, 250), (10, 42))
    p.axes(xt=(0, 125, 250), yt=(10, 20, 30, 40), grid=False)
    for k, col, v0 in (('calm', INK, 15.63), ('stress', CC, 40.0)):
        xs = [a for a, b in d[k]]; ys = [b for a, b in d[k]]
        p.line(xs, ys, col, 3.5)
        lab(host, p.X(xs[0]) + 40, p.Y(ys[0]) + (8 if k == 'calm' else -10), 200, f'VIX {v0:g}', 'ink' if k == 'calm' else 'sage2')
    p.done('公式算出來的期貨曲線：VIX 15.63 往上，VIX 40 往下')
    lab(host, p.r - 270, p.b + 48, 200, '到期天數', 'r ax')
    lab(host, 0, 0, 200, '期貨價格', 'ax')
    return card(host.html(), cap='參數取論文 Table II 的 SV 欄')


def f_c7_12(s):
    d = D('v2/c7_integrand')
    W = WIDE; host = Host(W, 500)
    lx = [math.log10(v) for v in d['s']]
    p = Plot(host, 80, 30, W - 20, 430, (math.log10(0.05), math.log10(4000)), (0, max(d['integrand']) * 1.1))
    P = ' '.join(f'{p.X(a):.1f},{p.Y(b):.1f}' for a, b in zip(lx, d['integrand']))
    p.body.append(f'<polygon points="{p.X(lx[0]):.1f},{p.Y(0):.1f} {P} {p.X(lx[-1]):.1f},{p.Y(0):.1f}" fill="{CC}" fill-opacity="0.18"/>')
    p.line(lx, d['integrand'], CC, 3.5)
    p.axes(xt=[math.log10(v) for v in (0.1, 1, 10, 100, 1000)], yt=(), xfmt=lambda v: f'{10 ** v:g}', grid=False)
    p.done('Proposition 1 的被積函數，對數橫軸')
    lab(host, p.X(math.log10(0.06)), p.Y(max(d['integrand'])) - 40, 300, '像 $1/√s$', 'sage2')
    lab(host, p.X(math.log10(60)), p.Y(max(d['integrand']) * 0.25), 300, '掉得比 $1/s$ 快', 'sage2')
    lab(host, p.r - 330, p.b + 48, 260, '$s$（對數刻度）', 'r ax')
    return card(host.html(), cap='今天的 VIX 15.63，30 天後到期，SV 參數')


def f_c8_1(s):
    rows = D('zl_convexity')['rows']; sv = [r[0] for r in rows]
    host = Host(WIDE, 470)
    p = Plot(host, 80, 30, WIDE - 20, 390, (0.1, 1.0), (8, 22))
    p.axes(xt=(0.1, 0.4, 0.7, 1.0), yt=(10, 14, 18, 22), xfmt=lambda v: f'{v:g}', grid=False)
    p.line(sv, [r[2] for r in rows], GREYM, 2)
    p.line(sv, [r[3] for r in rows], CB, 3, '10 7')
    p.line(sv, [r[1] for r in rows], CA, 4.5)
    p.vline(0.3856, INK, '4 5')
    p.done('期貨價格對 σ_V：精確值、二階近似、遠期變異數開根號')
    lab(host, p.X(0.3856) + 10, p.Y(11), 220, '論文的估計值', 'ink')
    lab(host, p.r - 330, p.b + 48, 260, 'σ_V（波動率的波動率）', 'r ax')
    items = [(swatch(CA, w=4.5), '精確值'), (swatch(CB, '10 7', 3), '二階近似'), (swatch(GREYM, w=2), '遠期變異數開根號（20.58）')]
    leg = '<div class="legend">' + ''.join(f'<div class="lgi">{a}<p class="lgt">{b}</p></div>' for a, b in items) + '</div>'
    return card(host.html() + leg, cap='SV 參數，現貨 15.63、一年後到期')


def f_c8_2(s):
    return card(fig_table(s), head='論文 Table II')


def f_c8_3(s):
    d = D('zl_table4')
    ser = [('SV', '#D2C8B8'), ('SVJ', '#B3A796'), ('SVVJ', '#8C7F70'), ('SVJJ', CA)]
    host = Host(WIDE, 480)
    p = Plot(host, 70, 30, WIDE - 10, 420, (0, 3), (0, 3.7))
    p.axes(yt=(0, 1, 2, 3), yfmt=lambda v: f'{v:g}', grid=False)
    gw = (p.r - p.l) / 3; bw = gw * 0.72 / 4
    for gi, g in enumerate(d['buckets']):
        x0 = p.l + gi * gw + gw * 0.14
        for si, (n, c) in enumerate(ser):
            v = d['RMSE'][n][gi]; x = x0 + si * bw
            p.body.append(f'<rect x="{x + 2:.1f}" y="{p.Y(v):.1f}" width="{bw - 4:.1f}" height="{p.b - p.Y(v):.1f}" fill="{c}"/>')
            lab(host, x - 18, p.Y(v) - 32 - (30 if si % 2 else 0), bw + 36, f'{v:g}', 'c ink')
        lab(host, x0 - 10, p.b + 8, gw * 0.72 + 20, g, 'c ax')
    p.done('四個模型在三個天期組的均方根誤差')
    leg = '<div class="legend">' + ''.join(f'<div class="lgi">{swatch(c, kind="box")}<p class="lgt">{n}</p></div>' for n, c in ser) + '</div>'
    return card(host.html() + leg, head='均方根誤差（VIX 點數）')


def f_c8_4(s):
    q = quotes(s['fig'])
    def col(title, items, c):
        cards = ''.join(f'<div class="cd3" style="border-color:{c}"><p class="cv1">{esc(t)}</p></div>' for t in items)
        return f'<div class="ckcol"><p class="sub3">{esc(title)}</p>{cards}</div>'
    return card(f'<div class="ckwrap">{col(q[0], q[1:4], CA)}{col(q[4], q[5:8], CB)}</div>')


def f_c8_5(s):
    from PIL import Image
    iw, ih = Image.open(f'{ROOT}/img/zhu_vix_compare.png').size
    w = 1060; h = round(w * ih / iw)
    if h > 670:
        h = 670; w = round(h * iw / ih)
    return (f'<div class="imgcard2"><img src="{ASSETS["zhu_vix_compare.png"]}" alt="論文 SV 參數定價 2018 年 11 月以後近月 VIX 期貨的結果（課堂報告第 18 頁的圖）" '
            f'style="width:{w}px;height:{h}px;object-fit:contain"></div>')


def f_c9_1(s):
    d = D('pa_oos_ladder')['weighted']
    names = [('一個因子', 'one_state'), ('兩個狀態', 'two_state_tied'), ('三個狀態', 'three_state'), ('兩個因子', 'two_factor')]
    host = Host(WIDE, 500)
    p = Plot(host, 80, 40, WIDE - 20, 430, (0, 4), (0, 2.6))
    p.axes(yt=(0, 1, 2), yfmt=lambda v: f'{v:g}', grid=False)
    for i, (n, k) in enumerate(names):
        v = d[k]; x = p.X(i + 0.5)
        p.body.append(f'<rect x="{x - 70:.1f}" y="{p.Y(v):.1f}" width="140" height="{p.b - p.Y(v):.1f}" fill="{CA if k == "two_factor" else GREYM}"/>')
        lab(host, x - 70, p.Y(v) - 38, 140, f'{v:.2f}', 'c ink')
        lab(host, x - 90, p.b + 8, 180, n, 'c')
    p.done('四種模型的樣本外均方根誤差：' + '、'.join(f'{n} {d[k]:.2f}' for n, k in names))
    lab(host, 0, 0, 500, '樣本外均方根誤差（VIX 點數）', 'ax')
    return card(host.html())


def f_c9_2(s):
    d = D('c5_ou_curves'); t = d['tau_years']
    host = Host(CARD_IN, 470)
    p = Plot(host, 70, 30, CARD_IN - 20, 410, (0, 1), (10, 42))
    p.axes(xt=(0, 0.5, 1), yt=(10, 20, 30, 40), xfmt=lambda v: f'{v:g}', grid=False)
    for k, ys in d['curves'].items():
        p.line(t, ys, INK, 2.5)
    hump = [20 + 8 * math.sin(math.pi * min(x / 0.45, 1) / 2) - (3 * (x - 0.45) / 0.55 if x > 0.45 else 0) for x in t]
    p.line(t, hump, GREYM, 3, '9 7')
    xm = 0.45; ym = 28
    p.body.append(f'<path d="M{p.X(xm) - 14:.0f},{p.Y(ym) - 14:.0f} l28,28 M{p.X(xm) + 14:.0f},{p.Y(ym) - 14:.0f} l-28,28" stroke="{CA}" stroke-width="4"/>')
    p.done('單因子曲線一路往上或一路往下；中間隆起的曲線做不出來')
    lab(host, p.X(0.5) + 20, p.Y(31) - 30, 200, '做不出來', 'terra2')
    lab(host, p.X(0.2), p.Y(41), p.r - p.X(0.2), '做得出來：一路往上或一路往下', 'ink')
    lab(host, p.r - 330, p.b + 48, 260, '到期時間（年）', 'r ax')
    return card(host.html(), cap='墨色：第 5 章的四條曲線；灰色虛線：示意的隆起曲線')


def f_c9_3(s):
    q = quotes(s['fig'])
    host = Host(CARD_IN, 470)
    p = Plot(host, 40, 30, CARD_IN - 20, 410, (0, 1), (10, 32))
    t = [i / 100 for i in range(101)]
    p.line([0, 1], [20, 20], GREYM, 2, '8 6'); p.line([0, 1], [26, 26], CB, 2, '8 6')
    p.line(t, [20 - 8 * math.exp(-4 * x) for x in t], GREYM, 3)
    p.line(t, [26 - 14 * math.exp(-4 * x) for x in t], CB, 3)
    p.body.append(arrow(p.X(0.9), p.Y(20) - 4, p.X(0.9), p.Y(26) + 4, CB))
    p.axes(xt=(), yt=(), grid=False)
    p.done('跳躍把長期水準往上搬')
    lab(host, p.X(0.35), p.Y(20) + 6, 300, q[0], 'ax')
    lab(host, p.X(0.25), p.Y(26) - 40, 400, q[1], 'ochre2')
    lab(host, p.X(0.9) - 230, p.Y(23) - 16, 216, q[2], 'r ochre2')
    return card(host.html(), cap='示意圖')


def f_c9_4(s):
    d = D('pa_example_curve')
    host = Host(930, 250)
    p = Plot(host, 70, 30, 870, 200, (0, 6), (24, 33))
    p.axes(yt=(25, 29, 33), yfmt=lambda v: f'{v:g}', grid=False)
    p.line(list(range(7)), d['values'], INK, 3)
    for i, v in enumerate(d['values']):
        p.dot(i, v, 8, CA if i == 5 else INK)
        lab(host, p.X(i) - 60, p.b + 8, 120, d['labels'][i], 'c ax')
    p.done('2020 年 6 月 3 日的期貨曲線，第 5 個月份隆起')
    lab(host, p.X(5) - 120, p.Y(31.2) - 40, 240, '2020 年 10 月合約', 'c terra2')
    return card(host.html() + fig_table(s, 't2 sm2'), head='2020 年 6 月 3 日的曲線')


def f_c9_5(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 460)
    body = (f'<circle cx="130" cy="170" r="110" fill="#FFFBF2" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="{W - 130}" cy="170" r="110" fill="#FFFBF2" stroke="{CA}" stroke-width="3"/>'
            f'<path d="M200,80 Q{W / 2},10 {W - 200},80" fill="none" stroke="{LINE}" stroke-width="2.5"/>' + arrow(W - 214, 70, W - 200, 80)
            + f'<path d="M{W - 200},260 Q{W / 2},330 200,260" fill="none" stroke="{LINE}" stroke-width="2.5"/>' + arrow(214, 270, 200, 260)
            + f'<path d="M70,430 Q130,420 190,370" fill="none" stroke="{INK}" stroke-width="3"/>'
            + f'<path d="M{W - 190},370 Q{W - 130},420 {W - 70},430" fill="none" stroke="{CA}" stroke-width="3"/>')
    host.svg(body, '兩個狀態：平靜和恐慌，各自以頻率 λ_1、λ_2 切換；平靜時曲線往上，恐慌時往下')
    lab(host, 30, 150, 200, q[0], 'c ink')
    lab(host, W - 230, 150, 200, q[1], 'c terra2')
    lab(host, W / 2 - 100, 4, 200, q[2], 'c ax')
    lab(host, W / 2 - 100, 316, 200, q[3], 'c ax')
    return card(host.html(), cap='示意圖')


def f_c9_6(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 480)
    pa = Plot(host, 20, 40, W - 20, 200, (0, 1), (-1.3, 1.0))
    pb = Plot(host, 20, 270, W - 20, 450, (0, 1), (0, 1.2))
    t = [i / 100 for i in range(101)]
    comps = [lambda x: -1.2 * math.exp(-5 * x), lambda x: 0.9 * math.exp(-1.2 * x), lambda x: 0.6 * math.exp(-0.05 * x)]
    for f, c in zip(comps, (INK, GREYM, GREYL)):
        pa.line(t, [f(x) for x in t], c, 2)
    tot = [0.1 + sum(f(x) for f in comps) for x in t]
    pb.line(t, tot, CA, 4)
    im = max(range(101), key=lambda i: tot[i])
    pb.dot(t[im], tot[im], 8, CA)
    host.svg(''.join(pa.body + pb.body), '三個指數曲線（上）和它們的和（下），和只有一個隆起')
    lab(host, 20, 0, 300, q[0], 'ink')
    lab(host, pb.X(t[im]) + 14, pb.Y(tot[im]) - 36, 300, q[1], 'terra2')
    return card(host.html(), cap='示意圖')


FIGS2.update({'c6-1': f_c6_1, 'c6-2': f_c6_2, 'c6-3': f_c6_3, 'c6-4': f_c6_4, 'c6-5': f_c6_5, 'c6-6': f_c6_6,
              'c7-1': f_c7_1, 'c7-2': f_c7_2, 'c7-3': f_c7_3, 'c7-4': f_c7_4, 'c7-5': f_c7_5, 'c7-6': f_c7_6, 'c7-7': f_c7_7,
              'c7-8': f_c7_8, 'c7-9': f_c7_9, 'c7-10': f_c7_10, 'c7-11': f_c7_11, 'c7-12': f_c7_12,
              'c8-1': f_c8_1, 'c8-2': f_c8_2, 'c8-3': f_c8_3, 'c8-4': f_c8_4, 'c8-5': f_c8_5,
              'c9-1': f_c9_1, 'c9-2': f_c9_2, 'c9-3': f_c9_3, 'c9-4': f_c9_4, 'c9-5': f_c9_5, 'c9-6': f_c9_6})
PICSLIDES = {'c8-5', 'c11-6', 'c11-7'}


# ======================= chapters 10-12 =======================
def f_c10_1(s):
    q = quotes(s['fig'])
    host = Host(CARD_IN, 470)
    p = Plot(host, 50, 30, CARD_IN - 20, 410, (0, 10), (10, 50))
    t = [i / 10 for i in range(101)]
    cen = [30 + 3 * math.sin(x / 1.6) for x in t]
    p.line([0, 10], [20, 20], CB, 2.5)
    p.line(t, cen, CC, 3)
    p.dot(3, 44, 9, CA)
    p.body.append(arrow(p.X(3), p.Y(44) + 8, p.X(3), p.Y(cen[30]) - 6, CA))
    p.body.append(arrow(p.X(7.5), p.Y(cen[75]) + 6, p.X(7.5), p.Y(20) - 6, CC))
    p.axes(xt=(), yt=(), grid=False)
    p.done('現貨往中樞追得快，中樞往長期均值回得慢')
    lab(host, p.X(3) + 18, p.Y(44) - 16, 120, q[2], 'terra2')
    lab(host, p.X(3) + 14, p.Y(38), 160, q[3], 'terra2')
    lab(host, p.X(7.5) + 12, p.Y(24.5), 160, q[4], 'sage2')
    lab(host, p.X(0.2), p.Y(20) + 6, 200, q[0], 'ochre2')
    lab(host, p.X(0.2), p.Y(cen[2]) - 40, 160, q[1], 'sage2')
    lab(host, p.r - 160, p.b + 8, 150, '時間', 'r ax')
    return card(host.html(), cap='示意圖')


def chase_fig(both):
    d = D('v2/c10_chase'); t = d['tau_years']
    host = Host(CARD_IN, 470)
    p = Plot(host, 70, 30, CARD_IN - 20, 410, (0, 1.5), (18, 47))
    p.axes(xt=(0, 0.5, 1, 1.5), yt=(20, 30, 40), xfmt=lambda v: f'{v:g}', grid=False)
    p.line([0, 1.5], [d['theta_bar']] * 2, CB, 2.5, '9 7')
    p.line(t, d['target_m_theta'], CC, 3.5)
    if both:
        p.line(t, d['chaser_m_S'], CA, 3.5)
        lab(host, p.X(0.04), p.Y(45) - 12, 200, '追的人', 'terra2')
        lab(host, p.X(0.5), p.Y(42), p.r - p.X(0.5), '先很快追上去，再跟著目標一起慢慢下來', 'ink')
        lab(host, p.X(1.2), p.Y(d['target_m_theta'][120]) - 40, 100, '目標', 'sage2')
    else:
        lab(host, p.X(0.04), p.Y(28) - 40, 260, '今天的中樞 28', 'sage2')
    p.done('中樞的期望從 28 往 23 回歸' + ('，現貨的期望從 45 先追上再一起下來' if both else ''))
    lab(host, p.r - 230, p.Y(d['theta_bar']) + 6, 220, '長期均值 23', 'r ochre2')
    lab(host, p.r - 330, p.b + 48, 260, '時間（年）', 'r ax')
    lab(host, 0, 0, 100, 'VIX', 'ax')
    return host


def f_c10_2(s):
    return card(chase_fig(False).html())


def f_c10_3(s):
    return card(chase_fig(True).html(), cap='例子：今天的現貨 45，中樞 28，長期均值 23')


def f_c10_4(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 460)
    host.kids.append(boxp(0, 20, 260, 100, q[0], INK))
    host.kids.append(boxp(W - 260, 180, 260, 100, q[2], CA))
    host.kids.append(boxp(0, 340, 260, 100, q[4], INK))
    body = (arrow(264, 70, W - 130, 176) + arrow(W - 130, 284, 264, 390))
    host.svg(body, '導數加上自己的倍數，乘上積分因子變成乘積的導數，積分得到頭尾相減')
    lab(host, 300, 80, 240, q[1], 'ink')
    lab(host, 300, 330, 200, q[3], 'ink')
    return card(host.html(), cap='示意圖')


def f_c10_5(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 460)
    segs = [(q[0], CB, 200), (q[1], CA, 100), (q[2], CC, 120)]
    body = ''; y = 440
    for t, c, h in segs:
        body += f'<rect x="80" y="{y - h}" width="160" height="{h}" fill="{c}"/>'
        lab(host, 260, y - h / 2 - 18, 300, t, {CB: 'ochre2', CA: 'terra2', CC: 'sage2'}[c])
        y -= h
    body += f'<path d="M60,{y} h-14 V440 h14" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    host.svg(body, '一個月份的期貨價格疊成三段：長期均值、現貨的偏離乘 B、中樞的偏離乘 C')
    lab(host, 0, y - 44, W, q[3], 'ink')
    return card(host.html(), cap='示意圖')


def f_c10_6(s):
    d = D('pa_loadings'); t = d['tau_years']
    host = Host(WIDE, 500)
    p = Plot(host, 80, 30, WIDE - 20, 430, (0, 1), (0, 1.05))
    p.axes(xt=(0, 0.25, 0.5, 0.75, 1), yt=(0, 0.5, 1), xfmt=lambda v: f'{v:g}', yfmt=lambda v: f'{v:g}', grid=False)
    p.line(t, d['B'], CA, 3.5); p.line(t, d['C'], CC, 3.5)
    pk = d['C_peak_tau_days'] / 365
    p.dot(pk, d['C_peak'], 9, CC)
    p.done('兩個載荷 B 和 C')
    lab(host, p.X(pk) - 100, p.Y(d['C_peak']) - 42, 200, '0.36 年，0.76', 'c sage2')
    lab(host, p.X(0.06), p.Y(0.45), 420, '$B$：快的時鐘，半衰期 25 個交易日', 'terra2')
    lab(host, p.X(0.55), p.Y(0.78), p.r - p.X(0.55), '$C$：慢的時鐘，半衰期 231 個交易日', 'sage2')
    lab(host, p.r - 330, p.b + 48, 260, '到期時間（年）', 'r ax')
    lab(host, 0, 0, 100, '載荷', 'ax')
    return card(host.html())


def f_c10_7(s):
    d = D('v2/c10_hump'); t = d['tau_years']
    W = WIDE; host = Host(W, 540)
    pa = Plot(host, 80, 30, W - 20, 280, (0, 1.5), (18, 30))
    pb = Plot(host, 80, 330, W - 20, 490, (0, 1.5), (-3.5, 6))
    pa.line([0, 1.5], [d['theta_bar']] * 2, CB, 2.5, '9 7')
    pa.line(t, d['curve'], INK, 4)
    pa.dot(d['peak_tau'], d['peak'], 9, INK)
    pa.axes(xt=(), yt=(20, 25, 30), yfmt=lambda v: f'{v:g}', grid=False)
    pb.line([0, 1.5], [0, 0], LINE, 1.5)
    pb.line(t, d['part_spot'], CA, 3); pb.line(t, d['part_center'], CC, 3)
    pb.axes(xt=(0, 0.5, 1, 1.5), yt=(-3, 0, 3, 6), xfmt=lambda v: f'{v:g}', yfmt=lambda v: f'{v:g}', grid=False)
    host.svg(''.join(pa.body + pb.body), '上：整條期貨曲線在 0.41 年升到 28.1；下：現貨的成分（負，很快回 0）和中樞的成分（正，先升後降）')
    lab(host, pa.X(d['peak_tau']) - 50, pa.Y(d['peak']) - 42, 100, '28.1', 'c ink')
    lab(host, pa.r - 120, pa.Y(d['theta_bar']) + 6, 110, '23', 'r ochre2')
    lab(host, pb.X(0.08), pb.Y(-2.5), 400, '現貨的偏離 × $B$', 'terra2')
    lab(host, pb.X(0.7), pb.Y(5.2), 400, '中樞的偏離 × $C$', 'sage2')
    lab(host, W - 330, pb.b + 48, 310, '到期時間（年）', 'r ax')
    return card(host.html(), cap='現貨 20、中樞 30。上下兩張共用橫軸')


def f_c10_8(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 470)
    pos = [(W / 2 - 150, 10), (W - 300, 300), (0, 300)]
    body = ''
    for (x, y), t in zip(pos, q[:3]):
        host.kids.append(boxp(x, y, 300, 110, t, CC))
    body += arrow(W / 2 + 120, 124, W - 150, 296, CC) + arrow(W - 304, 355, 304, 355, CC) + arrow(150, 296, W / 2 - 120, 124, CC)
    host.svg(body, '循環：預測今天的中樞 → 和 6 個期貨價格比較 → 修正中樞的估計')
    lab(host, W / 2 - 100, 210, 200, q[3], 'c sage2')
    return card(host.html(), cap='示意圖')


def f_c10_9(s):
    items = re.findall(r'「([^｜」]+)｜([^｜」]+)｜([^」]+)」（`?\\?(c[abc])?`?[^）]*）', s['fig'])
    cols = {'ca': CA, 'cb': CB, 'cc': CC, '': GREYM}
    cards = ''.join(f'<div class="pcard" style="border-color:{cols[c]}"><p class="pck">{utext(a)}</p><p class="pcv">{utext(b)}</p><p class="pcs">{utext(e)}</p></div>'
                    for a, b, e, c in items)
    assert len(items) == 5, items
    return card(f'<div class="pgrid">{cards}</div>', head='估出來的五個參數')


def f_c10_10(s):
    d = D('pa_oos_ladder')
    ser = [('一個狀態', '#D2C8B8', d['one_state']), ('兩個狀態', '#B3A796', d['two_state_tied']),
           ('三個狀態', '#8C7F70', d['three_state']), ('兩因子', CA, d['two_factor'])]
    host = Host(WIDE, 480)
    p = Plot(host, 70, 30, WIDE - 10, 420, (0, 5), (0, 3.1))
    p.axes(yt=(0, 1, 2, 3), yfmt=lambda v: f'{v:g}', grid=False)
    gw = (p.r - p.l) / 5; bw = gw * 0.72 / 4
    for gi, g in enumerate(d['years']):
        x0 = p.l + gi * gw + gw * 0.14
        for si, (n, c, vals) in enumerate(ser):
            v = vals[gi]; x = x0 + si * bw
            p.body.append(f'<rect x="{x + 2:.1f}" y="{p.Y(v):.1f}" width="{bw - 4:.1f}" height="{p.b - p.Y(v):.1f}" fill="{c}"/>')
        lab(host, x0 - 10, p.b + 8, gw * 0.72 + 20, str(g), 'c ax')
    p.done('5 個測試年度、四種模型的樣本外誤差')
    leg = '<div class="legend">' + ''.join(f'<div class="lgi">{swatch(c, kind="box")}<p class="lgt">{n}</p></div>' for n, c, _ in ser) + '</div>'
    return card(host.html() + leg, head='樣本外均方根誤差（VIX 點數），依測試年度')


def f_c10_11(s):
    q = quotes(s['fig'])
    def col(title, items, c):
        cards = ''.join(f'<div class="cd3" style="border-color:{c}"><p class="cv2">{utext(t)}</p></div>' for t in items)
        return f'<div class="ckcol"><p class="sub3">{esc(title)}</p>{cards}</div>'
    return card(f'<div class="ckwrap">{col(q[0], q[1:4], GREYM)}{col(q[4], q[5:8], CA)}</div><p class="banner2">{utext(q[8])}</p>')


def f_c11_1(s):
    d = D('nov_window_dec2017'); days = d['days']
    fill = {'交易日': 'cal2-t', '週末': 'cal2-w', '休市': 'cal2-h'}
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
    cnt = {k: sum(1 for x in days if x['kind'] == k) for k in fill}
    line = re.search(r'「(\d+ 個交易日、\d+ 個週末日、\d+ 個休市日)」', s['fig']).group(1)
    assert line == f'{cnt["交易日"]} 個交易日、{cnt["週末"]} 個週末日、{cnt["休市"]} 個休市日'
    leg = legend_html([('cal2-t', '交易日'), ('cal2-w', '週末'), ('cal2-h', '休市日')])
    return card(f'{rows}{leg}<p class="cap ink2">{line}</p>', head=f'{d["contract"]}的結算窗口')


def legend_html(items):
    return '<div class="legend">' + ''.join(f'<div class="lgi"><div class="cbox sm {c}"></div><p class="lgt">{t}</p></div>' for c, t in items) + '</div>'


def f_c11_2(s):
    W = CARD_IN; host = Host(W, 440)
    vals = [('交易日', 1.0, GREYL), ('平日休市', 0.62, CA), ('週末日', 0.38, '#8C7F70')]
    body = f'<line x1="20" y1="380" x2="{W - 20}" y2="380" stroke="{LINE}" stroke-width="2"/>'
    for i, (n, v, c) in enumerate(vals):
        cx = W * (i + 0.5) / 3; h = v * 300
        body += f'<rect x="{cx - 60:.0f}" y="{380 - h:.0f}" width="120" height="{h:.0f}" fill="{c}"/>'
        lab(host, cx - 60, 380 - h - 36, 120, f'{v:g}', 'c ink')
        lab(host, cx - 90, 388, 180, n, 'c')
    host.svg(body, '權重：交易日 1、平日休市 0.62、週末日 0.38')
    return card(host.html(), cap='0.62 和 0.38 是後面估出來的值')


def f_c11_3(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 420)
    cw = 13; body = ''
    for r, hol in ((0, set()), (1, {5, 12, 26})):
        y = 60 + r * 170
        for i in range(30):
            c = CA if i in hol else GREYL
            body += f'<rect x="{10 + i * (cw + 2)}" y="{y}" width="{cw}" height="40" rx="2" fill="{c}"/>'
        L = 150 if r == 0 else 120
        body += f'<rect x="{10 + 30 * (cw + 2) + 30}" y="{y + 8}" width="{L}" height="24" rx="3" fill="{CB}"/>'
        lab(host, 10, y + 48, 300, q[r], 'terra2' if r else 'ink')
    host.svg(body, '兩排 30 格的窗口：上面沒有休市日，業務時間長；下面有 3 個休市日，業務時間短；右邊的橫條是 VIX 的平方')
    lab(host, 10 + 30 * (cw + 2) + 20, 20, W - (30 + 30 * (cw + 2)), 'VIX 的平方', 'ochre2')
    return card(host.html(), cap='示意圖')


def f_c11_4(s):
    q = quotes(s['fig'])
    host = Host(CARD_IN, 440)
    p = Plot(host, 40, 40, CARD_IN - 30, 390, (0, 7), (10, 30))
    xs = list(range(1, 8)); ys = [18 + 6 * (1 - math.exp(-x / 2.5)) for x in xs]
    p.line(xs, ys, GREYM, 3)
    for x, y in zip(xs, ys):
        p.dot(x, y, 6, GREYM)
    k = 4; yd = ys[k - 1] - 1.6
    p.dot(k, yd, 9, CA)
    p.body.append(arrow(p.X(k), p.Y(ys[k - 1]) + 8, p.X(k), p.Y(yd) - 10, CA))
    p.axes(xt=(), yt=(), grid=False)
    p.done('平滑的期貨曲線，其中一個月份的點因為窗口有休市日而往下移')
    lab(host, p.X(k) + 16, p.Y(yd) + 4, CARD_IN - p.X(k) - 30, q[0], 'terra2')
    return card(host.html(), cap='示意圖')


def f_c11_5(s):
    W = CARD_IN; host = Host(W, 440)
    Y = lambda v: 380 - (v - 98) / 2.2 * 330
    body = f'<line x1="70" y1="{Y(98)}" x2="{W - 20}" y2="{Y(98)}" stroke="{LINE}" stroke-width="2"/>'
    for i, (n, v, c) in enumerate((('沒有休市日', 100, GREYM), ('多一個休市日', 99.24, CA))):
        cx = 200 + i * 240
        body += f'<rect x="{cx - 60}" y="{Y(v):.0f}" width="120" height="{Y(98) - Y(v):.0f}" fill="{c}"/>'
        lab(host, cx - 100, Y(98) + 8, 200, n, 'c')
        lab(host, cx - 60, Y(v) - 36, 120, f'{v:g}%', 'c ink')
    body += f'<path d="M{W - 80},{Y(100):.0f} h14 V{Y(99.24):.0f} h-14" fill="none" stroke="{CA}" stroke-width="2.5"/>'
    host.svg(body, '沒有休市日 100%，多一個休市日 99.24%，差 −0.76%；縱軸從 98% 開始')
    lab(host, W - 200, (Y(100) + Y(99.24)) / 2 - 16, 100, '−0.76%', 'r terra2')
    lab(host, 0, Y(98) - 16, 64, '98%', 'r ax')
    return card(host.html(), cap='縱軸從 98% 開始')


def picslide(name, alt):
    from PIL import Image
    iw, ih = Image.open(f'{ROOT}/img/{name}').size
    w = 1060; h = round(w * ih / iw)
    if h > 670:
        h = 670; w = round(h * iw / ih)
    return (f'<div class="imgcard2"><img src="{ASSETS[name]}" alt="{H.escape(alt)}" '
            f'style="width:{w}px;height:{h}px;object-fit:contain"></div>')


def f_c11_6(s):
    cap = quotes(s['fig'])
    return picslide('nov_fig2_holiday_by_rank.png', '11 月報告圖 2') + (f'<p class="cdc2">{utext(cap[0])}</p>' if cap else '')


def f_c11_7(s):
    return picslide('nov_fig1_example_curves.png', '11 月報告圖 1：兩個例子的期貨曲線')


def f_c11_8(s):
    host = Host(CARD_IN, 470)
    p = Plot(host, 70, 30, CARD_IN - 20, 410, (0, 600), (0, 1.05))
    p.axes(xt=(0, 200, 400, 600), yt=(0, 0.5, 1), yfmt=lambda v: f'{v:g}', grid=False)
    t = list(range(0, 601, 5))
    for hl, c, yl in ((24, '#7A5612', 0.12), (83, CB, 0.35), (503, '#D9B36A', 0.82)):
        p.line(t, [0.5 ** (x / hl) for x in t], c, 3)

    p.done('三條指數衰減，半衰期 24、83、503 天')
    lab(host, p.r - 270, p.b + 48, 200, '日曆天數', 'r ax')
    leg = '<div class="legend">' + ''.join(f'<div class="lgi">{swatch(c, w=3)}<p class="lgt">半衰期 {h} 天</p></div>' for h, c in ((24, '#7A5612'), (83, CB), (503, '#D9B36A'))) + '</div>'
    return card(host.html() + leg, cap='三個半衰期是後面估出來的值')


def f_c11_9(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 460)
    l, r, cy = 40, W - 160, 220
    body = (f'<polygon points="{l},{cy} {r},{cy - 130} {r},{cy + 130}" fill="{CB}" fill-opacity="0.18"/>'
            f'<path d="M{l},{cy} Q{(l + r) / 2},{cy - 10} {r},{cy + 20}" fill="none" stroke="{CB}" stroke-width="3"/>'
            f'<circle cx="{l}" cy="{cy}" r="8" fill="{INK}"/>')
    pts = ' '.join(f'{r + 10 + 90 * math.exp(-((y - cy - 20) / 50) ** 2):.0f},{y}' for y in range(cy - 140, cy + 151, 6))
    body += f'<polyline points="{pts}" fill="none" stroke="{CC}" stroke-width="3"/>'
    host.svg(body, '扇形：對數 VIX 的分布隨時間張開，到期時是常態分布')
    lab(host, l - 20, cy + 14, 120, q[0], 'ink')
    lab(host, r - 100, cy + 160, 260, q[1], 'r sage2')
    lab(host, l + 60, 30, r - l, q[2], 'ochre2')
    return card(host.html(), cap='示意圖')


def f_c11_10(s):
    q = quotes(s['fig'])
    W = CARD_IN; host = Host(W, 420)
    segs = [(q[0], CA, 0.18), (q[1], GREYM, 0.34), (q[2], CB, 0.3), (q[3], CC, 0.18)]
    subs = q[5:9]
    body = ''; x = 0
    for (t, c, f), sub in zip(segs, subs):
        w = (W - 10) * f
        body += f'<rect x="{x:.0f}" y="130" width="{w - 4:.0f}" height="80" fill="{c}"/>'
        lab(host, x, 216, w - 4, t, 'c ink')
        lab(host, x, 256, w - 4, sub, 'c ax')
        x += w
    body += f'<path d="M4,118 V102 H{W - 14} V118 M{W / 2},102 V86" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    host.svg(body, '一張合約的對數價格分成四段：日曆、長期水準、三個因子、凸性項')
    lab(host, 0, 40, W, q[4], 'c ink')
    return card(host.html(), cap='示意圖')


def f_c11_11(s):
    d = D('nov_params'); hl = d['half_lives_Q_days']
    names = [('快', 'fast', '#7A5612'), ('中', 'mid', CB), ('慢', 'slow', '#D9B36A')]
    bars = ''.join(f'<div class="hb"><p class="hbn">{n}</p><div class="hbb" style="width:{hl[k] / 503 * 560:.0f}px;background:{c}"></div>'
                   f'<p class="hbv">{hl[k]} 天</p></div>' for n, k, c in names)
    sq = lambda v, lab_, col: (f'<div class="wq"><div class="wqb" style="width:{round(170 * math.sqrt(v))}px;height:{round(170 * math.sqrt(v))}px;background:{col}"></div>'
                               f'<p class="wqv">{lab_}</p></div>')
    sqs = sq(1.0, '交易日 1', GREYL) + sq(d['w_hol'], f'平日休市 {d["w_hol"]:.2f}', CA) + sq(d['w_wk'], f'週末日 {d["w_wk"]:.2f}', CA)
    return card(f'<div class="panes"><div class="pane"><p class="sub2">三個半衰期（日曆天）</p>{bars}</div>'
                f'<div class="pane"><p class="sub2">日曆權重（面積照比例）</p><div class="wqrow">{sqs}</div></div></div>')


def f_c11_12(s):
    d = D('nov_oos')
    ser = [('Paper A 的模型', GREYM, d['old']), ('三因子', CB, d['log3']), ('三因子加日曆', CA, d['log3c'])]
    host = Host(WIDE, 400)
    p = Plot(host, 100, 20, WIDE - 10, 330, (0, 10), (0, 1.6))
    p.axes(yt=(0, 0.5, 1, 1.5), yfmt=lambda v: f'{v:g}', grid=False)
    gw = (p.r - p.l) / 10; bw = gw * 0.75 / 3
    for gi, y in enumerate(d['years']):
        x0 = p.l + gi * gw + gw * 0.125
        for si, (n, c, vals) in enumerate(ser):
            v = vals[gi]; x = x0 + si * bw
            p.body.append(f'<rect x="{x + 1:.1f}" y="{p.Y(v):.1f}" width="{bw - 2:.1f}" height="{p.b - p.Y(v):.1f}" fill="{c}"/>')
        lab(host, x0 - 14, p.b + 8, gw * 0.75 + 28, str(y)[2:].join(["'", ""]), 'c ax')
    p.done('10 個測試年度、三個模型的樣本外誤差')
    P = d['pooled_spot_update']
    nums = [('Paper A', P['old']), ('三因子', P['log3']), ('加日曆', P['log3c']), ('大選隨價格更新', P['log3ce'])]
    big = ''.join(f'<div class="bn"><p class="bnv">{v:.3f}</p><p class="bnl">{n}</p></div>' for n, v in nums)
    leg = '<div class="legend">' + ''.join(f'<div class="lgi">{swatch(c, kind="box")}<p class="lgt">{n}</p></div>' for n, c, _ in ser) + '</div>'
    return card(f'<div class="bnrow">{big}</div>{host.html()}{leg}', cap='縱軸：誤差（VIX 點數）；橫軸：測試年度（2017 到 2026）')


def f_c11_13(s):
    d = D('nov_params')['shape_two_turns_pct']
    vals = [('原始價格', d['raw'], GREYM), ('除掉日曆之後', d['calendar_fixed'], CA), ('再除掉大選狀態之後', d['calendar_plus_election_state'], CA)]
    bars = ''.join(f'<div class="hb3"><p class="hbn3">{n}</p><div class="hbb3" style="width:{v / 10 * 520:.0f}px;background:{c}"></div><p class="hbv3">{v}%</p></div>' for n, v, c in vals)
    P = D('nov_oos')['pooled_spot_update']
    big = (f'<div class="bnrow3"><div class="bn"><p class="bnv3">{P["rw_times_spot_move"]:.3f}</p><p class="bnl3">簡單基準的誤差</p></div>'
           f'<div class="bn"><p class="bnv3 mute">{P["log3c"]:.3f}</p><p class="bnl3">三因子加日曆的誤差</p></div></div>')
    return card(f'<div class="panes3"><div class="pane"><p class="sub3">曲線轉折兩次以上的日子</p>{bars}</div>{big}</div>')


def custom_c12_1(ch, s):
    tbl = fig_table(s, 'ftb2')
    for i, c in enumerate((CA, CB, CC)):
        tbl = tbl.replace('<th>', f'<th style="color:{c}">', 1) if False else tbl
    # colour the three model headers (2nd-4th header cells)
    hdr = re.search(r'<tr>(.*?)</tr>', tbl).group(1)
    cells = re.findall(r'<th>(.*?)</th>', hdr)
    new = '<th></th>' + ''.join(f'<th style="color:{c}">{t}</th>' for t, c in zip(cells[1:], (CA, CB, CC)))
    tbl = tbl.replace(hdr, new, 1)
    ps = ''.join(f'<p class="bd2">{utext(t)}</p>' for t in s['text'])
    return [(s['id'], f'<section id="{s["id"]}" class="content f2">{title_block(s["title"])}{ps}{tbl}'
                      f'{src_line(s)}{foot(ch["name"])}{notes(s["terms"])}</section>')]


def f_c12_2(s):
    pts = re.findall(r'(\d+(?:\.\d+)?)（`\\(c[abc])` 的顏色，標「([^」]+)」）', s['fig'])
    W = WIDE; host = Host(W, 400)
    lo, hi = 0, math.log10(300)
    X = lambda v: 30 + (math.log10(v) - lo) / (hi - lo) * (W - 60)
    body = f'<line x1="30" y1="200" x2="{W - 30}" y2="200" stroke="{LINE}" stroke-width="4"/>'
    for t in (1, 3, 10, 30, 100, 300):
        body += f'<line x1="{X(t):.1f}" y1="190" x2="{X(t):.1f}" y2="210" stroke="{LINE}" stroke-width="2.5"/>'
        lab(host, X(t) - 30, 216, 60, str(t), 'c ax')
    cols = {'ca': CA, 'cb': CB, 'cc': CC}; cls = {'ca': 'terra2', 'cb': 'ochre2', 'cc': 'sage2'}
    for v, c, t in pts:
        body += f'<circle cx="{X(float(v)):.1f}" cy="200" r="20" fill="{cols[c]}"/>'
        lab(host, X(float(v)) - 100, 100, 200, v, 'c big3 ' + cls[c])
        lab(host, min(max(X(float(v)) - 150, 0), W - 300), 270, 300, t, 'c big4 ' + cls[c])
    host.svg(body, '對數刻度的時間軸：' + '、'.join(f'{v}（{t}）' for v, c, t in pts))
    assert len(pts) == 3, pts
    return card(f'<div class="vc">{host.html()}</div>', cap='橫軸：交易日（對數刻度，1 到 300）；示意圖')


def closing(cl):
    items = cl['items']
    bw, bh, gx, gy = 340, 120, 68, 130
    host = Host(1664, 2 * bh + gy + 50)
    body = ''
    for i, (t, c) in enumerate(items):
        r, k = divmod(i, 4); x = k * (bw + gx); y = r * (bh + gy)
        host.kids.append(f'<div class="bx3" style="left:{x}px;top:{y}px;width:{bw}px;height:{bh}px;border-color:{"#E8A08C" if i in (4, 7) else "#9C9184"}"><p class="bxt3">{utext(t)}</p></div>')
        lab(host, x, y + bh + 8, bw, c, 'c cl2')
        if k < 3:
            body += arrow(x + bw + 6, y + bh / 2, x + bw + gx - 6, y + bh / 2, '#B8AC99')
    x4 = 3 * (bw + gx) + bw / 2; ym = bh + gy / 2 + 14
    body += (f'<polyline points="{x4},{bh + 44} {x4},{ym} {bw / 2},{ym} {bw / 2},{bh + gy - 16}" fill="none" stroke="#B8AC99" stroke-width="3"/>'
             + arrow(bw / 2, bh + gy - 20, bw / 2, bh + gy - 4, '#B8AC99'))
    host.svg(body, '鏈：' + ' → '.join(t for t, c in items))
    return (f'<section id="closing" class="opener2 closing2"><h2 class="ttl2">{esc(cl["title"])}</h2>'
            f'<div class="chainwrap2">{host.html()}</div></section>')


FIGS2.update({'c10-1': f_c10_1, 'c10-2': f_c10_2, 'c10-3': f_c10_3, 'c10-4': f_c10_4, 'c10-5': f_c10_5, 'c10-6': f_c10_6,
              'c10-7': f_c10_7, 'c10-8': f_c10_8, 'c10-9': f_c10_9, 'c10-10': f_c10_10, 'c10-11': f_c10_11,
              'c11-1': f_c11_1, 'c11-2': f_c11_2, 'c11-3': f_c11_3, 'c11-4': f_c11_4, 'c11-5': f_c11_5, 'c11-6': f_c11_6,
              'c11-7': f_c11_7, 'c11-8': f_c11_8, 'c11-9': f_c11_9, 'c11-10': f_c11_10, 'c11-11': f_c11_11,
              'c11-12': f_c11_12, 'c11-13': f_c11_13, 'c12-2': f_c12_2})
CUSTOM2 = {'c12-1': custom_c12_1}
