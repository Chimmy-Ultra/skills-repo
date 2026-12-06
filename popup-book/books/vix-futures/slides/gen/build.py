"""Build project/ (deck.json, deck.css, slides/*.html) from content/part*.md and data/.
Usage: python3 gen/build.py
Adding chapters: drop content/part2.md in place (same format); add a figure function for each new
「圖」 to FIGS in charts.py. Derivation, narrative and chart slides are laid out from the content alone.
"""
import json, os, sys, glob, re, math, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from content import parse
from rich import sym, esc, para
import texsvg
import charts
import v2

ROOT = os.path.dirname(HERE)
PROJ = f'{ROOT}/project'
CW = 1664            # content width
BUDGET = 792         # 1080 - 128 - 160
FX_PX, FX_MIN = 38, 30
SPLIT = {}           # manual overrides: slide id -> list of step counts per part, e.g. {'c3-2': [2, 1]}
BROKEN, SPLITS = [], []
NOSPLIT = '--nosplit' in sys.argv
MAXCH = 12
AUTO = json.load(open(f'{HERE}/splits.json')) if os.path.exists(f'{HERE}/splits.json') else {}


def tw(t, px):
    """rough rendered width of text in px"""
    t = re.sub(r'<[^>]+>', '', t)
    return sum(px if ord(c) > 0x2E80 else px * 0.56 for c in t)


def nlines(t, px, w):
    return max(1, math.ceil(tw(t, px) / w * 1.04))


# ---------- formulas ----------
def split_points(tex):
    pts, depth, i, lr = [], 0, 0, 0
    while i < len(tex):
        c = tex[i]
        if tex.startswith('\\left', i): lr += 1; i += 5; continue
        if tex.startswith('\\right', i): lr -= 1; i += 6; continue
        if tex.startswith('\\qquad', i) and depth == 0 and lr == 0:
            pts.append((i, i + 6)); i += 6; continue
        if c == '\\':
            i += 2; continue
        if c == '{': depth += 1
        elif c == '}': depth -= 1
        elif c in '=+' and depth == 0 and lr == 0 and i > 0:
            pts.append((i, i))
        i += 1
    return pts


def formula(tex, maxw, fxmin=FX_MIN):
    """-> html for one display formula fitted into maxw (shrink to fxmin, then break over two lines)."""
    w, h = texsvg.size(tex, FX_PX)
    if w <= maxw:
        return texsvg.svg(tex, FX_PX)[0], h
    px = FX_PX * maxw / w
    if px >= fxmin:
        px = math.floor(px * 10) / 10
        s, w2, h2 = texsvg.svg(tex, px)
        return s, h2
    best = None
    for a, b in split_points(tex):
        l1, l2 = tex[:a].rstrip().rstrip(','), '\\qquad {} ' + tex[b:].lstrip()
        if tex[a:b] == '\\qquad':
            l2 = '\\qquad ' + tex[b:].lstrip()
        w1, _ = texsvg.size(l1, FX_PX); w2, _ = texsvg.size(l2, FX_PX)
        m = max(w1, w2)
        if best is None or m < best[0]:
            best = (m, l1, l2)
    if best is None:
        raise ValueError('cannot fit ' + tex)
    m, l1, l2 = best
    px = min(FX_PX, math.floor(FX_PX * maxw / m * 10) / 10)
    BROKEN.append(tex)
    s1, _, h1 = texsvg.svg(l1, px, label=tex)
    s2, _, h2 = texsvg.svg(l2, px, label=tex + ' (continued)')
    return f'<div class="fx2">{s1}{s2}</div>', h1 + h2 + 6


def tex_table(rows, cls='tb'):
    head = ''.join(f'<th>{sym(c)}</th>' for c in rows[0])
    body = ''.join('<tr>' + ''.join(f'<td>{sym(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
    return f'<table class="{cls}"><tr>{head}</tr>{body}</table>'


# ---------- slide pieces ----------
def notes(terms):
    if not terms:
        return ''
    return '<aside>' + '<br>'.join(['專有名詞'] + [esc(f'{en}｜{zh}') for en, zh in terms]) + '</aside>'


def foot(chname):
    return f'<div class="foot"><p class="fl">{esc(chname)}</p><p class="pg"></p></div>'


def src_line(s):
    if not s['src']:
        return ''
    lit = any(k in s['src'] for k in ('〈', '《', '論文', 'Bulletin', '工作論文', '第 4 章', '說明係數'))
    data = any(k in s['src'] for k in ('資料', '結算價'))
    pre = '資料來源：' if data and not lit else '來源：'
    return f'<p class="src">{pre}{sym(s["src"])}</p>'


def title_block(t):
    return f'<div class="th"><h2 class="ttl">{sym(t)}</h2><hr class="rule"></div>'


def cover_slide(c):
    return (f'<section id="cover" class="cover"><div class="cv">'
            f'<h1 class="cvt">{esc(c["標題"])}</h1><hr class="rule wide">'
            f'<p class="cvs">{esc(c["副標題"])}</p><p class="cvm">{esc(c["小字"])}</p></div></section>')


def outline_slide(o):
    rows = o['rows']
    head = ''.join(f'<th>{esc(x)}</th>' for x in rows[0])
    body = ''.join('<tr>' + ''.join(f'<td>{esc(x)}</td>' for x in r) + '</tr>' for r in rows[1:])
    return (f'<section id="outline" class="outline">{title_block(o["title"])}'
            f'<table class="otb"><tr>{head}</tr>{body}</table></section>')


def opener_slide(ch):
    return (f'<section id="ch{ch["n"]}" class="opener"><div class="opt">'
            f'<p class="eyebrow">第 {ch["n"]} 章</p><h1 class="opn">{esc(ch["name"])}</h1>'
            f'<hr class="rule"><p class="opq">{esc(ch["q"])}</p></div></section>')


def step_html(st, fxw, fxmin=FX_MIN):
    forms, fh = [], 0
    for t in st['tex']:
        h, hh = formula(t, fxw, fxmin)
        forms.append(f'<div class="fxw">{h}</div>'); fh += hh + 8
    tb = tex_table(st['table']) if st['table'] else ''
    expl = f'<p class="sx">{sym(st["expl"])}</p>' if st['expl'] else ''
    html = (f'<div class="step"><div class="sh"><p class="sn">{st["n"]}</p><p class="st">{sym(st["title"])}</p></div>'
            f'<div class="sb">{"".join(forms)}{tb}{expl}</div></div>')
    th = nlines(st['title'], 30, 250) * 42
    bh = fh + (len(st['table']) * 52 + 10 if st['table'] else 0) + (nlines(st['expl'], 30, fxw) * 48 if st['expl'] else 0) + 10
    return html, max(th, bh) + 36


def deriv_parts(ch, s):
    fig = charts.FIGS.get(s['id'])
    figw = 560 if fig else 0
    colw = CW - (figw + 56 if fig else 0)
    fxw = colw - 330 - 36
    steps = [step_html(st, fxw, FX_MIN if ch['n'] <= 5 else 34) for st in s['steps']]
    head = 95 + 28 + nlines('目標　' + s['goal'], 30, colw) * 48 + 28
    tail = 0
    if s['text']: tail += sum(nlines(t, 30, CW) * 51 for t in s['text']) + 28
    if s['check']: tail += nlines('數值檢查：' + s['check'], 26, CW) * 42 + 28
    if s['src']: tail += nlines(s['src'], 24, CW) * 36 + 28
    # group steps into parts (gen/splits.json is written by gen/autosplit.py from measured heights)
    counts = SPLIT.get(s['id']) or ([len(steps)] if NOSPLIT else AUTO.get(s['id'], [len(steps)]))
    parts, k = [], 0
    for pi, c in enumerate(counts):
        last = pi == len(counts) - 1
        sid = s['id'] if pi == 0 else f'{s["id"]}-{pi + 1}'
        title = s['title'] if pi == 0 else s['title'] + '（續）'
        body = ''.join(h for h, _ in steps[k:k + c]); k += c
        extra, inner = '', ''
        if last:
            inner += ''.join(para(t, 'tx2') for t in s['text'])
            if s['check']:
                inner += para(s['check'], 'chk', px=26, prefix='數值檢查：')
        if fig:   # extras sit in the steps column, beside the figure
            stepsdiv = f'<div class="steps">{body}{f"<div class=xtra>{inner}</div>" if inner else ""}</div>'
            main = f'<div class="mainrow">{stepsdiv}<div class="fig" style="width:{figw}px">{fig(s)}</div></div>'
        else:
            stepsdiv = f'<div class="steps">{body}</div>'
            main = stepsdiv
            extra += inner
        if last:
            extra += src_line(s)
        goal = f'<p class="goal"><span class="gl">目標</span>　{sym(s["goal"])}</p>'
        parts.append((sid, f'<section id="{sid}" class="content deriv">{title_block(title)}{goal}{main}{extra}'
                           f'{foot(ch["name"])}{notes(s["terms"])}</section>'))
    if len(counts) > 1:
        SPLITS.append(f'{s["id"]} → {len(counts)} 頁（步驟 {counts}）')
    return parts


def narrative(ch, s, kind):
    if s['id'] in charts.CUSTOM:
        return charts.CUSTOM[s['id']](ch, s, Ctx)
    fig = charts.FIGS[s['id']]
    img = s['id'] in charts.IMGSLIDES
    cls = 'narr' if kind == '敘述' else 'chart'
    if img:
        cls = 'imgs'
    tl = sum(len(t) for t in s['text'])
    parts = charts.PARTS.get(s['id']) or [len(s['text'])]
    dense = ' dense' if tl > 240 and s['id'] not in charts.PARTS else ''
    sty_t, sty_v = '', ''
    if s['id'] in charts.TXTW:
        sty_t = f' style="width:{charts.TXTW[s["id"]]}px"'
    if s['id'] in charts.VISW:
        sty_v = f' style="width:{charts.VISW[s["id"]]}px"'
    out, k = [], 0
    for pi, c in enumerate(parts):
        last = pi == len(parts) - 1
        sid = s['id'] if pi == 0 else f'{s["id"]}-{pi + 1}'
        title = s['title'] if pi == 0 else s['title'] + '（續）'
        ps = ''.join(para(t, 'bd') for t in s['text'][k:k + c]); k += c
        if last and s['check']:
            ps += para(s['check'], 'chk', px=26, prefix='數值檢查：')
        src_in, src_out = (src_line(s), '') if img else ('', src_line(s))
        out.append((sid, f'<section id="{sid}" class="content {cls}{dense}">{title_block(title)}'
                         f'<div class="row"><div class="txt"{sty_t}>{ps}{src_in}</div><div class="vis"{sty_v}>{fig(s)}</div></div>'
                         f'{src_out}{foot(ch["name"])}{notes(s["terms"])}</section>'))
    if len(parts) > 1:
        SPLITS.append(f'{s["id"]} → {len(parts)} 頁（文 {parts}，圖重複）')
    return out


class Ctx:
    """helpers handed to custom slide builders in charts.py"""
    title_block = staticmethod(title_block)
    foot = staticmethod(foot)
    notes = staticmethod(notes)
    src_line = staticmethod(src_line)
    para = staticmethod(para)


def main(only=None):
    cover, outline, chapters, closing = parse()
    os.makedirs(f'{PROJ}/slides', exist_ok=True)
    slides = [('cover', cover_slide(cover)), ('outline', outline_slide(outline))]
    sections = {'s0': {'description': '封面與大綱', 'start': 'cover'}}
    for ch in chapters:
        if ch['n'] > MAXCH:
            continue
        if ch.get('v2'):
            sid = f'ch{ch["n"]}'
            sections[f's{ch["n"]}'] = {'description': f'第 {ch["n"]} 章　{ch["name"]}', 'start': sid}
            slides.append((sid, v2.opener(ch)))
            for s in ch['slides']:
                if s['kind'] == '推導':
                    slides += v2.deriv(ch, s, None if NOSPLIT else AUTO.get(s['id']))
                else:
                    slides += v2.figslide(ch, s)
            continue
        miss = [s['id'] for s in ch['slides'] if (s['kind'] != '推導' or s['fig']) and s['id'] not in charts.FIGS]
        if miss:
            print('skip chapter', ch['n'], 'no figure yet for', miss); continue
        sid = f'ch{ch["n"]}'
        sections[f's{ch["n"]}'] = {'description': f'第 {ch["n"]} 章　{ch["name"]}', 'start': sid}
        slides.append((sid, v2.opener(dict(ch, goal_tex='', oneline=''))))
        for s in ch['slides']:
            slides += deriv_parts(ch, s) if s['kind'] == '推導' else narrative(ch, s, s['kind'])
    if closing and MAXCH >= 12:
        slides.append(('closing', v2.closing(closing)))
        sections['s99'] = {'description': '收尾', 'start': 'closing'}
    keep = {i for i, _ in slides}
    for f in glob.glob(f'{PROJ}/slides/*.html'):
        if os.path.basename(f)[:-5] not in keep:
            os.remove(f)
    pages = {i: n + 1 for n, (i, _) in enumerate(slides)}
    slides = [(i, re.sub(r'\{\{PAGE:([\w-]+)\}\}', lambda m: str(pages[m.group(1)]), h)) for i, h in slides]
    for i, h in slides:
        assert '<text' not in h, i
        open(f'{PROJ}/slides/{i}.html', 'w', encoding='utf-8').write(h + '\n')
    djp = f'{PROJ}/deck.json'
    d = json.load(open(djp)) if os.path.exists(djp) else {
        'v': 5, 'createdOnFiles': {'v': 1, 'at': '2026-12-05T17:12:46Z'}, 'lists': 'css',
        'format': {'v': 1, 'shared': ['project/deck.css']}}
    d.update({'title': 'VIX 期貨', 'cover': 'cover', 'order': [i for i, _ in slides], 'sections': sections,
              'faces': {
                  'lxgw-wenkai-tc': {'family': 'LXGW WenKai TC', 'href': 'https://fonts.googleapis.com/css2?family=LXGW+WenKai+TC:wght@400;700&display=swap'},
                  'noto-sans-tc': {'family': 'Noto Sans TC', 'href': 'https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&display=swap'}},
              'designSystems': d.get('designSystems', [])})
    json.dump(d, open(djp, 'w'), ensure_ascii=False, indent=1)
    shutil.copy(f'{HERE}/deck.css', f'{PROJ}/deck.css')
    print(','.join(i for i, _ in slides))
    print('SPLITS:', SPLITS)
    print('BROKEN:', BROKEN + v2.BROKEN2)
    json.dump(texsvg.PENDING, open('/tmp/fx_pending.json', 'w'))
    tot = sum(os.path.getsize(f) for f in glob.glob(f'{PROJ}/slides/*.html'))
    print('PENDING ASSETS:', len(texsvg.PENDING), ' SLIDES SIZE: %.3f MB' % (tot / 1e6))


if __name__ == '__main__':
    main()
