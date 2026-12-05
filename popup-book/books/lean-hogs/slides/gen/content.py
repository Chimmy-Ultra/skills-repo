"""Parse content/outline.md and content/deck.md into plain Python data.

deck.md format (one block per chapter):
## 第 N 章　章名
本章要回答：問句
### 頁標題
內文：...
圖：...
術語：
- english｜/ipa/｜詞性｜中文
來源：
- url｜"quote"｜date
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def parse_outline(path=f'{ROOT}/content/outline.md'):
    txt = open(path, encoding='utf-8').read()
    cover = {}
    m = re.search(r'標題：(.+)', txt); cover['title'] = m.group(1).strip()
    m = re.search(r'副標：(.+)', txt); cover['subtitle'] = m.group(1).strip()
    parts = []
    for pm in re.finditer(r'^## (第.部分)\s*(.+)$', txt, re.M):
        parts.append({'label': pm.group(1), 'name': pm.group(2).strip(), 'chapters': []})
    cur = None
    for line in txt.splitlines():
        pm = re.match(r'^## (第.部分)', line)
        if pm:
            cur = next(p for p in parts if p['label'] == pm.group(1))
            continue
        if line.startswith('# '):
            cur = None
        cm = re.match(r'^(\d+)\.\s*(.+?)｜(.+)$', line)
        if cm and cur is not None:
            cur['chapters'].append({'n': int(cm.group(1)), 'name': cm.group(2).strip(), 'q': cm.group(3).strip()})
    return cover, parts


def parse_deck(path=f'{ROOT}/content/deck.md'):
    txt = open(path, encoding='utf-8').read()
    chapters = []
    for cblock in re.split(r'^(?=## 第)', txt, flags=re.M):
        cm = re.match(r'## 第\s*(\d+)\s*章\s*(.+)', cblock)
        if not cm:
            continue
        ch = {'n': int(cm.group(1)), 'name': cm.group(2).strip(), 'slides': []}
        qm = re.search(r'本章要回答：(.+)', cblock)
        ch['q'] = qm.group(1).strip() if qm else ''
        for k, sblock in enumerate(re.split(r'^(?=### )', cblock, flags=re.M)[1:], 1):
            s = {'id': f"c{ch['n']}-{k}", 'title': sblock.splitlines()[0][4:].strip()}
            body = re.search(r'^內文：(.+)$', sblock, re.M)
            s['body'] = body.group(1).strip() if body else ''
            fig = re.search(r'^圖：(.+)$', sblock, re.M)
            s['fig'] = fig.group(1).strip() if fig else ''
            terms = []
            tm = re.search(r'^術語：\n((?:- .+\n?)+)', sblock, re.M)
            if tm:
                for line in tm.group(1).strip().splitlines():
                    f = [x.strip() for x in line[2:].split('｜')]
                    if len(f) == 4:
                        terms.append({'en': f[0], 'ipa': f[1], 'pos': f[2], 'zh': f[3]})
            s['terms'] = terms
            srcs = []
            sm = re.search(r'^來源：\n((?:- .+\n?)+)', sblock, re.M)
            if sm:
                for line in sm.group(1).strip().splitlines():
                    srcs.append(line[2:].split('｜')[0].strip())
            s['sources'] = srcs
            ch['slides'].append(s)
        chapters.append(ch)
    return sorted(chapters, key=lambda c: c['n'])


def sentences(body):
    """Split 內文 into sentences at 。 without changing a single character."""
    out = re.findall(r'[^。]+。?', body)
    assert ''.join(out) == body
    return [x for x in out if x.strip()]


if __name__ == '__main__':
    c, p = parse_outline()
    print(c)
    for part in p:
        print(part['label'], part['name'], [x['n'] for x in part['chapters']])
    for ch in parse_deck():
        print(ch['n'], ch['name'], [(s['id'], s['title'], len(s['body']), len(s['terms'])) for s in ch['slides']])
