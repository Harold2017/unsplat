# Surface reconstruction

Use this reference before the first surface build and when a crater, inner sheet, or colour blotch suggests the reconstruction method needs to change. The numeric ranges come from a standing 1.75 m person. Treat them as a starting point that must be adapted to the subject's size, capture resolution, and Gaussian scale distribution.

## Gaussian-density reconstruction

1. **Build a multi-scale density field.** Transform Gaussian centres into the world frame. For each Gaussian, contribute its footprint area (mean scale squared) at its centre, convolved with a kernel matched to that Gaussian's own size. On the reference figure, this used size bins from about 1.5 mm to 30 mm, kernels from 1 to 14 voxels, and a voxel grid of about 2.5 mm. Sum the bins. A single-scale point-density field leaves gaps beneath large flat Gaussians.
2. **Close the density field into one solid.** Threshold the field, then close and fill holes so the solid covers the whole subject. On the reference run the threshold was about 0.14 times the median occupied density. A hollow-inclusive threshold produces an inner wall.
3. **Create a smooth zero level set.** Compute the signed distance field of the filled solid, apply Gaussian smoothing, and extract one surface with marching cubes. The reference run used a smoothing scale of about two voxels, roughly 5 mm.
4. **Clean the mesh.** Apply three to five Taubin smoothing iterations, decimate toward the target budget, and orient faces outward. On the reference figure the result was one watertight genus-0 surface at about 150,000 triangles.
5. **Finish in order.** Bake colour, assign part materials, add the physics primitive, then refine against the reference views.

## Approaches that failed

Preserve these results when choosing a reconstruction method:

- **Poisson reconstruction from Gaussian centres**, raw or MLS-denoised, retained about 7 mm centre noise and produced a lumpy surface.
- **A density isosurface without a filled solid** produced a hollow shell with an inner wall. Diffusion-filled inner geometry showed through as dark blotches, and the outer shell self-shadowed.
- **Outer-skin selection plus Poisson reconstruction** produced craters wherever large Gaussians left density gaps.
- **TSDF fusion from splat depth renders** produced a sponge because alpha-composited depth was too noisy across views.
- **Additional smoothing on a cratered mesh** left the craters while melting real features. Change the density field or solid construction instead.

A refine round may need to change the reconstruction method, not only a parameter. During the reference run, five of seven rounds changed the method.

## Reference run: `dan_barash_splat`

This synthetic capture contained 399,229 Gaussians at SH degree 1. It measured 0.61 capture units tall. A 1.75 m adult-height guess set the scale to 2.8717 m per capture unit, producing a 1.752 m subject.

The delivered surface had 75,002 vertices and 150,000 triangles, was watertight with genus 0, covered 1.94 m², and enclosed 0.099 m³. It used seven material zones: skin, hair, T-shirt, jeans, shoes, wristband, and sunglasses. Diffusion filled 1,723 unseen vertices, or 2.3 percent.

The physics proxy was one fixed cylinder with radius 0.27 m and height 1.752 m, using the `plastic` preset from `materials.json`. The source recorded a human-body density of about 985 kg/m³, which mapped to that preset. Seven refine rounds were recorded.

The world-frame asset was `mesh/person_dan_barash.glb` with glTF Y-up export. The capture-frame copy was `mesh/person_dan_barash_capture.glb`. Relative to the raw PLY, its nearest-Gaussian distance had a median of 3.0 mm in capture units, about 8.7 mm in world units. The scene recorded `capture_to_world`, `world_to_capture`, `scale_guess`, and `frame`; `explore.md` and `refine.md` held the full measurements and discarded attempts.
