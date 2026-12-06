"""Parse content/v2/chN.md (v2 grammar: 終點/標, 推導 with 手上有/行/得到/白話, 圖解)."""
import re

FIELD = re.compile(r'^(類型|手上有|行|得到|白話|文|圖|術語|來源)：(.*)$')


def _tex_lines(lines):
    return [l.strip()[4:].strip() for l in lines if l.strip().startswith('tex:')]


def parse_lines(lines):
    out, cur = [], None
    for l in lines:
        m = re.match(r'^(\d+)\.\s+動作：(.+)$', l)
        if m:
            cur = {'n': int(m.group(1)), 'act': m.group(2).strip(), 'tex': [], 'why': ''}
            out.append(cur); continue
        s = l.strip()
        if cur is None or not s:
            continue
        if s.startswith('tex:'):
            cur['tex'].append(s[4:].strip())
        elif s.startswith('為什麼：'):
            cur['why'] = s[4:].strip()
    return out


def parse_slide(sid, title, lines):
    s = {'id': sid, 'title': title, 'kind': '', 'have': [], 'lines': [], 'got': [], 'plain': '', 'text': [],
         'fig': '', 'terms': [], 'src': '', 'v2': True,
         # compatibility with the v1 build code
         'goal': '', 'steps': [], 'check': '', 'data': []}
    fields, cur = [], None
    for l in lines:
        m = FIELD.match(l)
        if m:
            cur = [m.group(1), m.group(2).strip(), []]; fields.append(cur)
        elif cur is not None:
            cur[2].append(l)
    for name, first, rest in fields:
        if name == '類型': s['kind'] = first
        elif name == '手上有': s['have'] = _tex_lines(rest)
        elif name == '行': s['lines'] = parse_lines(rest)
        elif name == '得到': s['got'] = _tex_lines(rest)
        elif name == '白話': s['plain'] = first
        elif name == '文': s['text'] = [l.strip()[2:].strip() for l in rest if l.strip().startswith('- ')]
        elif name == '圖':
            s['fig'] = ' '.join([first] + [l.strip() for l in rest if l.strip()])
            s['figlines'] = [l.strip() for l in rest if l.strip().startswith('|')]
        elif name == '術語':
            for l in rest:
                l = l.strip()
                if l.startswith('- ') and '｜' in l:
                    en, zh = l[2:].split('｜', 1); s['terms'].append((en.strip(), zh.strip()))
        elif name == '來源': s['src'] = first
    return s


def parse_chapter(path):
    txt = open(path, encoding='utf-8').read()
    blk = txt[txt.index('\n## ch') + 1:]
    closing = None
    mcl = re.search(r'^## 結尾頁', blk, re.M)
    if mcl:
        cl = blk[mcl.start():]; blk = blk[:mcl.start()]
        closing = {'title': re.search(r'^標題：(.+)$', cl, re.M).group(1).strip(),
                   'items': re.findall(r'^\d+\.\s*(.+?)（(.+?)）\s*$', cl, re.M)}
    head = blk.split('\n', 1)[0]
    m = re.match(r'^## ch(\d+)｜(.+)$', head)
    ch = {'n': int(m.group(1)), 'name': m.group(2).strip(), 'q': '', 'goal_tex': '', 'legend': [], 'slides': [], 'v2': True, 'closing': closing}
    pre = blk.split('\n### ')[0]
    ch['q'] = re.search(r'^問題：(.+)$', pre, re.M).group(1).strip()
    tl = _tex_lines(pre.split('\n'))
    ch['goal_tex'] = tl[0] if tl else ''
    m1 = re.search(r'^一句話：(.+)$', pre, re.M)
    ch['oneline'] = m1.group(1).strip() if m1 else ''
    for l in pre.split('\n'):
        mm = re.match(r'^\s*-\s*`(.+?)`｜(.+)$', l)
        if mm:
            ch['legend'].append((mm.group(1), mm.group(2).strip()))
    for sb in re.split(r'^(?=### )', blk, flags=re.M)[1:]:
        sl = sb.split('\n')
        ms = re.match(r'^### (c[\w-]+)｜(.+)$', sl[0])
        ch['slides'].append(parse_slide(ms.group(1), ms.group(2).strip(), sl[1:]))
    return ch


if __name__ == '__main__':
    import json, sys
    ch = parse_chapter(sys.argv[1])
    print(ch['n'], ch['name'], ch['q'], ch['goal_tex'], ch['legend'])
    for s in ch['slides']:
        print(s['id'], s['kind'], len(s['have']), [(l['act'][:12], len(l['tex'])) for l in s['lines']], len(s['got']), bool(s['plain']), len(s['text']), len(s['fig']), s['terms'])
