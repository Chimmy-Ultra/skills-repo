"""Expand fact ids (F7-1 …) in Gemini's 來源 lines into full source lines taken from facts/*.md."""
import re, sys

def load_facts(paths):
    facts = {}; prev_url = None
    for p in paths:
        for line in open(p, encoding='utf-8'):
            m = re.match(r'^(F\d+-\d+)(（[^）]*）)?｜(.*)$', line.strip())
            if not m: continue
            fid, tag, rest = m.group(1), m.group(2) or '', m.group(3)
            parts = rest.split('｜')
            zh = parts[0]; tail = '｜'.join(parts[1:])
            srcs = []
            if '計算' in tag or '舉例' in tag:
                base = re.findall(r'F\d+-\d+', tail)
                facts[fid] = {'zh': zh, 'srcs': [], 'base': base}
                continue
            tail = tail.replace('同上', prev_url or '同上', 1) if tail.startswith('同上') else tail
            segs = re.split(r'；(?=https?://)', tail)
            for seg in segs:
                sp = seg.split('｜')
                url = sp[0].strip()
                quote = sp[1].strip() if len(sp) > 1 else ''
                date = sp[2].strip() if len(sp) > 2 else ''
                srcs.append((url, quote, date))
            prev_url = srcs[0][0]
            facts[fid] = {'zh': zh, 'srcs': srcs, 'base': []}
    return facts

def expand(text, facts):
    out = []; in_src = False; seen = []; unknown = []
    def flush():
        for s in seen: out.append('- ' + '｜'.join(x for x in s if x))
        seen.clear()
    for line in text.split('\n'):
        if line.startswith('來源'):
            in_src = True; out.append('來源：'); continue
        if in_src:
            ids = re.findall(r'F\d+-\d+', line)
            if ids and line.strip().startswith('-'):
                for fid in ids:
                    f = facts.get(fid)
                    if not f: unknown.append(fid); continue
                    todo = f['srcs'] or [s for b in f['base'] for s in facts.get(b, {'srcs': []})['srcs']]
                    for s in todo:
                        if s not in seen: seen.append(s)
                continue
            flush(); in_src = False
        out.append(line)
    flush()
    return '\n'.join(out), unknown

if __name__ == '__main__':
    facts = load_facts(sys.argv[2:])
    txt, unk = expand(open(sys.argv[1], encoding='utf-8').read(), facts)
    sys.stdout.write(txt)
    if unk: sys.stderr.write('UNKNOWN IDS: %s\n' % unk)
