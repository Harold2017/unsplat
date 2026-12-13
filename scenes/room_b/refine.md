# room_b: refine record

Four rounds (three required, a fourth because time was left), 2026-12-12, unattended. Each round: look at the reference photos again (whole views, then close crops at full photo resolution), write down what is there, render the same cameras, list the differences, fix in the order light, large surfaces, wrong-kind objects, small objects, render again.

Pictures (on the GPU server under `tmp/unsplat_room_b/`): `refine_1/` first pairs, `refine_2/` after round 1, `refine_3/` after round 2, `refine_4/` after round 3, `refine_5/` after round 4 (copied here as `final_pairs_*.jpg`). Close crops: `refine_1/ref_a,b,c.jpg`, `refine_2/ref_a.jpg`, `refine_3/ref_a.jpg`, `refine_5/ref_a.jpg`.
Cameras used every round: v000, v043, v016, v052 (four directions); from round 1's re-check also v001, v061, v022, v059.
Brightness check: `bright.py` compares 11 matching patches (floor, walls, ceiling, table top, counter face) between photo and render.

## Round 1
**Reference, looked at first (18 crops):** maple strip floor with boards running north-south and a satin sheen; light grey walls washed by small square downlights; pale blue-grey shallow dome lamps with one bare bulb, two of them slate; dark polished counter top that mirrors the lamps; white thin table tops on charcoal frames; moulded plywood stools tucked under the tables; navy wire-grid arched cabinet with white ceramics; dark art print with pale clustered marks; steel band across the glass at 1.92-2.30 m.

| # | Size | Difference (render vs photo) | Fix | After |
|---|---|---|---|---|
| 1.1 | big | whole room about 1.6x too bright, table top burnt white | lamps and exposure lowered | closed (came back as wall balance, 2.1) |
| 1.2 | big | floor read as square tiles | boards drawn as strips with one tone per board | closed |
| 1.3 | big | stools were plank chairs, the wrong kind of object | first reshape | carried to 2.2 |
| 1.4 | medium | art speckle large and sparse | finer speckle | carried to 2.7 |
| 1.5 | medium | stools stood 0.3 m away from the tables | moved in | closed |
| 1.6 | medium | lamps bright cyan and glowing | colour and glow lowered | closed |
| 1.7 | medium | dracaena stand-in (anthurium) was the wrong kind | built to measure | closed |
| 1.8 | small | cabinet looked thin and open | darker back | carried to 2.5 |

## Round 2
**Reference, looked at again (6 new crops: stool, stool back, door, west openings, palm, cabinet):** the stool back is one curved bone-shaped panel with two slots on a centre spine, legs are flat bent strips with a square footrest; the door pulls are one tube per leaf running down and bending across the leaf, with a dark bottom rail; the cabinet has flat 5 cm frame bars, four shelves, the tall vases in the arch compartment; the lounge has a grey tile floor, a dark ceiling, a lit cove at the top of each opening, windows high up on the right; the two north pots are egg-shaped and stand at X 3.27 and 3.90 (measured in v059).

| # | Size | Difference | Fix | After |
|---|---|---|---|---|
| 2.1 | big | walls 0.4-0.75 of the photo while the floor was right | lighter wall paint, more wall wash | closed in round 3 |
| 2.2 | big | stools still the wrong kind (flat plank back, box legs) | rebuilt: two leg arches, footrest ring, slotted rounded seat, curved slotted back on a spine | right kind now; shape detail open (3.4) |
| 2.3 | big | lounge behind the openings wrong (wood floor, teal wall, no windows, small lamps) | tile floor, windows, larger orange lamps, planter | **open**: still a guess |
| 2.4 | medium | door pulls were double loops | one bent tube per leaf, bottom rail, more reflective glass | closed |
| 2.5 | medium | cabinet frame thin, five shelves, vases poking through the arch | flat-bar frame, four shelves, ceramics sized to the shelf gaps | closed (top sheet added in round 3) |
| 2.6 | medium | snake plant and dracaena 0.25-0.3 m too far west, pots cone-shaped | moved, egg-shaped pots | closed |
| 2.7 | medium | art marks evenly spread | clustered marks | closed in round 3 |
| 2.8 | medium | counter top too light | darker, glossier | closed |
| 2.9 | small | frosted marks on the glass too big | smaller, fainter | closed |
| 2.10 | small | corridor too bright and pink | dimmer, greyer | closed |
| 2.11 | small | steel band a clean mirror | rougher | **open**: no brushed streaks |

## Round 3
**Reference, looked at again (5 new crops: pendants, floor, ZZ plant, band and marks, stool from the side; a sixth crop of the counter's drawer side came out black because that camera faced away, so that side was not looked at again):** domes hang about 0.6 m below the ceiling on thin cords with small white caps, the slate ones are mid blue-grey, not black; floor boards about 8 cm wide in warm maple tones with little contrast between boards; the ZZ plant is about 1 m tall with arching stems of paired glossy leaflets in a ribbed terracotta pot; the stool back from the side is a thick layered panel.

| # | Size | Difference | Fix | After |
|---|---|---|---|---|
| 3.1 | big | downlight patches burnt out on the walls, table top 1.8x | downlights lowered and softened, weak light above each dome for the ceiling | closed: 11 patches now 0.58-1.24 of the photo |
| 3.2 | big | atrium behind the glass grey, not daylight | daylight lamp in the atrium (first try burnt out the north end, kept in `refine_4/overexposed_try`) | **open (small)**: less blue than the photo |
| 3.3 | medium | ZZ plant was fern fronds (wrong kind) | built to measure | closed, but seen only from far (v001) |
| 3.4 | medium | stool back too wide, flat ends | narrower, lower bar shorter | carried to 4.1 |
| 3.5 | medium | west walls lighter than in the photo | darker taupe | closed (0.94) |
| 3.6 | medium | slate domes black and glossy | mid slate | closed |
| 3.7 | small | no lit cove at the top of the west openings | added | closed |
| 3.8 | small | cabinet arch open on top | solid top sheet | closed |
| 3.9 | small | floor greyer than the photo's warm maple | warmer tones | **open (small)**: photo is still pinker |
| 3.10 | small | glass joints dark and thick | thin, light | closed |

## Round 4
**Reference, looked at again (5 new crops: stools from four sides, atrium; a crop of the palm's base came out black):** the stool back is one thick T-shaped panel: a wide curved top with two narrow slots and rounded ends, running down into a stem about 11 cm wide; the seat is a round slotted disc about 5 cm thick; the legs are 6 cm strips bent into two arches with a square footrest ring; all edges show plywood layers. The atrium wall is pale grey with dark-framed windows and a ledge below them.

| # | Size | Difference | Fix | After |
|---|---|---|---|---|
| 4.1 | medium | stool back was three thin bars with gaps, seat squarish, legs thin | back as one panel with two narrow slots and a wide stem, round seat, wider leg strips with rounder arches | closed for shape (v001 pair); the plywood layer lines are not modelled |
| 4.2 | medium | palm had leaves but no canes | nine thin canes added | **open**: still a money tree, not a lady palm |

## Totals
31 rows opened, 22 closed, 4 carried into a later row, 5 still open (2.3, 2.11, 3.2, 3.9, 4.2).

## Still different, by how visible
1. **Stools** (16 of them, in every view): right kind, size and colours after round 4, but built from bars, so no plywood layer lines and simpler curves; and they are not placed one by one as in the photos.
2. **Atrium through the north glass**: stair, windows, globe lamps and the city are approximate and less blue-bright than the photo.
3. **Lounge through the west openings**: layout guessed from two views; the high windows could not be placed (they sit higher than the room's ceiling in the photo, so the lounge is probably taller there).
4. **Palm in the NE corner**: a money tree stands in for the lady palm (no lady palm in the library); the leaf shape is close, the many thin canes are not.
5. **Art print**: a generic clustered pattern, by rule not the real picture.

Smaller: brushed streaks on the steel band; exit signs without letters; ceiling sensors and sprinklers left out; shadow under the tables darker than in the photo (floor patch 0.61 in v052).
