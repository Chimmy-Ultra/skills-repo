"""Drawn step-card versions of c3-hdd, c4-report and c4-math."""
from svgcards import *

# ======================= c3-hdd-svg: degree days =======================
T=tex([(r'T_{\text{mean}} = \tfrac{33 + 25}{2} = 29\,^{\circ}\mathrm{F}',24,'T mean equals 33 plus 25 over 2, which is 29 degrees Fahrenheit'),
       (r'\mathrm{HDD} = \max(65 - T_{\text{mean}},\,0)',24,'HDD equals the larger of 65 minus T mean, and zero'),
       (r'\mathrm{CDD} = \max(T_{\text{mean}} - 65,\,0)',24,'CDD equals the larger of T mean minus 65, and zero'),
       (r'7 \times 30 = 210,\quad 210 - 180 = +30',24,'7 times 30 is 210; 210 minus 180 is plus 30'),
       (r'\mathrm{HDD}_{\text{US}} = \textstyle\sum_i w_i\,\mathrm{HDD}_i',26,'US HDD equals the sum over regions of weight times regional HDD')])
# 1: one cold day on a temperature scale
Y=lambda t: 216-(t-20)*8
b=(f'<line x1="70" y1="{Y(20)}" x2="70" y2="{Y(45)}" stroke="{GREY}" stroke-width="2"/>'
   f'<rect x="86" y="{Y(33)}" width="44" height="{Y(25)-Y(33)}" fill="{BLUE}" rx="3"/>'
   f'<line x1="76" y1="{Y(29)}" x2="140" y2="{Y(29)}" stroke="{AMB}" stroke-width="5"/>')
c1=mini(b,'A temperature scale for one cold day: the bar runs from the low of 25 degrees to the high of 33 degrees, and an amber line marks the mean, 29 degrees.',
   [ml(0,6,362,'A cold day','c m'),ml(150,Y(33)-16,200,'High 33 °F'),ml(150,Y(29)-16,200,'Mean 29 °F','a'),ml(150,Y(25)-16,200,'Low 25 °F')])
# 2: gap to 65 F for three days
base=118; k=2.2
bars=[(90,29,'Cold'),(200,60,'Mild'),(300,85,'Hot')]
b=f'<line x1="66" y1="{base}" x2="352" y2="{base}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 5"/>'
labs=[ml(0,base-15,62,'65 °F','a')]
for x,t,name in bars:
    g=65-t
    if g>0: b+=f'<rect x="{x-20}" y="{base}" width="40" height="{g*k:.1f}" fill="{BLUE}"/>'; labs.append(ml(x+24,max(base+g*k/2-15,base+8),90,f'{g} HDD'))
    else: b+=f'<rect x="{x-20}" y="{base+g*k:.1f}" width="40" height="{-g*k:.1f}" fill="{AMB}"/>'; labs.append(ml(x+24,base+g*k/2-15,90,f'{-g} CDD','a'))
    labs.append(ml(x-40,212,80,name,'c m'))
c2=mini(b,'A dashed line at 65 degrees with three bars: the cold day, mean 29, falls 36 below it (36 HDD); the mild day, mean 60, falls 5 below (5 HDD); the hot day, mean 85, rises 20 above (20 CDD).',labs)
# 3: a week against normal
Yh=lambda h: 236-h*0.95
b=''.join(f'<rect x="110" y="{Yh((i+1)*30)+1:.1f}" width="70" height="{30*0.95-2:.1f}" fill="{BLUE}"/>' for i in range(7))
b+=(f'<line x1="90" y1="{Yh(180):.1f}" x2="350" y2="{Yh(180):.1f}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 5"/>'
    f'<path d="M192,{Yh(210):.1f} L200,{Yh(210):.1f} L200,{Yh(180):.1f} L192,{Yh(180):.1f}" fill="none" stroke="{AMB}" stroke-width="3"/>')
c3=mini(b,'A stack of seven daily blocks of 30 HDD reaching 210, above a dashed line at the normal of 180; an amber bracket marks the extra 30.',
   [ml(0,Yh(105)-14,104,'7 days × 30','m',';text-align:right'),ml(208,Yh(210)-30,154,'Week: 210'),ml(208,(Yh(210)+Yh(180))/2-14,154,'+30','a'),ml(208,Yh(180)+4,154,'Normal: 180')])
# 4: population weighting
def houses(x0,y0,n,cols):
    s=''
    for i in range(n):
        x=x0+(i%cols)*26; y=y0+(i//cols)*26
        s+=f'<path d="M{x},{y+10} L{x+10},{y} L{x+20},{y+10} L{x+20},{y+22} L{x},{y+22} Z" fill="{BLUE}"/>'
    return s
b=houses(24,48,12,4)+houses(210,74,3,3)
b+=(f'<rect x="24" y="184" width="100" height="22" fill="{AMB}"/>'
    f'<rect x="210" y="184" width="24" height="22" fill="{AMB}"/>')
c4=mini(b,'Two regions on the same cold day: one with sixteen houses and a long amber bar of gas use, one with three houses and a short bar.',
   [ml(0,6,362,'Same cold day, 30 HDD each','c m'),ml(24,132,170,'Many homes','m'),ml(210,132,150,'Few homes','m'),ml(130,180,130,'More gas','a'),ml(240,180,110,'Less gas','a')])
cards=[card(1,'Take the day’s mean',c1,[T[0]],'The mean of the high and the low stands for the whole day.'),
       card(2,'Measure the gap to 65 °F',c2,[T[1],T[2]],'Below 65 °F homes need heat (HDD). Above it they need cooling (CDD).'),
       card(3,'Add up the week',c3,[T[3]],'A week 30 HDD colder than normal means more heating and a bigger storage withdrawal.'),
       card(4,'Weight by population',c4,[T[4]],'w is a region’s share of the population, so a cold day in New York counts more than one in Montana.')]
notes=('Each step is explained by its drawing. Sources: U.S. EIA, Units and calculators explained: Degree days (base 65 °F; mean of high and low; the 33 °F / 25 °F example gives 29 °F and 36 HDD). EIA Monthly Energy Review notes and NOAA Climate Prediction Center: degree days relative to 65 °F; population-weighted degree days are used in EIA’s weather model. '
       'The mild (70/50 °F, mean 60, 5 HDD) and hot (95/75 °F, mean 85, 20 CDD) days and the weekly example (7 × 30 = 210 against a normal of 180) are arithmetic on the same definition. The houses in step 4 are schematic.')
write('c3-hdd-svg',slide('c3-hdd-svg','Chapter 3 · Demand','Natural Gas · 3 Demand','Degree days turn weather into demand','turn a weather forecast into a number for gas demand.',cards,notes))
place_after('c3-hdd-svg','c3-hdd')

# ======================= c4-report-svg: the Thursday report =======================
T=tex([(r'3{,}858 - 3{,}755 = +103\ \text{Bcf}',26,'3,858 minus 3,755 is plus 103 Bcf'),
       (r'\Delta S = 3{,}858 - 3{,}882 = -24\ \text{Bcf}',24,'Delta S equals 3,858 minus 3,882, which is minus 24 Bcf'),
       (r'\text{surprise} = \Delta S_{\text{reported}} - \Delta S_{\text{expected}}',22,'Surprise equals the reported change minus the expected change'),
       (r'360 \div 24 = 15',28,'360 divided by 24 is 15')])
# 1: level against the 5-year average and a year ago
X=lambda v: 24+(v-3700)*1.24
b=(f'<line x1="14" y1="128" x2="350" y2="128" stroke="{GREY}" stroke-width="2"/>'
   f'<path d="M{X(3755):.1f},100 L{X(3755):.1f},92 L{X(3858):.1f},92 L{X(3858):.1f},100" fill="none" stroke="{AMB}" stroke-width="3"/>'
   f'<circle cx="{X(3755):.1f}" cy="128" r="9" fill="{GREY}"/><circle cx="{X(3858):.1f}" cy="128" r="10" fill="{AMB}"/><circle cx="{X(3924):.1f}" cy="128" r="9" fill="{BLUE}"/>')
c1=mini(b,'A number line of storage levels: the 2021–2025 average of 3,755 Bcf, this week at 3,858 Bcf, and a year ago at 3,924 Bcf; an amber bracket marks the 103 Bcf surplus over the average.',
   [ml((X(3755)+X(3858))/2-70,58,140,'+103','c a'),ml(0,148,170,'5-yr avg<br>3,755','m'),ml(X(3858)-60,148,120,'This week<br>3,858','c a'),ml(242,62,120,'Year ago<br>3,924','m',';text-align:right')])
# 2: change from last week
X2=lambda v: 40+(v-3850)*7.6
b=(f'<line x1="20" y1="120" x2="350" y2="120" stroke="{GREY}" stroke-width="2"/>'
   f'<circle cx="{X2(3882):.1f}" cy="120" r="9" fill="{BLUE}"/><circle cx="{X2(3858):.1f}" cy="120" r="10" fill="{AMB}"/>'
   f'<path d="M{X2(3882)-14:.1f},96 L{X2(3858)+16:.1f},96" stroke="{AMB}" stroke-width="4"/><path d="M{X2(3858)+16:.1f},88 L{X2(3858)+2:.1f},96 L{X2(3858)+16:.1f},104 Z" fill="{AMB}"/>')
c2=mini(b,'A zoomed number line: storage was 3,882 Bcf on 13 November and 3,858 Bcf on 20 November; an amber arrow shows the 24 Bcf withdrawal.',
   [ml((X2(3882)+X2(3858))/2-60,56,120,'−24','c a'),ml(X2(3858)-70,140,140,'20 Nov<br>3,858','c a'),ml(X2(3882)-70,140,140,'13 Nov<br>3,882','c m')])
# 3: surprise (schematic, no numbers)
b=(f'<line x1="60" y1="30" x2="60" y2="210" stroke="{GREY}" stroke-width="2"/>'
   f'<line x1="48" y1="90" x2="140" y2="90" stroke="{BLUE}" stroke-width="4"/>'
   f'<line x1="48" y1="150" x2="140" y2="150" stroke="{AMB}" stroke-width="4"/>'
   f'<path d="M150,90 L162,90 L162,150 L150,150" fill="none" stroke="{INK}" stroke-width="2.5"/>'
   f'<path d="M250,170 L250,60" stroke="{AMB}" stroke-width="5"/><path d="M236,74 L250,52 L264,74 Z" fill="{AMB}"/>')
c3=mini(b,'A vertical scale of the weekly storage change, with withdrawals further down. The expected change sits higher; the reported change sits lower, a bigger withdrawal. The gap is the surprise, and an arrow shows the price tends to rise.',
   [ml(0,6,180,'Weekly change','m'),ml(68,56,130,'Expected'),ml(68,158,130,'Reported','a'),ml(170,106,110,'Surprise'),ml(272,90,90,'Price tends to rise','a'),ml(0,206,320,'↓ bigger withdrawal','m')])
# 4: the record week for scale
b=(f'<rect x="20" y="70" width="{24/360*320:.1f}" height="34" fill="{BLUE}"/>'
   f'<rect x="20" y="184" width="320" height="34" fill="{AMB}"/>')
c4=mini(b,'Two bars on the same scale: the 24 Bcf withdrawal of 20 November 2026 is short; the record 360 Bcf withdrawal of the week ending 30 January 2026 is fifteen times longer.',
   [ml(20,34,340,'20 Nov 2026: −24 Bcf'),ml(20,120,340,'30 Jan 2026: −360 Bcf, a record','a')])
cards=[card(1,'Read the level',c1,[T[0]],'Compare with the same week of the last five years, not with last week.'),
       card(2,'Read the change',c2,[T[1]],'ΔS is the net change in working gas from the week before.'),
       card(3,'Find the surprise',c3,[T[2]],'Prices react to the surprise. A bigger draw than expected usually lifts them.'),
       card(4,'Keep the scale in mind',c4,[T[3]],'During Winter Storm Fern one week drew 15 times as much as this late-November week.')]
notes=('Each step is explained by its drawing. Sources: EIA, Weekly Natural Gas Storage Report: released at 10:30 a.m. Eastern time, usually on Thursday. Week ending 20 November 2026: working gas 3,858 Bcf, net change −24 Bcf, 2021–2025 average for the same week 3,755 Bcf, year-ago 3,924 Bcf; week ending 13 November 2026: 3,882 Bcf (EIA weekly series). EIA Today in Energy, 5 February 2026 (id=67124): 360 Bcf withdrawal in the week ending 30 January 2026, the largest in the report’s history. '
       'Step 3 is a schematic: the report itself publishes no expectation; traders compare it with analyst surveys. Arithmetic: 3,858 − 3,755 = 103 (2.7%); 3,858 − 3,882 = −24; 360 / 24 = 15.')
write('c4-report-svg',slide('c4-report-svg','Chapter 4 · Storage','Natural Gas · 4 Storage','The Thursday storage report','read one EIA storage report the way the market reads it.',cards,notes))
place_after('c4-report-svg','c4-report')

# ======================= c4-math-svg: how low will storage go =======================
T=tex([(r'\bar W = \tfrac{1}{5}\textstyle\sum W = 2{,}012\ \text{Bcf}',26,'W bar equals one fifth of the sum of W, which is 2,012 Bcf'),
       (r'S_{\text{low}} = S_{\text{peak}} - W = 3{,}882 - 2{,}012 = 1{,}870',24,'S low equals S peak minus W: 3,882 minus 2,012 is 1,870'),
       (r'I = S_{\text{next Nov}} - S_{\text{low}}',28,'I equals next November storage minus S low')])
MW=502
# 1: past withdrawals
W=[('21/22',2262),('22/23',1814),('23/24',1577),('24/25',2274),('25/26',2132)]
Yw=lambda v: 210-(v-1000)/1400*170
b=''; labs=[]
for i,(n,v) in enumerate(W):
    x=20+i*80
    col=AMB if v in (1577,2274) else BLUE
    b+=f'<rect x="{x}" y="{Yw(v):.1f}" width="50" height="{210-Yw(v):.1f}" fill="{col}"/>'
    labs.append(ml(x-15,Yw(v)-32,80,f'{v:,}','c'+(' a' if col==AMB else '')))
    labs.append(ml(x-15,214,80,n,'c m'))
b+=f'<line x1="10" y1="{Yw(2012):.1f}" x2="392" y2="{Yw(2012):.1f}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 5"/>'
labs.append(ml(398,Yw(2012)-30,104,'avg<br>2,012','m'))
c1=mini(b,'Bars for the peak-to-low withdrawal of the last five winters: 2,262, 1,814, 1,577, 2,274 and 2,132 Bcf, with the smallest and largest in amber and a dashed line at the average of 2,012 Bcf.',labs,W=MW,H=250)
# 2: fan from the peak
Ys=lambda v: 226-(v-1400)/2600*200
b=f'<circle cx="40" cy="{Ys(3882):.1f}" r="9" fill="{BLUE}"/>'
labs=[ml(56,Ys(3882)-34,300,'Peak 3,882 · 13 Nov 2026')]
for v,name,col in ((2305,'Mild winter: 2,305',GREY),(1870,'Avg: 1,870',AMB),(1608,'Cold winter: 1,608',BLUE)):
    b+=f'<path d="M40,{Ys(3882):.1f} C160,{Ys(3882):.1f} 260,{Ys(v):.1f} 330,{Ys(v):.1f}" fill="none" stroke="{col}" stroke-width="{5 if col==AMB else 3}"/><circle cx="330" cy="{Ys(v):.1f}" r="7" fill="{col}"/>'
    dy={2305:-34,1870:-14,1608:8}[v]
    labs.append(ml(344,Ys(v)+dy,160,name.replace('winter: ','').replace(': ',' '),'a' if col==AMB else 'm'))
c2=mini(b,'Three curves leave the November 2026 peak of 3,882 Bcf and end in March: at 2,305 after a winter as mild as 2023/24, 1,870 after an average winter, and 1,608 after a winter like 2024/25.',labs,W=MW,H=250)
# 3: refill needed from a low or high start
Yr=lambda v: 230-(v-1400)/2600*200
b=(f'<line x1="20" y1="{Yr(3800):.1f}" x2="{MW-10}" y2="{Yr(3800):.1f}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 5"/>'
   f'<path d="M120,{Yr(2305):.1f} L120,{Yr(3800)+10:.1f}" stroke="{GREY}" stroke-width="6"/>'
   f'<path d="M340,{Yr(1608):.1f} L340,{Yr(3800)+10:.1f}" stroke="{AMB}" stroke-width="10"/>'
   f'<path d="M108,{Yr(3800)+18:.1f} L120,{Yr(3800)+2:.1f} L132,{Yr(3800)+18:.1f} Z" fill="{GREY}"/><path d="M324,{Yr(3800)+20:.1f} L340,{Yr(3800)+2:.1f} L356,{Yr(3800)+20:.1f} Z" fill="{AMB}"/>'
   f'<circle cx="120" cy="{Yr(2305):.1f}" r="7" fill="{GREY}"/><circle cx="340" cy="{Yr(1608):.1f}" r="8" fill="{AMB}"/>')
c3=mini(b,'Two arrows rise to the same dashed line for next November. The one starting from 2,305 Bcf is short; the one starting from 1,608 Bcf is long and thick: more gas must be injected over the summer.',
   [ml(20,Yr(3800)-34,300,'Next November','m'),ml(140,Yr(2305)-14,160,'from 2,305','m'),ml(360,Yr(1608)-30,140,'from 1,608:<br>more to inject','a')],W=MW,H=250)
cards=[card(1,'See how much winters draw',c1,[T[0]],'W is the drop from the November peak to the spring low. Weather makes it vary by about 700 Bcf.',True),
       card(2,'Subtract from this year’s peak',c2,[T[1]],'Each past winter gives one possible spring low for 2027. Three are drawn here.',True),
       card(3,'Why the spring low matters',c3,[T[2]],'I is the gas to inject over the summer. A low start needs more, which lifts summer and next-winter prices.',True)]
notes=('Each step is explained by its drawing. Data: EIA weekly Lower 48 working gas. Peaks and lows: 2021/22 3,644 (12 Nov 2021) to 1,382 (1 Apr 2022); 2022/23 3,644 (11 Nov 2022) to 1,830 (31 Mar 2023); 2023/24 3,836 (24 Nov 2023) to 2,259 (29 Mar 2024); 2024/25 3,972 (8 Nov 2024) to 1,698 (7 Mar 2025); 2025/26 3,950 (7 Nov 2025) to 1,818 (20 Mar 2026). 2026 peak 3,882 Bcf (13 Nov 2026). '
       'Arithmetic: mean withdrawal (2,262 + 1,814 + 1,577 + 2,274 + 2,132) / 5 = 2,011.8; 3,882 − 1,577 = 2,305; 3,882 − 2,012 = 1,870; 3,882 − 2,274 = 1,608; range 2,274 − 1,577 = 697. Step 3 is a schematic: the dashed line stands for next November’s level and is not a forecast.')
write('c4-math-svg',slide('c4-math-svg','Chapter 4 · Storage','Natural Gas · 4 Storage','How low will storage go?','estimate this spring’s storage low from November’s peak.',cards,notes))
place_after('c4-math-svg','c4-math')
print('ok')
