import sys; sys.path.insert(0,'/home/claude/natgas-deck/gen')
from build import *
from charts import chart, legend, BLUE, AMBER, GREY
import pandas as pd, numpy as np

C=7
write('ch7', opener(C,'ch7',
 'The market trades the weather forecast, not the weather. That is why gas is calm in summer and wild in January.',
 'ch7','Blueprint-style drawing of a winter storm over a snowy suburb at night, with isobar lines and a cold front drawn in the sky, lit windows and a weather-station mast.',
 'Chapter opener, deep winter: the season of the biggest price moves.'))

# ---------- forecasts
fl=flow([('New model run','The GFS weather model runs four times a day and looks 16 days ahead.',False),
         ('Degree days and demand change','Analysts turn the new temperatures into degree days, then into expected demand and storage draws.',False),
         ('Price moves','The price moves on the change, often before a single cold day has happened.',True)])
write('c7-forecast', content(C,'c7-forecast','The market trades the forecast',
 ps(['Gas prices react to weather news, and the news arrives on a timetable.',
     'NOAA’s Global Forecast System runs four times a day and gives forecasts up to 16 days ahead. The Climate Prediction Center issues its 6–10 day and 8–14 day outlooks every day between 3 and 4 p.m. Eastern time.',
     'A cold forecast that turns warm can push prices down even in the middle of winter. What matters is the change in expected degree days compared with what the market already believed.',
     {'note':'For this reason traders watch the difference between two model runs more closely than the forecast itself.'}]),
 fl,
 'Sources: NOAA Environmental Modeling Center, GFS: “The GFS is run four times a day, producing forecasts up to 16 days in advance.” NOAA Climate Prediction Center, Extended range outlooks: 6–10 day and 8–14 day outlooks issued daily between 3 PM and 4 PM Eastern time. Degree days: Chapter 3.'))

# ---------- vol by month (EIA settlement data)
SRC_EIA='NYMEX Henry Hub front-month settlement prices published by EIA (series RNGC1 and RNGC2), June 2010 to April 2024'
vm={1:75,2:59,3:45,4:46,5:47,6:50,7:44,8:40,9:48,10:49,11:60,12:62}
xs=list(range(1,13))
ch=chart([dict(x=xs,y=[vm[i] for i in xs],color=BLUE,bar=46)],980,430,(-0.3,12.6),(0,80),[0,20,40,60],[(i,'JFMAMJJASOND'[i-1]) for i in xs],
 ann=[dict(x=1,y=75,text='Jan: 75%',dx=32,dy=-16,align='l',w=200),dict(x=8,y=40,text='Aug: 40%',dy=-66,align='c',w=160)],
 aria='Bar chart of the annualized volatility of the front-month natural gas futures contract by calendar month, June 2010 to April 2024. January is highest at 75%; August is lowest at 40%.',
 yfmt=lambda v: f'{v:g}%')
write('c7-season', content(C,'c7-season','Volatility follows the seasons',
 ps(['The front-month contract moves almost twice as much in January as in August.',
     'In winter, a few degrees of forecast change swing heating demand by many Bcf per day, and storage is being drawn down. In summer, demand from air conditioning moves less, and storage is filling.',
     'The bars show the annualized volatility of daily settlement-to-settlement returns, grouped by calendar month.']),
 ch+f'<p class="credit">Source: {SRC_EIA}. EIA’s series ends on 5 April 2024.</p>',
 'Data: EIA, NYMEX futures prices, natural gas contract 1 and contract 2, daily settlement ($/MMBtu). Daily log return of the nearest contract; on the first day after an expiry the return is taken from the previous day’s contract 2, so every return compares the same contract. 3,487 daily returns, 8 June 2010 to 5 April 2024. Standard deviation by calendar month × √252: Jan 75%, Feb 59%, Mar 45%, Apr 46%, May 47%, Jun 50%, Jul 44%, Aug 40%, Sep 48%, Oct 49%, Nov 60%, Dec 62%. All months: 52.8%.', mode='chart'))

# ---------- daily move math + fat tails
bars=hbars([('Beyond 3σ, actual',44,AMBER),('Beyond 3σ, bell curve',9.4,GREY),('Beyond 4σ, actual',15,AMBER),('Beyond 4σ, bell curve',0.2,GREY)],50,'',labw=300,valw=80)
write('c7-daily', content(C,'c7-daily','From volatility to a daily move',
 ps(['Option prices imply a volatility for each contract. A trader can turn it into a typical one-day move, one standard deviation (σ): <b>daily σ = annual volatility ÷ √252</b>, because a year has about 252 trading days.',
     'At 60% annual volatility the daily σ is 3.8%. With gas at $4.00, that is about 15 cents, or $1,500 per contract.',
     'The rule assumes a bell curve, and gas does not follow one. From 2010 to 2024 the front month’s daily σ was 3.3%, so 3σ is a move of about 10%. A bell curve expects 9 such days in that period. There were 44.',
     {'note':'November 2018: options implied a 95% range of $2.63 to $3.95 for December gas. The contract expired at $4.715.'}]),
 '<h3 class="figh">Days with very large moves, June 2010 to April 2024</h3>'+bars+f'<p class="credit">Count of daily moves larger than 3σ (about 10%) and 4σ (about 13%), against the count a bell curve with the same σ expects in 3,487 trading days. Source: {SRC_EIA}.</p>',
 'Arithmetic: 60 / √252 = 3.78%; 0.0378 × $4.00 = $0.151; × 10,000 MMBtu = $1,512. Data: daily settlement-to-settlement log returns of the nearest contract (EIA RNGC1/RNGC2, same-contract returns across expiries), 8 June 2010 to 5 April 2024, 3,487 days; σ = 3.33%. |return| > 3σ: 44 days (normal distribution: 9.4). |return| > 4σ: 15 days (normal: 0.2). Excess kurtosis 7.3. EIA Today in Energy, 7 December 2018 (id=37713): based on futures and options for December 2018 delivery during the five days ending 1 November, the 95% confidence interval was $2.63 to $3.95 per MMBtu. S&P Global, 4 December 2018: the December contract settled and expired at $4.715 per MMBtu.', mode='side'))

# ---------- tails: dot chart of the 20 largest moves
import json
top=json.load(open('/home/claude/natgas-deck/data/top20_eia.json'))
bym={}
for d,v in top: bym.setdefault(pd.Timestamp(d).month,[]).append((d,v))
dots=[]; pos={}
for m,lst in bym.items():
    lst=sorted(lst,key=lambda t:t[1]); n=len(lst)
    for k,(d,v) in enumerate(lst):
        x=m+(k-(n-1)/2)*0.22
        pos[d]=(x,v)
        dots.append((x,v,AMBER if m in (11,12,1,2) else BLUE,8))
bands=[dict(x=[0.3,2.5],lo=[-35,-35],hi=[50,50],color='#C9DCEA',op=0.45),dict(x=[10.5,12.6],lo=[-35,-35],hi=[50,50],color='#C9DCEA',op=0.45)]
x1,y1=pos['2022-01-27']; x2,y2=pos['2018-11-14']; x3,y3=pos['2022-06-14']
ch=chart([],980,470,(-0.4,12.6),(-35,50),[-20,0,20,40],[(i,'JFMAMJJASOND'[i-1]) for i in xs],
 ann=[dict(x=x1,y=y1,text='27 Jan 2022: +46.5%, last trading day of the February contract',dx=22,dy=-18,align='l',w=560),
      dict(x=x2,y=y2,text='14 Nov 2018: +17.9%',dx=-20,dy=-40,align='r',w=280),
      dict(x=x3,y=y3,text='14 Jun 2022: −16.5%, Freeport LNG outage',dx=-30,dy=18,align='l',w=520,lite=True),
      dict(x=11.55,y=46,text='Nov–Feb',align='c',w=160,dy=-6,lite=True)],
 bands=bands,dots=dots,zero=True,
 aria='Dot chart of the 20 largest daily moves of the front-month natural gas contract, June 2010 to April 2024, placed by calendar month. Ten fall in November to February; the largest is +46.5% on 27 January 2022.',
 yfmt=lambda v: (f'+{v:g}%' if v>0 else (f'−{abs(v):g}%' if v<0 else '0')))
write('c7-tails', content(C,'c7-tails','Winter tails point up',
 ps(['Each dot is one of the 20 largest one-day moves of the front month from 2010 to 2024. Half of them fall between November and February, a third of the year.',
     'Winter moves also lean upward. The skewness of daily returns from November to February is +0.64. From May to September it is −0.06, close to zero.',
     'An option seller in winter therefore faces sudden spikes more than slow declines. Chapter 8 shows November 2018.']),
 ch+f'<p class="credit">Shaded: November to February. Source: {SRC_EIA}.</p>',
 'Data: daily settlement-to-settlement changes of the nearest contract (EIA RNGC1/RNGC2, same-contract returns across expiries), 8 June 2010 to 5 April 2024. The 20 largest absolute moves: ' + '; '.join(f'{pd.Timestamp(d):%d %b %Y} {v:+.1f}%' for d,v in top) + '. By month: January 6, February 2, November 2, June 3, October 2, March, May, July, August and September 1 each. Skewness of daily log returns: November–February +0.64, May–September −0.06. Context: 27 January 2022 was the last trading day of the February 2022 contract (settlement $4.277 → $6.265); 14 June 2022, Freeport LNG said its outage would last at least three months (S&P Global, 14 June 2022); 14 November 2018: EIA (id=37713) reports that inventories ended October 2018 at the lowest level since 2005.', mode='chart'))
print('ch7 done')
