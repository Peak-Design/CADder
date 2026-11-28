# CADder 1.2.4

Changes to projected appearance images and to material names. Blender 5.1
or later. Install the zip for your platform the same way as the first
time.

CADder 1.2.4 works with CADder Bridge 1.2.0 and later 1.2 versions. Use
[CADder Bridge 1.2.2](https://github.com/Peak-Design/CADder-SW-Bridge/releases/latest)
for its changes to assembly appearances and joint limits. See
[Which CADder Bridge works with this CADder](https://github.com/Peak-Design/CADder/blob/main/docs/GUIDE.md#which-cadder-bridge-works-with-this-cadder).

## Bug fixes

- **Projection mapping puts the middle of the image on the centre point.**
  For an appearance with projection mapping, CADder put the corner of the
  image on the centre point of the projection. SolidWorks puts the middle
  of the image there. CADder now does the same, so the image is no longer
  moved by half its width and half its height.
- **Material names include a custom image.** Before, a material had only
  the name of its SolidWorks appearance. Two appearances made from the same
  library appearance with different images got the same name. A material
  database maps by name, so one database entry replaced all of them. Now,
  when an appearance uses an image that is not in the SolidWorks library,
  the material name also has the name of the image file. An appearance
  with a library texture keeps its name, so database entries for it still
  apply.

  Example: decals made from the SolidWorks appearance "texture" now get
  names such as `SW texture Warning_label`, not `SW texture` for each one.

A material database entry for `SW texture` or `SW default texture` no
longer matches a material with a custom image. You can delete it.
