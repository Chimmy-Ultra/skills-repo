# Gemini prompts for the natural-gas book (blueprint style, chosen 2026-12-01).
STYLE = ("Style: a modern engineering blueprint illustration: precise fine white and pale-cyan line work "
 "on a deep Prussian-blue background with a faint square grid; line weights varied for depth; a few areas "
 "filled with flat lighter blue. The only warm colour in the picture is a single amber accent, used only "
 "where gas is burning (flames, flare tips) or for a few small lights. Not photorealistic, not a 3D render. "
 "Absolutely no text, no letters, no numbers, no digits, no dimension lines, no labels, no title block, "
 "no logos, no flags.")
OPEN = "Generate an image, landscape 3:2. " 
WIDE = " Leave generous empty grid around the scene."
OPENERS = {
 'c1': "Scene, early spring: Henry Hub in the Louisiana marsh. Several large pipelines come out of the ground and meet at a compact fenced interconnect station of valves, meter runs, headers and two small instrument buildings. Around it: flat marsh grass, a slow bayou, bald cypress trees just coming into leaf, a heron standing in the shallows. The station is small in the middle of the picture.",
 'c2': "Scene, spring: a shale gas well drawn as a cutaway. Above ground (top third): a drilling rig on a gravel pad with pipe racks and mud tanks, young green fields and low hills around. Below ground (lower two thirds): the cut face shows rock layers in section; the wellbore goes straight down a long way and then bends to run horizontally through one thin shale layer, with short fracture lines radiating from the horizontal section.",
 'c3': "Scene, high summer afternoon: a natural-gas combined-cycle power plant with two turbine halls and two tall slim exhaust stacks, a switchyard, and high-voltage transmission towers carrying lines toward a distant city skyline; a strong summer sun with heat-haze lines; suburban rooftops in the foreground with air-conditioner units on them.",
 'c4': "Scene, early autumn: underground gas storage drawn as a cutaway. Surface (top third): a compressor station with engine buildings and cooler fans, three storage wellheads, trees with a few falling leaves. Below ground: the cut face shows rock layers in section and a dome-shaped porous sandstone layer capped by a tight shale layer; the dome is filled with gas drawn as a field of fine dots; three wellbores go down into the top of the dome; small arrows in the pipes show gas flowing down into the ground.",
 'c5': "Scene, late autumn, around 1990: a commodity futures trading floor with one octagonal stepped trading pit, tiers of steps going down to the centre, a crowd of traders in trading jackets drawn as simple line figures with raised hands; large wall boards drawn only as blank grids of empty rectangles (no digits at all); tall windows showing bare autumn trees outside.",
 'c7': "Scene, deep winter night: a winter storm over a snow-covered suburb. Rows of houses with snowy roofs and chimneys with thin plumes; every lit window is a small amber light. The sky is drawn as swirling isobar contour lines and wind arrows, with one cold-front line marked by small triangles. In the foreground, a weather-station mast with anemometer cups and a wind vane.",
 'c8': "Scene, late winter, Texas, February 2021: a natural-gas wellhead and a separator on a frozen gravel pad, covered in ice with long icicles, frozen pipes, snow drifts; a stopped pumpjack and a dark flare stack in the background with no flame; one small amber warning light only.",
 'c9': "Scene, spring: a modern energy trading floor seen from the side: rows of desks with several monitors each, the monitors showing only simple line charts and candlestick shapes (no digits, no words); a few traders drawn as simple line figures; a tall window showing a city with blossoming trees.",
}
def opener(k): return OPEN + STYLE + WIDE + " " + OPENERS[k] + " No other people unless stated."
if __name__ == '__main__':
    import sys
    print(opener(sys.argv[1]))
