# Reference-project evidence

This file records observations from the reconstruction work that shaped this skill. Use them to recognize failure modes and validate a new project. Do not reuse the dimensions, thresholds, colours, gains, or recess depths as defaults; measure the current site.

## Camera and wall evidence

- A camera fit that assumed 4.0 m between architectural bands returned 31.6 m for seven levels, an implied 4.51 m per storey. Measuring the photographed wall rhythm gave 4.70 m bands. The band period therefore had to be measured independently on the rectified wall.
- One roof control point was accidentally read 25 px into the sky. It pulled the fitted height while still leaving the residual fit looking acceptable. Control-point inspection on the image caught the error.
- In an oblique shape check, a steep silhouette at a corner belonged to the neighbouring building. Treating it as part of the target produced an invented chamfered or projecting form.

## Façade measurements and mapping

- The reference façade was rectified at about 20 px/m, or 5 cm per pixel. The `u` origin was the first corner and `v` origin was the wall base.
- On clear storeys, green-minus-blue values gave a 99th-percentile occluder threshold of 0.039. The analysed wall required about 49 percent of pixels to be refilled. Both values came from the current wall and were kept as measurements, not constants.
- Panel joints repeated at 1.05 m and median panel height was 0.79 m, producing a 2.10 by 1.58 m white-panel tile. The glass ribbon used two mullion bays across one ribbon height, producing a 3.44 by 1.76 m tile.
- Median base colours sampled from the corresponding rectified rows were approximately `0.823 0.846 0.833` for pale cladding and `0.349 0.484 0.538` for glass. Roughness was set to about 0.60 and 0.06 respectively.
- Generated cladding appeared about 8 percent dark. A façade gain of 1.08 moved a comparison patch from `0.401 0.474 0.501` to `0.412 0.487 0.514` against the photograph's `0.442 0.507 0.542`.
- White bands stood about 0.5 m proud. Mullions were placed at individually measured positions because compact-camera distortion drifted approximately 0.2 m across a 58 m wall. A constant bay spacing misplaced them.
- The reference sunshade used four inclined slats projecting about 0.4 m. The balcony used a dark fascia, thin light coping, and roughly 1 m glass guard with posts and rail. It was not a full-height screen.
- Glazing was recessed with a stated guess of 0.12 m, which produced the expected shadow line beneath each band. The value still remained labelled as a model choice.
- Trials 10 and 11 passed superficially because a reversed band list created one broad slab that carried a projected wall image. Checking the bottom-to-top order exposed the error.
- Trial 15 established the delivery rule: keep the rectified image in `survey/` as a measurement aid, generate delivered tiles under `textures/`, and keep the projection out of the scene.

## Large plain ground

- A Poly Haven scan box-projected at a 4 m scale repeated as visible blotches on a plaza. Brightening a clean scan by a factor of 1.2 also bleached it under full sun.
- The reference generated tile used 1.2 m slabs, a 4.8 m repeat, per-slab tone variation, FFT mottling, 2 px joints, and roughness around 0.8. Scans remained preferable for roads, bark, and brick.

## Roof and skyline evidence

- In a vertical silhouetted view, 3.8 m overhang with a 0.68 m fascia and 0.2 m overhang with a 2.8 m upstand could both fit to about 1 pixel. The vertical image alone was degenerate.
- The Hong Kong example used Lands Department XYZ aerial tiles at zoom 20, about 0.14 m per pixel, stitched and rotated to a principal wall. The orthophoto made corners, chamfers, overhangs, and roof structures visible.
- The fitted roof plate measured approximately 56.8 by 57.6 m. It extended 3.5 m past the photographed wall, 1.3 m past the southeast end, and sat flush at the northwest end and northeast wall. The OSM outline instead exceeded the roof by about 3.2 m at one end and 1.5 m along the back wall.
- A 2007 photograph showed which canopy end was flush, and the wall corner stood about 1.8 m beyond the canopy tip. Reconciling these observations produced a footprint of about 57.0 by 54.1 m while keeping `u/d` measurement origins unchanged.
- A 23.5 by 20 m glazed lantern rose about 5 m above the roof, beside a flat glazed roof and four 6 to 7 m wide panel strips. These were hidden from the street-level view and therefore came from plan and oblique evidence.
- The reference roof plane sloped from approximately 31.70 to 30.01 m while storey bands stayed level. Walls, ledges, and decks were cut to that plane.
- The canopy top was dark roof material; its thin edge was the light coping. Coincident deck and soffit faces caused shadow acne, so the soffit was offset 2 cm above the deck.
- A strict ear-clipping interior test was required for collinear boundary vertices. A repeated closing vertex rotated the offset ring by one, so it was removed first.

## Brightness and output checks

- A façade comparison measured photograph means of approximately `0.39 0.43 0.41` and 90th percentile 0.85. The matching render measured `0.42 0.49 0.50` and 90th percentile 0.92. These figures guided material gain, sun energy, and exposure.
- The standalone overview still used Cycles at 96 samples and 1280 by 720, recorded in `views.json` with a hash. Check cameras retained their reference photos as backgrounds.
