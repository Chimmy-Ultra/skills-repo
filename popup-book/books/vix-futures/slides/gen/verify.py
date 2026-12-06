"""Check the built project against the content: every sentence, formula, number present; no raw TeX;
asides use <br>; svg size and element caps."""
import os, re, sys, glob, html
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from content import parse
from rich import sym
ROOT = os.path.dirname(HERE); P = f'{ROOT}/project/slides'
MAXCH = 12


def plain(h):
    h = re.sub(r'<aside>.*?</aside>', '', h, flags=re.S)
    h = re.sub(r'<svg.*?</svg>', ' ', h, flags=re.S)
    return re.sub(r'\s+', '', html.unescape(re.sub(r'<[^>]+>', '', h)))


def norm(t):
    return re.sub(r'\s+', '', html.unescape(re.sub(r'<[^>]+>', '', sym(t))))


cover, outline, chapters, _ = parse()
files = {os.path.basename(f)[:-5]: open(f).read() for f in glob.glob(f'{P}/*.html')}
bad = 0
for ch in chapters:
    if ch['n'] > MAXCH: continue
    if ch.get('v2'):
        for s in ch['slides']:
            ids = [k for k in files if k == s['id'] or re.fullmatch(re.escape(s['id']) + r'-\d+', k)]
            H = ''.join(files[k] for k in sorted(ids)); T = plain(H)
            need = [s['title'], s['plain']] + s['text'] + [x for l in s['lines'] for x in (l['act'], l['why'])]
            texs = s['have'] + s['got'] + [t for l in s['lines'] for t in l['tex']]
            for t in need:
                for p in [t.replace('$', '')]:
                    q = re.sub(r'\s+', '', p.replace('`', ''))
                    if q and q not in T: print('MISSING', s['id'], p[:50]); bad += 1
            for t in texs:
                lab = t.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')
                if not any(f'{a}="{lab}{c}"' in H for a in ('aria-label', 'alt') for c in ('', ' (continued)')): print('FORMULA MISSING', s['id'], t[:50]); bad += 1
            for en, zh in s['terms']:
                if html.escape(en, quote=False) not in H: print('TERM', s['id'], en); bad += 1
        H0 = files.get(f'ch{ch["n"]}', '')
        if ch['goal_tex'] and f'="{ch["goal_tex"]}"' not in H0.replace('&amp;', '&'): print('GOAL FORMULA MISSING'); bad += 1
        continue
    for s in ch['slides']:
        ids = [k for k in files if k == s['id'] or re.fullmatch(re.escape(s['id']) + r'-\d+', k)]
        H = ''.join(files[k] for k in sorted(ids))
        T = plain(H)
        need = [s['title'], s['goal'], s['check'], s['src']] + s['text']
        for st in s['steps']:
            need += [st['title'], st['expl']] + [c for r in st['table'] for c in r]
        for t in need:
            if not t: continue
            parts = re.split(r'\$[^$]+\$', t)
            for p in parts:
                if norm(p) and norm(p) not in T:
                    print('MISSING', s['id'], p[:60]); bad += 1
        for t in re.findall(r'\$([^$]+)\$', ' '.join(need)) + [x for st in s['steps'] for x in st['tex']]:
            lab = t.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')
            if not any(f'{a}="{lab}{c}"' in H for a in ('aria-label', 'alt') for c in ('', ' (continued)')):
                print('FORMULA MISSING', s['id'], t[:60]); bad += 1
        if s['terms']:
            for en, zh in s['terms']:
                if html.escape(f'{en}｜{zh}', quote=False) not in H:
                    print('TERM MISSING', s['id'], en); bad += 1
for k, h in files.items():
    t = plain(h)
    if '$' in t or re.search(r'\\[a-zA-Z]+', t) or '數值檢查' in h:
        print('RAW TEX', k); bad += 1
    a = re.findall(r'<aside>(.*?)</aside>', h, re.S)
    if a and ('\n' in a[0] or (a[0].count('<br>') == 0)):
        print('ASIDE', k); bad += 1
    for sv in re.findall(r'<svg.*?</svg>', h, re.S):
        if len(sv.encode()) > 52000: print('SVG TOO BIG', k, len(sv)); bad += 1
        if '<text' in sv: print('TEXT IN SVG', k); bad += 1
        w = re.search(r'width="([\d.]+)" height="([\d.]+)" viewBox="0 0 ([\d.]+) ([\d.]+)"', sv)
        if not w or w.group(1) != w.group(3) or w.group(2) != w.group(4): print('VIEWBOX', k, sv[:120]); bad += 1
    n = len(re.findall(r'<(p|div|h1|h2|h3|svg|table|tr|td|th|hr|img|ul|li|x-[a-z]+)\b', h))
    if n > 200: print('ELEMENTS', k, n); bad += 1
    for m in re.finditer(r'<div[^>]*class="host"[^>]*>(.*?)</div>(?=</div>|<p class="cap"|<div class="legend"|$)', h, re.S):
        pass
print('checked', len(files), 'slides;', bad, 'problems')
