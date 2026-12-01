import json,sys
F='/home/claude/natgas-deck/project/deck.json'
def add(ids, key, desc):
    d=json.load(open(F))
    for i in ids:
        if i not in d['order']: d['order'].append(i)
    d['sections'][key]={'description':desc,'start':ids[0]}
    json.dump(d,open(F,'w'),ensure_ascii=False,separators=(',',':'))
    print(len(d['order']),'slides')
if __name__=='__main__':
    add(sys.argv[1].split(','),sys.argv[2],sys.argv[3])
