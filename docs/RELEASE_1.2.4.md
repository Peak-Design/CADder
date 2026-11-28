# CADder 1.2.4

Fixes for labels and images from SolidWorks. Blender 5.1 or later. Install
the zip for your platform the same way as the first time.

CADder 1.2.4 works with CADder Bridge 1.2.0 and later 1.2 versions. Use
[CADder Bridge 1.2.2](https://github.com/Peak-Design/CADder-SW-Bridge/releases/latest)
for the fixes of appearances on subassemblies and of lid stays. See
[Which CADder Bridge works with this CADder](https://github.com/Peak-Design/CADder/blob/main/docs/GUIDE.md#which-cadder-bridge-works-with-this-cadder).

## Bug fixes

- **A projected image is centred as in SolidWorks.** SolidWorks puts the
  middle of a projected image on the appearance's centre point. CADder put
  a corner of the image there, so a label as large as its face showed as
  four quarters.
- **Each label keeps its own image with a material database.** Labels use
  the SolidWorks appearance "texture" with an image of your own, so every
  label material had the name "SW texture". A material database maps by
  name, and one entry put the image of one label on all of them. A
  material with an image of your own now has the image's name in its name,
  for example `SW texture Fill_warning_170x180`. A material with a texture
  of the SolidWorks library keeps its name, so a database entry such as
  `SW plain galvanized` still applies.

An entry in your material database for `SW texture` or `SW default texture`
no longer matches a label. You can delete it.
