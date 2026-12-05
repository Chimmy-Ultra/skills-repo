"""One visual per content slide, keyed by slide id (c<chapter>-<n>, in deck.md order).
Each function gets the slide dict and an `img(name)` lookup (returns the /_blob url or None)
and returns the HTML of the right-hand column (800px wide, at most 648px tall).
Numbers drawn here must match content/deck.md.
"""
import math
from viz import *

W = 800  # visual column width


def source(text):
    return f'<p class="src">資料來源：{text}</p>'


# ---------------- chapter 1 ----------------

def c1_1(s, img):
    """Corn (energy) + soybean meal (protein) -> mixed feed -> animals -> muscle."""
    h = Host(W, 640)
    h.box(0, 0, 340, 150, [('玉米', 't'), ('澱粉，提供熱量', 's'), ('占美國飼料穀物 95% 以上', 's')], 'ochre')
    h.box(460, 0, 340, 100, [('黃豆', 't')], 'paper2')
    h.box(460, 160, 340, 190, [('豆粕', 't'), ('榨油後的固體副產物', 's'), ('蛋白質含量 48%', 's'), ('提供胺基酸', 's')], 'sage')
    h.box(230, 400, 340, 110, [('混合飼料', 't'), ('熱量＋蛋白質', 's')], 'paper2')
    h.box(130, 560, 540, 80, [('牛、豬、雞把飼料轉化為肌肉', 't')], 'terra')
    h.conn(630, 100, 630, 160)
    h.conn(170, 150, 230, 455, route='vh')
    h.conn(630, 350, 570, 455, route='vh')
    h.conn(400, 510, 400, 560)
    h.lab(648, 112, 140, '榨油', 'lb mute')
    return h.html()


def c1_2(s, img):
    """Feed per pound of gain as rows of one-pound blocks."""
    rows = [('肉雞', 1.91, OCHRE, '1.91 磅'), ('肥育期豬隻', 3, TERRA, '超過 3 磅'), ('肥育期肉牛', 6, SAGE, '約 6 磅')]
    B, G = 56, 8
    out = []
    pic = img('ch1-meats.png')
    if pic:
        out.append(f'<img class="vimg" src="{pic}" alt="牛排、豬排和雞腿放在包肉紙上" style="width:{W}px;height:200px">')
    out.append('<p class="cap">每增加 1 磅體重要吃下的飼料（一格＝1 磅）</p>')
    rr = []
    for name, v, col, val in rows:
        blocks = []
        full = int(math.floor(v + 1e-9)); frac = v - full
        for i in range(full):
            blocks.append(f'<div class="blk" style="width:{B}px;background:{col}"></div>')
        if frac > 0.01:  # a dashed full-size outline shows the part of the block that is missing
            blocks.append(f'<div class="blkp" style="width:{B}px"><div class="blkf" style="width:{round((B-4)*frac)}px;background:{col}"></div></div>')
        rr.append(f'<div class="brow"><p class="bname">{name}</p><div class="blks">{"".join(blocks)}</div><p class="bval">{val}</p></div>')
    out.append(f'<div class="brows">{"".join(rr)}</div>')
    out.append('<p class="cap2">肉牛的 6 磅是扣除水分後的飼料重量。</p>')
    out.append(source('美國農業部經濟研究局（USDA ERS）、愛荷華州立大學 IPIC'))
    return f'<div class="vcol">{"".join(out)}</div>'


def c1_3(s, img):
    """2/3 feed-cost donut beside the five-step chain from grain prices to meat prices."""
    h = Host(W, 640)
    R, cx, cy, sw = 92, 120, 120, 34
    a = 2 * math.pi * 2 / 3
    x2 = cx + R * math.sin(a); y2 = cy - R * math.cos(a)
    body = (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{PAPER2}" stroke-width="{sw}"/>'
            f'<path d="M {cx} {cy-R} A {R} {R} 0 1 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{TERRA}" stroke-width="{sw}"/>')
    h.svg(body, '環形圖：飼料占肉豬生產成本的三分之二', w=240, h=240, x=0, y=40)
    h.lab(40, 136, 160, '2/3', 'lb big c')
    h.lab(0, 300, 250, '飼料占肉豬總生產成本的比例（傳統上）', 'lb c')
    steps = [('1　玉米與豆粕漲價', 'ochre'), ('2　飼養利潤轉為負值', 'paper2'), ('3　淘汰母豬，縮減種豬群', 'paper2'),
             ('4　未來上市的肉豬減少', 'paper2'), ('5　肉價上漲', 'terra')]
    X, BW, BH, P = 300, 500, 80, 140
    for i, (t, tone) in enumerate(steps):
        h.box(X, i * P, BW, BH, [(t, 't')], tone)
    for i in range(4):
        h.conn(X + BW // 2, i * P + BH, X + BW // 2, (i + 1) * P)
    return h.html()


# ---------------- chapter 2 ----------------

def c2_1(s, img):
    """Weeks from birth to slaughter: broiler, hog, beef (beef stages drawn at the midpoint of each range)."""
    H_ = 520
    h = Host(W, H_)
    x0, x1, wk = 120, 760, 70
    px = (x1 - x0) / wk
    X = lambda w: x0 + w * px
    rows = {'雞': 40, '豬': 160, '牛': 280}
    BH = 56
    body = []
    # gridlines + axis
    for t in range(0, wk + 1, 10):
        body.append(f'<line x1="{X(t):.1f}" y1="20" x2="{X(t):.1f}" y2="440" stroke="{PAPER2}" stroke-width="2"/>')
    body.append(f'<line x1="{x0}" y1="440" x2="{x1}" y2="440" stroke="{LINE}" stroke-width="2"/>')
    def bar(a, b, y, col, op=1.0):
        body.append(f'<rect x="{X(a):.1f}" y="{y}" width="{X(b)-X(a):.1f}" height="{BH}" fill="{col}" fill-opacity="{op}"/>')
    bar(0, 7, rows['雞'], OCHRE); bar(7, 8, rows['雞'], OCHRE, 0.4)
    bar(0, 22, rows['豬'], TERRA); bar(22, 26, rows['豬'], TERRA, 0.4)
    m1 = 5 * 52 / 12; m2 = m1 + 3.5 * 52 / 12; m3 = m2 + 195 / 7
    bar(0, m1, rows['牛'], SAGE, 0.45); bar(m1, m2, rows['牛'], SAGE, 0.7); bar(m2, m3, rows['牛'], SAGE, 1.0)
    for a in (m1, m2):
        body.append(f'<line x1="{X(a):.1f}" y1="{rows["牛"]}" x2="{X(a):.1f}" y2="{rows["牛"]+BH}" stroke="{PAPER}" stroke-width="3"/>')
    h.svg(''.join(body), '橫向時間軸：肉雞 7 到 8 週、豬 22 到 26 週、肉牛經過哺乳、放牧、肥育場三段才上市')
    h.lab(0, rows['雞'] + 8, 100, '肉雞', 'lb nm')
    h.lab(0, rows['豬'] + 8, 100, '豬', 'lb nm')
    h.lab(0, rows['牛'] + 8, 100, '肉牛', 'lb nm')
    h.lab(X(8) + 16, rows['雞'] + 12, 200, '7–8 週', 'lb strong')
    h.lab(X(26) + 16, rows['豬'] + 12, 220, '22–26 週', 'lb strong')
    h.lab(X(0), rows['牛'] + BH + 10, X(m1) - X(0), '哺乳<br>3–7 個月', 'lb c')
    h.lab(X(m1), rows['牛'] + BH + 10, X(m2) - X(m1), '放牧<br>3–4 個月', 'lb c')
    h.lab(X(m2), rows['牛'] + BH + 10, X(m3) - X(m2), '肥育場<br>90–300 天', 'lb c')
    for t in range(0, wk + 1, 10):
        h.lab(X(t) - 40, 450, 80, str(t), 'lb ax c')
    h.lab(x0, 486, x1 - x0, '自出生起算的週數', 'lb ax c')
    return (f'<div class="vcol">{h.html()}'
            '<p class="cap2">淡色是區間的上限；肉牛三段各畫在區間的中點，標籤寫出實際區間。</p>'
            + source('美國農業部經濟研究局（USDA ERS）') + '</div>')


def c2_2(s, img):
    """Days to produce the next generation: egg 21, sow 113, cow 283."""
    data = [('雞蛋孵化期', 21, OCHRE, '21 天'), ('母豬懷孕期', 113, TERRA, '113 天'), ('母牛懷孕期', 283, SAGE, '283 天')]
    TR, top = 300, 300
    cols = []
    for name, v, col, val in data:
        hpx = round(v / top * TR)
        cols.append(f'<div class="vbc"><p class="vbv">{val}</p><div class="vbb" style="height:{hpx}px;background:{col}"></div></div>')
    labs = ''.join(f'<p class="vbl">{d[0]}</p>' for d in data)
    dots = ''.join(f'<circle cx="{10 + i*19}" cy="12" r="7" fill="{TERRA}"/>' for i in range(11))
    notes = (f'<div class="vbn"></div>'
             f'<div class="vbn"><svg width="210" height="24" viewBox="0 0 210 24" aria-label="11 個圓點代表 11 頭仔豬">{dots}</svg><p class="vbs">每胎約 11 頭仔豬</p></div>'
             f'<div class="vbn"></div>')
    return (f'<div class="vcol"><p class="cap">擴充下一代所需的天數</p>'
            f'<div class="vbt" style="height:{TR + 50}px">{"".join(cols)}</div>'
            f'<div class="vbls">{labs}</div><div class="vbls">{notes}</div>'
            + source('美國農業部經濟研究局（USDA ERS）、美國農業部動植物檢疫局（USDA APHIS）') + '</div>')


def _wave(x0, x1, y, amp, period, phase_x, n=180):
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append(f'{x:.1f},{y - amp * math.cos(2 * math.pi * (x - phase_x) / period):.1f}')
    return ' '.join(pts)


def c2_3(s, img):
    """Schematic: one long cattle cycle, about three hog cycles, a faint broiler ripple. No axis numbers."""
    h = Host(W, 590)
    x0, x1 = 130, 790
    Pc = 600; Ph = Pc * 0.35
    body = []
    yc, yh, yb = 120, 320, 480
    for y in (yc, yh, yb):
        body.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{PAPER2}" stroke-width="2"/>')
    body.append(f'<polyline points="{_wave(x0, x1, yc, 52, Pc, 160)}" fill="none" stroke="{SAGE}" stroke-width="5" stroke-linecap="round"/>')
    body.append(f'<polyline points="{_wave(x0, x1, yh, 52, Ph, 160)}" fill="none" stroke="{TERRA}" stroke-width="5" stroke-linecap="round"/>')
    rip = []
    for i in range(121):
        x = x0 + (x1 - x0) * i / 120
        yv = yb - 9 * math.sin(x / 13) - 6 * math.sin(x / 7.3 + 1)
        rip.append(f'{x:.1f},{yv:.1f}')
    body.append(f'<polyline points="{" ".join(rip)}" fill="none" stroke="{OCHRE}" stroke-width="4" stroke-linecap="round"/>')
    # period brackets (peak to peak)
    def bracket(a, b, y):
        body.append(f'<path d="M {a} {y+12} L {a} {y} L {b} {y} L {b} {y+12}" fill="none" stroke="{INK}" stroke-width="2"/>')
    bracket(160, 160 + Pc, yc - 74)
    bracket(160, 160 + Ph, yh - 74)
    body.append(f'<line x1="{x0}" y1="560" x2="{x1-10}" y2="560" stroke="{LINE}" stroke-width="2"/>')
    body.append(f'<path d="M {x1-14} 552 L {x1} 560 L {x1-14} 568 Z" fill="{LINE}"/>')
    h.svg(''.join(body), '示意圖：牛週期一個循環的時間裡，豬週期大約走完三個循環；肉雞只有不易辨認的小起伏')
    h.lab(0, yc - 20, 110, '牛', 'lb nm')
    h.lab(0, yh - 20, 110, '豬', 'lb nm')
    h.lab(0, yb - 20, 110, '肉雞', 'lb nm')
    h.lab(260, yc - 118, 400, '一個牛週期：8 到 12 年', 'lb strong c')
    h.lab(160, yh - 118, 240, '一個豬週期：3 到 4 年', 'lb strong')
    h.lab(400, yb - 66, 390, '循環短得多，也不容易辨認', 'lb strong')
    h.lab(x1 - 200, 572, 190, '時間', 'lb ax r')
    return f'<div class="vcol">{h.html()}<p class="cap2">示意圖：週期長短大致按比例，起伏幅度不代表實際數值。</p></div>'


# ---------------- chapter 3 ----------------

def c3_1(s, img):
    """Live cattle chain: pasture -> feedlot -> approved livestock yard (delivery) -> packing plant."""
    h = Host(W, 640)
    h.add(f'<div class="frame" style="left:0;top:140px;width:452px;height:310px"></div>')
    X, BW = 26, 400
    h.box(X, 0, BW, 90, [('牧場草地', 't')], 'paper2')
    h.box(X, 160, BW, 100, [('肥育場', 't'), ('吃穀物長到屠宰標準', 's')], 'paper2')
    h.box(X, 330, BW, 100, [('交易所核准的牲畜場', 't'), ('實物交割：賣方送來活牛', 's')], 'terra')
    h.box(X, 530, BW, 90, [('屠宰廠', 't')], 'paper2')
    h.conn(X + BW // 2, 90, X + BW // 2, 170)
    h.conn(X + BW // 2, 260, X + BW // 2, 330)
    h.conn(X + BW // 2, 430, X + BW // 2, 530)
    h.box(520, 190, 280, 210, [('活牛期貨的標的', 't'), ('每口 40,000 磅活牛', 's'), ('報價：每磅美分', 's'), ('到期：實物交割', 's')], 'terra', 'bx card')
    h.conn(452, 295, 520, 295, color=TERRA)
    return h.html()


def c3_2(s, img):
    """Feeder cattle (cash, index) vs live cattle (physical) on one growth chain."""
    h = Host(W, 620)
    X, BW = 0, 360
    h.box(X, 0, BW, 90, [('小牛斷奶', 't')], 'paper2')
    h.box(X, 160, BW, 110, [('育肥牛', 't'), ('準備進肥育場的年輕牛', 's')], 'sage')
    h.box(X, 340, BW, 90, [('肥育場吃穀物增重', 't')], 'paper2')
    h.box(X, 500, BW, 110, [('活牛', 't'), ('長到屠宰標準的成牛', 's')], 'terra')
    h.conn(180, 90, 180, 160)
    h.conn(180, 270, 180, 340)
    h.conn(180, 430, 180, 500)
    h.box(450, 70, 350, 290, [('育肥牛期貨', 't'), ('每口 50,000 磅去勢的年輕公牛', 's'), ('到期不交割牛隻', 's'),
                               ('依 CME 育肥牛指數最後 7 個日曆天的數值現金結算', 's')], 'sage', 'bx card')
    h.box(450, 420, 350, 190, [('活牛期貨', 't'), ('每口 40,000 磅活牛', 's'), ('到期時實物交割', 's')], 'terra', 'bx card')
    h.conn(360, 215, 450, 215, color=SAGE_T)
    h.conn(360, 555, 450, 555, color=TERRA)
    return h.html()


def c3_3(s, img):
    """Spec comparison of the three CME livestock contracts, with a bar for the contract size."""
    cards = [
        ('活牛', 'sage', '長到屠宰標準的成年肉牛', 40000, '每磅美分', '實物交割'),
        ('育肥牛', 'sage', '斷奶後準備進肥育場的年輕牛隻', 50000, '每磅美分', '現金結算：指數最後 7 個日曆天'),
        ('瘦肉豬', 'terra', '瘦肉價值豬隻屠體', 40000, '每磅美分', '現金結算：指數最後 2 天'),
    ]
    out = []
    for name, tone, what, lbs, quote, settle in cards:
        bw = round(lbs / 50000 * 190)
        out.append(f'<div class="spec tone-{tone}{" hl" if tone == "terra" else ""}">'
                   f'<p class="sph">{name}</p>'
                   f'<p class="spk">交易標的</p><p class="spv">{what}</p>'
                   f'<p class="spk">每口合約</p><div class="spbar" style="width:{bw}px;background:{EDGE[tone]}"></div><p class="spv">{lbs:,} 磅</p>'
                   f'<p class="spk">報價單位</p><p class="spv">{quote}</p>'
                   f'<p class="spk">到期結算</p><p class="spv">{settle}</p></div>')
    return (f'<div class="vcol"><div class="specs">{"".join(out)}</div>'
            + source('芝加哥商業交易所規則手冊（CME Rulebook）第 101、102、152 章') + '</div>')


# ---------------- chapter 4 ----------------

def c4_1(s, img):
    """The five-pig row (newborn to market hog) with stage labels in two staggered rows and a time arrow."""
    W_ = s['vw']
    ih = round(W_ * 250 / 1320)
    h = Host(W_, ih + 330)
    h.add(f'<img src="{img("ch4-stages.png")}" alt="五頭豬由左到右排成一列，從剛出生的仔豬到上市的肉豬" style="position:absolute;left:0;top:0;width:{W_}px;height:{ih}px;object-fit:contain">')
    cx = [0.090, 0.234, 0.412, 0.616, 0.848]
    foot = round(ih * 0.86)
    labs = [('出生', '一胎約 11 頭'), ('離乳', '哺乳平均 3 週，12–14 磅'), ('保育結束', '約 40 磅'),
            ('肥育', '通常 4 個月'), ('上市', '出生後 22–26 週，270–285 磅')]
    rowA, rowB = ih + 16, ih + 136
    body = ''
    for i, f in enumerate(cx):
        x = f * W_
        if i % 2 == 1:
            body += f'<line x1="{x:.0f}" y1="{foot}" x2="{x:.0f}" y2="{rowB - 8}" stroke="{LINE}" stroke-width="2"/>'
    ay = ih + 270
    body += f'<line x1="10" y1="{ay}" x2="{W_-16}" y2="{ay}" stroke="{LINE}" stroke-width="2"/><path d="M {W_-18} {ay-8} L {W_-2} {ay} L {W_-18} {ay+8} Z" fill="{LINE}"/>'
    h.svg(body, '時間箭頭與標籤引線', y=0)
    for i, (f, (t, d)) in enumerate(zip(cx, labs)):
        w = 230 if i % 2 == 0 else 280
        x = min(max(f * W_ - w / 2, 0), W_ - w)
        y = rowA if i % 2 == 0 else rowB
        h.lab(round(x), y, w, f'<b>{t}</b><br>{d}', 'lb c ink')
    h.lab(W_ - 200, ay + 10, 190, '時間', 'lb ax r')
    return (f'<div class="vcol">{h.html()}' + source('美國農業部經濟研究局（USDA ERS）') + '</div>')


def c4_2(s, img):
    """Weeks to more market hogs: bred sow (16 + 22–26) vs gilt (about 29 first, then the same)."""
    W_ = s['vw']
    h = Host(W_, 520)
    x0, x1, wk = 0, W_ - 30, 72
    X = lambda w: x0 + (x1 - x0) * w / wk
    BH = 64
    y1, y2 = 50, 270
    body = ''
    for t in range(0, wk + 1, 10):
        body += f'<line x1="{X(t):.1f}" y1="20" x2="{X(t):.1f}" y2="440" stroke="{PAPER2}" stroke-width="2"/>'
    body += f'<line x1="0" y1="440" x2="{x1}" y2="440" stroke="{LINE}" stroke-width="2"/>'
    def seg(a, b, y, col, op=1.0):
        return f'<rect x="{X(a):.1f}" y="{y}" width="{X(b)-X(a)-2:.1f}" height="{BH}" fill="{col}" fill-opacity="{op}"/>'
    body += seg(0, 16, y1, SAGE) + seg(16, 38, y1, TERRA) + seg(38, 42, y1, TERRA, 0.4)
    body += seg(0, 29, y2, OCHRE) + seg(29, 45, y2, SAGE) + seg(45, 67, y2, TERRA) + seg(67, 71, y2, TERRA, 0.4)
    h.svg(body, '水平堆疊長條：現有母豬配種要懷孕 16 週加出生到屠宰 22 到 26 週；用女豬擴產還要先等約 29 週')
    h.lab(0, y1 - 44, 400, '現有母豬配種', 'lb nm')
    h.lab(0, y2 - 44, 400, '用女豬擴產', 'lb nm')
    h.lab(X(0), y1 + BH + 8, X(16) - X(0), '懷孕<br>16 週', 'lb c')
    h.lab(X(16), y1 + BH + 8, X(42) - X(16), '出生到屠宰<br>22–26 週', 'lb c')
    h.lab(X(42) + 16, y1 + 2, W_ - X(42) - 16, '合計 38–42 週<br>約 9–10 個月', 'lb strong')
    h.lab(X(0), y2 + BH + 8, X(29) - X(0), '長到可配種<br>約 29 週', 'lb c')
    h.lab(X(29), y2 + BH + 8, X(45) - X(29), '懷孕<br>16 週', 'lb c')
    h.lab(X(45), y2 + BH + 8, X(71) - X(45), '出生到屠宰<br>22–26 週', 'lb c')
    for t in range(0, wk + 1, 10):
        h.lab(X(t) - 40, 450, 80, str(t), 'lb ax c')
    h.lab(0, 484, x1, '所需週數', 'lb ax c')
    return (f'<div class="vcol">{h.html()}<p class="cap2">淡色是 22–26 週區間的上限。</p>'
            + source('美國農業部經濟研究局（USDA ERS）') + '</div>')


def _hbars(rows, maxv, maxw, col=TERRA, namew=150):
    return ''.join(f'<div class="hbr"><p class="hbn" style="width:{namew}px">{n}</p><div class="hbb2" style="width:{round(v/maxv*maxw)}px;background:{col}"></div><p class="hbv2">{t}</p></div>' for n, v, t in rows)


def c4_3(s, img):
    """Top five states (Sept 1, 2026) and packing concentration: 65% ring and top three companies' 2023 daily capacity."""
    import csv, os
    d = {r['state']: int(r['thousand_head']) for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'state_inventory_2026-09-01.csv')))}
    zh = [('Iowa', '愛荷華'), ('Minnesota', '明尼蘇達'), ('North Carolina', '北卡羅來納'), ('Illinois', '伊利諾'), ('Indiana', '印第安納')]
    rows = [(z, d[e], f'{d[e]//10:,} 萬') for e, z in zh]
    total = d['United States'] // 10
    left = (f'<div class="pane"><p class="cap">前 5 大養豬州存欄（2026 年 9 月 1 日）</p>'
            f'<div class="hbrs" style="width:auto">{_hbars(rows, rows[0][1], 100, namew=124)}</div>'
            f'<p class="cap2">全美合計 {total:,} 萬頭</p></div>')
    R, c, sw = 62, 80, 24
    a = 2 * math.pi * 0.65
    x2 = c + R * math.sin(a); y2 = c - R * math.cos(a)
    ring = (f'<svg width="160" height="160" viewBox="0 0 160 160" aria-label="環形圖：最大 15 座工廠占 2025 年屠宰量的 65%">'
            f'<circle cx="{c}" cy="{c}" r="{R}" fill="none" stroke="{PAPER2}" stroke-width="{sw}"/>'
            f'<path d="M {c} {c-R} A {R} {R} 0 1 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{TERRA}" stroke-width="{sw}"/></svg>')
    comp = [('Smithfield', 113600, '113,600'), ('JBS', 93000, '93,000'), ('Tyson Foods', 83100, '83,100')]
    right = (f'<div class="pane"><p class="cap">屠宰加工的集中</p>'
             f'<div class="ringrow"><div class="ringh" style="width:160px;height:160px">{ring}<p class="ringv" style="left:0;top:56px;width:160px">65%</p></div>'
             f'<p class="cap2" style="width:150px">最大 15 座工廠占 2025 年屠宰量（全美 786 座）</p></div>'
             f'<p class="cap" style="margin-top:8px">2023 年每日屠宰產能（頭）</p>'
             f'<div class="hbrs" style="width:auto">{_hbars(comp, 113600, 76, col=LINE, namew=150)}</div></div>')
    return (f'<div class="vcol"><div class="pair">{left}{right}</div>'
            + source('USDA NASS 季度生豬存欄報告（2026）與 Livestock Slaughter 2025 Summary、美國肉類出口協會（2023）') + '</div>')


# ---------------- chapter 5 ----------------

def c5_1(s, img):
    """Four-stage clockwise loop of the hog cycle, with the delay marked between retaining gilts and offspring reaching market."""
    h = Host(800, 600)
    BW, BH = 330, 150
    h.box(0, 0, BW, BH, [('1　豬價上漲', 't'), ('留種擴充種豬群', 's')], 'terra')
    h.box(470, 0, BW, BH, [('2　短期供給變少', 't'), ('價格再漲', 's')], 'terra')
    h.box(470, 420, BW, BH, [('3　後代上市', 't'), ('供給過剩，價格下跌', 's')], 'sage')
    h.box(0, 420, BW, BH, [('4　淘汰種豬', 't'), ('送去屠宰，供給進一步增加', 's')], 'sage')
    h.conn(BW, 75, 470, 75)
    h.conn(635, BH, 635, 420, color=TERRA, width=4, dashed=True)
    h.conn(470, 495, BW, 495)
    h.conn(165, 420, 165, BH)
    h.lab(400, 250, 220, '產量反應的<br>時間延遲', 'lb strong r')
    return h.html()


def c5_2(s, img):
    """Histogram of US hog cycle lengths since 1950; the 4-year bar highlighted."""
    data = [('3 年', 2), ('4 年', 3), ('5 年', 1), ('6 年', 1), ('7 年', 1)]
    items = [(n, v, TERRA if v == 3 else '#C9B9A6', f'{v} 次') for n, v in data]
    return (f'<div class="vcol"><p class="cap">1950 年以後美國豬生產週期的長度與出現次數</p>'
            + _vbars(items, 290, 3, colw=130, gap=20)
            + '<p class="cap2">深色是最常見的 4 年週期。</p>'
            + source('Pork Information Gateway《Understanding Hog Production and Price Cycles》') + '</div>')


def c5_3(s, img):
    """Consolidation: +37% inventory vs −82% farms (1982–2022); hogs sold per farm 945 (1992) to 8,721 (2015)."""
    W2 = 330
    h = Host(W2, 420)
    zero = 150; k = 3.0
    body = (f'<rect x="40" y="{zero - 37*k:.0f}" width="110" height="{37*k:.0f}" fill="{TERRA}"/>'
            f'<rect x="190" y="{zero}" width="110" height="{82*k:.0f}" fill="{LINE}"/>'
            f'<line x1="0" y1="{zero}" x2="{W2}" y2="{zero}" stroke="{INK}" stroke-width="2"/>')
    h.svg(body, '長條圖：1982 到 2022 年豬隻總存欄增加 37%，養豬農場數量減少 82%')
    h.lab(15, zero - 37 * k - 42, 160, '+37%', 'lb val c')
    h.lab(165, zero + 82 * k + 6, 160, '−82%', 'lb val c')
    h.lab(15, zero + 10, 160, '豬隻總存欄', 'lb nm24 c')
    h.lab(165, zero - 44, 160, '養豬農場數量', 'lb nm24 c')
    left = f'<div class="pane"><p class="cap">1982 到 2022 年的變化</p>{h.html()}</div>'
    right = (f'<div class="pane"><p class="cap">平均每個農場一年賣出的豬</p>'
             + _vbars([('1992 年', 945, '#C9B9A6', '945 頭'), ('2015 年', 8721, TERRA, '8,721 頭')], 300, 8721, colw=150, gap=20, small=True)
             + '</div>')
    return (f'<div class="vcol"><div class="pair">{left}{right}</div>'
            + source('美國農業部經濟研究局（USDA ERS）報告 ERR-361（2026）、ERR-308') + '</div>')


# ---------------- chapter 6 ----------------

def c6_1(s, img):
    """2026 monthly estimated selling price, $/carcass cwt (ISU), July highlighted. Axis does not start at zero."""
    import csv, os
    rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'isu_farrow_to_finish_2026.csv'))))
    vals = [float(r['selling_carcass_cwt']) for r in rows]
    W_ = s['vw']
    h = Host(W_, 400)
    xl, xr, yt, yb = 70, W_ - 40, 20, 310
    lo, hi = 70, 100
    X = lambda i: xl + (xr - xl) * i / (len(vals) - 1)
    Y = lambda v: yb - (v - lo) / (hi - lo) * (yb - yt)
    body = ''
    for t in (70, 80, 90, 100):
        body += f'<line x1="{xl}" y1="{Y(t):.1f}" x2="{xr}" y2="{Y(t):.1f}" stroke="{PAPER2 if t > lo else LINE}" stroke-width="2"/>'
    pts = ' '.join(f'{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(vals))
    body += f'<polyline points="{pts}" fill="none" stroke="{TERRA}" stroke-width="4" stroke-linejoin="round"/>'
    for i, v in enumerate(vals):
        hl = i == 6
        body += f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="{10 if hl else 6}" fill="{OCHRE if hl else TERRA}" stroke="{PAPER}" stroke-width="3"/>'
    h.svg(body, '折線圖：2026 年 1 到 10 月肉豬估算售價，7 月最高 96.27 美元，10 月 73.45 美元')
    for t in (70, 80, 90, 100):
        h.lab(0, Y(t) - 17, 56, str(t), 'lb ax r')
    for i in range(len(vals)):
        h.lab(X(i) - 30, yb + 10, 60, f'{i+1}', 'lb ax c')
    h.lab(xl, yb + 44, xr - xl, '月份（2026 年）', 'lb ax c')
    h.lab(X(6) - 90, Y(vals[6]) - 46, 180, f'7 月 {vals[6]:.2f}', 'lb val24 c')
    h.lab(X(0) - 10, Y(vals[0]) + 14, 120, f'{vals[0]:.2f}', 'lb strong')
    h.lab(X(9) - 110, Y(vals[9]) - 4, 90, f'{vals[9]:.2f}', 'lb strong r')
    return (f'<div class="vcol"><p class="cap">肉豬估算售價（每百磅屠體重，美元；縱軸從 70 起）</p>{h.html()}'
            '<p class="cap2">季節指數：7 月約 1.175、11 月約 0.855、12 月約 0.857（全年平均＝1）</p>'
            + source('愛荷華州立大學 Estimated Returns（2026）、內布拉斯加大學 EC3055（2021）') + '</div>')


def c6_2(s, img):
    """12-month ring schematic: summer farrowing peak, born in summer, marketed in early winter."""
    h = Host(800, 640)
    cx, cy, R1, R2 = 270, 262, 120, 170
    off = -105
    def pt(r, ang):
        a = math.radians(ang)
        return cx + r * math.sin(a), cy - r * math.cos(a)
    body = ''
    for m in range(1, 13):
        a0 = off + (m - 1) * 30 + 1; a1 = a0 + 28
        col = OCHRE if m in (6, 7, 8) else (SAGE if m >= 9 else PAPER2)
        p1 = pt(R2, a0); p2 = pt(R2, a1); p3 = pt(R1, a1); p4 = pt(R1, a0)
        body += (f'<path d="M {p1[0]:.1f} {p1[1]:.1f} A {R2} {R2} 0 0 1 {p2[0]:.1f} {p2[1]:.1f} L {p3[0]:.1f} {p3[1]:.1f} '
                 f'A {R1} {R1} 0 0 0 {p4[0]:.1f} {p4[1]:.1f} Z" fill="{col}" fill-opacity="{0.85 if col != PAPER2 else 1}"/>')
    # arrow inside the ring from July to November/December
    r = 92
    a0, a1 = off + 6 * 30 + 15, off + 10 * 30 + 30
    s0 = pt(r, a0); s1 = pt(r, a1 - 8)
    body += (f'<defs><marker id="ah6" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible">'
             f'<path d="M0 0 L4 2 L0 4 Z" fill="{INK}"/></marker></defs>'
             f'<path d="M {s0[0]:.1f} {s0[1]:.1f} A {r} {r} 0 0 1 {s1[0]:.1f} {s1[1]:.1f}" fill="none" stroke="{INK}" stroke-width="3" marker-end="url(#ah6)"/>')
    h.svg(body, '示意圖：12 個月的環，6 到 8 月是分娩高峰，箭頭從夏天出生指向 11、12 月上市')
    for m in range(1, 13):
        x, y = pt(R2 + 32, off + (m - 1) * 30 + 15)
        h.lab(round(x - 40), round(y - 17), 80, f'{m} 月', 'lb ax c')
    h.lab(cx - 70, cy - 36, 140, '夏天出生<br>初冬上市', 'lb strong c')
    h.box(540, 150, 260, 180, [('夏季', 't'), ('6 到 8 月分娩最多、屠宰頭數最低、屠體重最輕', 's')], 'ochre', 'bx card')
    h.box(0, 486, 560, 154, [('秋冬', 't'), ('秋天屠宰頭數達高峰、第四季屠宰量最大、11 與 12 月肉豬供給充裕', 's')], 'sage', 'bx card')
    h.lab(620, 0, 180, '示意圖', 'lb tagp')
    return h.html()


def c6_3(s, img):
    """Lean hog futures on Nov 30, 2018: July 2019 about $84, about $26 above December 2018 (lower bar drawn at 58, gap labelled)."""
    h = Host(800, 500)
    base, k = 420, 4.0
    b1, b2 = 58, 84
    body = (f'<rect x="200" y="{base - b1*k:.1f}" width="150" height="{b1*k:.1f}" fill="#9EAE97"/>'
            f'<rect x="450" y="{base - b2*k:.1f}" width="150" height="{b2*k:.1f}" fill="{OCHRE}"/>'
            f'<line x1="120" y1="{base}" x2="700" y2="{base}" stroke="{LINE}" stroke-width="2"/>')
    t1, t2 = base - b2 * k, base - b1 * k
    body += f'<line x1="350" y1="{t2:.1f}" x2="440" y2="{t2:.1f}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 6"/>'
    body += (f'<defs><marker id="ah7" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible">'
             f'<path d="M0 0 L4 2 L0 4 Z" fill="{INK}"/></marker></defs>'
             f'<line x1="400" y1="{t2 - 8:.1f}" x2="400" y2="{t1 + 8:.1f}" stroke="{INK}" stroke-width="3" marker-end="url(#ah7)" marker-start="url(#ah7)"/>')
    h.svg(body, '長條圖：2018 年 11 月 30 日，2019 年 7 月合約約每百磅 84 美元，比 2018 年 12 月合約高出約 26 美元')
    h.lab(425, t1 - 46, 200, '約 84 美元', 'lb val c')
    h.lab(210, (t1 + t2) / 2 - 36, 180, '高出<br>約 26 美元', 'lb strong r')
    h.lab(175, base + 10, 200, '2018 年 12 月合約', 'lb nm24 c')
    h.lab(425, base + 10, 200, '2019 年 7 月合約', 'lb nm24 c')
    h.lab(0, 0, 800, '2018 年 11 月 30 日的瘦肉豬期貨（每百磅）', 'lb strong')
    return (f'<div class="vcol">{h.html()}<p class="cap2">12 月合約的長條只畫出相對高度，數字標的是兩者的差距。</p>'
            + source('伊利諾大學 farmdoc daily（2018）') + '</div>')


# ---------------- chapter 7 ----------------

def _csv(name):
    import csv, os
    return list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', name))))


def c7_1(s, img):
    """Contract card for HE, then a 12-month strip with the 8 contract months filled."""
    W_ = s['vw']
    cells = [('代號', 'HE'), ('每口', '40,000 磅'), ('報價單位', '每磅美分'),
             ('最小跳動', '每磅 0.00025 美元＝每口 10 美元'), ('每變動 1 美分', '每口 400 美元'), ('到期', '現金結算')]
    card = ''.join(f'<div class="spcell"><p class="spk2">{k}</p><p class="spv2">{v}</p></div>' for k, v in cells)
    months = {2, 4, 5, 6, 7, 8, 10, 12}
    cw = (W_ - 11 * 6) // 12
    strip = ''.join(f'<div class="mcell{" on" if m in months else ""}" style="width:{cw}px"><p class="mnum">{m}</p></div>' for m in range(1, 13))
    return (f'<div class="vcol"><div class="ccard"><p class="cch">瘦肉豬期貨</p><div class="ccgrid">{card}</div></div>'
            f'<p class="cap" style="margin-top:12px">合約月份（標色的 8 個月）</p><div class="mstrip">{strip}</div>'
            f'<p class="cap2">每個合約在該月第 10 個營業日中午 12:00 結束交易。</p>'
            + source('CME Group 合約規格與規則手冊第 152 章、CME 在 USDA AMS 的簡報（2021）') + '</div>')


def c7_2(s, img):
    """Live hog -> carcass at the standard yield 0.74; the same price written per carcass cwt and per live cwt."""
    W_ = s['vw']
    h = Host(W_, 200)
    bw = 230
    h.box(0, 40, bw, 120, [('活豬', 't'), ('活體重', 's')], 'paper2')
    h.box(W_ - bw, 40, bw, 120, [('屠體', 't'), ('屠體重', 's')], 'terra')
    h.conn(bw, 100, W_ - bw, 100, width=4)
    h.lab(bw + 10, 40, W_ - 2 * bw - 20, '標準屠宰率 0.74', 'lb strong c')
    k = (W_ - 260) / 60
    rows = (f'<div class="hbr"><p class="hbn" style="width:240px">每百磅屠體重</p><div class="hbb2" style="width:{round(60*k)}px;height:44px;background:{TERRA}"></div></div>'
            f'<p class="hbv3" style="margin-left:254px">60 美元</p>'
            f'<div class="hbr" style="margin-top:12px"><p class="hbn" style="width:240px">每百磅活體重</p><div class="hbb2" style="width:{round(44.40*k)}px;height:44px;background:{LINE}"></div></div>'
            f'<p class="hbv3" style="margin-left:254px">44.40 美元</p>')
    return (f'<div class="vcol">{h.html()}<p class="cap" style="margin-top:20px">同一個價格的兩種寫法：60 × 0.74 ＝ 44.40</p>'
            f'<div class="hbrs" style="width:auto;gap:4px">{rows}</div>'
            '<p class="cap2">合約以瘦肉率 51% 到 52% 的屠體為基準。</p>'
            + source('普渡大學 Swine Day 報告（1998）') + '</div>')


def c7_3(s, img):
    """The index formula as a three-step flow, then producer-sold head counts on 2026-11-27."""
    W_ = s['vw']
    h = Host(W_, 300)
    h.box(0, 0, W_, 64, [('頭數 × 平均屠體重 ＝ 總重量', 't')], 'paper2')
    h.box(0, 94, W_, 64, [('總重量 × 平均淨價 ＝ 總價值', 't')], 'paper2')
    h.box(0, 188, W_, 110, [('連續 2 天的總價值 ÷ 連續 2 天的總重量<br>＝ 指數', 't')], 'terra')
    h.conn(W_ // 2, 64, W_ // 2, 94)
    h.conn(W_ // 2, 158, W_ // 2, 188)
    rows = [('生產者賣出（總數）', 240769), ('依豬隻或豬肉市場公式計價', 130761), ('議價成交', 2536)]
    k = (W_ - 300 - 28 - 130) / 240769
    bars = ''.join(f'<div class="hbr"><p class="hbn" style="width:300px">{n}</p><div class="hbb2" style="width:{max(4, round(v*k))}px;background:{TERRA if i == 2 else LINE}"></div><p class="hbv2">{v:,} 頭</p></div>'
                   for i, (n, v) in enumerate(rows))
    return (f'<div class="vcol"><p class="cap">每一種成交方式先這樣算，再合併成指數</p>{h.html()}'
            f'<p class="cap" style="margin-top:8px">2026 年 11 月 27 日 LM_HG201 日報：生產者賣出的豬</p><div class="hbrs" style="width:auto;gap:8px">{bars}</div>'
            + source('CME 公告 SER-7740（2016）、USDA AMS 日報（2026）') + '</div>')


# ---------------- chapter 8 ----------------

def c8_1(s, img):
    """Inventory split (breeding vs market hogs) and market hogs by weight group on Sept 1, 2026."""
    W_ = s['vw']
    rows = _csv('market_hogs_by_weight_2026-09-01.csv')
    names = {'under 50 lb': '未滿 50 磅', '50-119 lb': '50–119 磅', '120-179 lb': '120–179 磅', '180 lb and over': '180 磅以上'}
    cols = ['#D9C9B6', '#C9A898', '#BE8270', TERRA]
    items = [(names[r['weight_group']], int(r['thousand_head']), c, f'{int(r["thousand_head"]):,}') for r, c in zip(rows, cols)]
    total = 587 + 6840
    bw = W_ - 4
    split = (f'<div class="split"><div style="width:{round(bw*587/total)}px;background:{SAGE}"></div><div style="width:{round(bw*6840/total)}px;background:{TERRA}"></div></div>')
    return (f'<div class="vcol"><p class="cap">全美 7,430 萬頭 ＝ 種豬 587 萬頭 ＋ 肉豬 6,840 萬頭</p>{split}'
            f'<p class="cap" style="margin-top:16px">肉豬依體重分組（千頭，2026 年 9 月 1 日）</p>'
            + _vbars(items, 210, 21866, colw=160, gap=16, small=True)
            + '<p class="cap2">越往右的組別越接近可宰的體重。</p>'
            + source('USDA NASS《生豬存欄報告》（2026 年 9 月）') + '</div>')


def c8_2(s, img):
    """The primal-cut picture (unlabelled) above the six primal yields."""
    W_ = s['vw']
    rows = _csv('cutout_primal_yields.csv')
    zh = {'Loin': '里肌', 'Ham': '後腿', 'Belly': '腹脇', 'Picnic': '前腿下段', 'Butt': '肩胛', 'Sparerib': '肋排'}
    bars = _hbars([(zh[r['primal']], float(r['percent_of_carcass']), f'{float(r["percent_of_carcass"]):.2f}%') for r in rows], 25.17, W_ - 280, namew=110)
    ih = 196
    return (f'<div class="vcol"><img class="vimg" src="{img("ch7-cuts.png")}" alt="一頭豬的側面，主要分切部位用不同顏色標出" style="width:{W_}px;height:{ih}px">'
            f'<p class="cap">六個主要部位占標準屠體的比例</p><div class="hbrs" style="width:auto;gap:12px">{bars}</div>'
            + source('USDA AMS《User's Guide to USDA's Pork Carcass Cutout》（2026 年 1 月）') + '</div>')


def c8_3(s, img):
    """Frozen hams and bellies at five month-ends; a visible break between Dec 2025 and Jul 2026."""
    W_ = s['vw']
    rows = _csv('cold_storage_hams_bellies.csv')
    h = Host(W_, 430)
    base, top, TR = 330, 170, 270
    k = TR / top
    gw, bwid = 112, 42
    xs = [20, 20 + gw + 70] + [20 + gw + 70 + gw * i for i in range(1, 4)]
    body = f'<line x1="0" y1="{base}" x2="{W_}" y2="{base}" stroke="{LINE}" stroke-width="2"/>'
    bx = xs[0] + gw + 24
    body += (f'<rect x="{bx - 6}" y="{base - 14}" width="34" height="28" fill="{PAPER}"/>'
             f'<line x1="{bx - 4}" y1="{base + 12}" x2="{bx + 8}" y2="{base - 12}" stroke="{INK}" stroke-width="2"/>'
             f'<line x1="{bx + 12}" y1="{base + 12}" x2="{bx + 24}" y2="{base - 12}" stroke="{INK}" stroke-width="2"/>')
    for x, r in zip(xs, rows):
        hm, bl = float(r['hams_million_lb']), float(r['bellies_million_lb'])
        body += f'<rect x="{x}" y="{base - hm*k:.1f}" width="{bwid}" height="{hm*k:.1f}" fill="{TERRA}"/>'
        body += f'<rect x="{x + bwid + 6}" y="{base - bl*k:.1f}" width="{bwid}" height="{bl*k:.1f}" fill="{OCHRE}"/>'
    h.svg(body, '分組直條圖：冷凍後腿與冷凍腹脇肉在 2025 年 12 月底和 2026 年 7 到 10 月底的庫存，兩段時間之間有斷開記號')
    dates = ['2025 年<br>12 月底', '2026 年<br>7 月底', '<br>8 月底', '<br>9 月底', '<br>10 月底']
    for x, r, d in zip(xs, rows, dates):
        hm, bl = float(r['hams_million_lb']), float(r['bellies_million_lb'])
        h.lab(x - 14, round(base - hm * k - 36), 70, f'{hm:.1f}', 'lb val24 c')
        h.lab(x + bwid - 8, round(base - bl * k - 36), 70, f'{bl:.1f}', 'lb val24 c')
        h.lab(x - 20, base + 10, gw + 10, d, 'lb ax c')
    leg = (f'<div class="legend2"><div class="sw2" style="background:{TERRA}"></div><p class="lgt">冷凍後腿（做火腿）</p>'
           f'<div class="sw2" style="background:{OCHRE}"></div><p class="lgt">冷凍腹脇肉（做培根）</p></div>')
    return (f'<div class="vcol"><p class="cap">月底冷凍庫存（百萬磅）</p>{leg}{h.html()}'
            + source('USDA NASS《冷藏庫存報告》（2026 年 1、9 月）及當月新聞引述') + '</div>')


# ---------------- chapter 9 ----------------

def c9_1(s, img):
    """Hog-corn ratio as a balance of value: one 60-dollar bar of hog = 15 stacked 4-dollar bushels of corn."""
    h = Host(800, 460)
    base, TR = 370, 320
    body = f'<rect x="120" y="{base - TR}" width="180" height="{TR}" fill="{TERRA}"/>'
    bh = TR / 15
    for i in range(15):
        body += f'<rect x="500" y="{base - (i+1)*bh + 2:.1f}" width="180" height="{bh - 4:.1f}" rx="3" fill="{OCHRE}"/>'
    body += f'<line x1="60" y1="{base}" x2="740" y2="{base}" stroke="{LINE}" stroke-width="2"/>'
    h.svg(body, '左邊一根長條是 100 磅活豬價值 60 美元，右邊 15 格每英斗 4 美元的玉米疊到同樣的 60 美元')
    h.lab(330, base - TR / 2 - 40, 140, '＝', 'lb big c')
    h.lab(70, base + 12, 280, '100 磅活豬<br>60 美元', 'lb nm24 c')
    h.lab(450, base + 12, 280, '15 英斗玉米<br>每英斗 4 美元', 'lb nm24 c')
    h.lab(620, 0, 180, '舉例的數字', 'lb tagp')
    return (f'<div class="vcol"><p class="cap">豬玉米比 ＝ 60 ÷ 4 ＝ 15</p>{h.html()}'
            + source('Pork Information Gateway《Understanding Hog Production and Price Cycles》') + '</div>')


def c9_2(s, img):
    """ISU farrow-to-finish profit per head incl. manure, Jan–Oct 2026; zero line; October negative."""
    W_ = s['vw']
    rows = _csv('isu_farrow_to_finish_2026.csv')
    v = [float(r['total_profit_per_head_incl_manure']) for r in rows]
    h = Host(W_, 430)
    xl, xr = 70, W_ - 10
    zero, k = 200, 5.2
    n = len(v); slot = (xr - xl) / n; bw = slot * 0.6
    body = ''
    for t in (-20, 20):
        body += f'<line x1="{xl}" y1="{zero - t*k:.1f}" x2="{xr}" y2="{zero - t*k:.1f}" stroke="{PAPER2}" stroke-width="2"/>'
    for i, x in enumerate(v):
        X = xl + slot * i + (slot - bw) / 2
        y = zero - max(x, 0) * k; hh = abs(x) * k
        col = SAGE if x < 0 else (OCHRE if i == 6 else TERRA)
        body += f'<rect x="{X:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{max(hh, 2):.1f}" fill="{col}"/>'
    body += f'<line x1="{xl}" y1="{zero}" x2="{xr}" y2="{zero}" stroke="{INK}" stroke-width="2"/>'
    h.svg(body, '直條圖：2026 年 1 到 10 月每頭豬損益，7 月最高 27.21 美元，10 月虧損 21.88 美元')
    for t in (-20, 0, 20):
        h.lab(0, round(zero - t * k - 17), 56, f'{t}' if t >= 0 else f'−{-t}', 'lb ax r')
    for i in range(n):
        h.lab(round(xl + slot * i + slot / 2 - 30), 360, 60, str(i + 1), 'lb ax c')
    h.lab(xl, 394, xr - xl, '出售月份（2026 年）', 'lb ax c')
    X7 = xl + slot * 6 + slot / 2
    h.lab(round(X7 - 70), round(zero - v[6] * k - 40), 140, f'7 月 {v[6]:.2f}', 'lb val24 c')
    X10 = xl + slot * 9 + slot / 2
    h.lab(round(X10 - bw / 2 - 168), zero + 24, 160, f'10 月 −{-v[9]:.2f}', 'lb val24 r')
    return (f'<div class="vcol"><p class="cap">一貫作業每頭豬損益（含糞肥收入，美元）</p>{h.html()}'
            '<p class="cap2">每頭總成本 166.68–176.76 美元，其中飼料 84.14–93.01 美元。</p>'
            + source('愛荷華州立大學 Estimated Returns to Farrow to Finish（2026）') + '</div>')


def c9_3(s, img):
    """Years (of 27, 1998–2024) in which the value of production covered each cost level."""
    items = [('高於營運成本', 27, TERRA, '27 年'), ('高於營運加持有成本', 19, '#C9A898', '19 年'), ('高於全部成本', 13, '#D9C9B6', '13 年')]
    return (f'<div class="vcol"><p class="cap">1998–2024 年，共 27 年：養豬產值高於各層成本的年數</p>'
            + _vbars(items, 320, 27, colw=210, gap=24)
            + source('美國農業部經濟研究局（USDA ERS）報告 ERR-361（2026）') + '</div>')


# ---------------- chapter 10 ----------------

def _vbars(items, track, top, colw=200, gap=40, fade=False, small=False):
    """items: (label, value, colour, value_text). Bars stand on one baseline; heights share one scale."""
    cols, labs = [], []
    for name, v, col, val in items:
        hpx = round(v / top * track)
        bg = f'linear-gradient(to top, {col} 70%, {col}00)' if fade else col
        cols.append(f'<div class="vbc" style="width:{colw}px"><p class="{'vbv vbsm' if small else 'vbv'}">{val}</p><div class="vbb" style="height:{hpx}px;width:{min(130, colw-40)}px;background:{bg}"></div></div>')
        labs.append(f'<p class="vbl2" style="width:{colw}px">{name}</p>')
    pad = ';padding-left:0' if small else ''
    return (f'<div class="vbt" style="height:{track + 56}px;gap:{gap}px{pad}">{"".join(cols)}</div>'
            f'<div class="vbls" style="gap:{gap}px{pad}">{"".join(labs)}</div>')


def c10_1(s, img):
    """PEDv timeline, then the June 2014 lean hog futures in April 2013 vs May 2014."""
    W_ = s['vw']
    h = Host(W_, 150)
    xs = [110, W_ // 2, W_ - 110]
    ev = [('2013 年春季', '首次在美國確診'), ('2014 年 5 月', '擴散到 29 個州'), ('2014 年 7 月', '活豬現貨將近每百磅 100 美元')]
    body = f'<line x1="20" y1="52" x2="{W_-20}" y2="52" stroke="{LINE}" stroke-width="3"/>'
    for i, x in enumerate(xs):
        body += f'<circle cx="{x}" cy="52" r="10" fill="{TERRA if i < 2 else OCHRE}" stroke="{PAPER}" stroke-width="3"/>'
    h.svg(body, '時間軸：2013 年春季首次確診，2014 年 5 月擴散到 29 個州，2014 年 7 月活豬現貨價格將近每百磅 100 美元')
    for x, (d, e) in zip(xs, ev):
        h.lab(x - 110, 0, 220, d, 'lb strong c')
        h.lab(x - 110, 72, 220, e, 'lb c')
    bars = _vbars([('2013 年 4 月', 0.90, '#D9A496', '約 0.90 美元'), ('2014 年 5 月', 1.20, TERRA, '約 1.20 美元')], 200, 1.20, colw=230, gap=60)
    return (f'<div class="vcol">{h.html()}<p class="cap" style="margin-top:16px">2014 年 6 月到期的瘦肉豬期貨（每磅）</p>{bars}'
            + source('愛荷華州立大學 CARD、伊利諾大學 farmdoc daily、普渡大學') + '</div>')


def c10_2(s, img):
    """China hog inventory 2018 vs 2019; US summer futures high vs cash high in spring 2019 (approximate levels)."""
    left = _vbars([('2018 年', 428, '#C9B9A6', '4.28 億頭'), ('2019 年', 310, TERRA, '3.10 億頭')], 260, 428, colw=150, gap=24, small=True)
    right = _vbars([('夏季期貨高點', 100, OCHRE, '超過 100 美元'), ('現貨高點', 82, '#8C7F70', '80 美元出頭')], 260, 100, colw=160, gap=24, fade=True, small=True)
    return (f'<div class="vcol"><div class="pair">'
            f'<div class="pane"><p class="cap">中國生豬存欄</p>{left}<p class="cap2">減少 1.18 億頭，將近 28%</p></div>'
            f'<div class="pane"><p class="cap">2019 年春季的美國（每百磅）</p>{right}<p class="cap2">高度是大約的位置，沒有確切數值</p></div>'
            f'</div>' + source('美國農業部經濟研究局（USDA ERS，ERR-326）、伊利諾大學 farmdoc daily') + '</div>')


def c10_3(s, img):
    """53.9% capacity ring; cutout $115 vs hog price $66 per cwt (week ending May 16, 2020) with the gap marked."""
    h = Host(800, 520)
    R, cx, cy, sw = 92, 120, 160, 34
    a = 2 * math.pi * 0.539
    x2 = cx + R * math.sin(a); y2 = cy - R * math.cos(a)
    body = (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{PAPER2}" stroke-width="{sw}"/>'
            f'<path d="M {cx} {cy-R} A {R} {R} 0 1 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{SAGE}" stroke-width="{sw}"/>')
    base, k = 470, 3.3
    bx = [(370, 115, TERRA), (560, 66, '#8C7F70')]
    for x, v, col in bx:
        body += f'<rect x="{x}" y="{base - v*k:.1f}" width="130" height="{v*k:.1f}" fill="{col}"/>'
    body += f'<line x1="330" y1="{base}" x2="790" y2="{base}" stroke="{LINE}" stroke-width="2"/>'
    t1, t2 = base - 115 * k, base - 66 * k
    body += f'<line x1="500" y1="{t1:.1f}" x2="736" y2="{t1:.1f}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 6"/>'
    body += f'<line x1="690" y1="{t2:.1f}" x2="736" y2="{t2:.1f}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 6"/>'
    body += f'<path d="M 728 {t1:.1f} L 744 {t1:.1f} M 736 {t1:.1f} L 736 {t2:.1f} M 728 {t2:.1f} L 744 {t2:.1f}" stroke="{INK}" stroke-width="3" fill="none"/>'
    h.svg(body, '左：產能利用率降到 53.9%；右：豬肉分切價值每百磅 115 美元，現貨豬價每百磅 66 美元，兩者之間標出價差')
    h.lab(30, cy - 36, 180, '53.9%', 'lb big2 c')
    h.lab(0, 290, 250, '美國豬肉加工業的產能利用率（2020 年 4 月 29 日）', 'lb c')
    h.lab(345, base - 115 * k - 44, 180, '115 美元', 'lb val c')
    h.lab(535, base - 66 * k - 44, 180, '66 美元', 'lb val c')
    h.lab(345, base + 10, 180, '豬肉分切價值', 'lb nm24 c')
    h.lab(535, base + 10, 180, '現貨豬價', 'lb nm24 c')
    h.lab(748, (t1 + t2) / 2 - 18, 52, '價差', 'lb strong')
    h.lab(330, 0, 470, '截至 2020 年 5 月 16 日那一週（每百磅）', 'lb strong')
    return (f'<div class="vcol">{h.html()}<p class="cap2">價差在 4 月初大約是每百磅 5 美元，最大的一週達到每百磅 51 美元。</p>'
            + source('美國農業部經濟研究局（USDA ERS）') + '</div>')


# ---------------- chapter 11 ----------------

def c11_1(s, img):
    """Who sells and who buys lean hog futures: farmer sells, packer buys, speculator takes either side."""
    h = Host(800, 560)
    h.box(0, 0, 800, 100, [('瘦肉豬期貨市場', 't'), ('每口 40,000 磅', 's')], 'paper2')
    BW, Y, BH = 230, 300, 200
    h.box(0, Y, BW, BH, [('養豬戶', 't'), ('手上有正在長大的肉豬', 's'), ('怕豬價下跌', 's')], 'sage')
    h.box(285, Y, BW, BH, [('投機者', 't'), ('手上沒有實體豬隻', 's'), ('承擔價格波動', 's')], 'ochre')
    h.box(570, Y, BW, BH, [('肉品加工廠', 't'), ('需要持續買豬屠宰', 's'), ('怕收購成本上漲', 's')], 'terra')
    h.conn(115, Y, 115, 100, color=SAGE_T)
    h.conn(400, Y, 400, 100, head='both', color=OCHRE_T)
    h.conn(685, 100, 685, Y, color=TERRA)
    h.lab(127, 150, 150, '賣出期貨<br>鎖定售價', 'lb strong')
    h.lab(412, 150, 160, '買進或賣出<br>兩個方向都承接', 'lb strong')
    h.lab(697, 150, 103, '買進期貨<br>鎖定成本', 'lb strong')
    return h.html()


def c11_2(s, img):
    """Schematic of the disaggregated Commitments of Traders report: four columns, long and short cells."""
    cols = [('生產者與<br>加工商', 'terra', '養豬戶與肉品加工廠的避險部位'), ('交換交易商', 'paper2', ''),
            ('管理資金', 'sage', '替客戶操作期貨的基金部位'), ('其他申報者', 'paper2', '')]
    out = []
    for name, tone, note in cols:
        hl = tone != 'paper2'
        cells = ''.join(f'<div class="cotc tone-{tone}{" hl" if hl else ""}"><p class="cotk">{k}</p></div>' for k in ('多單', '空單'))
        out.append(f'<div class="cotcol"><div class="coth tone-{tone}{" hl" if hl else ""}"><p class="cotn">{name}</p></div>{cells}<p class="cotx">{note}</p></div>')
    return (f'<div class="vcol"><p class="tag">示意圖</p>'
            f'<p class="cap">細分版交易人持倉報告：每週五公布，統計當週星期二收盤時的部位；瘦肉豬期貨達到 100 口就要申報</p>'
            f'<div class="cot">{"".join(out)}</div>'
            + source('美國商品期貨交易委員會（CFTC）、17 CFR § 15.03') + '</div>')


def c11_3(s, img):
    """Top 10 destinations' shares of 2025 US pork exports, and a 25.3% ring for exports as a share of production."""
    data = [('墨西哥', 40), ('日本', 14), ('南韓', 9), ('加拿大', 7), ('中國和香港', 5), ('哥倫比亞', 5),
            ('多明尼加', 4), ('澳洲', 3), ('宏都拉斯', 3), ('瓜地馬拉', 2)]
    rows = ''.join(f'<div class="hbr"><p class="hbn">{n}</p><div class="hbb2" style="width:{round(v/40*330)}px"></div><p class="hbv2">{v}%</p></div>' for n, v in data)
    R, c, sw = 70, 95, 26
    a = 2 * math.pi * 0.253
    x2 = c + R * math.sin(a); y2 = c - R * math.cos(a)
    ring = (f'<svg width="190" height="190" viewBox="0 0 190 190" aria-label="環形圖：出口占美國商業豬肉產量的 25.3%">'
            f'<circle cx="{c}" cy="{c}" r="{R}" fill="none" stroke="{PAPER2}" stroke-width="{sw}"/>'
            f'<path d="M {c} {c-R} A {R} {R} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{TERRA}" stroke-width="{sw}"/></svg>')
    side = (f'<div class="ringc"><div class="ringh">{ring}<p class="ringv">25.3%</p></div>'
            f'<p class="cap2c">出口占美國商業豬肉產量的比例（2025 年）</p></div>')
    return (f'<div class="vcol"><p class="cap">2025 年美國豬肉出口：各市場占總出口量的比例</p>'
            f'<div class="hbwrap"><div class="hbrs">{rows}</div>{side}</div>'
            + source('USDA ERS，Livestock, Dairy, and Poultry Outlook，2026 年 3 月') + '</div>')


VISUALS = {
    'c1-1': c1_1, 'c1-2': c1_2, 'c1-3': c1_3,
    'c2-1': c2_1, 'c2-2': c2_2, 'c2-3': c2_3,
    'c3-1': c3_1, 'c3-2': c3_2, 'c3-3': c3_3,
    'c4-1': c4_1, 'c4-2': c4_2, 'c4-3': c4_3,
    'c5-1': c5_1, 'c5-2': c5_2, 'c5-3': c5_3,
    'c6-1': c6_1, 'c6-2': c6_2, 'c6-3': c6_3,
    'c7-1': c7_1, 'c7-2': c7_2, 'c7-3': c7_3,
    'c8-1': c8_1, 'c8-2': c8_2, 'c8-3': c8_3,
    'c9-1': c9_1, 'c9-2': c9_2, 'c9-3': c9_3,
    'c10-1': c10_1, 'c10-2': c10_2, 'c10-3': c10_3,
    'c11-1': c11_1, 'c11-2': c11_2, 'c11-3': c11_3,
}

# chapter opener illustrations (used only when the file has been uploaded)
OPENER_IMG = {1: ('ch1-feed.png', '玉米、黃豆和一勺豆粕放在飼料槽旁'),
              2: ('ch2-three-animals.png', '一隻肉雞、一頭肉豬和一頭肉牛並排站著'),
              3: ('ch3-stockyard.png', '1900 年前後芝加哥的牲畜圍欄和磚造交易所大樓'),
              4: ('ch4-farrowing.png', '母豬躺在稻草上哺育一窩仔豬'),
              5: ('ch5-barn.png', '玉米田裡的現代肉豬肥育舍和飼料桶'),
              9: ('ch9-scale.png', '天平一邊是一頭豬，另一邊是玉米和豆粕的袋子'),
              10: ('ch10-plant.png', '豬肉加工廠外排隊等候的運豬卡車'),
              11: ('ch11-people.png', '養豬戶、肉品加工廠經理和期貨交易員')}

# names pinned under the animals of an opener picture: (centre x as a fraction of the width, top as a fraction of the height, text)
OPENER_MULTI = {6: [('ch6-grill.png', '夏天炭火烤架上的豬排和肋排', '夏天的烤肉'), ('ch6-ham.png', '聖誕節裝飾冬青的蜜汁火腿', '冬天節日的火腿')]}

OPENER_LABELS = {2: [(0.116, 0.81, '肉雞'), (0.355, 0.81, '豬'), (0.68, 0.81, '肉牛')],
                 11: [(0.224, 0.895, '養豬戶'), (0.504, 0.895, '肉品加工廠'), (0.781, 0.895, '投機者')]}
