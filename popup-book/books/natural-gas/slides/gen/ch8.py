import sys; sys.path.insert(0,'/home/claude/natgas-deck/gen')
from build import *
from charts import chart, legend, BLUE, AMBER, GREY
import pandas as pd, numpy as np

C=8
write('ch8', opener(C,'ch8',
 'Five weeks that every gas trader remembers: a fund that bet on a spread, a squeeze, two storms and one fire.',
 'ch8','Blueprint-style drawing of a large Gulf Coast natural gas processing and export site at night, with storage tanks, flare stacks and a ship at the dock.',
 'Chapter opener. Each episode in this chapter links back to a mechanism from earlier chapters: spreads (Chapter 5), storage (Chapter 4), weather (Chapter 7) and LNG exports (Chapter 6).'))

h=pd.read_csv('/home/claude/natgas-deck/hh_daily.csv'); h.columns=['date','v']; h['date']=pd.to_datetime(h['date']); h=h.set_index('date').v
SRC_SPOT='EIA, Henry Hub natural gas spot price, daily (series RNGWHHD)'

# ---------- overview timeline
d=h['2006-01-01':'2026-10-31']
ep=[('2006-09-15','Amaranth, 2006'),('2018-11-14','Nov 2018'),('2021-02-17','Uri, 2021'),('2022-06-09','Freeport, 2022'),('2026-01-23','Fern, 2026')]
dots=[(pd.Timestamp(a),h[a],AMBER,9) for a,_ in ep]
ch=chart([dict(x=list(d.index),y=list(d.values),color=BLUE,w=1.6)],980,450,(pd.Timestamp('2006-01-01'),pd.Timestamp('2026-12-31')),(0,32),[0,10,20,30],
 [(pd.Timestamp(f'{y}-01-01'),str(y)) for y in (2006,2010,2014,2018,2022,2026)],
 ann=[dict(x=pd.Timestamp('2006-09-15'),y=h['2006-09-15'],text='Amaranth',dx=-10,dy=10,align='l',w=200),
      dict(x=pd.Timestamp('2018-11-14'),y=h['2018-11-14'],text='Nov 2018',dx=0,dy=-74,align='c',w=160),
      dict(x=pd.Timestamp('2021-02-17'),y=h['2021-02-17'],text='Uri: $23.86',dx=-16,dy=-14,align='r',w=200),
      dict(x=pd.Timestamp('2022-06-09'),y=h['2022-06-09'],text='Freeport',dx=0,dy=-74,align='c',w=160),
      dict(x=pd.Timestamp('2026-01-23'),y=h['2026-01-23'],text='Fern: $30.72',dx=-18,dy=-14,align='r',w=220)],
 dots=dots,
 aria='Line chart of the daily Henry Hub spot price from 2006 to 2026 with five episodes marked: Amaranth in September 2006, the November 2018 squeeze, Winter Storm Uri in February 2021 at $23.86, the Freeport LNG fire in June 2022, and Winter Storm Fern in January 2026 at a record $30.72.',
 yfmt=lambda v: f'${v:g}')
write('c8-map', content(C,'c8-map','Five episodes, twenty years',
 ps(['Most days, gas prices move a few percent. A handful of weeks did far more, and each one exposed a mechanism from the earlier chapters.',
     ['<b>2006:</b> a hedge fund’s spread bet (Chapter 5)','<b>2018:</b> low storage meets a cold forecast (Chapters 4 and 7)','<b>2021 and 2026:</b> storms cut supply and lift demand together','<b>2022:</b> an export plant goes offline (Chapter 6)'],
     'The chart shows the daily spot price at Henry Hub. The two storms set the highest prices in the series.']),
 ch+f'<p class="credit">Source: {SRC_SPOT}, January 2006 to October 2026. Dots: the episode dates used in this chapter.</p>',
 'Data: EIA daily Henry Hub spot price. Marked dates and prices: 15 September 2006; 14 November 2018; 17 February 2021, $23.86; 9 June 2022, $8.16; 23 January 2026, $30.72, a nominal record (EIA Short-Term Energy Outlook, February 2026).', mode='chart'))

# ---------- Amaranth
ch=chart([dict(x=[1,2,3],y=[2.49,1.15,0.58],color=AMBER,bar=120)],660,380,(0.4,3.6),(0,3),[0,1,2,3],[(1,'Late Aug'),(2,'15 Sep'),(3,'Late Sep')],xw=150,
 ann=[dict(x=1,y=2.49,text='$2.49',align='c',w=160,dy=-36),dict(x=2,y=1.15,text='$1.15',align='c',w=160,dy=-36),dict(x=3,y=0.58,text='$0.58',align='c',w=160,dy=-36)],
 aria='Bar chart of the March 2007 minus April 2007 natural gas futures spread in 2006: $2.49 in the last week of August, $1.15 on 15 September and 58 cents in late September.',
 yfmt=lambda v: f'${v:g}')
write('c8-amaranth', content(C,'c8-amaranth','2006: Amaranth and the widowmaker',
 ps(['Amaranth Advisors was a hedge fund with about $9 billion under management. Its gas desk held huge positions that winter contracts would rise against the following spring months, including March 2007 against April 2007.',
     'In August 2006 the fund moved much of its trading from NYMEX to ICE, where its position size had no limits. Then gas prices fell steeply in August and September, and the spread fell from $2.49 to 58 cents in about a month.',
     {'note':'By the end of September 2006 the fund had lost about $6.6 billion, and it collapsed.'}]),
 '<h3 class="figh">March 2007 minus April 2007 futures, autumn 2006</h3>'+ch+'<p class="credit">Source: The New York Times, 29 September 2006. Spread in $/MMBtu.</p>',
 'Sources: The New York Times, 29 September 2006: Amaranth bet that the March–April spread for 2007 and 2008 would widen; the March–April 2007 spread was $2.49 during the last week of August 2006, fell to $1.15 by 15 September and later to 58 cents. U.S. Senate Permanent Subcommittee on Investigations, “Excessive Speculation in the Natural Gas Market” (25 June 2007): Amaranth dominated the U.S. natural gas market in 2006; in August 2006 it traded on ICE rather than NYMEX so it could trade without restrictions on position size; losses of $6.6 billion (Risk.net on the report). Assets of up to $9.2 billion at its peak (Wikipedia, citing press reports). FERC later found that the lead gas trader, Brian Hunter, had manipulated NYMEX settlement prices in early 2006; FERC said the collapse was not related to those manipulations (NGI).', mode='fig'))

# ---------- November 2018
def ld(s):
    x=pd.read_excel(f'/home/claude/natgas-deck/data/{s}.xls',sheet_name='Data 1',skiprows=2); x.columns=['date',s]; x['date']=pd.to_datetime(x['date']); return x.set_index('date')[s]
c1=ld('RNGC1'); c2=ld('RNGC2')
dec=pd.concat([c2['2018-10-01':'2018-10-29'], c1['2018-10-30':'2018-11-28']]).drop(pd.Timestamp('2018-11-22'))
xs=list(dec.index)
band=[dict(x=[pd.Timestamp('2018-09-24'),pd.Timestamp('2018-12-03')],lo=[2.63,2.63],hi=[3.95,3.95],color='#C9DCEA',op=0.6)]
ch=chart([dict(x=xs,y=list(dec.values),color=BLUE,w=3)],980,430,(pd.Timestamp('2018-09-24'),pd.Timestamp('2018-12-03')),(2.5,5.0),[2.5,3.0,3.5,4.0,4.5,5.0],
 [(pd.Timestamp('2018-10-01'),'1 Oct'),(pd.Timestamp('2018-10-15'),'15 Oct'),(pd.Timestamp('2018-11-01'),'1 Nov'),(pd.Timestamp('2018-11-15'),'15 Nov'),(pd.Timestamp('2018-11-28'),'28 Nov')],
 ann=[dict(x=pd.Timestamp('2018-09-27'),y=2.85,text='95% range implied by options: $2.63–$3.95',dy=-14,align='l',w=560,lite=True),
      dict(x=pd.Timestamp('2018-11-14'),y=4.837,text='14 Nov: $4.837, +17.9%',dx=-16,dy=-16,align='r',w=320),
      dict(x=pd.Timestamp('2018-11-15'),y=4.038,text='15 Nov: −16.5%',dx=14,dy=10,align='l',w=220,lite=True),
      dict(x=pd.Timestamp('2018-11-28'),y=4.715,text='Expiry: $4.715',dx=-8,dy=-48,align='r',w=220)],
 dots=[(pd.Timestamp('2018-11-14'),4.837,AMBER,8),(pd.Timestamp('2018-11-28'),4.715,AMBER,8)],
 aria='Line chart of the December 2018 natural gas futures contract from 1 October to its expiry on 28 November 2018, against the shaded 95% range of $2.63 to $3.95 implied by options at the start of November. The price broke above the range, jumped to $4.837 on 14 November and expired at $4.715.',
 yfmt=lambda v: f'${v:.2f}', bands=band, xw=110)
write('c8-2018', content(C,'c8-2018','November 2018: the options squeeze',
 ps(['Storage ended October 2018 at its lowest level since 2005. Then weather forecasts for November turned colder than expected.',
     'At the start of the month, options priced December gas inside $2.63 to $3.95 with 95% confidence. On 14 November the December contract settled up 17.9%. The next day it fell 16.5%.',
     'OptionSellers.com, a firm that sold call options for private clients, told them on 15 November that a “catastrophic loss event” had wiped out their accounts.']),
 ch+f'<p class="credit">December 2018 contract, daily settlement. Source: EIA (series RNGC1 and RNGC2); range from EIA Today in Energy, 7 December 2018.</p>',
 'Sources: Oil & Energy Online, November–December 2018: the spike was attributed to falling oil prices, colder-than-expected weather forecasts and record-low inventories. EIA Today in Energy, 7 December 2018 (id=37713): inventories at the end of October 2018 were the lowest since 2005; based on futures and options for December delivery during the five days ending 1 November, the 95% confidence interval was $2.63 to $3.95 per MMBtu. EIA NYMEX settlement series: December 2018 contract (contract 2 until the November contract expired on 29 October, contract 1 after); 13 November $4.101, 14 November $4.837 (+17.9%), 15 November $4.038 (−16.5%), 28 November $4.715 (expiry, also reported by S&P Global, 4 December 2018). OptionSellers.com: email titled “Catastrophic Loss Event” of 15 November 2018 reported a loss from a short call position in natural gas and margin calls owed to INTL FCStone (press reports, including Oilprice.com and SteadyOptions). Chapter 9 shows that funds held their largest net long of 2016–2026 on 13 November 2018.', mode='chart'))

# ---------- Uri
u=h['2021-02-01':'2021-02-28']
ch=chart([dict(x=list(u.index),y=list(u.values),color=BLUE,w=3)],980,430,(pd.Timestamp('2021-01-29'),pd.Timestamp('2021-02-28')),(0,28),[0,5,10,15,20,25],
 [(pd.Timestamp(f'2021-02-{d:02d}'),f'{d} Feb') for d in (1,8,15,22)],
 ann=[dict(x=pd.Timestamp('2021-02-17'),y=23.86,text='17 Feb: $23.86',dx=-18,dy=-14,align='r',w=260),
      dict(x=pd.Timestamp('2021-02-08'),y=3.40,text='8 Feb: $3.40',dx=0,dy=-48,align='c',w=200,lite=True)],
 dots=[(pd.Timestamp('2021-02-17'),23.86,AMBER,8)],
 aria='Line chart of the Henry Hub daily spot price in February 2021. It rose from about $3.40 on 8 February to $23.86 on 17 February, then fell back below $3 by 23 February.',
 yfmt=lambda v: f'${v:g}')
write('c8-uri', content(C,'c8-uri','February 2021: Winter Storm Uri',
 ps(['Extreme cold reached Texas. Wells froze, which the industry calls freeze-offs, and power outages stopped more equipment.',
     'U.S. dry gas production fell from 90.7 Bcf/d on 8 February to about 69.7 Bcf/d on 17 February. At the same time, demand hit a daily record of 148.3 Bcf on 14 February.',
     'Storage covered the gap: 338 Bcf left storage in one week. Henry Hub spot reached $23.86, then fell back within a week.']),
 ch+f'<p class="credit">Source: {SRC_SPOT}.</p>',
 'Sources: EIA Natural Gas Weekly Update, 18 February 2021: dry production fell 21.0 Bcf/d, from 90.7 Bcf/d on 8 February to about 69.7 Bcf/d on 17 February; Texas fell over 10 Bcf/d. EIA Today in Energy, 25 February 2021 (id=46896): Texas production fell almost 45% to 11.8 Bcf/d on 17 February (IHS Markit estimates). EIA Today in Energy, 26 February 2021 (id=46916): estimated U.S. demand of 148.3 Bcf on 14 February, a single-day record (IHS Markit); storage fell 338 Bcf in the week ending 19 February 2021. EIA Today in Energy, 13 March 2024 (id=61563): power outages across Texas also contributed to production losses. EIA daily spot: 8 February $3.40; 17 February $23.86; 23 February $2.94.', mode='chart'))

# ---------- Freeport
f=h['2022-05-02':'2022-07-29']
ch=chart([dict(x=list(f.index),y=list(f.values),color=BLUE,w=3),dict(x=[pd.Timestamp('2022-06-09')]*2,y=[5.0,8.0],color='#8A9BAD',w=1.5,dash='5 5')],980,430,(pd.Timestamp('2022-04-22'),pd.Timestamp('2022-07-31')),(4,10),[4,6,8,10],
 [(pd.Timestamp('2022-05-01'),'1 May'),(pd.Timestamp('2022-06-01'),'1 Jun'),(pd.Timestamp('2022-07-01'),'1 Jul')],xw=110,
 ann=[dict(x=pd.Timestamp('2022-06-08'),y=9.43,text='8 Jun: fire',dx=-14,dy=-30,align='r',w=200),
      dict(x=pd.Timestamp('2022-06-09'),y=4.95,text='9 Jun: $8.16, down $1.27',dx=8,dy=-6,align='l',w=340),
      dict(x=pd.Timestamp('2022-06-30'),y=6.54,text='30 Jun: $6.54',dx=0,dy=-62,align='c',w=220,lite=True)],
 dots=[(pd.Timestamp('2022-06-08'),9.43,AMBER,8),(pd.Timestamp('2022-06-09'),8.16,AMBER,8)],
 aria='Line chart of the Henry Hub daily spot price from May to July 2022. After the Freeport LNG fire on 8 June the price fell $1.27 to $8.16 on 9 June and ended June at $6.54.',
 yfmt=lambda v: f'${v:g}')
write('c8-freeport', content(C,'c8-freeport','June 2022: Freeport LNG goes dark',
 ps(['On 8 June 2022 a fire shut the Freeport LNG export plant in Texas. Freeport could take about 2 Bcf/d of gas, 17% of U.S. export capacity.',
     'That gas now stayed in the U.S. market. Henry Hub spot fell $1.27 the next day. On 14 June Freeport said it would not return to full service until late 2022, and futures fell about 16%.',
     {'note':'Henry Hub fell while Europe was short of gas. In January to May 2022, 72% of Freeport’s exports had gone to Europe.'}]),
 ch+f'<p class="credit">Source: {SRC_SPOT}.</p>',
 'Sources: EIA Today in Energy, 23 June 2022 (id=52859): the shutdown reduces U.S. LNG export capacity by about 2 Bcf/d, or 17%; Freeport’s three trains have a baseload capacity of 1.98 Bcf/d; in January–May 2022, 72% of Freeport’s exports went to Europe. EIA Today in Energy, 19 July 2022 (id=53079): Henry Hub spot fell $1.27 to $8.16 on 9 June and ended June at $6.54. S&P Global, 14 June 2022: Freeport said the terminal would not return to full service until late 2022. EIA NYMEX settlement (RNGC1): 13 June $8.609, 14 June $7.189 (−16.5%). Chapter 6 covers U.S. LNG exports and the link to Europe.', mode='chart'))

# ---------- Fern
g=h['2026-01-02':'2026-02-27']
ch=chart([dict(x=list(g.index),y=list(g.values),color=BLUE,w=3)],980,430,(pd.Timestamp('2026-01-01'),pd.Timestamp('2026-02-28')),(0,32),[0,10,20,30],
 [(pd.Timestamp('2026-01-01'),'1 Jan'),(pd.Timestamp('2026-01-15'),'15 Jan'),(pd.Timestamp('2026-02-01'),'1 Feb'),(pd.Timestamp('2026-02-15'),'15 Feb')],
 ann=[dict(x=pd.Timestamp('2026-01-23'),y=30.72,text='23 Jan: $30.72, a record',dx=-18,dy=-14,align='r',w=380),
      dict(x=pd.Timestamp('2026-02-02'),y=4.40,text='2 Feb: $4.40',dx=-14,dy=8,align='r',w=220,lite=True)],
 dots=[(pd.Timestamp('2026-01-23'),30.72,AMBER,8),(pd.Timestamp('2026-02-02'),4.40,AMBER,8)],
 aria='Line chart of the Henry Hub daily spot price in January and February 2026. It rose from about $3 in mid-January to a record $30.72 on 23 January, then fell to $4.40 by 2 February.',
 yfmt=lambda v: f'${v:g}')
write('c8-fern', content(C,'c8-fern','January 2026: Winter Storm Fern',
 ps(['Fern brought extreme cold, snow and ice from New Mexico to New England. Heating demand jumped while wells froze.',
     'U.S. demand set a record for any seven-day period. Storage fell by 360 Bcf in the week ending 30 January, the largest weekly withdrawal ever reported.',
     'Henry Hub spot reached $30.72 on 23 January, a nominal record. Ten days later it was back at $4.40.']),
 ch+f'<p class="credit">Source: {SRC_SPOT}.</p>',
 'Sources: EIA Short-Term Energy Outlook, February 2026: Henry Hub set a nominal record of $30.72 on 23 January; January averaged $7.72. EIA Today in Energy, 5 February 2026 (id=67124): stocks fell 360 Bcf in the week ending 30 January 2026, the largest weekly net withdrawal in the history of the Weekly Natural Gas Storage Report; the storm brought extreme cold, heavy snow and ice from New Mexico to New England (NOAA). The previous record was 359 Bcf, week ending 5 January 2018 (S&P Global, 25 February 2021). AGA: highest seven-day rolling average of U.S. demand on record, 167.4 Bcf/d for 24–30 January (Natural Gas Market Indicators, 5 February 2026, S&P Global data), later given as 165.6 Bcf/d (AGA Winter Storm Fern one-pager, April 2026). AGA: Henry Hub at $4.40 on 2 February. EIA STEO: production fell because of temporary well freeze-offs.', mode='chart'))
print('ch8 done')
