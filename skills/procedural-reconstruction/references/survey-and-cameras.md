# Sources, geodesy, and cameras

Read this reference when acquiring public data, establishing coordinates, checking control elevations, or fitting camera poses.

## Sources and provenance

Record each source with its URL, licence, and required credit before building.

- **OpenStreetMap.** Use closed ways and multipolygon relations for building footprints and tagged geometry for roads, paths, bridges, rail, and water. OSM data is ODbL 1.0 and requires the credit “© OpenStreetMap contributors”.
- **Elevation and LiDAR.** Use a DSM when available for roofs and vegetation and a DTM for bare ground. Typical resolution is 0.5 to 1 m. Examples include Scottish Public Sector LiDAR and DEFRA EA LiDAR, subject to their stated Crown copyright and OGL terms. Convert WGS84 coordinates through the correct national-grid transformation, such as PROJ or OSTN15, instead of approximating the offset.
- **Oblique views.** Before building meshes, inspect the site from two or three sides in Google Earth or a national 3D viewer. This quickly distinguishes a flat roof, stepped roof, rooftop plant room, skylight, overhang, or neighbouring building. Google Earth web may load in 2D; enable its 3D view or construct a URL with altitude, distance, tilt, and heading. Treat proprietary imagery as viewing evidence only. Keep screenshots in the git-ignored `survey/` notes and out of `reference/` and delivered shaders. Use open-licence orthophotos where the reference image and attribution must ship.
- **Photographs.** Use street-level, panoramic, building, doorway, and aerial photographs for storeys, bays, material, colour, wear, signs, and form. Record each image's licence and whether it permits derivatives or requires attribution. A measured projection or rectification retains the source licence and must be credited.
- **Models, textures, and skies.** Use `assets/` or Poly Haven CC0 material obtained through the connector. Use an open OFL font when lettering is required.
- **Architectural records.** Use listing descriptions, heritage records, and historical images to establish identity, construction periods, and changes when available.

Never paste a photograph or map screenshot into delivered geometry, windows, textures, or a backdrop as the finished visual. A rectified wall can be a development reference under `survey/`; delivered textures are generated from measurements and sampled colours.

## Geodesy

Put all survey geometry, elevation data, and fitted cameras into one metric local frame:

- Set the origin to a chosen WGS84 or national-grid coordinate.
- Align +Y with a stated true bearing, such as north or the main viewing direction.
- Set Z to elevation in metres above the stated vertical datum, not to floor height.
- Store `Geodesy` with origin and bearing, `Setting` with place and date, and `Plan` with data credits and licences as scene custom properties.
- Select 5 to 8 control elevations along the route, such as junctions, bridge decks, slope points, and a known forecourt. Set the vertical frame from them and quote both the survey value and final model value.
- If part of the place also has a 3DGS capture, record its `capture_to_world` and use it as an additional reference layer after placing the survey geometry.

## Camera poses

Use recorded camera poses and lenses when EXIF or the source dataset provides them.

When no pose exists, fit a horizontal pinhole camera from landmarks:

1. Choose 4 to 6 well-spread points with known map coordinates, such as building corners, a tower axis, or bridge parapet ends.
2. Read their image coordinates from the uncropped frame. Use vertical coordinates only where the construction supports them.
3. Fit camera position in the plan plane, heading, and horizontal field of view. Report residuals in pixels; roughly under 5 pixels is a useful target for a clean fit.
4. Convert field of view to an equivalent focal length at a stated sensor width. Treat eye height as a guess unless measured.
5. Assign uncertainty to each control point's mapped location and image reading. Refit repeatedly and report the middle 90 percent interval for position, bearing, and field of view. Do not claim accuracy beyond the observations.
6. Inspect the fitted result over the photograph. Verify that every control point lies on the intended visible feature. A point placed in the sky, for example, can dominate a building-height fit while still producing a small residual.
7. Do not insert an assumed floor height or storey spacing as a camera control. Measure repeated wall rhythms independently on a rectified elevation. If map geometry and photographed silhouette disagree, record the difference in `refine.md` before changing either source.

Create each fitted reference camera in `0_Reference` with the photograph as its background. Add it to the rig manifest with print or view ID, pose, lens or field of view, sensor size, resolution, focus settings, and intended inventory items.
