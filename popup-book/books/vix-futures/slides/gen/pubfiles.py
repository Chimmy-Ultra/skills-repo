"""Write /tmp/files.json (deck.json, deck.css, all slides in order) and /tmp/remove.json (live files no longer in order).
Live set is kept in gen/live.json; run with --commit after a successful publish."""
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
order = json.load(open(f'{R}/project/deck.json'))['order']
live = json.load(open(f'{H}/live.json'))
if '--commit' in sys.argv:
    json.dump(order, open(f'{H}/live.json', 'w')); os.system(f'rm -rf /tmp/snap && cp -r {R}/project /tmp/snap'); print('committed', len(order)); sys.exit()
files = [{'as': 'project/deck.json', 'path': f'{R}/project/deck.json'}, {'as': 'project/deck.css', 'path': f'{R}/project/deck.css'}] + \
        [{'as': f'project/slides/{i}.html', 'path': f'{R}/project/slides/{i}.html'} for i in order
         if not os.path.exists(f'/tmp/snap/slides/{i}.html') or open(f'/tmp/snap/slides/{i}.html').read() != open(f'{R}/project/slides/{i}.html').read()]
rm = [f'project/slides/{i}.html' for i in live if i not in order]
print(json.dumps(files, ensure_ascii=False)); print('REMOVE', json.dumps(rm)); print(len(order))
