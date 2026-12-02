"""Helpers for drawn step-card slides: TeX formulas as SVG, mini diagrams with pinned labels, cards, slide shell."""
import json, subprocess, itertools
ROOT='/home/claude/natgas-deck/project'
BLUE='#054570'; AMB='#E8A33D'; GREY='#8A9BAD'; RULE='#C9D3DD'; PAPER='#F3F5F7'; INK='#0B2540'; ICE='#C9DCEA'
_ctr=itertools.count()
def tex(items):
    out=json.loads(subprocess.run(['node','/tmp/mj/tex2svg.js'],input=json.dumps(items),capture_output=True,text=True,check=True).stdout)
    return [s.replace('MJX-',f'MJ{next(_ctr)}x-') for s in out]
def ml(x,y,w,t,cls='',extra=''):
    return f'<p class="ml {cls}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px{extra}">{t}</p>'
def mini(body,aria,labels,W=362,H=240):
    assert len(labels)<=23, len(labels)
    return f'<div class="mini" style="width:{W}px;height:{H}px"><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-label="{aria}">{body}</svg>{"".join(labels)}</div>'
def card(n,t,m,forms,x,wide=False):
    return f'<div class="stp{" w3" if wide else ""}"><div class="sth"><p class="stn">{n}</p><p class="stt">{t}</p></div>{m}<div class="stf">{"".join(forms)}</div><p class="stx">{x}</p></div>'
def slide(sid,eyebrow,foot,title,goal,cards,notes,tag=True):
    t='<p class="tag">SVG version · waiting for your OK</p>\n' if tag else ''
    return f'''<section id="{sid}">
<p class="eyebrow">{eyebrow}</p>
<h2 class="title">{title}</h2>
{t}<p class="goal">Goal: {goal}</p>
<div class="steps">{"".join(cards)}</div>
<div class="foot"><p>{foot}</p><p class="pg"></p></div>
<aside>{notes}</aside>
</section>
'''
def place_after(sid,after):
    d=json.load(open(f'{ROOT}/deck.json'))
    o=[x for x in d['order'] if x!=sid]; i=o.index(after)+1
    d['order']=o[:i]+[sid]+o[i:]
    json.dump(d,open(f'{ROOT}/deck.json','w'),ensure_ascii=False,indent=1)
def write(sid,html): open(f'{ROOT}/slides/{sid}.html','w').write(html)
