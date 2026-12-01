import sys; sys.path.insert(0,'/home/claude/natgas-deck/gen')
from build import *
from charts import chart, legend, BLUE, AMBER, GREY, LIGHT, RULE, MUTED, INK
import pandas as pd, numpy as np

C=4
s=pd.read_csv('/home/claude/natgas-deck/data/storage_weekly.csv',index_col=0,parse_dates=True)['v']

write('ch4', opener(C,'ch4',
 'Where the gap between flat supply and seasonal demand goes: underground storage, filled in summer and drawn down in winter.',
 'ch4','Blueprint-style cutaway of underground gas storage: a compressor station and three wellheads above a dome-shaped porous rock layer filled with gas, with arrows showing gas pushed down into the ground.',
 'Chapter opener, early autumn: the end of the injection season, when storage is nearly full.'))

# ---------- types: cutaway SVG
W,Hh=660,520
svg=[f'<svg width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" xmlns="http://www.w3.org/2000/svg" aria-label="Cutaway drawing of the three kinds of underground storage: a depleted gas field under a dome of cap rock, an aquifer where gas pushes water down, and a salt cavern dissolved inside a thick salt layer.">']
svg.append(f'<rect x="0" y="90" width="{W}" height="{Hh-90}" fill="#E4EBF1"/>')
svg.append(f'<line x1="0" y1="90" x2="{W}" y2="90" stroke="#5C6F82" stroke-width="3"/>')
cols=[(110,'#054570'),(330,'#054570'),(550,'#054570')]
# depleted field: dome of cap rock with gas dots
svg.append('<path d="M10 330 Q110 230 210 330 L210 360 Q110 260 10 360 Z" fill="#8A9BAD"/>')
svg.append('<path d="M10 360 Q110 260 210 360 L210 400 L10 400 Z" fill="#9DB8CF"/>')
for i in range(40):
    x=25+(i*37)%170; y=330+(i*23)%60
    if y>360-0.0 or True: svg.append(f'<circle cx="{x}" cy="{y+10}" r="3" fill="#054570"/>')
# aquifer: gas over water
svg.append('<path d="M230 330 Q330 230 430 330 L430 360 Q330 260 230 360 Z" fill="#8A9BAD"/>')
svg.append('<path d="M230 360 Q330 260 430 360 L430 380 L230 380 Z" fill="#9DB8CF"/>')
svg.append('<rect x="230" y="380" width="200" height="40" fill="#C9DCEA"/>')
svg.append('<path d="M230 392 q12 -6 24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0" fill="none" stroke="#054570" stroke-width="2"/>')
for i in range(22):
    x=250+(i*29)%165; y=345+(i*17)%30; svg.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#054570"/>')
# salt cavern
svg.append('<rect x="450" y="200" width="200" height="300" fill="#F3F5F7" stroke="#8A9BAD" stroke-width="2"/>')
svg.append('<path d="M530 260 Q500 300 512 380 Q520 450 550 470 Q580 450 588 380 Q600 300 570 260 Z" fill="#9DB8CF" stroke="#054570" stroke-width="3"/>')
# wells
for x,yb in [(110,300),(330,300),(550,262)]:
    svg.append(f'<line x1="{x}" y1="70" x2="{x}" y2="{yb}" stroke="#054570" stroke-width="5"/>')
    svg.append(f'<rect x="{x-12}" y="52" width="24" height="22" rx="3" fill="#054570"/>')
svg.append('</svg>')
labs=('<p class="lab c" style="left:0;top:8px;width:220px">Depleted field</p>'
      '<p class="lab c" style="left:220px;top:8px;width:220px">Aquifer</p>'
      '<p class="lab c" style="left:440px;top:8px;width:220px">Salt cavern</p>'
      '<p class="lab c lite" style="left:0;top:408px;width:220px">gas in porous rock under cap rock</p>'
      '<p class="lab c lite" style="left:220px;top:428px;width:220px">gas pushes the water down</p>'
      '<p class="lab c lite" style="left:450px;top:470px;width:200px">salt layer</p>')
dia=f'<div class="dia" style="height:{Hh}px">'+''.join(svg)+labs+'</div>'
write('c4-types', content(C,'c4-types','Three kinds of underground storage',
 ps(['Gas is stored deep underground, in rock that once held gas or in caverns made for the job. EIA counted 387 active storage fields in the Lower 48 states in November 2024.',
     [ '<b>Depleted fields</b> are old oil or gas reservoirs. They hold most of the gas, sit close to cities, and are usually filled once a year and emptied once.',
       '<b>Aquifers</b> are porous rock filled with water. They need more cushion gas and are less flexible.',
       '<b>Salt caverns</b> are dissolved out of salt deposits, mostly along the Gulf Coast. EIA says they hold about 10% of capacity but supply 28% of daily deliverability, and can be cycled up to a dozen times a year.'],
     {'note':'Only working gas can be taken out. Cushion gas (base gas) stays in place to keep the pressure up.'}]),
 dia+'<p class="credit">Schematic cutaway, not to scale.</p>',
 'Sources: EIA, Natural gas storage basics (eia.gov/naturalgas/storage/basics): depleted reservoirs, aquifers and salt caverns; most storage is in depleted fields close to consumption centers; aquifers usually require more base (cushion) gas; salt caverns provide very high withdrawal and injection rates. EIA storage capacity definitions: 387 active storage fields in the Lower 48 as of November 2024. EIA Today in Energy (id=22232): salt facilities account for 10% of storage capacity but 28% of daily deliverability, and can be cycled as many as a dozen times a year.'))

# ---------- the yearly cycle chart
doy=lambda t: t.dayofyear
band=[];
yrs=range(2021,2026)
grid=pd.DataFrame({y:pd.Series(s[s.index.year==y].values,index=[d.dayofyear for d in s[s.index.year==y].index]) for y in yrs})
grid=grid.interpolate(limit_area='inside').dropna()
x=list(grid.index); lo=list(grid.min(axis=1)); hi=list(grid.max(axis=1)); avg=list(grid.mean(axis=1))
c26=s[s.index.year==2026]
months=[(pd.Timestamp(f'2026-{m:02d}-01').dayofyear,'JFMAMJJASOND'[m-1]) for m in range(1,13)]
last=c26.index[-1]
ch=chart([dict(x=x,y=avg,color=GREY,w=2.5,dash='8 6'),dict(x=[d.dayofyear for d in c26.index],y=list(c26.values),color=AMBER,w=4)],
 980,450,(1,366),(1000,4200),[1000,2000,3000,4000],months,
 bands=[dict(x=x,lo=lo,hi=hi,color='#9DB8CF',op=0.45)],
 ann=[dict(x=last.dayofyear,y=float(c26.iloc[-1]),text=f'{last:%-d %b} 2026: {c26.iloc[-1]:,} Bcf',dy=-56,align='r',w=360),
      dict(x=c26.idxmin().dayofyear,y=float(c26.min()),text=f'2026 low: {c26.min():,} Bcf',dy=16,align='c',w=300),
      dict(x=200,y=2600,text='Range 2021–2025',dy=-6,align='c',w=280,lite=True,color='#3A4E63')],
 aria=f'Line chart of Lower 48 working gas in storage in Bcf by day of year. A shaded band shows the 2021 to 2025 range and a dashed line its average. The 2026 line falls to {c26.min():,} Bcf in March and rises to {c26.max():,} Bcf in November.',
 yfmt=lambda v: f'{v:,.0f} Bcf' if v==4000 else f'{v:,.0f}')
write('c4-cycle', content(C,'c4-cycle','The yearly cycle: fill in summer, draw in winter',
 ps(['Storage fills from about April to early November. This is the injection season. It is then drawn down until about March, the withdrawal season.',
     f'In 2026, working gas fell to {c26.min():,} Bcf in the week ending {c26.idxmin():%-d %B}. By {c26.idxmax():%-d %B} it had been refilled to {c26.max():,} Bcf.',
     'Traders compare the current level with the same week of the last five years. The shaded band shows that range, and the dashed line shows its average.']),
 ch+legend([('2026',AMBER),('2021–2025 average','#8A9BAD')])+'<p class="credit">Source: U.S. EIA, Weekly Natural Gas Storage Report, Lower 48 working gas.</p>',
 f'Data: EIA series NW2_EPG0_SWO_R48_BCF (weekly Lower 48 working gas), downloaded 1 December 2026, last week ending {last:%-d %B %Y} ({c26.iloc[-1]:,} Bcf). Band: minimum and maximum of 2021 to 2025 by day of year (weekly values interpolated); dashed line: their average.', mode='chart'))

# ---------- weekly report
yago=3924; avg5=3755; cur=int(c26.iloc[-1]); chg=int(c26.iloc[-1]-c26.iloc[-2])
tbl=table([['Week ending 20 Nov 2026','Bcf'],['Working gas in storage',f'{cur:,}'],['Net change from last week',f'{chg:+d}'.replace('-','−')],['Same week, 2021–2025 average',f'{avg5:,}'],['Difference from the 5-year average',f'{cur-avg5:+d} ({(cur/avg5-1)*100:+.1f}%)'],['Same week a year ago',f'{yago:,}']],['70%','30%'])
write('c4-report', content(C,'c4-report','The Thursday storage report',
 ps(['EIA publishes the Weekly Natural Gas Storage Report at 10:30 a.m. Eastern time, usually on Thursday. It is based on a survey of storage operators that covers about 95% of working capacity, split into five regions.',
     'Prices often jump in the first minute. The market does not react to the number alone. It reacts to the difference between the number and what traders expected.',
     'EIA reported a net withdrawal of 360 Bcf in the week ending 30 January 2026, during Winter Storm Fern. It was the largest weekly withdrawal in the report’s history.']),
 '<h3>Reading one report</h3>'+tbl+'<p>A withdrawal of 24 Bcf in late November was small. Storage was still 103 Bcf above the 5-year average.</p>',
 f'Sources: EIA, Weekly Natural Gas Storage Report schedule: standard release 10:30 a.m. Eastern time on Thursdays, with holiday exceptions. EIA Today in Energy (id=56900): survey covers about 95% of working capacity in each of five regions. EIA Today in Energy, 5 February 2026 (id=67124): 360 Bcf withdrawal in the week ending 30 January 2026, the largest in the report’s history. Table: EIA weekly series; 5-year average = mean of the same ISO week in 2021–2025 (3,564; 3,483; 3,836; 3,967; 3,924 Bcf).', mode='side'))

# ---------- winter math
win=[('2021/22',2262),('2022/23',1814),('2023/24',1577),('2024/25',2274),('2025/26',2132)]
mean=round(np.mean([w for _,w in win])); peak=int(c26.max())
bars=hbars([(a,b) for a,b in win],2500,'',labw=130,valw=90)
write('c4-math', content(C,'c4-math','How low will storage go?',
 ps(['Each winter draws a different amount from storage, mostly because of weather.',
     f'Over the last five winters, storage fell by {min(w for _,w in win):,} to {max(w for _,w in win):,} Bcf from its November peak to its spring low. The average was {mean:,} Bcf.',
     f'Storage peaked at {peak:,} Bcf on 13 November 2026. The simple arithmetic for the end of this winter is:',
     {'html':table([['If this winter is like…','Withdrawal','Spring low'],['the mildest (2023/24)','1,577',f'{peak-1577:,}'],['the average',f'{mean:,}',f'{peak-mean:,}'],['the largest (2024/25)','2,274',f'{peak-2274:,}']],['46%','27%','27%'])},
     'The spring low matters because it is the starting point for next summer’s refill. A low end of winter raises the price of summer and next-winter contracts.']),
 '<h3 class="figh">Peak-to-low withdrawal by winter, Bcf</h3>'+bars+'<p class="credit">Source: U.S. EIA weekly storage data. Each winter is measured from the highest week in Oct–Nov to the lowest week after it.</p>',
 'Data: EIA weekly Lower 48 working gas. Peaks and lows: 2021/22 3,644 (12 Nov 2021) to 1,382 (1 Apr 2022); 2022/23 3,644 (11 Nov 2022) to 1,830 (31 Mar 2023); 2023/24 3,836 (24 Nov 2023) to 2,259 (29 Mar 2024); 2024/25 3,972 (8 Nov 2024) to 1,698 (7 Mar 2025); 2025/26 3,950 (7 Nov 2025) to 1,818 (20 Mar 2026). 2026 peak 3,882 Bcf (13 Nov 2026). The table is arithmetic, not a forecast.'))

# ---------- storage vs price scatter
d=pd.read_csv('/home/claude/natgas-deck/data/storage_dev.csv',index_col=0,parse_dates=True).dropna()
d=d[d.index.year>=2015]
Wc,Hc=980,450; x0,x1=-35,45; y0,y1=0,10
X=lambda v:(v-x0)/(x1-x0)*Wc; Y=lambda v:Hc-(v-y0)/(y1-y0)*Hc
sv=[f'<svg width="{Wc}" height="{Hc+12}" viewBox="0 0 {Wc} {Hc+12}" xmlns="http://www.w3.org/2000/svg" aria-label="Scatter plot of weekly storage difference from the five-year average, in percent, against the weekly average Henry Hub spot price, 2015 to 2026. Prices are mostly higher when storage is below average; the 2022 points are high because of the global gas crisis.">']
for v in (2,4,6,8,10): sv.append(f'<line x1="0" y1="{Y(v):.1f}" x2="{Wc}" y2="{Y(v):.1f}" stroke="{RULE}" stroke-width="1"/>')
sv.append(f'<line x1="{X(0):.1f}" y1="0" x2="{X(0):.1f}" y2="{Hc}" stroke="{MUTED}" stroke-width="2" stroke-dasharray="6 6"/>')
sv.append(f'<line x1="0" y1="{Hc}" x2="{Wc}" y2="{Hc}" stroke="{MUTED}" stroke-width="2"/>')
for t,r in d.iterrows():
    if r.p>10: continue
    c=AMBER if t.year==2022 else BLUE
    sv.append(f'<circle cx="{X(r.dev):.1f}" cy="{Y(r.p):.1f}" r="4" fill="{c}" fill-opacity="0.45"/>')
for v in (-30,-15,0,15,30,45):
    sv.append(f'<line x1="{X(v):.1f}" y1="{Hc}" x2="{X(v):.1f}" y2="{Hc+10}" stroke="{MUTED}" stroke-width="2"/>')
sv.append('</svg>')
lab=''.join(f'<p class="ax yr" style="left:{X(v)-40:.0f}px;top:{Hc+18}px">{v:+d}%</p>'.replace('-','−') for v in (-30,-15,0,15,30) )
lab+=''.join(f'<p class="ax" style="left:0;top:{Y(v)-32:.0f}px">${v}</p>' for v in (2,4,6,8,10))
lab+=f'<p class="ann" style="left:{X(2):.0f}px;top:{Y(7.8):.0f}px;width:400px;color:#9A5A0B">← 2022 (amber): global gas crisis</p>'
lab+=f'<p class="ann lite" style="left:{X(5):.0f}px;top:{Y(9.7):.0f}px;width:330px">storage above average →</p>'
lab+=f'<p class="ann lite r" style="left:{X(-5)-330:.0f}px;top:{Y(9.7):.0f}px;width:330px">← below average</p>'
sc=f'<div class="chart" style="width:{Wc}px;height:{Hc+56}px">'+''.join(sv)+lab+'</div>'
corr=d[['dev','p']].corr().iloc[0,1]
ya=d.groupby(d.index.year)[['dev','p']].mean()
write('c4-price', content(C,'c4-price','Storage surplus or deficit, and the price',
 ps(['Each dot is one week from 2015 to 2026. Its position across shows how far storage was above or below the 5-year average. Its height shows the Henry Hub spot price.',
     f'The pattern is loose but clear: below-average storage has usually come with higher prices. In 2018 storage averaged {abs(ya.loc[2018,"dev"]):.0f}% below normal and the price averaged ${ya.loc[2018,"p"]:.2f}. In 2024 storage averaged {ya.loc[2024,"dev"]:+.0f}% and the price ${ya.loc[2024,"p"]:.2f}.',
     f'The correlation over these weeks is −{abs(corr):.2f}. Storage is one input, not the whole price: in 2022 (amber) prices were high because of the war in Ukraine and the pull of LNG exports, even with storage only about 10% below average.']),
 sc+'<p class="credit">Sources: U.S. EIA weekly storage and Henry Hub spot price. Weeks above $10 are left off the chart (a few in 2022).</p>',
 f'Data: EIA weekly Lower 48 working gas; difference from the average of the same ISO week in the previous five years; EIA daily Henry Hub spot averaged by week. Yearly means: 2016 +21.9% / $2.52; 2018 −19.3% / $3.18; 2022 −9.8% / $6.44; 2024 +17.4% / $2.19. Pearson correlation of weekly values 2015–2026: {corr:.2f}.', mode='chart'))
print('ch4 done')
