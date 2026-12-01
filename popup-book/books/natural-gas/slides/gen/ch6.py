import sys; sys.path.insert(0,'/home/claude/natgas-deck/gen')
from build import *
from charts import chart, legend, BLUE, AMBER, GREY
import pandas as pd

C=6
write('ch6', opener(C,'ch6',
 'Why the same gas has different prices in different places, and how LNG ships tie the U.S. price to Europe and Asia.',
 'ch6','Blueprint-style drawing of an LNG export terminal at night: a carrier with four spherical tanks at a jetty, two storage tanks, a liquefaction plant and a flare stack.',
 'Chapter opener, early winter. LNG export terminals are where Henry Hub meets the world price of gas.'))

# ---------- basis
tbl=table([['Place and date','Local price','Henry Hub'],
 ['Waha, West Texas, 2024','below zero on 42% of trading days','about $2'],
 ['Waha, 15 April 2024','−$2.99','—'],
 ['Iroquois Zone 2 (New York), 26 Jan 2026','$186.00','$28.00']],['46%','30%','24%'])
write('c6-basis', content(C,'c6-basis','Basis: the price of a place',
 ps(['Gas at Henry Hub and gas in New York or West Texas are not the same product, because moving gas between them needs pipeline space.',
     'Traders quote a local price as its difference to Henry Hub, called the basis: <b>basis = local price − Henry Hub price</b>.',
     'When pipelines out of a supply region are full, gas is trapped and the local basis turns deeply negative. When pipelines into a cold city are full, the basis there can jump far above Henry Hub. New pipelines narrow these gaps. The 2.5 Bcf/d Matterhorn Express pipeline, started in 2024, was built to carry Permian gas to the Houston area.',
     {'note':'NYMEX lists basis futures for many hubs. Each settles to the hub’s monthly index minus the Henry Hub futures final settlement price.'}]),
 '<h3>Three examples</h3>'+tbl+'<p>Prices in $/MMBtu. In January 2026 New York gas cost more than six times Henry Hub on the same day, because the pipelines into the region were full.</p>',
 'Sources: EIA Today in Energy, 3 February 2025 (id=64445): Waha below zero on 42% of trading days in 2024. Reuters, 16 April 2024: Waha closed at −$2.99 per MMBtu, its lowest since December 2022 (LSEG data). American Gas Association, Natural Gas Market Indicators, 5 February 2026, citing Argus: Henry Hub $28.00 on 26 January 2026; Iroquois Zone 2 $186.00 on the same day. EIA Today in Energy, 10 September 2024 (id=63044): Matterhorn Express, 2.5 Bcf/d, Permian Basin to Katy near Houston. CFTC filing ptc120820nymexdcm002: NYMEX basis futures (for example Waha, Platts IFERC) settle to the index minus the NYMEX Henry Hub final settlement price. Henry Hub 2024 average from EIA: $2.19.', mode='side'))

# ---------- world prices
p=pd.read_csv('/home/claude/natgas-deck/data/pink_gas.csv',index_col=0,parse_dates=True).loc['2010':]
us=p['Natural gas, US']; eu=p['Natural gas, Europe']; jp=p['Liquefied natural gas, Japan']
ch=chart([dict(x=list(eu.index),y=list(eu.values),color=AMBER,w=3),dict(x=list(jp.index),y=list(jp.values),color=GREY,w=3),dict(x=list(us.index),y=list(us.values),color=BLUE,w=3.5)],
 980,450,(pd.Timestamp('2010-01-01'),pd.Timestamp('2026-12-31')),(0,72),[0,20,40,60],[(pd.Timestamp(f'{y}-01-01'),str(y)) for y in range(2010,2027,4)][:-1]+[(pd.Timestamp('2025-01-01'),'2025')],
 ann=[dict(x=eu.idxmax(),y=float(eu.max()),text=f'Europe, {eu.idxmax():%b %Y}: ${eu.max():.0f}',dy=-36,align='r',w=360,dx=-12)],
 aria='Line chart of monthly natural gas prices, 2010 to 2025, in dollars per MMBtu: Europe, Japan LNG and the United States. Europe peaked near $70 in August 2022; the U.S. price stayed far below the other two.',
 yfmt=lambda v: f'${v:g}')
write('c6-world', content(C,'c6-world','Three regions, three prices',
 ps(['Gas is cheapest where it is produced and dearest where it must be shipped in. U.S. gas has traded far below gas in Europe and Japan for most of the last fifteen years.',
     f'In 2022, after Russia cut pipeline supply to Europe, the European price averaged ${eu.loc["2022"].mean():.2f} per MMBtu, Japan’s LNG price ${jp.loc["2022"].mean():.2f}, and the U.S. price ${us.loc["2022"].mean():.2f}.',
     f'By 2025 the gaps had narrowed: Europe ${eu.loc["2025"].mean():.2f}, Japan ${jp.loc["2025"].mean():.2f}, U.S. ${us.loc["2025"].mean():.2f}. LNG ships are what connect these prices.']),
 ch+legend([('United States (Henry Hub)',BLUE),('Europe (TTF)',AMBER),('Japan LNG',GREY)])+'<p class="credit">Source: World Bank Commodity Price Data (the Pink Sheet), monthly, through December 2025.</p>',
 f'Data: World Bank CMO Historical Data Monthly (Pink Sheet), series Natural gas US, Natural gas Europe, Liquefied natural gas Japan; downloaded 1 December 2026, last month December 2025. Annual averages 2022: Europe {eu.loc["2022"].mean():.2f}, Japan {jp.loc["2022"].mean():.2f}, U.S. {us.loc["2022"].mean():.2f}; 2025: {eu.loc["2025"].mean():.2f}, {jp.loc["2025"].mean():.2f}, {us.loc["2025"].mean():.2f}. Europe monthly peak {eu.max():.2f} in {eu.idxmax():%B %Y}.', mode='chart'))

# ---------- LNG contract math
hh=3.50; var=1.15*hh
tbl=table([['Item','$/MMBtu'],['Henry Hub price','3.50'],['Gas cost: 115% × 3.50','4.03'],['Fixed liquefaction fee (example)','2.50'],['Price at the U.S. terminal','6.53'],],['70%','30%'])
write('c6-lngmath', content(C,'c6-lngmath','How a U.S. LNG cargo is priced',
 ps(['Most U.S. export terminals sell LNG under long contracts with a simple formula: 115% of the Henry Hub futures price, plus a fixed fee for liquefaction.',
     'The extra 15% roughly covers the gas the plant burns to chill the rest. The fixed fee pays for the plant. Some contracts make the buyer pay it whether or not the buyer takes the cargo.',
     'So once the plant is built, a buyer compares only the variable cost, 115% of Henry Hub plus shipping, with the price in Europe or Asia. While that margin is positive, cargoes keep sailing and U.S. demand stays high.']),
 img('sabine','The Sabine Pass LNG export terminal in Louisiana seen across the water, with process trains and a flare.',240,'Sabine Pass LNG, Cameron Parish, Louisiana. Photo: Quintin Soloviev, CC BY 4.0, via Wikimedia Commons')+tbl,
 'Sources: Cheniere Energy Partners 8-K, 26 October 2011 (SPA with BG): contract sales price equal to 115% of the final settlement price of the NYMEX Henry Hub futures contract, plus a fixed fee. Cheniere 8-K (2014, SPA with EDF for Corpus Christi): $3.50 plus 115% of Henry Hub. Cheniere Energy Partners 8-K (SPA with Gas Natural Fenosa): fixed sales charge of $2.49 per MMBtu payable for the full annual contract quantity regardless of whether cargoes are taken. The $2.50 fee in the table is a round example inside the range of these contracts. Photo: “Cheniere Sabine Pass LNG Terminal.jpg”, Quintin Soloviev, CC BY 4.0, Wikimedia Commons.'))

# ---------- capacity 2026
write('c6-capacity', content(C,'c6-capacity','2026: more terminals, a tighter world',
 ps(['U.S. export capacity is still growing. EIA put current peak capacity at 18.3 Bcf/d in April 2026. Golden Pass LNG in Texas shipped its first cargo on 22 April 2026, and the Department of Energy reported U.S. export capacity of more than 20 Bcf/d by September 2026.',
     'The rest of the world tightened at the same time. EIA wrote in April 2026 that disruptions in the Strait of Hormuz affected over 10 Bcf/d, about 20% of global supply. Qatar reported damage to 17% of its export capacity after an attack on Ras Laffan on 18 March.',
     {'note':'More export capacity ties Henry Hub more closely to world prices. A problem in the Persian Gulf can now reach a U.S. gas bill through the pull on U.S. terminals.'}]),
 img('goldenpass','The Golden Pass LNG loading jetty with its loading arms, and tugboats waiting in the water.',260,'Golden Pass LNG jetty, Sabine Pass, Texas. Photo: roy.luck, CC BY 2.0, via Wikimedia Commons')+
 img('map','World map of natural gas pipelines and LNG terminals.',230,'World gas pipelines and LNG terminals. Map: Wikideas1, CC0, data from Global Energy Monitor, via Wikimedia Commons'),
 'Sources: EIA Today in Energy, 16 April 2026 (id=67484): current U.S. peak export capacity 18.3 Bcf/d; Qatar sustained damage to 17% of its export capacity after a March 18 attack on Ras Laffan. EIA Today in Energy, 23 April 2026 (id=67564): Golden Pass shipped its first cargo on 22 April 2026; developments in the Strait of Hormuz affected over 10 Bcf/d, about 20% of global supply. U.S. DOE LNG Snapshot, 30 September 2026: U.S. export capacity is more than 20 Bcf/d. Photos: “Golden Pass LNG, Sabine Pass.jpg”, roy.luck, CC BY 2.0; “Natural gas pipelines and LNG terminals.webp”, Wikideas1, CC0; both Wikimedia Commons.'))
print('ch6 done')
