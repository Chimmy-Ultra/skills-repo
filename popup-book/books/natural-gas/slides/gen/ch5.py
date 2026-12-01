import sys, json; sys.path.insert(0,'/home/claude/natgas-deck/gen')
from build import *
from charts import chart, legend, BLUE, AMBER, GREY, RULE, MUTED
import pandas as pd, numpy as np

C=5
write('ch5', opener(C,'ch5',
 'How the futures market turns the seasons into prices: the shape of the curve, the winter premium, and the spread called the widowmaker.',
 'ch5','Blueprint-style drawing of a 1990s futures trading floor with an octagonal stepped pit full of traders and blank price boards on the wall.',
 'Chapter opener, late autumn. The drawing shows an open-outcry trading pit of the kind NYMEX used before electronic trading.'))

# ---------- curve shape
c=pd.read_csv('/home/claude/natgas-deck/data/curve_20260327.csv',parse_dates=['cm'])
c=c[c.cm<=pd.Timestamp('2028-03-01')]
c=c.set_index('cm')['close']
xs=list(range(len(c))); lab=[f"{t:%b}"[0] for t in c.index]
ticks=[(i,(f"{t:%b}"[:1] if t.month!=1 else f"Jan {t:%y}")) for i,t in enumerate(c.index) if t.month in (1,4,7,10)]
ticks=[(i,(f"{t:%b} {t:%y}")) for i,t in enumerate(c.index) if t.month in (1,4,7,10)]
ann=[]
for t in [pd.Timestamp('2027-01-01'),pd.Timestamp('2027-04-01'),pd.Timestamp('2028-01-01')]:
    if t in c.index:
        i=list(c.index).index(t)
        ann.append(dict(x=i,y=float(c[t]),text=f"{t:%b %Y}: ${c[t]:.2f}",dy=(-44 if t.month==1 else 14),align=('r' if t.year==2028 else 'c'),w=240,dx=(24 if t.year==2028 else 0)))
wint=[i for i,t in enumerate(c.index) if t.month in (12,1,2)]
bands=[]
for i in wint:
    pass
ch=chart([dict(x=xs,y=list(c.values),color=BLUE,w=3.5)],980,450,(-2.4,len(c)-0.4),(2.5,5.75),[3,4,5],ticks,ann=ann,
 dots=[(i,float(v),AMBER if c.index[i].month in (12,1,2) else BLUE,6) for i,v in enumerate(c.values)],
 aria='Line chart of NYMEX Henry Hub futures closing prices on 27 March 2026 for contracts from April 2026 to March 2028. The curve has a peak every January, near $5.16, and a low every April and May, near $3.0 to $3.3.',
 yfmt=lambda v: f'${v:g}')
write('c5-shape', content(C,'c5-shape','The curve has a winter hump every year',
 ps(['A futures curve lists the price of each delivery month on one day. This one is from 27 March 2026.',
     'The curve rises to a peak every January and falls to a low every April or May. Winter months, shown in amber, cost more because that is when demand is highest and storage is being drawn down.',
     'On this day January 2027 gas cost $5.16 per MMBtu, while April 2027 gas cost $3.31. The two months are only three months apart, but the price differs by $1.85.']),
 ch+'<p class="credit">Source: NYMEX Henry Hub futures, daily closing prices (Databento), 27 March 2026. Amber dots: December, January and February contracts.</p>',
 'Data: Databento NYMEX NG outright futures, daily bars, close on 27 March 2026 (the last date in the data set). Selected values: Apr 2026 $3.081; Jul 2026 $3.420; Jan 2027 $5.163; Apr 2027 $3.307; Jan 2028 $5.135.', mode='chart'))

# ---------- carry
buy=3.420; sell=5.163; spr=sell-buy
tbl=table([['Step','Price','Per contract'],['Buy July 2026 gas','$3.420','−$34,200'],['Sell January 2027 gas','$5.163','+$51,630'],['Gross spread','$1.743','+$17,430'],['Less: storage fee, fuel for injection, interest','?','?']],['54%','20%','26%'])
write('c5-carry', content(C,'c5-carry','Why winter costs more: the storage trade',
 ps(['Someone who controls storage space can lock in the winter premium on the day the curve is quoted.',
     'They buy summer gas, inject it, and sell a winter contract against it. In January they withdraw the gas and deliver it. The price moves in between no longer matter to them. Only the spread does.',
     'This trade links the two seasons. If the spread is wider than the full cost of storage, owners fill every free space, which raises summer prices and lowers winter prices. If the spread is narrower, nobody pays to store. So the summer–winter spread tends to track how scarce storage space is.']),
 '<h3>Using the curve of 27 March 2026</h3>'+tbl+'<p>The trade earns $1.743 per MMBtu before costs. It is worth doing only if storage costs less than that.</p>',
 'Arithmetic on Databento NYMEX NG closing prices of 27 March 2026: July 2026 $3.420, January 2027 $5.163; spread $1.743 per MMBtu, $17,430 per 10,000 MMBtu contract. Storage fees are set by contract between storage owners and customers and are not shown. EIA Natural Gas Weekly Update, 15 November 2018: summer–winter price spreads affect the economics of using storage; when injection-season prices are close to winter futures, traders have less incentive to store gas, particularly because of storage fees.', mode='side'))

# ---------- H-J
hj=json.load(open('/home/claude/natgas-deck/data/hj.json'))
yrs=list(range(2014,2027))
o=[hj[str(y)]['oct'] for y in yrs]; e=[hj[str(y)]['exp'] for y in yrs]
Wc,Hc=980,430; y0,y1=-0.3,1.5
X=lambda i: 40+i*(Wc-60)/len(yrs); Y=lambda v: Hc-(v-y0)/(y1-y0)*Hc
sv=[f'<svg width="{Wc}" height="{Hc+12}" viewBox="0 0 {Wc} {Hc+12}" xmlns="http://www.w3.org/2000/svg" aria-label="Paired bar chart of the March minus April futures spread for each winter from 2014 to 2026. Blue bars show the spread on 1 October before the winter; amber bars show it at the March contract expiry. The amber bar is lower in every year except 2014.">']
for v in (0.5,1.0,1.5): sv.append(f'<line x1="0" y1="{Y(v):.1f}" x2="{Wc}" y2="{Y(v):.1f}" stroke="{RULE}" stroke-width="1"/>')
sv.append(f'<line x1="0" y1="{Y(0):.1f}" x2="{Wc}" y2="{Y(0):.1f}" stroke="{MUTED}" stroke-width="2"/>')
bw=26
for i,(a,b) in enumerate(zip(o,e)):
    for k,(v,col) in enumerate([(a,BLUE),(b,AMBER)]):
        x=X(i)+k*(bw+4); top=min(Y(v),Y(0)); h=abs(Y(v)-Y(0))
        sv.append(f'<rect x="{x:.1f}" y="{top:.1f}" width="{bw}" height="{max(h,2):.1f}" rx="3" fill="{col}"/>')
sv.append('</svg>')
labs=''.join(f'<p class="ax yr" style="left:{X(i)+bw-40:.0f}px;top:{Hc+16}px">{str(y)[2:]}</p>' for i,y in enumerate(yrs))
labs+=''.join(f'<p class="ax" style="left:{Wc-90}px;top:{Y(v)-32:.0f}px">${v:.2f}</p>' for v in (0.5,1.0,1.5))
labs+=f'<p class="ann" style="left:{X(8)-40:.0f}px;top:{Y(1.364)-34:.0f}px;width:200px">$1.36</p>'
labs+=f'<p class="ann" style="left:{X(0)-10:.0f}px;top:{Y(0.27)-34:.0f}px;width:200px">2014: rose</p>'
sc=f'<div class="chart" style="width:{Wc}px;height:{Hc+56}px">'+''.join(sv)+labs+'</div>'
ex22=hj['2022']
write('c5-hj', content(C,'c5-hj','March–April: the widowmaker spread',
 ps(['March is the last winter month and April is the first refill month. The March minus April spread prices one question: will storage run short at the end of winter?',
     f'The chart compares the spread on 1 October with its value when the March contract expired. It ended lower in 12 of these 13 winters. For 2021/22 it fell from ${ex22["oct"]:.2f} to ${ex22["exp"]:.2f}. The exception was the cold winter of 2013/14.',
     {'note':'Traders call it the widowmaker: shorts have been wiped out by rare, violent jumps (Chapter 8).'}]),
 sc+legend([('Spread on 1 October',BLUE),('Spread at March expiry',AMBER)])+'<p class="credit">Source: NYMEX Henry Hub futures, daily closing prices (Databento). Year = the March contract’s year.</p>',
 'Data: Databento NYMEX NG outrights; March minus April closing price for each year, first on the first trading day on or after 1 October of the previous year, then on the March contract’s last trading day. Values (Oct → expiry, $/MMBtu): ' + '; '.join(f'{y}: {hj[str(y)]["oct"]:.3f} → {hj[str(y)]["exp"]:.3f}' for y in yrs) + '. Closing price = last trade of each UTC calendar day, Monday to Friday. Highest closing values between 1 October and expiry: 2014 contract $1.248 (20 February 2014); 2019 contract $1.401 (14 November 2018); 2022 contract $1.823 (5 October 2021).', mode='chart'))

# ---------- Samuelson
vol=[('1st (front)',51.5),('2nd',45.2),('3rd',41.6),('6th',32.1),('12th',21.7),('24th',14.2)]
bars=hbars([(a,b,AMBER if i==0 else BLUE) for i,(a,b) in enumerate(vol)],55,'%',labw=170,valw=110)
write('c5-vol', content(C,'c5-vol','Near months move more than far months',
 ps(['The front-month contract is far more volatile than contracts two years out. In the 2010–2026 data, the front month’s annualized volatility was 51.5%. The 24th contract’s was 14.2%.',
     'Near months react to today’s weather, today’s storage level and today’s pipeline problems. Far months are anchored by what it costs to drill new wells, which changes slowly.',
     'Economists call this pattern the Samuelson effect. For a trader it means the same dollar position carries very different risk depending on the delivery month.']),
 '<h3 class="figh">Annualized volatility of daily returns, by position on the curve</h3>'+bars+'<p class="credit">Source: NYMEX Henry Hub futures, daily closing prices (Databento), June 2010 to March 2026. Position 1 = nearest contract still trading.</p>',
 'Data: Databento NYMEX NG outrights, June 2010 to 27 March 2026. Closing price = last trade of each UTC calendar day, Monday to Friday (Sunday-evening bars dropped, so Monday returns run from the Friday close). For each day, contracts were ranked by delivery month (contracts in their last three trading days dropped); daily log returns of each contract were grouped by rank; standard deviation × √252. Results: rank 1 51.5%, 2 45.2%, 3 41.6%, 6 32.1%, 12 21.7%, 24 14.2%.'))

# ---------- roll and expiry
roll=[(10,'Oct','Nov → Dec',8.4),(9,'Sep','Oct → Nov',5.6),(4,'Apr','May → Jun',4.1),(1,'Jan','Feb → Mar',-4.4),(12,'Dec','Jan → Feb',-1.4)]
tbl=table([['Calendar month','Roll','2nd vs 1st']]+[[b,c_,f'{v:+.1f}%'.replace('-','−')] for a,b,c_,v in roll],['32%','36%','32%'])
write('c5-roll', content(C,'c5-roll','Expiry, rolling and the shape of returns',
 ps(['NYMEX gas futures stop trading three business days before the first day of the delivery month. Physical buyers and sellers then fix most next-month deals during bidweek, the last days of the month.',
     'Anyone who wants to stay in the market must roll: close the expiring contract and open the next one. The table shows how much more the second contract cost than the first, on average, in each calendar month.',
     'In autumn the next month is often much more expensive, because it is closer to winter. If the curve keeps its shape, the new contract drifts down toward the old price as it becomes the front month. A long position that keeps rolling gives up that difference. A short position collects it.']),
 '<h3>Average premium of the second contract, 2010–2026</h3>'+tbl+'<p>Example: in October the December contract cost 8.4% more than November on average.</p>',
 'Sources: U.S. EIA futures price definitions: natural gas contracts expire three business days prior to the first calendar day of the delivery month. S&P Global Platts: bidweek is the three-day period near the end of the month when fixed-price and basis trades for monthly indexes are done. Data: Databento NYMEX NG outrights, June 2010 to March 2026; daily ratio of the second to the first contract closing price minus 1, Monday to Friday, averaged by calendar month. All months: Jan −4.4%, Feb +0.6%, Mar +2.4%, Apr +4.1%, May +3.8%, Jun +1.3%, Jul +0.2%, Aug +2.0%, Sep +5.6%, Oct +8.4%, Nov +3.5%, Dec −1.4%.', mode='side'))
print('ch5 done')
