import sys; sys.path.insert(0,'/home/claude/natgas-deck/gen')
from build import *
from charts import chart, legend, BLUE, AMBER, GREY
import pandas as pd, numpy as np

C=9
write('ch9', opener(C,'ch9',
 'Producers, banks, funds and option sellers meet in the same contract. Each one wants something different from the price.',
 'ch9','Blueprint-style drawing of a modern trading room at night, with rows of desks, multiple screens and a wall display of a price curve.',
 'Chapter opener. This chapter covers who holds gas futures, how to read their positions, the three basic ways to trade, and the weekly calendar of data that moves the price.'))

cot=pd.read_csv('/home/claude/natgas-deck/data/cot_ng.csv',parse_dates=['date'])
L=cot.iloc[-1]
nets=[('Producers, merchants, processors, users',int(L.pm_l-L.pm_s)),('Swap dealers',int(L.sd_l-L.sd_s)),('Managed money',int(L.mm_l-L.mm_s)),('Other reportables',int(L.or_l-L.or_s))]
asof=f'{L.date:%-d %B %Y}'

def divbars(items, maxv, half=280):
    rows=''
    for lab,v in items:
        w=max(4,round(abs(v)/maxv*half)); col=BLUE if v>0 else AMBER
        neg=f'<div class="dbb" style="width:{w}px;background:{col}"></div>' if v<0 else ''
        pos=f'<div class="dbb" style="width:{w}px;background:{col}"></div>' if v>0 else ''
        val=f'{v:+,}'.replace('-','−')
        rows+=(f'<div class="db"><p class="dbl">{lab}</p><div class="dbt"><div class="dbh neg">{neg}</div><div class="dbh">{pos}</div></div><p class="dbv">{val}</p></div>')
    axis='<div class="dbax"><p style="width:250px"></p><p style="width:280px;text-align:left">← net short</p><p style="width:280px;text-align:right">net long →</p></div>'
    return '<div class="dbars">'+rows+axis+'</div>'

write('c9-players', content(C,'c9-players','Who holds gas futures',
 ps(['Every Friday at 3:30 p.m. Eastern time, the CFTC publishes the positions of large traders as of Tuesday. It sorts them into four groups:',
     ['<b>Producers and users:</b> firms that handle physical gas and hedge it','<b>Swap dealers:</b> sell swaps to clients and hedge them with futures','<b>Managed money:</b> trading advisors, commodity pools and funds','<b>Other reportables:</b> all other large traders'],
     f'On {asof}, swap dealers and funds held almost mirror-image positions.']),
 f'<h3 class="figh">Net futures position by group, {asof} (contracts)</h3>'+divbars(nets,250000)+'<p class="credit">Long minus short, excluding spread positions. NYMEX Henry Hub futures (CFTC code 023651), futures only. One contract = 10,000 MMBtu. Source: CFTC, Disaggregated Commitments of Traders.</p>',
 'Sources: CFTC, Commitments of Traders: reports are based on Tuesday positions and generally released Friday at 3:30 p.m. Eastern time. CFTC Disaggregated Explanatory Notes: a producer/merchant/processor/user predominantly engages in the production, processing, packing or handling of a physical commodity and uses futures to manage or hedge those risks; a swap dealer deals primarily in swaps for a commodity and uses futures to manage or hedge that risk; managed money is a registered commodity trading advisor, a registered commodity pool operator or an unregistered fund identified by the CFTC; classification follows each trader’s self-reported business on CFTC Form 40. Data: CFTC disaggregated futures-only file, '+asof+': '+'; '.join(f'{a} {b:+,}' for a,b in nets)+'. Open interest '+f'{int(L.oi):,}'+'.', mode='chart'))

# ---------- managed money over time
mx=cot.loc[cot.mm_net.idxmax()]; mn=cot.loc[cot.mm_net.idxmin()]
ch=chart([dict(x=list(cot.date),y=list(cot.mm_net/1000),color=BLUE,w=2.2)],980,440,(pd.Timestamp('2014-11-01'),pd.Timestamp('2026-12-31')),(-400,350),[-300,-200,-100,0,100,200,300],
 [(pd.Timestamp(f'{y}-01-01'),str(y)) for y in (2016,2018,2020,2022,2024,2026)],
 ann=[dict(x=mx.date,y=mx.mm_net/1000,text=f'{mx.date:%-d %b %Y}: +{int(mx.mm_net):,}',dx=16,dy=-20,align='l',w=380),
      dict(x=mn.date,y=mn.mm_net/1000,text=f'{mn.date:%-d %b %Y}: −{abs(int(mn.mm_net)):,}',dx=16,dy=-8,align='l',w=380),
      dict(x=L.date,y=L.mm_net/1000,text=f'{L.date:%-d %b %Y}: −{abs(int(L.mm_net)):,}',dx=-16,dy=18,align='r',w=380,lite=True)],
 dots=[(mx.date,mx.mm_net/1000,AMBER,8),(mn.date,mn.mm_net/1000,AMBER,8),(L.date,L.mm_net/1000,AMBER,8)],
 zero=True,
 aria='Line chart of the managed-money net futures position in NYMEX Henry Hub natural gas, weekly from 2016 to November 2026. It peaked at a net long of 279,113 contracts on 13 November 2018, bottomed at a net short of 331,548 on 11 February 2020, and stood at a net short of 240,300 on 24 November 2026.',
 yfmt=lambda v: (f'+{v:g}k' if v>0 else (f'−{abs(v):g}k' if v<0 else '0')))
write('c9-cot', content(C,'c9-cot','Reading the fund position',
 ps(['Traders watch managed money most closely, because funds can change their view in days.',
     f'The largest net long in this data came on {mx.date:%-d %B %Y}, one day before the 17.9% jump in Chapter 8. The largest net short came in February 2020, when Henry Hub spot averaged $1.91.',
     {'note':'A large position on one side does not say when the price will turn. It says how many traders would have to exit together if the story changes.'}]),
 ch+'<p class="credit">Managed money, long minus short, NYMEX Henry Hub futures only, weekly (Tuesday positions). Source: CFTC, Disaggregated Commitments of Traders, January 2016 to November 2026.</p>',
 f'Data: CFTC disaggregated futures-only files 2016–2026, NAT GAS NYME (code 023651); net = managed money long − managed money short (spread positions excluded). Maximum +{int(mx.mm_net):,} on {mx.date:%-d %B %Y}; minimum {int(mn.mm_net):,} on {mn.date:%-d %B %Y}; latest {int(L.mm_net):,} on {L.date:%-d %B %Y}. EIA daily Henry Hub spot, February 2020 average: $1.91 per MMBtu. 14 November 2018: December contract settled +17.9% (EIA RNGC1).', mode='chart'))

# ---------- three ways to trade (cards with small charts)
def tk(v): return '0' if v==0 else (f'+${v:g}k' if v>0 else f'−${abs(v):g}k')
x=np.linspace(2,6,9)
c1=chart([dict(x=[2,6],y=[-20,20],color=BLUE,w=3),dict(x=[2,6],y=[20,-20],color=AMBER,w=3,dash='8 6')],480,200,(1.2,6.2),(-24,24),[-20,0,20],[(2,'$2'),(4,'$4'),(6,'$6')],
 zero=True,yfmt=tk,aria='Profit and loss of one natural gas futures contract bought or sold at $4.00, against the price at exit from $2 to $6: plus or minus $20,000.')
o=pd.read_pickle('/home/claude/natgas-deck/data/ng_out.pkl'); o['date']=pd.to_datetime(o['date']); o['cm']=pd.to_datetime(o['cm'])
if o['date'].dt.tz is not None: o['date']=o['date'].dt.tz_localize(None)
o=o[o.date.dt.dayofweek<5]
px=o.pivot_table(index='date',columns='cm',values='close',aggfunc='last').sort_index()
H=px[pd.Timestamp('2022-03-01')]['2021-10-01':'2022-02-24'].dropna(); J=px[pd.Timestamp('2022-04-01')]['2021-10-01':'2022-02-24'].dropna()
ix=H.index.intersection(J.index); H=H[ix]; J=J[ix]
c2=chart([dict(x=list(ix),y=list(H.values),color=BLUE,w=2.5),dict(x=list(ix),y=list(J.values),color=AMBER,w=2.5)],480,200,(pd.Timestamp('2021-08-25'),pd.Timestamp('2022-03-01')),(2,8),[2,4,6,8],
 [(pd.Timestamp('2021-10-01'),'Oct'),(pd.Timestamp('2021-12-01'),'Dec'),(pd.Timestamp('2022-02-01'),'Feb')],
 yfmt=lambda v: f'${v:g}',aria='March 2022 and April 2022 natural gas futures closing prices from October 2021 to February 2022. Both fell; the gap between them shrank from about $1.36 to about 5 cents.')
c3=chart([dict(x=[3,5,7],y=[2,2,-18],color=AMBER,w=3)],480,200,(2.2,7.2),(-21,6),[-15,0],[(3,'$3'),(5,'$5'),(7,'$7')],
 ann=[dict(x=3.2,y=2,text='keep the premium',dx=0,dy=-34,align='l',w=240),dict(x=6.3,y=-14,text='loss grows with price',dx=-24,dy=-6,align='r',w=280)],
 zero=True,yfmt=tk,aria='Profit and loss at expiry of selling one $5.00 call option for a premium of 20 cents: plus $2,000 below $5, then a loss that grows by $10,000 for every dollar above $5.20.')
c1+=legend([('Long',BLUE),('Short',AMBER)]); c2+=legend([('March 2022',BLUE),('April 2022',AMBER)])
cards=[('Outright futures',c1,'Buy or sell one contract of 10,000 MMBtu. Every 10-cent move is $1,000. Entry here: $4.00.','<b>Risk:</b> the price level itself.'),
       ('Calendar spread',c2,'Buy one month, sell another. Only the gap between them matters. In winter 2021/22 March–April fell from $1.36 to 5 cents.','<b>Risk:</b> the gap, which can move as violently as the price (Chapter 8).'),
       ('Options',c3,'Sell a $5 call for 20 cents: keep $2,000 if gas stays below $5. Above $5.20, the loss grows $10,000 per dollar.','<b>Risk for sellers:</b> a spike. Buyers can lose only the premium.')]
body=''.join(f'<div class="card"><h3>{t}</h3>{c}<p>{a}</p><p>{b}</p></div>' for t,c,a,b in cards)
write('c9-ways', f'''<section id="c9-ways">
{eyebrow(C)}
<h2 class="title">Three ways to hold a view</h2>
<div class="cards">{body}</div>
{foot(C)}
<aside>Arithmetic: one NYMEX Henry Hub contract = 10,000 MMBtu, so $0.10 = $1,000 and $2.00 = $20,000. Short call: strike $5.00, premium $0.20 = $2,000; break-even $5.20; at $7.00 the loss is ($7.00 − $5.00 − $0.20) × 10,000 = $18,000. Spread data: Databento NYMEX NG daily closing prices (last trade of each UTC day, Monday to Friday), March 2022 and April 2022 contracts, 1 October 2021 to 24 February 2022 (the March contract’s last trading day); March minus April: $1.364 on 1 October 2021, $0.048 on 24 February 2022 (Chapter 5). Option buyers’ maximum loss is the premium paid.</aside>
</section>
''')

# ---------- the week
def ev(t,x,hot=False): return f'<div class="ev{" hot" if hot else ""}"><p class="evt">{t}</p><p class="evx">{x}</p></div>'
daily=[ev('GFS weather model','Four runs a day, 16 days ahead'),ev('6–10 and 8–14 day outlooks','NOAA, 3–4 p.m. ET'),ev('Daily settlement','2:30 p.m. ET'),ev('Pipeline flow data','Estimates of output and LNG feedgas')]
days=[('Monday',[ev('Weekend forecasts priced','Trading reopened Sunday 6 p.m. ET')]),
      ('Tuesday',[ev('Positions recorded','The CFTC report uses Tuesday’s close')]),
      ('Wednesday',[ev('Storage surveys','Analysts estimate Thursday’s number')]),
      ('Thursday',[ev('10:30 a.m. ET: EIA storage','Weekly Natural Gas Storage Report',True)]),
      ('Friday',[ev('1:00 p.m. ET: rig count','Baker Hughes'),ev('3:30 p.m. ET: CFTC report','Commitments of Traders',True)])]
monthly=[ev('Expiry','Three business days before the delivery month'),ev('Bidweek','Last days of the month'),ev('EIA Short-Term Energy Outlook','Monthly forecast')]
grid='<div class="week">'+''.join(f'<div class="day"><p class="dayh">{d}</p>{"".join(e)}</div>' for d,e in days)+'</div>'
write('c9-week', f'''<section id="c9-week">
{eyebrow(C)}
<h2 class="title">A trader’s week</h2>
<p class="bandh">Every trading day</p>
<div class="band">{"".join(daily)}</div>
{grid}
<p class="bandh">Every month</p>
<div class="band">{"".join(monthly)}</div>
{foot(C)}
<aside>Sources: NOAA Environmental Modeling Center: the GFS runs four times a day with forecasts up to 16 days ahead. NOAA Climate Prediction Center: 6–10 and 8–14 day outlooks issued daily between 3 and 4 p.m. Eastern time. CME Group, Henry Hub Natural Gas futures specifications: CME Globex trading Sunday–Friday 6:00 p.m. to 5:00 p.m. ET with a 60-minute break each day beginning at 5:00 p.m.; trading at settlement ends at 2:30 p.m. ET. EIA: the Weekly Natural Gas Storage Report is released Thursdays at 10:30 a.m. ET, with holiday exceptions. Baker Hughes North America rig count: Fridays, about 1:00 p.m. ET, with holiday exceptions. CFTC: Commitments of Traders generally released Friday at 3:30 p.m. ET with Tuesday data. Expiry: three business days before the first calendar day of the delivery month (EIA). Bidweek: S&P Global Platts. Storage surveys: e.g. the S&P Global Platts survey of analysts.</aside>
</section>
''')

# ---------- closing
fl=flow([('Weather and demand','Chapters 3 and 7',False),('Supply: wells, pipes, LNG','Chapters 2 and 6',False),('Storage against the five-year average','Chapter 4',False),('The curve and the price','Chapters 5, 8 and 9',True)])
write('c9-end', content(C,'c9-end','How the pieces fit',
 ps(['Most of the gas market comes down to one question: will storage be short at the end of winter?',
     'Weather and the economy set demand. Wells, pipelines and LNG plants set supply. Every Thursday the gap between them appears as a change in storage.',
     'The curve turns the expected storage path into a price for each month. Positioning decides how violently that price moves when the answer changes.']),
 fl,
 'Closing slide. Suggested use: start each week from the storage number and the weather change, then check the curve and the fund position. The chapter numbers point back to the slides with the data.'))
print('ch9 done')
