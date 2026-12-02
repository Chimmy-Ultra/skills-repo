"""Drawn step-card versions of c5-carry, c6-lngmath and c7-daily."""
from svgcards import *
import pandas as pd, math, random

# ======================= c5-carry-svg: the storage trade =======================
T=tex([(r'F_{\text{Jan}} - F_{\text{Jul}} = 5.163 - 3.420 = \$1.743',22,'F January minus F July: 5.163 minus 3.420 is 1.743 dollars'),
       (r'\text{profit} = (F_{\text{Jan}} - F_{\text{Jul}}) - c',26,'Profit equals F January minus F July, minus c'),
       (r'\Delta\text{P/L} = 10{,}000\,(\Delta F_{\text{Jul}} - \Delta F_{\text{Jan}})',22,'Change in profit and loss equals 10,000 times the change in F July minus the change in F January'),
       (r'\text{store} \iff F_{\text{Jan}} - F_{\text{Jul}} > c',26,'Store if and only if F January minus F July is greater than c')])
cv=pd.read_csv('/home/claude/natgas-deck/data/curve_20260327.csv').head(10)
Xc=lambda i: 14+i*26; Yc=lambda p: 210-(p-2.8)/2.6*190
# 1: curve with the two legs
pts=' '.join(f'{Xc(i):.1f},{Yc(p):.1f}' for i,p in enumerate(cv.close))
b=(f'<polyline points="{pts}" fill="none" stroke="{GREY}" stroke-width="3"/>'
   f'<circle cx="{Xc(3):.1f}" cy="{Yc(3.420):.1f}" r="9" fill="{BLUE}"/><circle cx="{Xc(9):.1f}" cy="{Yc(5.163):.1f}" r="9" fill="{AMB}"/>'
   f'<path d="M{Xc(9)+18:.1f},{Yc(5.163):.1f} L{Xc(9)+26:.1f},{Yc(5.163):.1f} L{Xc(9)+26:.1f},{Yc(3.420):.1f} L{Xc(9)+18:.1f},{Yc(3.420):.1f}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
   f'<line x1="{Xc(3):.1f}" y1="{Yc(3.420):.1f}" x2="{Xc(9)+18:.1f}" y2="{Yc(3.420):.1f}" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="5 5"/>')
c1=mini(b,'The futures curve of 27 March 2026 from April 2026 to January 2027. July 2026 at 3.420 dollars is marked in blue as the month to buy, January 2027 at 5.163 dollars in amber as the month to sell; a bracket marks the 1.743 dollar gap.',
   [ml(Xc(3)+10,Yc(3.420)+10,180,'Buy Jul $3.420',''),ml(20,Yc(5.163)-14,200,'Sell Jan $5.163','a',';text-align:right'),ml(Xc(9)+30,(Yc(5.163)+Yc(3.420))/2-14,90,'$1.743','a')])
# 2: hold gas between July and January
b=(f'<line x1="20" y1="206" x2="346" y2="206" stroke="{GREY}" stroke-width="2"/>'
   f'<path d="M60,200 L60,120 L300,120 L300,200 Z" fill="{ICE}"/>'
   f'<path d="M60,200 L180,120 L300,120" fill="none" stroke="{BLUE}" stroke-width="4"/>'
   f'<path d="M300,120 L340,200" fill="none" stroke="{AMB}" stroke-width="4"/>'
   f'<path d="M40,60 L40,100" stroke="{BLUE}" stroke-width="4"/><path d="M30,92 L40,110 L50,92 Z" fill="{BLUE}"/>'
   f'<path d="M330,110 L330,70" stroke="{AMB}" stroke-width="4"/><path d="M320,78 L330,60 L340,78 Z" fill="{AMB}"/>')
c2=mini(b,'Gas in storage over time: it is injected from July, held through autumn, and withdrawn in January to be delivered against the short January contract.',
   [ml(0,22,120,'Inject','c'),ml(250,22,112,'Deliver','c a'),ml(150,130,120,'Hold','c m'),ml(20,212,80,'Jul','m'),ml(296,212,66,'Jan','m',';text-align:right')])
# 3: a parallel move cancels
b=(f'<line x1="20" y1="170" x2="346" y2="170" stroke="{GREY}" stroke-width="2" stroke-dasharray="6 5"/>'
   f'<path d="M90,168 L90,96" stroke="{BLUE}" stroke-width="6"/><path d="M76,104 L90,80 L104,104 Z" fill="{BLUE}"/>'
   f'<path d="M270,168 L270,96" stroke="{AMB}" stroke-width="6"/><path d="M256,104 L270,80 L284,104 Z" fill="{AMB}"/>')
c3=mini(b,'Two upward arrows of the same length: the July price and the January price both rise by one dollar. The long July leg gains 10,000 dollars and the short January leg loses 10,000 dollars.',
   [ml(0,40,180,'Jul +$1.00','c'),ml(182,40,180,'Jan +$1.00','c a'),ml(0,120,80,'long','m',';text-align:right'),ml(296,120,66,'short','m'),
    ml(0,178,180,'+$10,000','c'),ml(182,178,180,'−$10,000','c a'),ml(0,210,362,'Net: $0','c')])
# 4: spread versus cost of storage
b=(f'<line x1="20" y1="120" x2="346" y2="120" stroke="{GREY}" stroke-width="3"/>'
   f'<line x1="170" y1="70" x2="170" y2="170" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>'
   f'<rect x="174" y="100" width="168" height="40" fill="{AMB}" opacity="0.35"/><rect x="20" y="100" width="146" height="40" fill="{RULE}"/>'
   f'<path d="M330,192 L230,192" stroke="{AMB}" stroke-width="4"/><path d="M240,184 L222,192 L240,200 Z" fill="{AMB}"/>')
c4=mini(b,'A horizontal scale of the summer to winter spread with a dashed mark at c, the cost of storage. Below c nobody stores; above c owners fill every free space, and their buying and selling pushes the spread back toward c.',
   [ml(150,40,40,'c','c'),ml(20,150,146,'store none','c m'),ml(178,150,170,'store all','c a'),ml(100,204,258,'spread narrows','a',';text-align:right'),ml(0,6,362,'Spread: Jan minus Jul','c m')])
cards=[card(1,'Buy summer, sell winter',c1,[T[0]],'On 27 March 2026 January gas cost $1.743 more than July gas: $17,430 per contract.'),
       card(2,'Store the gas in between',c2,[T[1]],'c is the full cost of storage: the fee, the fuel for injection, and interest.'),
       card(3,'Price moves cancel',c3,[T[2]],'When both months move together, the two legs offset. Only the spread matters.'),
       card(4,'Spread against cost',c4,[T[3]],'Owners fill storage until the spread falls toward c, so the spread tracks how scarce storage is.')]
notes=('Each step is explained by its drawing. Data: Databento NYMEX NG daily closing prices of 27 March 2026: July 2026 $3.420, January 2027 $5.163; spread $1.743 per MMBtu, $17,430 per 10,000 MMBtu contract. Storage fees are set by contract between storage owners and customers and are not shown. EIA Natural Gas Weekly Update, 15 November 2018: summer–winter price spreads affect the economics of using storage; when injection-season prices are close to winter futures, traders have less incentive to store gas, particularly because of storage fees. '
       'Step 3 is a schematic: a $1.00 move in both legs is 10,000 × 1.00 = $10,000 on each leg; the curve in step 1 is the actual curve of that day.')
write('c5-carry-svg',slide('c5-carry-svg','Chapter 5 · The Curve','Natural Gas · 5 The Curve','Why winter costs more: the storage trade','see how a storage owner locks in the winter premium, and why that ties summer to winter.',cards,notes))
place_after('c5-carry-svg','c5-carry')

# ======================= c6-lngmath-svg: pricing an LNG cargo =======================
T=tex([(r'F_{\text{HH}} = \$3.50',28,'F Henry Hub equals 3.50 dollars'),
       (r'1.15 \times 3.50 = \$4.03',28,'1.15 times 3.50 is 4.03 dollars'),
       (r'P = 4.03 + 2.50 = \$6.53',26,'P equals 4.03 plus the 2.50 fee: 6.53 dollars'),
       (r'\text{sail} \iff P_{\text{Europe}} > 1.15\,F_{\text{HH}} + s',24,'Sail if and only if the European price exceeds 1.15 times F Henry Hub plus shipping s')])
Ys=lambda v: 228-v*28
def stack(parts,x=150,w=80,Y=Ys,k=28):
    s=''; y=0
    for v,col,op in parts:
        s+=f'<rect x="{x}" y="{Y(y+v):.1f}" width="{w}" height="{v*k:.1f}" fill="{col}" opacity="{op}"/>'; y+=v
    return s
base=f'<line x1="20" y1="228" x2="346" y2="228" stroke="{GREY}" stroke-width="2"/>'
L=lambda v,t: ml(4,Ys(v)-14,140,t,'a',';text-align:right')
R=lambda v,t,c='m': ml(238,Ys(v)-14,124,t,c)
c1=mini(base+stack([(3.50,BLUE,1)]),'One blue block of 3.50 dollars per MMBtu: the Henry Hub futures price.',[L(3.5,'$3.50'),R(1.75,'Henry Hub')])
c2=mini(base+stack([(3.50,BLUE,1),(0.525,AMB,1)]),'The Henry Hub block plus a thin amber block of 0.53 dollars, the extra 15 percent that pays for the gas the plant burns: 4.03 dollars in all.',
   [L(4.025,'$4.03'),R(3.9,'+15% fuel','a'),R(1.75,'Henry Hub')])
c3=mini(base+stack([(3.50,BLUE,1),(0.525,AMB,1),(2.50,GREY,1)]),'A grey block of 2.50 dollars, the fixed liquefaction fee, sits on top: 6.53 dollars per MMBtu at the U.S. terminal.',
   [L(6.525,'$6.53'),R(5.275,'fixed fee'),R(3.76,'+15%','a'),R(1.75,'Henry Hub')])
Ye=lambda v: 228-v*15
b=(f'<line x1="20" y1="228" x2="346" y2="228" stroke="{GREY}" stroke-width="2"/>'
   +stack([(3.50,BLUE,1),(0.525,AMB,1)],x=40,w=70,Y=Ye,k=15)
   +f'<rect x="40" y="{Ye(4.025)-30:.1f}" width="70" height="30" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>'
   +f'<rect x="270" y="{Ye(11.96):.1f}" width="70" height="{11.96*15:.1f}" fill="{INK}"/>')
c4=mini(b,'Left: the 4.03 dollar gas cost with a dashed box on top for shipping. Right: a much taller dark bar for the 2025 European average of 11.96 dollars.',
   [ml(14,Ye(4.025)-66,120,'$4.03 + s','c a'),ml(120,Ye(11.96),140,'Europe 2025<br>$11.96','a',';text-align:right')])
cards=[card(1,'Start from Henry Hub',c1,[T[0]],'Most U.S. contracts index the gas to the NYMEX Henry Hub settlement price.'),
       card(2,'Add 15% for fuel',c2,[T[1]],'The plant burns part of the gas to chill the rest, so the buyer pays 115%.'),
       card(3,'Add the fixed fee',c3,[T[2]],'The fee pays for the plant. Some contracts charge it whether or not the cargo is taken.'),
       card(4,'Sail or not',c4,[T[3]],'The fee is paid either way, so only gas plus shipping s counts. In 2025 Europe paid far more.')]
notes=('Each step is explained by its drawing. Sources: Cheniere Energy Partners 8-K, 26 October 2011 (SPA with BG): contract sales price equal to 115% of the final settlement price of the NYMEX Henry Hub futures contract, plus a fixed fee. Cheniere 8-K (2014, SPA with EDF for Corpus Christi): $3.50 plus 115% of Henry Hub. Cheniere Energy Partners 8-K (SPA with Gas Natural Fenosa): fixed sales charge of $2.49 per MMBtu payable for the full annual contract quantity regardless of whether cargoes are taken. '
       'The $3.50 Henry Hub price and the $2.50 fee are round examples inside the range of these contracts. World Bank Pink Sheet: Europe (TTF) averaged $11.96 per MMBtu in 2025. Shipping cost s is not shown because it varies by route and charter rate. Arithmetic: 1.15 × 3.50 = 4.025; 4.025 + 2.50 = 6.525.')
write('c6-lngmath-svg',slide('c6-lngmath-svg','Chapter 6 · Basis and the World','Natural Gas · 6 Basis and the World','How a U.S. LNG cargo is priced','build the price of one U.S. LNG cargo, and see when cargoes keep sailing.',cards,notes))
place_after('c6-lngmath-svg','c6-lngmath')

# ======================= c7-daily-svg: from volatility to a daily move =======================
T=tex([(r'\sigma_{\text{day}} = \sigma_{\text{year}} / \sqrt{252}',28,'sigma day equals sigma year divided by the square root of 252'),
       (r'60\% / \sqrt{252} = 3.78\%',28,'60 percent divided by the square root of 252 is 3.78 percent'),
       (r'0.0378 \times \$4.00 = \$0.151 \;\Rightarrow\; \$1{,}512',22,'0.0378 times 4 dollars is 0.151 dollars, or 1,512 dollars per contract'),
       (r'3{,}487 \times 0.0027 \approx 9',26,'3,487 times the bell-curve probability of a move beyond 3 sigma, 0.0027, is about 9')])
# 1: fan of random paths with a sqrt(t) envelope
rng=random.Random(7)
k=88/math.sqrt(320); b=''
env_u=' '.join(f'{x},{120-k*math.sqrt(x-20):.1f}' for x in range(20,341,8)); env_d=' '.join(f'{x},{120+k*math.sqrt(x-20):.1f}' for x in range(340,19,-8))
b+=f'<polygon points="{env_u} {env_d}" fill="{ICE}"/>'
for p in range(6):
    y=120; pts=['20,120']
    for x in range(24,341,4):
        y+=rng.gauss(0,k*math.sqrt(4)*0.9); y=max(min(y,120+k*math.sqrt(x-20)),120-k*math.sqrt(x-20)); pts.append(f'{x},{y:.1f}')
    b+=f'<polyline points="{" ".join(pts)}" fill="none" stroke="{GREY}" stroke-width="1.5"/>'
b+=(f'<line x1="20" y1="120" x2="346" y2="120" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 5"/>'
    f'<path d="M346,{120-88} L346,{120+88}" stroke="{AMB}" stroke-width="4"/><path d="M28,{120-5} L28,{120+5}" stroke="{AMB}" stroke-width="4"/>')
c1=mini(b,'Six random price paths spread out over a year inside a shaded envelope that widens with the square root of time. A short amber mark at the start shows one day of spread; a long amber bar at the end shows a year.',
   [ml(0,6,200,'1 day: σ','a'),ml(120,212,242,'252 days: σ × √252','a',';text-align:right')])
# 2: per year vs per day
b=(f'<rect x="60" y="{220-60*3:.1f}" width="80" height="{60*3:.1f}" fill="{BLUE}"/>'
   f'<rect x="220" y="{220-3.78*3:.1f}" width="80" height="{3.78*3:.1f}" fill="{AMB}"/>'
   f'<line x1="20" y1="220" x2="346" y2="220" stroke="{GREY}" stroke-width="2"/>')
c2=mini(b,'Two bars on the same scale: 60 percent a year is tall; 3.78 percent a day is a thin sliver.',
   [ml(10,4,180,'60% a year','c'),ml(180,170,180,'3.78% a day','c a'),ml(130,96,120,'÷ √252','c m')])
# 3: one sigma in dollars
Xp=lambda p: 30+(p-3.75)/0.5*300
b=(f'<line x1="20" y1="130" x2="346" y2="130" stroke="{GREY}" stroke-width="2"/>'
   f'<rect x="{Xp(3.849):.1f}" y="112" width="{Xp(4.151)-Xp(3.849):.1f}" height="36" fill="{AMB}" opacity="0.45"/>'
   f'<circle cx="{Xp(4.0):.1f}" cy="130" r="9" fill="{BLUE}"/>')
c3=mini(b,'A price line around 4.00 dollars with a shaded band from 3.85 to 4.15 dollars: one standard deviation for one day.',
   [ml(Xp(4.0)-60,72,120,'$4.00','c'),ml(Xp(3.849)-60,160,120,'$3.85','c a'),ml(Xp(4.151)-60,160,120,'$4.15','c a'),ml(0,206,362,'±1σ ≈ ±15¢ = ±$1,512 a contract','c m')])
# 4: fat tails
rows=[('> 3σ, gas',44,INK),('> 3σ, bell',9.4,GREY),('> 4σ, gas',15,INK),('> 4σ, bell',0.2,GREY)]
b=''; labs=[]
for i,(n,v,col) in enumerate(rows):
    y=26+i*52
    b+=f'<rect x="150" y="{y}" width="{max(v/44*150,2):.1f}" height="30" fill="{AMB if col==INK else col}"/>'
    labs.append(ml(0,y+1,144,n,'m' if col==GREY else '',';text-align:right'))
    labs.append(ml(156+max(v/44*150,2),y+1,50,f'{v:g}','a' if col==INK else 'm'))
c4=mini(b,'Bars counting days with very large moves from June 2010 to April 2024: beyond 3 sigma, 44 for gas against 9.4 for a bell curve; beyond 4 sigma, 15 against 0.2.',labs)
cards=[card(1,'Scale by the square root of time',c1,[T[0]],'Independent daily moves add their variances, so the spread grows with the square root of the number of days.'),
       card(2,'Plug in 60%',c2,[T[1]],'A year has about 252 trading days.'),
       card(3,'Turn it into dollars',c3,[T[2]],'With gas at $4.00, one standard deviation for one day is about 15 cents, $1,512 per contract.'),
       card(4,'Where the rule breaks',c4,[T[3]],'A bell curve puts 0.27% of days beyond 3σ: about 9 of 3,487. Gas had 44, so its tails are much fatter.')]
notes=('Each step is explained by its drawing. Arithmetic: 60 / √252 = 3.78%; 0.0378 × $4.00 = $0.151; × 10,000 MMBtu = $1,512. The paths in step 1 are simulated for illustration. Data for step 4: daily settlement-to-settlement log returns of the nearest contract (EIA RNGC1/RNGC2, same-contract returns across expiries), 8 June 2010 to 5 April 2024, 3,487 days; σ = 3.33%. '
       '|return| > 3σ: 44 days (normal distribution: 9.4, from P(|z| > 3) = 0.0027). |return| > 4σ: 15 days (normal: 0.2). Excess kurtosis 7.3.')
write('c7-daily-svg',slide('c7-daily-svg','Chapter 7 · Weather and Volatility','Natural Gas · 7 Weather and Volatility','From volatility to a daily move','turn an annual volatility into a one-day move in dollars, and see where the rule breaks.',cards,notes))
place_after('c7-daily-svg','c7-daily')
print('ok')
