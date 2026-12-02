import json, subprocess
ROOT='/home/claude/natgas-deck/project'
F=[(r'1\ \text{contract} = 10{,}000\ \text{MMBtu}',28,'One contract equals 10,000 MMBtu'),
   (r'V = 10{,}000 \times F',30,'V equals 10,000 times F'),
   (r'F = \$3.250 \;\Rightarrow\; V = \$32{,}500',26,'If F is 3.250 dollars, V is 32,500 dollars'),
   (r'\Delta V = 10{,}000 \times \Delta F',30,'Delta V equals 10,000 times delta F'),
   (r'\Delta F = \$0.10 \;\Rightarrow\; \Delta V = \$1{,}000',26,'A 10-cent move is worth 1,000 dollars'),
   (r'\Delta F = \$0.001 \;\Rightarrow\; \Delta V = \$10',26,'A one-tick move of 0.001 dollars is worth 10 dollars'),
   (r'T_{\text{last}} = D_1 - 3\ \text{business days}',26,'The last trading day is three business days before D1, the first day of the delivery month'),
   (r'10{,}000 \times \$6.265 = \$62{,}650',28,'10,000 times 6.265 dollars equals 62,650 dollars')]
out=json.loads(subprocess.run(['node','/tmp/mj/tex2svg.js'],input=json.dumps(F),capture_output=True,text=True,check=True).stdout)
S=[s.replace('MJX-',f'MJX{k}-') for k,s in enumerate(out)]
def card(n,t,forms,x): return f'<div class="stp"><div class="sth"><p class="stn">{n}</p><p class="stt">{t}</p></div><div class="stf">{"".join(forms)}</div><p class="stx">{x}</p></div>'
cards=(card(1,'What one contract holds',[S[0]],'Gas delivered at Henry Hub during one calendar month, spread across the month.')
      +card(2,'What it is worth',[S[1],S[2]],'F is the futures price in dollars per MMBtu, and V is the value of one contract.')
      +card(3,'What a move is worth',[S[3],S[4],S[5]],'Δ means “change in”. The smallest price step, one tick, is a tenth of a cent.')
      +card(4,'When it stops trading',[S[6]],'D₁ is the first day of the delivery month. Most traders close or roll before the last trading day, so they never make or take delivery.'))
xs=[90,520,950,1340]; y=60
tl=[f'<svg width="1664" height="250" viewBox="0 0 1664 250" aria-label="Timeline of the February 2022 contract: listed years ahead, front month from 30 December 2021, last trading day 27 January 2022 at a final settlement of 6.265 dollars, delivery at Henry Hub from 1 to 28 February 2022.">',
    f'<line x1="40" y1="{y}" x2="1624" y2="{y}" stroke="#5C6F82" stroke-width="3"/>',
    f'<rect x="{xs[3]-20}" y="{y-14}" width="{1624-xs[3]+20}" height="28" fill="#E8A33D" opacity="0.35"/>']
for i,x in enumerate(xs): tl.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{"#E8A33D" if i==2 else "#054570"}"/>')
tl.append('</svg>')
labs=[(xs[0]-50,'Years earlier','Listed, years before delivery. Little trading at first.'),
      (xs[1]-50,'30 Dec 2021','Becomes the front month after the January contract expires on 29 December.'),
      (xs[2]-50,'Thu 27 Jan 2022','Last trading day. Final settlement: $6.265 per MMBtu.'),
      (xs[3]-50,'1–28 Feb 2022','Gas flows at Henry Hub to whoever still holds a long position.')]
L=''.join(f'<p class="tll {"amb" if i==2 else "h"}" style="left:{x}px;top:{y+26}px;width:320px">{a}</p><p class="tll" style="left:{x}px;top:{y+58}px;width:320px">{b}</p>' for i,(x,a,b) in enumerate(labs))
L+=f'<p class="tll h" style="left:40px;top:0px;width:900px">Example: the life of the February 2022 contract</p>'
L+=f'<div class="tlf" style="left:{xs[2]-50}px;top:{y+172}px">{S[7]}</div>'
html=f'''<section id="c1-contract2">
<p class="eyebrow">Chapter 1 · The Molecule</p>
<h2 class="title">One futures contract, step by step</h2>
<p class="tag">New version · waiting for your OK</p>
<p class="goal">Goal: know what one NYMEX Henry Hub contract holds, what it is worth, and when it ends.</p>
<div class="steps">{cards}</div>
<div class="tl">{"".join(tl)}{L}</div>
<div class="foot"><p>Natural Gas · 1 The Molecule</p><p class="pg"></p></div>
<aside>Draft replacement for the previous slide (“The benchmark: NYMEX Henry Hub futures”), drawn as step cards with typeset formulas. Sources: CME Group, Henry Hub Natural Gas futures contract specifications: 10,000 MMBtu; price in U.S. dollars and cents per MMBtu; minimum fluctuation $0.001 per MMBtu = $10; trading terminates three business days prior to the first calendar day of the delivery month; physical delivery at Henry Hub. Kentucky Public Service Commission training material on the NYMEX natural gas contract: deliveries as uniform as possible on an hourly and daily rate of flow during the delivery month. Example dates: Databento NYMEX NG data, last trading day of the January 2022 contract 29 December 2021 and of the February 2022 contract 27 January 2022. EIA NYMEX contract 1 settlement on 27 January 2022: $6.265 per MMBtu. Arithmetic: 10,000 × 3.250 = 32,500; 10,000 × 0.10 = 1,000; 10,000 × 0.001 = 10; 10,000 × 6.265 = 62,650.</aside>
</section>
'''
open(f'{ROOT}/slides/c1-contract2.html','w').write(html)
d=json.load(open(f'{ROOT}/deck.json'))
o=[x for x in d['order'] if x!='c1-contract2']; i=o.index('c1-contract')+1
d['order']=o[:i]+['c1-contract2']+o[i:]
json.dump(d,open(f'{ROOT}/deck.json','w'),ensure_ascii=False,indent=1)
print('ok', len(html))
