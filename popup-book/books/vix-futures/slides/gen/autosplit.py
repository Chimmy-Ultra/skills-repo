"""Measure every derivation slide unsplit in a headless browser, then choose where to split
(content must end above y=920) and write gen/splits.json. Usage: python3 gen/autosplit.py"""
import json, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT = 920
subprocess.run(['python3', f'{HERE}/build.py', '--nosplit'], check=True, capture_output=True)
subprocess.run(['bash', '/tmp/pvv/measure.sh'], check=True)
out = {}
for r in json.load(open('/tmp/pvv/measure.json')):
    counts, cur, used = [], 0, r['head']
    n = len(r['steps'])
    for i, h in enumerate(r['steps']):
        need = h + (r['tail'] if i == n - 1 else 0)
        body = used - r['head'] + h
        if cur and (r['head'] + max(body, r['fig']) + (r['tail'] if i == n - 1 else 0) > LIMIT):
            counts.append(cur); cur, used = 0, r['head']
        cur += 1; used += h
    counts.append(cur)
    total = r['head'] + sum(r['steps']) + r['tail']
    print(r['id'], 'total', round(total), 'fig', round(r['fig']), counts)
    if len(counts) > 1:
        out[r['id']] = counts
GAP2, HAVE2 = 10, 110
for r in json.load(open('/tmp/pvv/measure2.json')):
    lim = LIMIT - r['src']
    tail = sum(GAP2 + x for x in (r['got'], r['plain']) if x)
    counts, cur = [], 0
    used = r['head'] + (r['have'] + GAP2 if r['have'] else 0)
    n = len(r['lines'])
    for i, h in enumerate(r['lines']):
        need = h + GAP2 + (tail if i == n - 1 else 0)
        if cur and used + need > lim:
            counts.append(cur); cur, used = 0, r['head'] + HAVE2 + GAP2
        cur += 1; used += h + GAP2
    counts.append(cur)
    total = r['head'] + (r['have'] + GAP2 if r['have'] else 0) + sum(h + GAP2 for h in r['lines']) + tail
    print(r['id'], 'v2 total', round(total), 'limit', lim, counts)
    if len(counts) > 1:
        out[r['id']] = counts
json.dump(out, open(f'{HERE}/splits.json', 'w'), indent=1)
subprocess.run(['python3', f'{HERE}/build.py'], check=True)
