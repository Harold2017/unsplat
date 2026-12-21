# Camera and scale

Read this reference before creating the first reference camera or choosing a metric working size.

## Camera evidence

Prefer, in order:

1. a supplied calibrated camera with pose and intrinsics;
2. usable camera or phone EXIF focal length, sensor information, and orientation;
3. a pose fitted from verified landmarks or shared features in a multi-view set;
4. an estimated pinhole camera chosen from visible perspective and iterated against composition.

Convert a 35 mm-equivalent focal length to Blender's lens setting on a matching sensor width. For example, a 35 mm-equivalent value can be used directly on a 36 mm sensor when the crop and aspect match. Treat all unspecified intrinsics and principal-point motion as assumptions.

Record:

- source and focal length;
- sensor width or inferred sensor crop;
- resolution and aspect ratio;
- camera location, rotation, and height;
- pose status: supplied, fitted, or estimated;
- known distortion or lens model;
- the photographs using each camera.

Create the camera in `0_Reference` with the photo as a non-rendering background. Keep the photograph out of geometry and materials.

## Scale evidence

Choose the strongest available basis:

1. **Measured:** a dimension supplied by the user, product documentation, or calibrated imagery.
2. **Known object:** a real object with a well-supported standard dimension in the image.
3. **Nominal estimate:** a typical size, such as a common table or door height, used only to establish a working world scale.
4. **Relative only:** build in proportional units and report that physical scale is unknown.

When using an estimate, state the object, assumed dimension, and why it is plausible. Name the resulting scene scale basis in `scale_basis` and mark affected dimensions `_guess`. A working scale can feel natural without being proven.

Use a metric frame with Z up and metres. Put the dominant floor or support plane on a stated height. If no floor is visible, choose an origin from the main object and say so.

## Fit by visible composition

When the pose is estimated, tune the camera against the photo:

- match the vanishing directions and ground plane;
- match top surfaces, contact points, and object overlap;
- check the principal object's apparent width and height;
- keep foreground cropping consistent with the source;
- adjust object placement and camera jointly when one reveals the other is wrong.

Fixing camera distance alone can distort foreground objects. Fixing object size alone can make the background impossible. Evaluate the whole composition.

Record uncertainty in words when no quantitative uncertainty is available:

- focal length reasonably constrained by EXIF;
- pose estimated from visible perspective;
- scale estimated from a nominal object;
- hidden depth unknown.

Do not claim metrological accuracy for an estimated single-view model.
