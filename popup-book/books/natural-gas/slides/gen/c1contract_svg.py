import json, subprocess
ROOT='/home/claude/natgas-deck/project'
BLUE='#054570'; AMB='#E8A33D'; GREY='#8A9BAD'; RULE='#C9D3DD'; PAPER='#F3F5F7'
F=[(r'10{,}000 \div 28 \approx 357\ \text{MMBtu a day}',24,'10,000 divided by 28 is about 357 MMBtu a day'),
   (r'V = 10{,}000 \times F',28,'V equals 10,000 times F'),
   (r'F = \$3.25 \;\Rightarrow\; V = \$32{,}500',24,'If F is 3.25 dollars, V is 32,500 dollars'),
   (r'\Delta V = 10{,}000 \times \Delta F',28,'Delta V equals 10,000 times delta F'),
   (r'\Delta F = \$0.001 \;\Rightarrow\; \Delta V = \$10',24,'One tick of 0.001 dollars is worth 10 dollars'),
   (r'T_{\text{last}} = D_1 - 3\ \text{business days}',24,'The last trading day is three business days before D1')]
out=json.loads(subprocess.run(['node','/tmp/mj/tex2svg.js'],input=json.dumps(F),capture_output=True,text=True,check=True).stdout)
S=[s.replace('MJX-',f'MJY{k}-') for k,s in enumerate(out)]
def ml(x,y,w,t,cls='',extra=''): return f'<p class="ml {cls}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px{extra}">{t}</p>'
def mini(svg,labels): return f'<div class="mini">{svg}{"".join(labels)}</div>'
W,H=362,240
def svg(body,aria): return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-label="{aria}">{body}</svg>'

# 1: one month of even daily flow
b=''.join(f'<rect x="{8+i*12.3:.1f}" y="118" width="9" height="72" fill="{BLUE}"/>' for i in range(28))
b+=f'<path d="M8,104 L8,96 L350,96 L350,104" fill="none" stroke="{AMB}" stroke-width="3"/>'
m1=mini(svg(b,'Twenty-eight equal daily bars for February 2022, bracketed together as 10,000 MMBtu.'),
        [ml(0,30,362,'10,000 MMBtu in February 2022','c a'),ml(0,198,120,'1 Feb','m'),ml(242,198,120,'28 Feb','m',';text-align:right')])
# 2: value line
X=lambda f:40+(f-2)/4*310; Y=lambda v:200-(v-20)/40*180
b=(f'<line x1="40" y1="200" x2="352" y2="200" stroke="{GREY}" stroke-width="2"/><line x1="40" y1="200" x2="40" y2="14" stroke="{GREY}" stroke-width="2"/>'
   f'<line x1="{X(2):.1f}" y1="{Y(20):.1f}" x2="{X(6):.1f}" y2="{Y(60):.1f}" stroke="{BLUE}" stroke-width="4"/>'
   f'<path d="M{X(3.25):.1f},200 L{X(3.25):.1f},{Y(32.5):.1f} L40,{Y(32.5):.1f}" fill="none" stroke="{AMB}" stroke-width="2.5" stroke-dasharray="7 5"/>'
   f'<circle cx="{X(3.25):.1f}" cy="{Y(32.5):.1f}" r="8" fill="{AMB}"/>')
m2=mini(svg(b,'Straight line of contract value V against price F, with the point F = 3.25 dollars, V = 32,500 dollars marked.'),
        [ml(X(3.25)-40,206,90,'$3.25','c a'),ml(46,Y(32.5)-34,120,'$32,500','a'),ml(330,206,40,'F','m'),ml(14,0,30,'V','m')])
# 3: slope triangle
A=(110,158.7); B=(250,158.7); C=(250,86.5)
b=(f'<line x1="30" y1="200" x2="340" y2="40" stroke="{BLUE}" stroke-width="4"/>'
   f'<path d="M{A[0]},{A[1]} L{B[0]},{B[1]} L{C[0]},{C[1]}" fill="none" stroke="{AMB}" stroke-width="4"/>')
m3=mini(svg(b,'A zoomed piece of the value line with a slope triangle: a run of 10 cents in price gives a rise of 1,000 dollars in value.'),
        [ml(96,168,200,'ΔF = $0.10','c a'),ml(258,96,104,'ΔV = $1,000','a')])
# 4: counting back business days
days=[('We','26'),('Th','27'),('Fr','28'),('Sa','29'),('Su','30'),('Mo','31'),('Tu','1 Feb')]
b=''
labs=[]
for i,(d,n) in enumerate(days):
    x=4+i*51.5
    fill=AMB if i==1 else (RULE if i in (3,4) else (BLUE if i==6 else PAPER))
    b+=f'<rect x="{x:.1f}" y="64" width="47" height="86" rx="4" fill="{fill}" stroke="{GREY}" stroke-width="1"/>'
    cls='c w' if i==6 else ('c m' if i in (3,4) else 'c')
    labs.append(ml(x,72,47,f'{d}<br>{n.split()[0]}',cls))
for i,k in ((1,'3'),(2,'2'),(5,'1')):
    labs.append(ml(4+i*51.5,30,47,k,'c a'))
b+=f'<path d="M{4+6*51.5-4:.1f},45 L{4+1*51.5+24:.1f},45" stroke="{AMB}" stroke-width="2" stroke-dasharray="5 5" fill="none"/>'
labs.append(ml(0,0,362,'Count back from D₁ = 1 Feb','c m'))
labs.append(ml(0,160,362,'Weekends do not count. Last trading day: Thu 27 Jan 2022.','c'))
m4=mini(svg(b,'A row of seven days from Wednesday 26 January to Tuesday 1 February 2022. Counting back three business days from 1 February, skipping the weekend, lands on Thursday 27 January, the last trading day.'),labs)

def card(n,t,m,forms,x): return f'<div class="stp"><div class="sth"><p class="stn">{n}</p><p class="stt">{t}</p></div>{m}<div class="stf">{"".join(forms)}</div><p class="stx">{x}</p></div>'
cards=(card(1,'What one contract holds',m1,[S[0]],'Gas is delivered at Henry Hub at an even rate through the delivery month.')
      +card(2,'What it is worth',m2,[S[1],S[2]],'F is the futures price per MMBtu. V, the value of one contract, rises in a straight line with it.')
      +card(3,'What a move is worth',m3,[S[3],S[4]],'The slope is 10,000, so every 10 cents is $1,000. One tick, a tenth of a cent, is $10.')
      +card(4,'When it stops trading',m4,[S[5]],'D₁ is the first day of the delivery month. Most traders close or roll before the last day.'))
html=f'''<section id="c1-contract-svg">
<p class="eyebrow">Chapter 1 · The Molecule</p>
<h2 class="title">One futures contract, step by step</h2>
<p class="tag">SVG version · waiting for your OK</p>
<p class="goal">Goal: know what one NYMEX Henry Hub contract holds, what it is worth, and when it ends.</p>
<div class="steps">{cards}</div>
<div class="foot"><p>Natural Gas · 1 The Molecule</p><p class="pg"></p></div>
<aside>Draft: each step is explained by its drawing. Sources: CME Group, Henry Hub Natural Gas futures specifications: 10,000 MMBtu; price in U.S. dollars and cents per MMBtu; minimum fluctuation $0.001 per MMBtu = $10; trading terminates three business days prior to the first calendar day of the delivery month; physical delivery at Henry Hub. Kentucky Public Service Commission training material on the NYMEX contract: deliveries as uniform as possible on an hourly and daily rate of flow during the delivery month. February 2022 had 28 days: 10,000 / 28 = 357.1 MMBtu a day. Calendar: 26 January 2022 was a Wednesday; counting back three business days from Tuesday 1 February (Monday 31 January, Friday 28 January, Thursday 27 January) gives 27 January, the last trading day of the February 2022 contract (Databento NYMEX NG data; EIA contract 1 settlement that day $6.265). Arithmetic: 10,000 × 3.25 = 32,500; 10,000 × 0.10 = 1,000; 10,000 × 0.001 = 10.</aside>
</section>
'''
open(f'{ROOT}/slides/c1-contract-svg.html','w').write(html)
d=json.load(open(f'{ROOT}/deck.json'))
o=[x for x in d['order'] if x!='c1-contract-svg']; i=o.index('c1-contract')+1
d['order']=o[:i]+['c1-contract-svg']+o[i:]
json.dump(d,open(f'{ROOT}/deck.json','w'),ensure_ascii=False,indent=1)
print('ok',len(html))
