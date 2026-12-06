"""Parse content/part*.md into Python data. Format: see the header of content/part1.md."""
import os, re, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
V2_CHAPTERS = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}
FIELD = re.compile(r'^(類型|目標|步驟|文|圖|檢查|術語|來源|表)(（[^）]*）)?：(.*)$')


def table(lines):
    rows = []
    for l in lines:
        l = l.strip()
        if not l.startswith('|'):
            continue
        cells = [c.strip() for c in l.strip('|').split('|')]
        if all(re.fullmatch(r':?-+:?', c) for c in cells if c) and any(cells):
            continue
        rows.append(cells)
    return rows


def parse_steps(lines):
    steps, cur, mode = [], None, None
    for l in lines:
        m = re.match(r'^(\d+)\.\s+\*\*(.+?)\*\*\s*$', l)
        if m:
            cur = {'n': int(m.group(1)), 'title': m.group(2), 'tex': [], 'expl': '', 'table': []}
            steps.append(cur); mode = None
            continue
        s = l.strip()
        if cur is None or not s:
            continue
        if s.startswith('tex:'):
            cur['tex'].append(s[4:].strip()); mode = None
        elif s.startswith('說明：'):
            cur['expl'] = s[3:].strip(); mode = 'expl'
        elif s.startswith('表：'):
            mode = 'table'
        elif mode == 'table' and s.startswith('|'):
            cur['table'].append(s)
        elif mode == 'expl':
            cur['expl'] += s
    for st in steps:
        st['table'] = table(st['table'])
    return steps


def parse_slide(sid, title, lines):
    s = {'id': sid, 'title': title, 'kind': '', 'goal': '', 'steps': [], 'text': [], 'fig': [], 'check': '',
         'terms': [], 'src': '', 'data': []}
    fields, cur = [], None
    for l in lines:
        m = FIELD.match(l)
        if m:
            cur = [m.group(1), m.group(3).strip(), []]
            fields.append(cur)
        elif cur is not None:
            cur[2].append(l)
    for name, first, rest in fields:
        if name == '類型': s['kind'] = first
        elif name == '目標': s['goal'] = first
        elif name == '步驟': s['steps'] = parse_steps(rest)
        elif name == '文': s['text'] = [l.strip()[2:].strip() for l in rest if l.strip().startswith('- ')]
        elif name == '圖': s['fig'] = [first] + [l for l in rest if l.strip()]
        elif name == '檢查': s['check'] = first
        elif name == '術語':
            for l in rest:
                l = l.strip()
                if l.startswith('- ') and '｜' in l:
                    en, zh = l[2:].split('｜', 1)
                    s['terms'].append((en.strip(), zh.strip()))
        elif name == '來源': s['src'] = first
        elif name == '表': s['data'] = table(rest)
    return s


def parse(paths=None):
    paths = paths or [f'{ROOT}/content/part1.md']   # part2.md is no longer read: chapters 6-12 come from content/v2
    cover, outline, chapters, closing = {}, {}, [], None
    for p in paths:
        txt = open(p, encoding='utf-8').read()
        for blk in re.split(r'^(?=## )', txt, flags=re.M):
            head = blk.split('\n', 1)[0]
            body = blk.split('\n')[1:]
            if head.startswith('## 封面'):
                for l in body:
                    m = re.match(r'^(標題|副標題|小字)：(.+)$', l)
                    if m: cover[m.group(1)] = m.group(2).strip()
            elif head.startswith('## 大綱'):
                for l in body:
                    m = re.match(r'^標題：(.+)$', l)
                    if m: outline['title'] = m.group(1).strip()
                outline['rows'] = table(body)
            elif re.match(r'^## ch\d+｜', head):
                m = re.match(r'^## ch(\d+)｜(.+)$', head)
                ch = {'n': int(m.group(1)), 'name': m.group(2).strip(), 'q': '', 'slides': []}
                pre = blk.split('\n### ')[0]
                mq = re.search(r'^問題：(.+)$', pre, re.M)
                ch['q'] = mq.group(1).strip() if mq else ''
                for sb in re.split(r'^(?=### )', blk, flags=re.M)[1:]:
                    sl = sb.split('\n')
                    ms = re.match(r'^### (c[\w-]+)｜(.+)$', sl[0])
                    ch['slides'].append(parse_slide(ms.group(1), ms.group(2).strip(), sl[1:]))
                chapters.append(ch)
            elif head.startswith('## 收尾') or head.startswith('## 結尾'):
                closing = {'head': head[3:].strip(), 'lines': [l for l in body if l.strip() and not l.startswith('---')]}
    import os as _os
    from content_v2 import parse_chapter
    have = {ch['n'] for ch in chapters}
    for n in sorted(V2_CHAPTERS):
        if n not in have and _os.path.exists(f'{ROOT}/content/v2/ch{n}.md'):
            chapters.append({'n': n})
    chapters.sort(key=lambda c: c['n'])
    for i, ch in enumerate(chapters):
        v2 = f'{ROOT}/content/v2/ch{ch["n"]}.md'
        if ch['n'] in V2_CHAPTERS and _os.path.exists(v2):
            chapters[i] = parse_chapter(v2)
            if chapters[i].get('closing'):
                closing = chapters[i]['closing']
    return cover, outline, chapters, closing


if __name__ == '__main__':
    import json
    c, o, chs, cl = parse()
    print(c, o)
    for ch in chs:
        print(ch['n'], ch['name'], ch['q'])
        for s in ch['slides']:
            tl = sum(len(t) for t in s['text']); el = sum(len(x['expl']) for x in s['steps'])
            print(' ', s['id'], s['kind'], len(s['steps']), 'text', tl, 'expl', el, 'fig', len(s['fig']), 'chk', len(s['check']), 'terms', len(s['terms']), 'tbl', [len(x['table']) for x in s['steps']], len(s['data']))
