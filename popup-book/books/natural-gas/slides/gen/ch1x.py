"""Chapter 1 additions: where gas comes from, how a well is made, and the chain from well to burner."""
import math, json
ROOT='/home/claude/natgas-deck/project'
ICE='#C9DCEA'; AMB='#E8A33D'; NIGHT='#062B45'; MID='#0E3A5C'; DEEP='#04203A'; CAP='#2B5C80'; SH='#14324D'

def eyebrow(): return '<p class="eyebrow">Chapter 1 · The Molecule</p>'
def foot(): return '<div class="foot"><p>Natural Gas · 1 The Molecule</p><p class="pg"></p></div>'
def lab(x,y,w,t,cls=''): return f'<p class="bpl {cls}" style="left:{x}px;top:{y}px;width:{w}px">{t}</p>'
def write(sid,html): open(f'{ROOT}/slides/{sid}.html','w').write(html)

# ---------------- slide 1: where gas comes from (geology cross-section)
W,Hh=760,640
def arch(base,A=70,c=200,s=130,step=10):
    return [(x, base-A*math.exp(-((x-c)/s)**2)) for x in range(0,W+1,step)]
def pts(p): return ' '.join(f'{x:.0f},{y:.1f}' for x,y in p)
def band(top,bot):  # closed polygon between two arch curves
    return pts(arch(top)+list(reversed(arch(bot))))
svg=[f'<svg width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" aria-label="Cross-section of rock layers. Near the surface is groundwater. On the left the layers arch upward; gas, shown in amber, sits at the top of a porous sandstone layer under an arched cap rock, with oil below it, and a vertical well reaches it. Deep below runs a shale layer; dashed arrows show gas migrating up from the shale to the trap, and on the right a well turns horizontal inside the shale and is fractured in stages.">',
     f'<defs><clipPath id="res"><polygon points="{band(300,370)}"/></clipPath>',
     f'<marker id="ah" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{AMB}"/></marker></defs>',
     f'<rect x="0" y="70" width="{W}" height="80" fill="{MID}"/>',
     f'<line x1="0" y1="70" x2="{W}" y2="70" stroke="{ICE}" stroke-width="3"/>']
for b in (190,250): svg.append(f'<polyline points="{pts(arch(b))}" fill="none" stroke="{ICE}" stroke-width="1.5" opacity="0.7"/>')
svg.append(f'<polygon points="{band(250,300)}" fill="{CAP}"/>')            # cap rock
svg.append(f'<polygon points="{band(300,370)}" fill="{DEEP}"/>')           # reservoir rock
svg.append(f'<g clip-path="url(#res)"><rect x="0" y="0" width="{W}" height="282" fill="{AMB}" opacity="0.85"/><rect x="0" y="282" width="{W}" height="24" fill="#9A5A0B"/></g>')
for b in (300,370,430): svg.append(f'<polyline points="{pts(arch(b))}" fill="none" stroke="{ICE}" stroke-width="1.5" opacity="0.7"/>')
svg.append(f'<rect x="0" y="500" width="{W}" height="64" fill="{SH}"/>')
for y in (512,524,536,548): svg.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{ICE}" stroke-width="1" stroke-dasharray="14 10" opacity="0.45"/>')
svg.append(f'<line x1="0" y1="500" x2="{W}" y2="500" stroke="{ICE}" stroke-width="1.5"/><line x1="0" y1="564" x2="{W}" y2="564" stroke="{ICE}" stroke-width="1.5"/>')
# migration arrows
for x0,x1 in ((370,300),(440,345)):
    svg.append(f'<path d="M{x0},498 C{x0},440 {x1+30},400 {x1},352" fill="none" stroke="{AMB}" stroke-width="2.5" stroke-dasharray="7 6" marker-end="url(#ah)"/>')
# rigs and wells
for xr in (200,520):
    svg.append(f'<path d="M{xr-16},70 L{xr},28 L{xr+16},70 M{xr-10},52 L{xr+10},52" fill="none" stroke="{ICE}" stroke-width="2.5"/>')
svg.append(f'<line x1="200" y1="70" x2="200" y2="{arch(300)[20][1]-26:.0f}" stroke="{ICE}" stroke-width="4"/>')
svg.append(f'<path d="M520,70 L520,470 C520,515 545,532 585,532 L735,532" fill="none" stroke="{ICE}" stroke-width="4"/>')
for x in range(605,735,26): svg.append(f'<line x1="{x}" y1="508" x2="{x}" y2="556" stroke="{AMB}" stroke-width="3"/>')
svg.append('</svg>')
labels=[lab(24,84,220,'Groundwater'),
        lab(545,262,200,'Cap rock: the seal'),
        lab(24,384,260,'Trap: gas (amber) above oil, held under the seal','amb'),
        lab(300,520,260,'Gas seeps upward'),
        lab(24,574,400,'Shale: the source rock still holds much of its gas'),
        lab(450,574,290,'Horizontal well, fractured in stages','r')]
geo=f'<div class="bp" style="height:{Hh}px">{"".join(svg)}{"".join(labels)}</div>'
text=('<p class="lead">Natural gas is made from the remains of ancient plants and animals, such as tiny algae called diatoms.</p>'
 '<p>These remains settled on land and on sea floors and were buried under sand, silt and rock. Over millions of years, heat and pressure turned them into coal, oil and natural gas.</p>'
 '<p>Some gas seeped upward until a layer of tight rock stopped it. That gas collects in a trap and flows easily into a well: <b>conventional gas</b>. Much of the gas never left the fine-grained rock where it formed: <b>shale and tight gas</b>. Gas also comes with oil (<b>associated gas</b>) and from coal seams (<b>coalbed methane</b>).</p>'
 '<div class="note"><p>Why this matters: about four-fifths of U.S. gas now comes from shale and tight rock. That gas flows only after the rock is fractured, so every new well costs money, and drilling rises and falls with the price.</p></div>')
notes=('Sources: U.S. EIA, Natural gas explained (eia.gov/energyexplained/natural-gas): natural gas formed from the remains of plants and animals, such as diatoms, that accumulated on land and ocean floors; burial, pressure and heat over millions to hundreds of millions of years turned them into coal, oil and natural gas; conventional gas migrated into large cracks and spaces between layers of overlying rock and flows easily; shale and tight gas is held in tiny pores of shale, sandstone and other sedimentary rock and usually needs hydraulic fracturing; associated gas is found with crude oil; coalbed methane is found in coal deposits. '
 'EIA Today in Energy, 24 October 2024 (id=63506): production from shale and tight formations was 79% of U.S. dry gas production. EIA Today in Energy, 17 April 2025 (id=65025): Haynesville output fell in 2024 as producers drilled less because of historically low prices. '
 'The diagram is schematic and not to scale.')
write('c1-origin',f'''<section id="c1-origin">
{eyebrow()}
<h2 class="title">Where natural gas comes from</h2>
<div class="cols">
<div class="txt w8">{text}</div>
{geo}
</div>
{foot()}
<aside>{notes}</aside>
</section>
''')

# ---------------- slide 2: drilling and completing a well
W2,H2=760,600
s=[f'<svg width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}" aria-label="Diagram of a shale gas well. A vertical wellbore runs down from a wellhead at the surface, through groundwater that is sealed off by steel surface casing and cement, then curves at the heel into a horizontal section inside the shale. Along the horizontal section, five stages of fractures are shown, ending at the toe.">',
   f'<rect x="0" y="84" width="{W2}" height="96" fill="{MID}"/>',
   f'<line x1="0" y1="64" x2="{W2}" y2="64" stroke="{ICE}" stroke-width="3"/>']
for y in (240,310,380): s.append(f'<line x1="0" y1="{y}" x2="{W2}" y2="{y}" stroke="{ICE}" stroke-width="1.5" opacity="0.5"/>')
s.append(f'<rect x="0" y="440" width="{W2}" height="80" fill="{SH}"/>')
for y in (452,466,480,494,508): s.append(f'<line x1="0" y1="{y}" x2="{W2}" y2="{y}" stroke="{ICE}" stroke-width="1" stroke-dasharray="14 10" opacity="0.45"/>')
s.append(f'<line x1="0" y1="440" x2="{W2}" y2="440" stroke="{ICE}" stroke-width="1.5"/><line x1="0" y1="520" x2="{W2}" y2="520" stroke="{ICE}" stroke-width="1.5"/>')
# cement and surface casing
s.append(f'<rect x="128" y="64" width="44" height="150" fill="{AMB}" opacity="0.35"/>')
s.append(f'<line x1="138" y1="64" x2="138" y2="214" stroke="{AMB}" stroke-width="3"/><line x1="162" y1="64" x2="162" y2="214" stroke="{AMB}" stroke-width="3"/>')
# wellbore
s.append(f'<path d="M150,64 L150,380 C150,450 190,480 260,480 L715,480" fill="none" stroke="{ICE}" stroke-width="5"/>')
# wellhead
s.append(f'<path d="M150,64 L150,30 M134,50 L166,50 M138,38 L162,38" stroke="{ICE}" stroke-width="3" fill="none"/><rect x="144" y="20" width="12" height="10" fill="{AMB}"/>')
# stages
for k in range(5):
    x0=330+k*78
    s.append(f'<line x1="{x0}" y1="468" x2="{x0}" y2="492" stroke="{ICE}" stroke-width="2"/>')
    for d in (18,36,54):
        s.append(f'<path d="M{x0+d},480 L{x0+d-6},452 M{x0+d},480 L{x0+d+6},508" stroke="{AMB}" stroke-width="3" fill="none"/>')
s.append(f'<line x1="720" y1="468" x2="720" y2="492" stroke="{ICE}" stroke-width="2"/>')
s.append('</svg>')
l2=[lab(176,14,200,'Wellhead'),
    lab(196,100,420,'Groundwater'),
    lab(196,190,540,'Steel casing and cement seal off the groundwater','amb'),
    lab(176,330,300,'Vertical section'),
    lab(110,532,140,'Heel'),
    lab(640,532,100,'Toe','r'),
    lab(300,532,320,'Lateral inside the shale'),
    lab(230,400,520,'Stages fractured one by one, from the toe','amb')]
well=f'<div class="bp" style="height:{H2}px">{"".join(s)}{"".join(l2)}</div>'
steps=('<ol>'
 '<li><b>Drill and case.</b> A rig drills down. Steel casing is cemented into the hole, first through the shallow layers, to keep groundwater out of the well.</li>'
 '<li><b>Turn sideways.</b> In shale, the well bends and runs along the layer for thousands of feet, so it touches far more rock.</li>'
 '<li><b>Perforate.</b> A perforating gun shoots small holes through the casing and cement, one short stage at a time, starting at the far end, the toe.</li>'
 '<li><b>Fracture.</b> Water, sand and additives are pumped in at very high pressure. The rock cracks, and the sand keeps the cracks open.</li>'
 '<li><b>Produce.</b> The fluid flows back out, and gas rises through the valves of the wellhead.</li>'
 '</ol>'
 '<div class="note"><p>Why this matters: existing wells lose output every month, so new wells must keep replacing it. In 2024, low prices cut drilling in the Haynesville, and its output fell 12% from a year earlier.</p></div>')
notes2=('Sources: Oklahoma State University Extension, Hydraulic Fracturing and Domestic Water Issues: surface casing is drilled and cemented first, typically to about 500 feet, to isolate the well from potable groundwater; a perforating gun is run down the well; fluids are pumped at very high pressure (up to 14,000 psi) to create fractures; proppants such as sand hold them open; the fluid is then brought back to the surface before production. '
 'Penn State, EARTH 109: perforating is done in short segments of the well, typically 150–250 feet long, called stages; the first stage is at the end of the well, the toe; a 5,000-foot lateral may have 25 stages of 200 feet. British Geological Survey OR/15/066: casing cemented in place stops the inflow of groundwater and prevents the borehole from collapsing. '
 'EIA Today in Energy, 24 October 2024 (id=63506): Haynesville shale gas production fell 12% (1.8 Bcf/d) in January–September 2024 from a year earlier; low prices made drilling less profitable. S&P Global, 14 May 2024, citing EIA’s Drilling Productivity Report: EIA projected a decline of nearly 740 MMcf/d in legacy (existing-well) Haynesville production for June 2024, only partly offset by new wells. Diagram schematic, not to scale.')
write('c1-well',f'''<section id="c1-well">
{eyebrow()}
<h2 class="title">Drilling and completing a shale well</h2>
<div class="cols">
<div class="txt w8">{steps}</div>
{well}
</div>
{foot()}
<aside>{notes2}</aside>
</section>
''')

# ---------------- slide 3: from the well to the burner
def node(n,t,x,cls=''): return f'<div class="cn {cls}"><p class="cnt">{n}. {t}</p><p class="cnx">{x}</p></div>'
arr='<x-shape kind="arrow-right" class="carr"></x-shape>'
r1=[node(1,'Well','Gas comes up mixed with water and liquids such as ethane and propane.'),
    node(2,'Gathering lines','Small pipes collect gas from many wells and carry it to a plant.'),
    node(3,'Processing plant','Removes water, oil and impurities such as CO₂, hydrogen sulfide and nitrogen, and separates the liquids. What leaves is dry gas.'),
    node(4,'Transmission pipelines','Wide, high-pressure pipes cross the country. Compressor stations, usually 50–100 miles apart, keep the gas moving.')]
r2=[node(5,'Storage or export','Summer gas is stored underground for winter (Chapter 4). Some goes to LNG plants and leaves by ship (Chapter 6).'),
    node(6,'City gate and local mains','A local utility lowers the pressure, adds the odorant, and sends gas through smaller pipes.'),
    node(7,'The burner','Homes and businesses, power plants and factories burn it (Chapter 3).','end'),
    '<div class="cn why"><p class="cnt">Why this matters</p><p class="cnx">Each link has a fixed size. When one is full, gas backs up behind it, and the local price falls away from Henry Hub (Chapter 6).</p></div>']
chain=('<div class="chain">'
       f'<div class="crow">{arr.join(r1)}</div>'
       f'<div class="crow">{arr.join(r2[:3])}<div style="width:32px"></div>{r2[3]}</div>'
       '<p class="credit">The U.S. has about 305,000 miles of high-pressure transmission pipelines and about 2.2 million miles of local distribution pipes. Sources: EIA; U.S. Department of Energy, Alternative Fuels Data Center.</p>'
       '</div>')
notes3=('Sources: EIA, Natural gas explained, Delivery and storage (eia.gov/energyexplained/natural-gas/delivery-and-storage.php): gathering pipelines carry gas from wells to processing plants; plants remove water, oil, hydrocarbon gas liquids and impurities such as hydrogen sulfide, carbon dioxide, nitrogen and helium, and the output is dry natural gas; high-pressure transmission pipelines; distribution through smaller mains and service lines; storage in depleted fields, salt caverns and aquifers. '
 'EIA, Natural Gas Compressor Stations on the Interstate Pipeline Network (2007): compressor stations are usually 50 to 100 miles apart. EIA Energy in Brief (archived 2008): local distribution companies reduce the pressure of gas received from the transmission system to a level acceptable for homes and businesses. EIA: companies add mercaptan so leaks can be smelled. '
 'DOE Alternative Fuels Data Center, Natural Gas Distribution: 305,000 miles of transmission pipelines and an additional 2.2 million miles of distribution pipes.')
write('c1-chain',f'''<section id="c1-chain">
{eyebrow()}
<h2 class="title">From the well to the burner</h2>
{chain}
{foot()}
<aside>{notes3}</aside>
</section>
''')

d=json.load(open(f'{ROOT}/deck.json'))
o=[x for x in d['order'] if x not in ('c1-origin','c1-well','c1-chain')]
i=o.index('c1-methane')+1
d['order']=o[:i]+['c1-origin','c1-well','c1-chain']+o[i:]
d['sections']['s1']['description']='Chapter 1, The Molecule: what natural gas is, where it comes from, how a well is drilled and fractured, how gas travels from the well to the burner, how it is measured, why it is hard to move, and where the benchmark price is set.'
json.dump(d,open(f'{ROOT}/deck.json','w'),ensure_ascii=False,indent=1)
print('ch1 additions written')
