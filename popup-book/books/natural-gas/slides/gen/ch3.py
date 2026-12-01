import sys; sys.path.insert(0,'/home/claude/natgas-deck/gen')
from build import *
from charts import chart, BLUE, AMBER, GREY, TEAL
from eia import bcfd
import pandas as pd

C=3
res=bcfd('N3010US2m'); com=bcfd('N3020US2m'); ind=bcfd('N3035US2m'); pw=bcfd('N3045US2m')
cons=bcfd('N9140US2m'); lng=bcfd('N9133US2m'); mx=bcfd('N9132MX2m'); exp=bcfd('N9130US2m')
y='2025'
v=lambda s: round(s[y].mean(),1)
other=round(v(cons)-v(res)-v(com)-v(ind)-v(pw),1); can=round(v(exp)-v(lng)-v(mx),1)
print('2025',v(pw),v(ind),v(lng),v(res),v(com),v(mx),can,other, 'total', v(cons)+v(exp))

write('ch3', opener(C,'ch3',
 'Who burns the gas: homes in winter, power plants in summer, factories all year, and a fast-growing line of LNG ships.',
 'ch3','Blueprint-style drawing of a gas-fired power plant with two tall exhaust stacks, a switchyard and transmission towers under a summer sun, with rooftop air conditioners in the foreground.',
 'Chapter opener, summer: the season when power plants burn the most gas to run air conditioners.'))

bars=hbars([('Power plants',v(pw)),('Industry',v(ind)),('LNG exports',v(lng),AMBER),('Homes',v(res)),('Businesses',v(com)),('Other uses',other,'#8A9BAD'),('Pipeline to Mexico',v(mx),AMBER),('Pipeline to Canada',can,AMBER)],40,'',labw=250,valw=80)
write('c3-uses', content(C,'c3-uses','Where the gas goes',
 ps(['In 2025 the United States used or sold about 118 Bcf/d of natural gas. Power plants were the largest single user, followed by industry.',
     'Industry uses gas as a fuel and as a raw material, for example to make ammonia fertilizer and chemicals. Its demand is steady through the year.',
     'Exports, shown in amber, have grown fastest. In 2025 LNG ships took 15.1 Bcf/d and pipelines to Mexico took 6.6 Bcf/d.',
     {'note':'“Other uses” is gas burned to run wells, processing plants and pipeline compressors, plus a little vehicle fuel.'}],
    lead=None),
 '<h3 class="figh">Average use in 2025, Bcf/d</h3>'+bars+'<p class="credit">Source: U.S. EIA, consumption by sector and exports by type, 2025 monthly data averaged and converted to Bcf per day.</p>',
 f'Data: EIA monthly series, 2025 averages in Bcf/d: electric power (N3045US2) {v(pw)}; industrial (N3035US2) {v(ind)}; residential (N3010US2) {v(res)}; commercial (N3020US2) {v(com)}; other consumption = total consumption (N9140US2, {v(cons)}) minus the four sectors = {other}; LNG exports (N9133US2) {v(lng)}; pipeline exports to Mexico (N9132MX2) {v(mx)}; other exports = total exports (N9130US2, {v(exp)}) minus LNG and Mexico = {can}, almost all by pipeline to Canada. Total use including exports ≈ {round(v(cons)+v(exp))} Bcf/d.'))

# seasonal
d=pd.DataFrame({'rc':res+com,'ind':ind,'pw':pw}).loc['2021':'2025']
m=d.groupby(d.index.month).mean()
xs=list(range(1,13))
ch=chart([dict(x=xs,y=list(m.rc),color=BLUE,w=3.5),dict(x=xs,y=list(m.pw),color=AMBER,w=3.5),dict(x=xs,y=list(m.ind),color=GREY,w=3.5)],
 980,460,(0.6,12.6),(0,60),[0,20,40,60],[(i,'JFMAMJJASOND'[i-1]) for i in xs],
 ann=[dict(x=1.15,y=float(m.rc[1]),text=f'Homes and businesses: {m.rc[1]:.0f}',dy=-40,w=380,dx=10),
      dict(x=6.3,y=float(m.pw[7]),text=f'Power plants: {m.pw[7]:.0f}',dy=-44,w=260),
      dict(x=5.7,y=22,text='Industry: 22 to 26 all year',dy=-40,align='c',w=360,lite=True),
      dict(x=8,y=float(m.rc[8]),text=f'{m.rc[8]:.0f} in August',dy=12,align='c',w=180,lite=True)],
 aria='Line chart of average monthly U.S. gas use by sector, 2021 to 2025, in Bcf per day. Homes and businesses peak at 47 in January and fall to 8 in August. Power plants peak at 46 in July. Industry stays between 22 and 26.',
 yfmt=lambda v: f'{v:g} Bcf/d' if v==60 else f'{v:g}')
write('c3-season', content(C,'c3-season','Two peaks a year',
 ps(['Gas demand has a winter peak and a smaller summer peak.',
     f'In winter, homes and businesses burn gas for heat. Their use rises from about {m.rc[8]:.0f} Bcf/d in August to {m.rc[1]:.0f} Bcf/d in January.',
     f'In summer, power plants burn more gas to run air conditioners. Their use peaks at about {m.pw[7]:.0f} Bcf/d in July.',
     f'Total U.S. consumption averaged {d.sum(axis=1).groupby(d.index.month).mean()[1]:.0f} Bcf/d of these three uses in January and only {d.sum(axis=1).groupby(d.index.month).mean()[5]:.0f} Bcf/d in May. Production stays nearly flat, so this gap must come from storage (Chapter 4).']),
 ch+'<p class="credit">Source: U.S. EIA, monthly consumption by sector, averages for 2021 to 2025, converted to Bcf per day.</p>',
 'Data: EIA series N3010US2 + N3020US2 (residential + commercial), N3045US2 (electric power), N3035US2 (industrial), monthly, 2021 to 2025, averaged by calendar month and converted to Bcf/d.', mode='chart'))

# HDD
tbl=table([['Day','High','Low','Mean','HDD','CDD'],['Cold','33 °F','25 °F','29 °F','36','0'],['Mild','70 °F','50 °F','60 °F','5','0'],['Hot','95 °F','75 °F','85 °F','0','20']],['22%','16%','16%','16%','15%','15%'])
write('c3-hdd', content(C,'c3-hdd','Degree days turn weather into demand',
 ps(['Traders do not forecast “cold” or “hot”. They forecast degree days, a number that grows with how much heating or cooling people need.',
     'Take the mean of the day’s high and low temperature. If it is below 65 °F, the difference is the day’s heating degree days (HDD). If it is above 65 °F, the difference is cooling degree days (CDD).',
     'Days are added up over a week or a month. The figure is usually weighted by population, because a cold day in New York burns more gas than a cold day in Montana.'],
    lead=None),
 '<h3>Three example days</h3>'+tbl+'<p>A week of 30 HDD per day is 210 HDD. If the normal for that week is 180, the market expects more heating demand than usual and a larger storage withdrawal.</p>',
 'Sources: U.S. EIA, Units and calculators explained: Degree days (base 65 °F; mean of high and low; the 33 °F / 25 °F example gives 29 °F and 36 HDD). EIA Monthly Energy Review notes and NOAA Climate Prediction Center: degree days relative to 65 °F; population-weighted degree days are used in EIA’s weather model. The mild and hot rows and the weekly example are arithmetic on the same definition.', mode='side'))

# power burn
a=pw.groupby(pw.index.year).mean().loc[2001:2025]
ch=chart([dict(x=list(a.index),y=list(a.values),color=AMBER,w=3.5)],980,460,(2000.5,2026.2),(0,40),[0,10,20,30,40],[(yy,str(yy)) for yy in range(2005,2026,5)],
 ann=[dict(x=2001,y=float(a[2001]),text=f'2001: {a[2001]:.1f}',dy=-44,w=200),dict(x=2024,y=float(a[2024]),text=f'2024: {a[2024]:.1f}',dy=-46,align='r',w=200)],
 aria='Line chart of annual average U.S. gas use in power plants, 2001 to 2025, in Bcf per day. It rises from about 14 in 2001 to about 37 in 2024.',
 yfmt=lambda v: f'{v:g} Bcf/d' if v==40 else f'{v:g}')
write('c3-power', content(C,'c3-power','Power plants: the biggest and most flexible buyer',
 ps([f'Power plants burned {a[2001]:.1f} Bcf/d of gas in 2001 and {a[2024]:.1f} Bcf/d in 2024. Natural gas made about 41% of U.S. utility-scale electricity in 2025, more than any other source.',
     'This demand is flexible. Grid operators run the cheapest plants first. When gas is cheap, gas plants run more and coal plants less. When gas is expensive, the opposite happens.',
     'EIA reports that coal-fired generation rose 13% in 2025, partly because natural gas prices were relatively higher. This switching acts like a spring: it softens both price spikes and price collapses.']),
 ch+'<p class="credit">Source: U.S. EIA, natural gas consumed by the electric power sector (N3045US2), annual averages in Bcf per day.</p>',
 f'Data: EIA series N3045US2, annual averages: 2001 {a[2001]:.1f} Bcf/d, 2024 {a[2024]:.1f} Bcf/d, 2025 {a[2025]:.1f} Bcf/d. EIA Electricity explained: natural gas about 41% of U.S. utility-scale generation in 2025. EIA Today in Energy, 16 January 2026 (id=67005): gas share peaked at 42% in 2024; coal generation increased 13% in 2025 due to cold temperatures in some regions and relatively higher natural gas prices.', mode='chart'))

# LNG
l=lng.loc['2016':]; x2=mx.loc['2016':]
ch=chart([dict(x=list(l.index),y=list(l.values),color=AMBER,w=3.5),dict(x=list(x2.index),y=list(x2.values),color=GREY,w=3)],980,460,
 (pd.Timestamp('2016-01-01'),pd.Timestamp('2027-01-01')),(0,20),[0,5,10,15,20],[(pd.Timestamp(f'{yy}-01-01'),str(yy)) for yy in range(2016,2027,2)],
 ann=[dict(x=pd.Timestamp('2026-09-15'),y=float(l.iloc[-1]),text=f'LNG: {l.iloc[-1]:.1f}',dy=-44,align='r',w=200),
      dict(x=pd.Timestamp('2026-09-15'),y=float(x2.iloc[-1]),text=f'Mexico: {x2.iloc[-1]:.1f}',dy=-42,align='r',w=220)],
 aria='Line chart of monthly U.S. LNG exports and pipeline exports to Mexico, January 2016 to September 2026, in Bcf per day. LNG rises from near zero to about 18; Mexico rises from about 3 to about 7.',
 yfmt=lambda v: f'{v:g} Bcf/d' if v==20 else f'{v:g}')
write('c3-lng', content(C,'c3-lng','LNG exports: the new source of demand',
 ps(['The first U.S. LNG export cargo left Sabine Pass, Louisiana, on 24 February 2016. LNG exports grew from 0.5 Bcf/d that year to 15.0 Bcf/d in 2025, and averaged 17.4 Bcf/d in the first half of 2026.',
     'Golden Pass LNG in Texas, the ninth U.S. export terminal, shipped its first cargo on 22 April 2026.',
     {'note':'LNG demand is not set by U.S. weather. Terminals run near full whenever overseas prices are high enough, so an outage at one terminal suddenly frees gas at home (Chapter 8).'}]),
 ch+'<p class="credit">Source: U.S. EIA, liquefied natural gas exports (N9133US2) and pipeline exports to Mexico (N9132MX2), monthly, converted to Bcf per day.</p>',
 'Sources: EIA Today in Energy, 24 February 2026 (id=67224): first Sabine Pass cargo on 24 February 2016; exports rose from 0.5 Bcf/d in 2016 to 15.0 Bcf/d in 2025. EIA Today in Energy, 1 September 2026 (id=68064): exports averaged 17.4 Bcf/d in the first half of 2026. EIA Today in Energy, 23 April 2026 (id=67564): Golden Pass, the 9th U.S. LNG export terminal, shipped its first cargo on 22 April 2026. Chart data: EIA series N9133US2 and N9132MX2.', mode='chart'))
print('ch3 done')
