"""Small SVG chart helpers for the Slides deck. Labels are HTML <p> pinned over the SVG."""
import math, html as H
import pandas as pd
INK='#0B2540'; BLUE='#054570'; AMBER='#E8A33D'; GREY='#8A9BAD'; RULE='#C9D3DD'; MUTED='#5C6F82'; LIGHT='#9DB8CF'; TEAL='#2F7F8F'

def _xmap(v, lo, hi, W):
    if isinstance(v, pd.Timestamp) or hasattr(v,'year'):
        v=pd.Timestamp(v); lo=pd.Timestamp(lo); hi=pd.Timestamp(hi)
        return (v-lo)/(hi-lo)*W
    return (v-lo)/(hi-lo)*W

def chart(series, W, H_, xlim, ylim, yticks, xticks, ann=(), aria='', bands=(), yfmt=lambda v: f'{v:g}', zero=False, dots=(), height_extra=44, xw=80):
    """series: list of dict(x=list, y=list, color, w, dash, area_to=None)
    xticks: list of (xvalue, label); yticks: list of values; ann: list of dict(x,y,text,align('l'|'r'|'c'),dx,dy,bold)
    bands: list of dict(x=list, lo=list, hi=list, color, op)"""
    x0,x1=xlim; y0,y1=ylim
    X=lambda v:_xmap(v,x0,x1,W); Y=lambda v:H_-(v-y0)/(y1-y0)*H_
    s=[f'<svg width="{W}" height="{H_+12}" viewBox="0 0 {W} {H_+12}" xmlns="http://www.w3.org/2000/svg" aria-label="{H.escape(aria)}">']
    for v in yticks:
        if v==y0: continue
        s.append(f'<line x1="0" y1="{Y(v):.1f}" x2="{W}" y2="{Y(v):.1f}" stroke="{RULE}" stroke-width="1"/>')
    if zero and y0<0<y1:
        s.append(f'<line x1="0" y1="{Y(0):.1f}" x2="{W}" y2="{Y(0):.1f}" stroke="{MUTED}" stroke-width="2"/>')
    for b in bands:
        pts=[f'{X(a):.1f},{Y(h):.1f}' for a,h in zip(b['x'],b['hi'])]+[f'{X(a):.1f},{Y(l):.1f}' for a,l in reversed(list(zip(b['x'],b['lo'])))]
        s.append(f'<polygon points="{" ".join(pts)}" fill="{b.get("color",LIGHT)}" fill-opacity="{b.get("op",0.35)}" stroke="none"/>')
    s.append(f'<line x1="0" y1="{H_}" x2="{W}" y2="{H_}" stroke="{MUTED}" stroke-width="2"/>')
    for xv,_ in xticks:
        xx=X(xv); s.append(f'<line x1="{xx:.1f}" y1="{H_}" x2="{xx:.1f}" y2="{H_+10}" stroke="{MUTED}" stroke-width="2"/>')
    for se in series:
        pts=' '.join(f'{X(a):.1f},{Y(b):.1f}' for a,b in zip(se['x'],se['y']) if b==b)
        dash=f' stroke-dasharray="{se["dash"]}"' if se.get('dash') else ''
        if se.get('bar'):
            bw=se['bar']
            for a,b in zip(se['x'],se['y']):
                top=min(Y(b),Y(max(y0,0))); hgt=abs(Y(b)-Y(max(y0,0)))
                s.append(f'<rect x="{X(a)-bw/2:.1f}" y="{top:.1f}" width="{bw}" height="{hgt:.1f}" rx="3" fill="{se.get("color",BLUE)}"/>')
        else:
            s.append(f'<polyline points="{pts}" fill="none" stroke="{se.get("color",BLUE)}" stroke-width="{se.get("w",2.5)}" stroke-linejoin="round"{dash}/>')
    for d in dots:
        s.append(f'<circle cx="{X(d[0]):.1f}" cy="{Y(d[1]):.1f}" r="{d[3] if len(d)>3 else 7}" fill="{d[2] if len(d)>2 else AMBER}" stroke="#F3F5F7" stroke-width="2"/>')
    s.append('</svg>')
    labs=[]
    for xv,lab in xticks:
        labs.append(f'<p class="ax yr" style="left:{X(xv)-xw/2:.0f}px;top:{H_+18}px'+(f';width:{xw}px' if xw!=80 else '')+f'">{lab}</p>')
    for v in yticks:
        if v==y0 and not zero: 
            continue
        top=Y(v)-32
        labs.append(f'<p class="ax" style="left:0;top:{max(top,-4):.0f}px">{yfmt(v)}</p>')
    for a in ann:
        xx=X(a['x'])+a.get('dx',0); yy=Y(a['y'])+a.get('dy',-34); w=a.get('w',300)
        al=a.get('align','l')
        left = xx if al=='l' else (xx-w if al=='r' else xx-w/2)
        cls='ann'+(' r' if al=='r' else (' c' if al=='c' else ''))+(' lite' if a.get('lite') else '')
        col=f';color:{a["color"]}' if a.get('color') else ''
        labs.append(f'<p class="{cls}" style="left:{left:.0f}px;top:{yy:.0f}px;width:{w}px{col}">{a["text"]}</p>')
    assert len(labs)<=24, len(labs)
    return f'<div class="chart" style="width:{W}px;height:{H_+height_extra+12}px">'+''.join(s)+''.join(labs)+'</div>'

def legend(items):
    return '<div class="legend">'+''.join(f'<div class="lg"><div class="sw" style="background:{c}"></div><p>{t}</p></div>' for t,c in items)+'</div>'
