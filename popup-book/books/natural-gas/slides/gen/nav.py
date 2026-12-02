"""Outline slide after the cover, and a recap slide at the end of chapters 1-8."""
import json, html as H
ROOT='/home/claude/natgas-deck/project'
NAMES={1:'The Molecule',2:'Supply',3:'Demand',4:'Storage',5:'The Curve',6:'Basis and the World',7:'Weather and Volatility',8:'Episodes',9:'Who Trades It'}
Q={1:'What is natural gas, how is it produced, and where is it priced?',
   2:'Where does the gas come from, and how fast can it change?',
   3:'Who burns the gas, and when?',
   4:'Where does the gap between summer and winter go?',
   5:'How do futures put a price on each month?',
   6:'Why does the price depend on the place?',
   7:'Why is gas calm in summer and wild in winter?',
   8:'What happens when the system breaks?',
   9:'Who is on the other side, and what do they watch each week?'}
PARTS=[('I · The physical market',[1,2,3,4]),('II · From storage to price',[5,6,7]),('III · The market in action',[8,9])]

RECAP={
1:[('Natural gas is methane made from life buried long ago.','Heat and pressure turned buried plants and animals into gas over millions of years. Most U.S. gas now comes from shale and tight rock, which must be fractured before it flows.'),
   ('Getting gas to a burner takes a chain of fixed-size links.','Well, gathering line, processing plant, pipeline, storage or export, local mains. When one link is full, gas backs up behind it, and the local price splits from Henry Hub.'),
   ('Henry Hub is the benchmark, priced by energy.','NYMEX futures deliver gas at Henry Hub. One contract is 10,000 MMBtu, so a 10-cent move is $1,000.')],
2:[('Shale made the United States the largest producer.','Dry gas output rose from 49.5 Bcf/d in 2005 to 108.3 Bcf/d in 2025. Shale gave about 82% of it.'),
   ('Three regions react in three ways.','Appalachia is limited by pipelines, Permian gas follows the oil price, and Haynesville drilling follows the gas price.'),
   ('Supply answers the price only after months.','A new well takes months to drill and connect, and fewer rigs no longer mean less gas.')],
3:[('Power plants are the largest and most flexible buyer.','They burn more gas when it is cheap and more coal when gas is dear. This softens both spikes and collapses.'),
   ('Demand has two peaks a year.','Homes and businesses peak in January at about 47 Bcf/d, power plants in July at about 46 Bcf/d. Degree days turn the weather into these numbers.'),
   ('LNG exports are the new, steady demand.','They reached 15.0 Bcf/d in 2025. Overseas prices, not U.S. weather, decide how much leaves.')],
4:[('Storage absorbs the gap between flat supply and seasonal demand.','It fills from about April to early November and is drawn down until about March.'),
   ('The market trades the surprise.','Each Thursday at 10:30 a.m. ET, the price reacts to the storage change minus what traders expected.'),
   ('The five-year average is the yardstick.','Below-average storage has usually come with higher prices. The weekly correlation since 2015 is −0.42.')],
5:[('Winter costs more on the curve.','On 27 March 2026, January 2027 gas cost $5.16 and April 2027 gas cost $3.31.'),
   ('The storage trade ties the seasons together.','Buy summer gas, store it, sell winter gas. So the summer–winter spread tracks how scarce storage space is.'),
   ('Near months carry most of the risk.','The front month’s volatility was 51.5% a year, the 24th month’s 14.2%. March–April prices the end-of-winter question.')],
6:[('Every place has its own price.','Basis = local price − Henry Hub price. Full pipelines push it far below or far above zero.'),
   ('LNG ships link Henry Hub to Europe and Asia.','U.S. cargoes are sold at 115% of Henry Hub plus a fixed fee, so they keep sailing while the overseas margin is positive.'),
   ('More export capacity means a tighter link.','U.S. capacity passed 20 Bcf/d by September 2026. A problem abroad now pulls on U.S. gas.')],
7:[('The market trades the forecast, not the weather.','Model runs and NOAA outlooks arrive on a timetable, and the price moves with each update.'),
   ('Volatility follows the seasons.','The front month’s volatility was 75% in January and 40% in August.'),
   ('The tails are fat, and in winter they point up.','From 2010 to 2024 there were 44 daily moves beyond 3σ, where a bell curve expects 9.')],
8:[('A spread can be as dangerous as an outright position.','Amaranth lost about $6.6 billion in 2006 on bets that winter gas would rise against spring gas. Its March–April 2007 spread fell from $2.49 to 58 cents.'),
   ('Low storage plus a cold forecast is explosive.','In November 2018 the December contract broke out of the range options had priced and expired at $4.715.'),
   ('A shock can push the price either way.','Storms cut supply and raise demand at once (Uri, Fern). An export outage traps gas at home and pushes the price down (Freeport).')],
}

def eyebrow(t): return f'<p class="eyebrow">{t}</p>'
def foot(t): return f'<div class="foot"><p>Natural Gas · {t}</p><p class="pg"></p></div>'

def roadmap(cur):
    rows=''
    for n in range(1,10):
        cls='done' if n<cur else ('cur' if n==cur else ('nxt' if n==cur+1 else ''))
        rows+=f'<div class="mr {cls}"><p class="mb">{n}</p><p class="mn">{NAMES[n]}</p></div>'
        if n==cur+1: rows+=f'<p class="mq">Next: {Q[n]}</p>'
    return f'<div class="map"><p class="maph">Where you are</p>{rows}</div>'

def recap(ch):
    items=''.join(f'<div class="rki"><p class="rkn">{i}</p><div class="rkb"><p class="rkt">{t}</p><p class="rkx">{x}</p></div></div>' for i,(t,x) in enumerate(RECAP[ch],1))
    notes=f'Recap of Chapter {ch}, {NAMES[ch]}. The numbers repeat those on the chapter’s slides, where the sources are listed. Next: Chapter {ch+1}, {NAMES[ch+1]}: {Q[ch+1]}'
    return f'''<section id="c{ch}-recap">
{eyebrow(f"Chapter {ch} · {NAMES[ch]}")}
<h2 class="title">Chapter {ch} in three points</h2>
<div class="recap"><div class="rk">{items}</div>{roadmap(ch)}</div>
{foot(f"{ch} {NAMES[ch]}")}
<aside>{H.escape(notes)}</aside>
</section>
'''

d=json.load(open(f'{ROOT}/deck.json'))
order=[s for s in d['order'] if s!='outline' and not s.endswith('-recap')]
# insert recaps before each next opener (chapters 1-8)
new=[]
for s in order:
    if s.startswith('ch') and s[2:].isdigit() and int(s[2:])>=2:
        new.append(f'c{int(s[2:])-1}-recap')
    new.append(s)
new.insert(new.index('cover')+1,'outline')
d['order']=new
d['sections']['s0']['description']='Cover and outline: one central question and the nine chapters that answer it.'
page={n:new.index(f'ch{n}')+1 for n in range(1,10)}

cols=[]
for i,(ph,chs) in enumerate(PARTS):
    if i: cols.append('<x-shape kind="arrow-right" class="parr"></x-shape>')
    cards=''.join(f'<div class="chc"><p class="chn">{n}</p><div class="chb"><div class="chh"><p class="chname">{NAMES[n]}</p><p class="chpg">p. {page[n]}</p></div><p class="chq">{Q[n]}</p></div></div>' for n in chs)
    cols.append(f'<div class="part"><p class="parth">{ph}</p>{cards}</div>')
outline=f'''<section id="outline">
{eyebrow("Outline")}
<h2 class="title">One question, nine chapters</h2>
<div class="ql"><p class="qk">The question</p><p class="qt">Will there be enough gas in storage at the end of winter?</p></div>
<div class="parts">{"".join(cols)}</div>
{foot("Outline")}
<aside>{H.escape("Part I builds the physical balance: what gas is, where it comes from, who uses it, and how storage covers the seasonal gap. Part II shows how the futures market turns that balance into a price for each month and each place, and why the price is calm in summer and wild in winter. Part III shows the market under stress and the people in it. Each chapter ends with a three-point recap. Page numbers refer to each chapter's opening slide.")}</aside>
</section>
'''
open(f'{ROOT}/slides/outline.html','w').write(outline)
for ch in range(1,9): open(f'{ROOT}/slides/c{ch}-recap.html','w').write(recap(ch))
json.dump(d,open(f'{ROOT}/deck.json','w'),ensure_ascii=False,indent=1)
print(len(new),'slides; chapter pages',page)

import glossary
glossary.main()
