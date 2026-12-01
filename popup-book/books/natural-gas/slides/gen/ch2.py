import sys; sys.path.insert(0,'/home/claude/natgas-deck/gen')
from build import *
from charts import chart, BLUE, AMBER, GREY
from eia import bcfd
import pandas as pd

C=2
# ---------- opener
write('ch2', opener(C,'ch2',
 'Where the gas comes from: shale wells, three big regions, and why supply answers a price change only after months.',
 'ch2','Blueprint-style cutaway of a shale gas well: a drilling rig on a pad above ground and a wellbore that turns horizontal inside a thin shale layer.',
 'Chapter opener, spring. The drawing is a cutaway of a horizontal shale well, the technology that doubled U.S. production.'))

# ---------- growth chart
p=bcfd('N9070US2m').loc['2000':]
ch=chart([dict(x=list(p.index),y=list(p.values),color=BLUE,w=2.5)],980,470,
 (pd.Timestamp('2000-01-01'),pd.Timestamp('2027-01-01')),(0,125),[0,40,80,120],
 [(pd.Timestamp(f'{y}-01-01'),str(y)) for y in range(2000,2030,5)],
 ann=[dict(x=pd.Timestamp('2005-07-01'),y=49.5,text='2005: 49.5',dy=-44,align='c',w=200),
      dict(x=pd.Timestamp('2026-09-15'),y=115.4,text='Sep 2026: 115.4',dy=-46,align='r',w=260,dx=10)],
 aria='Line chart of U.S. dry natural gas production in Bcf per day, monthly, January 2000 to September 2026. It is flat near 50 until 2007, then rises to 108 in 2025 and 115 in September 2026.',
 yfmt=lambda v: f'{v:g} Bcf/d' if v==120 else f'{v:g}')
write('c2-growth', content(C,'c2-growth','U.S. production has more than doubled',
 ps(['Dry natural gas production in the United States averaged 49.5 Bcf/d in 2005. It averaged 108.3 Bcf/d in 2025 and reached 115.4 Bcf/d in September 2026.',
     'The United States is now the world’s largest producer of natural gas. Almost all of the growth came from shale.',
     {'note':'Small changes matter. An extra 1 Bcf/d over the 214 days from April to October puts 214 more Bcf into storage.'}]),
 ch+'<p class="credit">Source: U.S. EIA, U.S. dry natural gas production (series N9070US2), monthly, converted to Bcf per day.</p>',
 'Data: EIA series N9070US2, U.S. dry natural gas production, million cubic feet per month, divided by days in month and by 1,000. Annual averages: 2005 49.5 Bcf/d; 2025 108.3 Bcf/d; September 2026 115.4 Bcf/d (latest month at download, 1 December 2026). U.S. Department of Energy: “Today, the United States is the world’s largest producer of natural gas.”', mode='chart'))

# ---------- shale
write('c2-shale', content(C,'c2-shale','Shale: horizontal wells and hydraulic fracturing',
 ps(['Shale is a dense rock. Gas cannot flow through it on its own, so for a long time it was not worth drilling.',
     'Two techniques changed that. A horizontal well turns sideways inside the shale layer and runs along it for thousands of feet, so one well touches far more rock. Hydraulic fracturing then pumps water and sand into the well at high pressure. The water cracks the rock, and the sand holds the cracks open so the gas can reach the well.',
     {'note':'EIA estimates that shale formations produced about 89 Bcf/d of dry gas in 2025, roughly 82% of all U.S. dry gas production.'}],
    lead='Most U.S. gas now comes from shale, a rock that was useless to drillers until about 2008.') if False else
 ps(['Shale is a dense rock. Gas cannot flow through it on its own, so for a long time it was not worth drilling.',
     'Two techniques changed that. A horizontal well turns sideways inside the shale layer and runs along it for thousands of feet, so one well touches far more rock. Hydraulic fracturing then pumps water and sand into the well at high pressure. The water cracks the rock, and the sand holds the cracks open so the gas can reach the well.',
     {'note':'EIA estimates that shale formations produced about 89 Bcf/d of dry gas in 2025, roughly 82% of all U.S. dry gas production.'}]),
 img('rig','A tall drilling rig on a hillside pad above a country road in Pennsylvania.',520,'Rig drilling horizontally into the Marcellus Shale, Lycoming County, Pennsylvania. Photo: Ruhrfisch, CC BY-SA 4.0, via Wikimedia Commons'),
 'Sources: EIA Short-Term Energy Outlook, November 2026, Table 10b (shale dry natural gas production by formation): 2025 average 89.0 Bcf/d. EIA series N9070US2: 2025 U.S. dry production 108.3 Bcf/d; 89.0 / 108.3 = 82%. EIA, Natural gas explained, for how horizontal drilling and hydraulic fracturing work. Photo: “Marcellus Shale Gas Drilling Tower 1.jpg”, Ruhrfisch, CC BY-SA 4.0, Wikimedia Commons.'))

# ---------- basins
bars=hbars([('Marcellus',26.9),('Permian',21.5),('Haynesville',13.2),('Utica',6.8),('Eagle Ford',4.3),('Other shale',16.3,'#8A9BAD')],30,' Bcf/d',labw=190,valw=150)
write('c2-basins', content(C,'c2-basins','Three regions supply most of the gas',
 ps([['<b>Appalachia</b> (Marcellus and Utica: Pennsylvania, West Virginia, Ohio) is the largest. Its wells give mostly dry gas, and the pipelines out of the region are often full.',
      '<b>Permian</b> (West Texas and New Mexico) produces gas as a by-product of oil wells. Its output follows the oil price more than the gas price.',
      '<b>Haynesville</b> (Louisiana and East Texas) sits next to the Gulf Coast LNG terminals. Its wells are deep and costly, so drilling there rises and falls with the gas price.'],
     {'note':'EIA says these three regions produced 66% of U.S. natural gas in 2023.'}],
    lead='Three regions produce most U.S. gas, and each one reacts to prices in its own way.'),
 '<h3 class="figh">Shale dry gas by formation, 2025 average</h3>'+bars+'<p class="credit">Source: U.S. EIA, Short-Term Energy Outlook, November 2026, Table 10b. Estimates by geologic formation, not by state.</p>',
 'Sources: EIA STEO November 2026, Table 10b, 2025 averages: Marcellus 26.9, Permian 21.5, Haynesville 13.2, Utica 6.8, Eagle Ford 4.3 Bcf/d; other shale formations (Bakken 2.7, Barnett 1.6, Fayetteville 0.8, Mississippian 2.2, Niobrara 2.9, Woodford 2.6, other 3.5) total 16.3 Bcf/d. EIA Today in Energy (id=61563): Appalachia, Permian and Haynesville accounted for 66% of U.S. production in 2023.'))

# ---------- associated gas
fl=flow([('Oil wells in the Permian','Companies drill for oil. Gas comes up with it as a by-product.',False),
         ('Pipelines out of the basin','They can carry only a fixed amount of gas to the Gulf Coast and Mexico.',False),
         ('Waha price falls','When pipelines are full, extra gas has nowhere to go. The local price can drop below zero.',True)])
write('c2-associated', content(C,'c2-associated','Permian gas comes with oil',
 ps(['In the Permian Basin, oil pays for the wells. Gas from the same wells is called associated gas, and it keeps flowing even when the local gas price is very low.',
     'The local price is set at the Waha hub in West Texas. EIA reports that Waha traded below zero on 42% of trading days in 2024. In the summer of 2024, prices there stayed negative for more than three weeks in a row while producers waited for the 2.5 Bcf/d Matterhorn Express pipeline.',
     {'note':'So more Permian gas pushes Henry Hub down only when pipelines can carry it to the Gulf Coast. New pipes connect the two prices (Chapter 6).'}]),
 fl,
 'Sources: EIA Today in Energy, 3 February 2025 (id=64445): Waha below zero on 42% of trading days in 2024. S&P Global, 21 August 2024: 26-day stretch of negative Waha prices, the longest in at least a decade, ahead of the 2.5 Bcf/d Matterhorn Express startup. EIA Today in Energy, 10 September 2024 (id=63044): Matterhorn Express, 2.5 Bcf/d, expected to begin service in September 2024; Permian production primarily associated gas, more than doubled since 2018.'))

# ---------- rigs
st=stats([('127','gas-directed rigs in the week to 13 Nov 2026 (Baker Hughes)'),('96','gas rigs in September 2024, a low after prices fell'),('−29%','rigs in Appalachia, while its production rose 10%')])
write('c2-rigs', content(C,'c2-rigs','Rigs, efficiency and the lag',
 ps(['The rig count is the number of drilling rigs at work. Baker Hughes publishes it every week, split into oil-directed and gas-directed rigs.',
     'Fewer rigs no longer mean less gas. In Appalachia, EIA reported that the number of rigs dropped 29% while production rose 10%, or 3.3 Bcf/d, because each rig now drills longer wells faster.',
     'Supply also answers prices with a lag. A new well takes months to drill, fracture and connect to a pipeline. This is one reason a high or low price can last for many months.']),
 st+img('frac','A natural gas production facility with tanks, pipework and a tanker truck in Texas.',170,'Gas facility in DISH, Texas. Photo: Jeremy Buckingham, CC BY 2.0, via Wikimedia Commons'),
 'Sources: Newsquawk, Baker Hughes rig count for the week to 13 November 2026: oil 463, gas 127, total 601. EIA Today in Energy, 17 November 2025 (id=66645): gas-directed rigs dropped to 96 in September 2024; in Appalachia the number of rigs dropped 29% while production increased 10% (3.3 Bcf/d). RBN Energy, 6 November 2026: Haynesville 67 rigs, up 17 from a year earlier. Photo: “Natural gas fracking facility in DISH, Texas.jpg”, Jeremy Buckingham, CC BY 2.0, Wikimedia Commons.'))
print('ch2 done')
