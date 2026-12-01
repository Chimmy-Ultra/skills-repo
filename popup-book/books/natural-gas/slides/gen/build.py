import html as H, json, os
ROOT='/home/claude/natgas-deck/project'
BLOB=json.load(open('/home/claude/natgas-deck/gen/blobs.json')) if os.path.exists('/home/claude/natgas-deck/gen/blobs.json') else {}
CH={2:'Supply',3:'Demand',4:'Storage',5:'The Curve',6:'Basis and the World',7:'Weather and Volatility',8:'Episodes',9:'Who Trades It'}

def foot(ch): return f'<div class="foot"><p>Natural Gas · {ch} {CH[ch]}</p><p class="pg"></p></div>'
def eyebrow(ch): return f'<p class="eyebrow">Chapter {ch} · {CH[ch]}</p>'
def ps(items, lead=None):
    out=''
    if lead: out+=f'<p class="lead">{lead}</p>'
    for it in items:
        if isinstance(it,list): out+='<ul>'+''.join(f'<li>{x}</li>' for x in it)+'</ul>'
        elif isinstance(it,dict) and 'note' in it: out+=f'<div class="note"><p>{it["note"]}</p></div>'
        elif isinstance(it,dict) and 'table' in it: out+=table(it['table'],it.get('w'))
        elif isinstance(it,dict) and 'html' in it: out+=it['html']
        else: out+=f'<p>{it}</p>'
    return out
def table(rows,w=None):
    h='<table class="tbl">'
    for i,r in enumerate(rows):
        tag='th' if i==0 else 'td'
        cells=''.join(f'<{tag}{(" style=\"width:%s\"" % w[j]) if (i==0 and w and j<len(w) and w[j]) else ""}>{c}</{tag}>' for j,c in enumerate(r))
        h+=f'<tr>{cells}</tr>'
    return h+'</table>'
def img(key,alt,h,credit=None,w=660):
    s=f'<img src="{BLOB[key]}" alt="{H.escape(alt)}" style="height:{h}px">'
    if credit: s+=f'<p class="credit">{credit}</p>'
    return s
def opener(ch, sid, sub, bgkey, alt, notes):
    return f'''<section id="{sid}" class="dark" data-transition="fade">
<img class="bg" src="{BLOB[bgkey]}" alt="{H.escape(alt)}">
<div class="scrim"></div>
<div class="opener">
<p class="eyebrow">Chapter {ch}</p>
<h1>{CH[ch]}</h1>
<p class="sub">{sub}</p>
</div>
<aside>{notes}</aside>
</section>
'''
def content(ch,sid,title,left,right,notes,mode='fig'):
    """mode: fig (940 + 660 fig), side (940 + 660 text), chart (620 narrow + 980 chart), wide (full width left only)"""
    if mode=='fig': L,R=f'<div class="txt">{left}</div>',f'<div class="fig">{right}</div>'
    elif mode=='side': L,R=f'<div class="txt">{left}</div>',f'<div class="side">{right}</div>'
    elif mode=='chart': L,R=f'<div class="narrow">{left}</div>',f'<div class="chartcol">{right}</div>'
    elif mode=='rchart': L,R=f'<div class="chartcol">{left}</div>',f'<div class="narrow">{right}</div>'
    return f'''<section id="{sid}">
{eyebrow(ch)}
<h2 class="title">{title}</h2>
<div class="cols">
{L}
{R}
</div>
{foot(ch)}
<aside>{notes}</aside>
</section>
'''
def write(sid,htmls):
    open(f'{ROOT}/slides/{sid}.html','w').write(htmls)

def hbars(items, maxv, unit='', W=660, color='#054570', hi=None, labw=230, valw=120):
    """items: list of (label, value[, color])"""
    bw=W-labw-valw-24
    rows=''
    for it in items:
        lab,v=it[0],it[1]; c=it[2] if len(it)>2 else color
        w=max(4,round(v/maxv*bw))
        rows+=(f'<div class="hb"><p class="hbl" style="width:{labw}px">{lab}</p>'
               f'<div class="hbt" style="width:{bw}px"><div class="hbb" style="width:{w}px;background:{c}"></div></div>'
               f'<p class="hbv" style="width:{valw}px">{v:g}{unit}</p></div>')
    return f'<div class="hbars">{rows}</div>'
def stats(items):
    return '<div class="stack">'+''.join(f'<div class="statrow"><p class="big">{a}</p><p class="bigl">{b}</p></div>' for a,b in items)+'</div>'
def flow(steps, W=660):
    """vertical flow of boxes joined by down arrows; steps: list of (title, text, dark?)"""
    out='<div class="flow">'
    for i,(t,x,dk) in enumerate(steps):
        if i: out+='<x-shape kind="arrow-down" class="fa"></x-shape>'
        out+=f'<div class="fb{" dk" if dk else ""}"><p class="fbt">{t}</p><p class="fbx">{x}</p></div>'
    return out+'</div>'
