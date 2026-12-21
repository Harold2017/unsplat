# Indoor and outdoor scenes

Read the relevant section when the capture is explicitly indoors or an outdoor area.

## Indoors

- Build visible glass and lamps as light sources. Add invisible fill lighting only when needed and label it `_guess`.
- Model ceilings, coves, strips, and what is visible through doors and glass, including adjacent rooms, corridors, and the exterior. Keep those adjacent views simple but closed.
- LiDAR meshes commonly have holes at glass and bridge thin structures. Recover windows, doors, and thin elements from the photos.
- Rectify fisheye photos to a normal lens before use. Check actual image dimensions against the recorded lens before fitting poses.
- With thousands of photos, choose about 100 views by floor cell and heading. The reference workflow used 1.5 m cells and four headings, plus two close-ups per inventory item. Record the count inspected. Exclude views that show only a blank wall or door at arm's length.

## Outdoors

- Build ground as terrain from the scan height map. Split it by surface kind such as asphalt, concrete, gravel, grass, and water, with each surface its own object.
- Set the sun direction from shadows in the photos and combine it with the sky model. Use a display transform that preserves sky and ground values; the film-like transform used in the reference tests made the sky grey and ground too dark. Match sunlit ground first, then the sky.
- Build surroundings such as tree lines, banks, hills, and water at a level of detail appropriate to distance. No view should end in a void. Invisible boundary walls may close physics when required, but mark them as controls rather than visible scenery.
- Choose views by 4 m cells and four headings in large outdoor areas. Some route captures show objects from only one side; use the available sides and record the missing coverage.
- For heavy vegetation, keep the scene loaded between views and hide collections containing library source objects, or they can render at the origin.
- If no suitable model exists for dense woods, cars, houses, or other major objects, leave them out or use a clearly marked stand-in and report it. Do not substitute boxes assembled into an invented final object.
