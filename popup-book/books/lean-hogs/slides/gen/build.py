"""Build project/ (deck.json, deck.css, slides/*.html) from content/*.md, gen/visuals.py and gen/assets.json.
Usage: python3 gen/build.py   (prints the slide order)
Adding a chapter: append it to content/deck.md, add one function per slide to VISUALS in visuals.py,
upload any new picture and record its url in gen/assets.json. Nothing else changes.
"""
import json, os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from content import parse_outline, parse_deck, sentences
from visuals import VISUALS, OPENER_IMG, OPENER_LABELS, OPENER_MULTI
from PIL import Image
from viz import esc

ROOT = os.path.dirname(HERE)
PROJ = f'{ROOT}/project'
ASSETS = json.load(open(f'{HERE}/assets.json'))
LONG = 240  # 內文 longer than this uses the 30px body and a wider text column
XLONG = 295  # longer still: an even wider text column and a 680px visual
NBSP2 = '  '
CN_NUM = '〇一二三四五六七八九十'


def img(name):
    return ASSETS.get(name)


def cn(n):
    if n <= 10:
        return CN_NUM[n]
    if n < 20:
        return '十' + CN_NUM[n - 10]
    return CN_NUM[n // 10] + '十' + (CN_NUM[n % 10] if n % 10 else '')


def notes(terms):
    if not terms:
        return ''
    lines = ['專有名詞'] + [NBSP2.join([t['en'], t['ipa'], t['pos'], t['zh']]) for t in terms]
    return '<aside>' + '<br>'.join(esc(x) for x in lines) + '</aside>'


def foot(chname):
    return f'<div class="foot"><p class="fl">{esc(chname)}</p><p class="pg"></p></div>'


def cover_slide(cover):
    return (f'<section id="cover" class="cover">'
            f'<img class="bg bleed" src="{img("cover.png")}" alt="一頭母豬帶著三隻小豬站在草地上，水墨淡彩">'
            f'<div class="cv"><h1 class="cvt">{esc(cover["title"])}</h1><p class="cvs">{esc(cover["subtitle"])}</p></div>'
            f'</section>')


def outline_slide(parts):
    cols = []
    for p in parts:
        items = ''.join(
            f'<div class="oc"><p class="on">{c["n"]}</p><div class="ob"><p class="oname">{esc(c["name"])}</p><p class="oq">{esc(c["q"])}</p></div></div>'
            for c in p['chapters'])
        cls = 'part one' if len(p['chapters']) <= 4 else 'part two'
        cols.append(f'<div class="{cls}"><p class="ph">{esc(p["label"])}　{esc(p["name"])}</p><div class="ol">{items}</div></div>')
    return f'<section id="outline" class="outline"><h2 class="ttl">目錄</h2><div class="parts">{"".join(cols)}</div></section>'


def name_lines(name, per=9):
    """Break a long chapter name at a natural point so no line holds more than `per` characters."""
    if len(name) <= 8:
        return esc(name)
    if '，' in name:
        i = name.index('，') + 1
        return esc(name[:i]) + '<br>' + esc(name[i:])
    cands = [i + 1 for i, c in enumerate(name) if c in '的與和' and i + 1 <= per]
    i = max(cands) if cands else min(per, (len(name) + 1) // 2)
    return esc(name[:i]) + '<br>' + esc(name[i:])


def opener_slide(ch, q):
    pic = OPENER_IMG.get(ch['n'])
    url = img(pic[0]) if pic else None
    right = ''
    multi = [(img(n), alt, cap) for n, alt, cap in OPENER_MULTI.get(ch['n'], []) if img(n)]
    if len(multi) >= 2:
        cells = ''.join(f'<div class="opc"><img class="opimg" src="{u}" alt="{esc(alt)}" style="width:340px;height:340px"><p class="opcap">{esc(cap)}</p></div>' for u, alt, cap in multi)
        right = f'<div class="oppair">{cells}</div>'
    elif url:
        iw, ih = Image.open(f'{ROOT}/img_out/{pic[0]}').size
        w = 720; h = round(w * ih / iw)
        im = f'<img class="opimg" src="{url}" alt="{esc(pic[1])}" style="width:{w}px;height:{h}px">'
        labs = OPENER_LABELS.get(ch['n'])
        if labs:
            ps = ''.join(f'<p class="opl" style="left:{round(fx*w-80)}px;top:{round(fy*h)}px;width:160px">{esc(t)}</p>' for fx, fy, t in labs)
            right = f'<div class="ophost" style="width:{w}px;height:{h}px">{im}{ps}</div>'
        else:
            right = im
    return (f'<section id="ch{ch["n"]}" class="opener">'
            f'<div class="opt"><p class="eyebrow">第 {ch["n"]} 章</p><h1 class="opn">{name_lines(ch["name"])}</h1>'
            f'<hr class="rule"><p class="opq">{esc(q)}</p></div>{right}</section>')


def content_slide(ch, s):
    sent = sentences(s['body'])
    paras = [''.join(sent[:-1]), sent[-1]] if len(sent) > 2 else [''.join(sent)]
    ps = ''.join(f'<p class="{"bd end" if i == len(paras) - 1 and len(paras) > 1 else "bd"}">{esc(t)}</p>' for i, t in enumerate(paras))
    long = len(s['body']) > LONG
    xlong = len(s['body']) > XLONG
    s['vw'] = 680 if xlong else (740 if long else 800)
    vis = VISUALS[s['id']](s, img)
    return (f'<section id="{s["id"]}" class="content{" long" if long else ""}{" xlong" if xlong else ""}">'
            f'<div class="th"><h2 class="ttl">{esc(s["title"])}</h2><hr class="rule"></div>'
            f'<div class="row"><div class="txt">{ps}</div><div class="vis">{vis}</div></div>'
            f'{foot(ch["name"])}{notes(s["terms"])}</section>')


CHAIN = [('動物的時鐘', '第 1–2 章'), ('供給的時間差', '第 4 章'), ('週期和季節', '第 5–6 章'),
         ('合約和指數', '第 3、7 章'), ('報告', '第 8–9 章'), ('誰在交易', '第 10–11 章')]


def closing_slide():
    bw, gap = 240, 44
    boxes, conns, labs = [], [], []
    for i, (t, chs) in enumerate(CHAIN):
        x = i * (bw + gap)
        boxes.append(f'<div class="bx tone-{"terra" if i in (0, 5) else "paper2"} chainbx" style="left:{x}px;top:0;width:{bw}px;height:130px"><p class="bt c">{t}</p></div>')
        labs.append(f'<p class="lb c ax" style="left:{x}px;top:146px;width:{bw}px">{chs}</p>')
        if i < len(CHAIN) - 1:
            conns.append(f'<x-connector x1="{x + bw}" y1="65" x2="{x + bw + gap}" y2="65" style="color:#8C7F70;border-width:3px"></x-connector>')
    host = f'<div class="host" style="width:1664px;height:200px">{"".join(boxes + conns + labs)}</div>'
    sow = img('closing-sow.png')
    pic = f'<img class="closesow" src="{sow}" alt="母豬帶著三隻小豬">' if sow else ''
    return (f'<section id="closing" class="closing">{pic}<div class="th"><h2 class="ttl">從一頭豬的一生，讀懂一個價格</h2><hr class="rule"></div>'
            f'<div class="chainwrap">{host}</div></section>')


def main():
    cover, parts = parse_outline()
    chapters = parse_deck()
    qs = {c['n']: c['q'] for p in parts for c in p['chapters']}
    os.makedirs(f'{PROJ}/slides', exist_ok=True)
    slides = [('cover', cover_slide(cover)), ('outline', outline_slide(parts))]
    sections = {'s0': {'description': '封面與目錄', 'start': 'cover'}}
    for ch in chapters:
        missing = [s['id'] for s in ch['slides'] if s['id'] not in VISUALS]
        if missing:
            print('skip chapter', ch['n'], '(no visual yet for', missing, ')')
            continue
        sid = f'ch{ch["n"]}'
        sections[f's{ch["n"]}'] = {'description': f'第 {ch["n"]} 章　{ch["name"]}', 'start': sid}
        slides.append((sid, opener_slide(ch, qs.get(ch['n'], ch['q']))))
        for s in ch['slides']:
            slides.append((s['id'], content_slide(ch, s)))
    if any(c['n'] == 11 for c in chapters) and all(any(c['n'] == n for c in chapters) for n in range(1, 12)):
        slides.append(('closing', closing_slide()))
        sections['s99'] = {'description': '收尾：把整條鏈串起來', 'start': 'closing'}
    keep = {i for i, _ in slides}
    for f in glob.glob(f'{PROJ}/slides/*.html'):
        if os.path.basename(f)[:-5] not in keep:
            os.remove(f)
    for i, html in slides:
        open(f'{PROJ}/slides/{i}.html', 'w', encoding='utf-8').write(html + '\n')
    djp = f'{PROJ}/deck.json'
    d = json.load(open(djp)) if os.path.exists(djp) else {
        'v': 5, 'createdOnFiles': {'v': 1, 'at': '2026-12-05T00:42:43Z'}, 'lists': 'css',
        'format': {'v': 1, 'shared': ['project/deck.css']}}
    d.update({'title': '瘦肉豬期貨', 'cover': 'cover', 'order': [i for i, _ in slides], 'sections': sections,
              'faces': {
                  'lxgw-wenkai-tc': {'family': 'LXGW WenKai TC', 'href': 'https://fonts.googleapis.com/css2?family=LXGW+WenKai+TC:wght@400;700&display=swap'},
                  'noto-sans-tc': {'family': 'Noto Sans TC', 'href': 'https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&display=swap'}},
              'designSystems': d.get('designSystems', [])})
    json.dump(d, open(djp, 'w'), ensure_ascii=False, indent=1)
    import shutil
    shutil.copy(f'{HERE}/deck.css', f'{PROJ}/deck.css')
    print(','.join(i for i, _ in slides))


if __name__ == '__main__':
    main()
