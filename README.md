<p align="center">
  <img src="docs/images/hero.png" alt="An assembly imported into Blender with CADder" width="100%">
</p>

<h1 align="center">CADder</h1>

<p align="center">
  <strong>CAD into Blender. Import STEP, IGES and BREP, link SolidWorks, and get a rig that moves.</strong><br>
  <a href="https://github.com/Peak-Design/CADder/releases/latest">Download</a> ·
  <a href="#install">Install</a> ·
  <a href="docs/GUIDE.md">Guide</a> ·
  <a href="https://github.com/Peak-Design/CADder-SW-Bridge">CADder Bridge for SolidWorks</a> ·
  <a href="https://ko-fi.com/oskarasspalvys">Tip jar</a>
</p>

> [!NOTE]
> **STEPper NEXT is now CADder.** It outgrew the one file format it was
> named after, so it has a new name and starts again at 1.0.0. It is a
> separate install, not an update: see
> [Upgrading from STEPper NEXT](#upgrading-from-stepper-next).

## SolidWorks to Blender

<!--
  VIDEO: to put the export video here, open this file for editing on
  github.com and drag the .mp4 into the editor. GitHub uploads it and
  writes a https://github.com/user-attachments/assets/... line. Put that
  line in place of the image below, on a line of its own, and GitHub shows
  a player. Keep the file small: GitHub caps uploaded videos.
-->
https://github.com/user-attachments/assets/15615e1b-af0d-496c-b1ca-24b47a547dbb

https://www.youtube.com/watch?v=vcaNa9JF-_M


<table>
  <tr>
    <td width="112" align="center">
      <a href="https://github.com/Peak-Design/CADder-SW-Bridge"><img src="docs/images/cadder-bridge.png" alt="CADder Bridge" width="96"></a>
    </td>
    <td>
      <strong><a href="https://github.com/Peak-Design/CADder-SW-Bridge">CADder Bridge</a></strong>
      is the SolidWorks add-in that goes with CADder. Press <strong>Send to
      Blender</strong> and the open assembly arrives in Blender with its tree,
      its appearances and a rig built from its mates. No files, no dialogs.<br>
      <a href="https://github.com/Peak-Design/CADder-SW-Bridge/releases/latest"><strong>Get CADder Bridge</strong></a>
    </td>
  </tr>
</table>

- **One button.** Blender starts if it is not running, and the parts land
  with their own names and the assembly tree intact.
- **A working rig.** The mates become an armature: joints, limits drawn to
  the real values, and gears, screws and cams that drive each other.
- **Stays in step with the design.** Refresh Model updates the scene part
  by part and keeps your rig, materials, modifiers and animation.
- **Looks like SolidWorks.** Appearances, textures and decals arrive as
  Blender materials.

<p align="center">
  <img src="docs/images/rig.png" alt="A generated rig, with the limit arcs drawn" width="80%">
</p>

## New in 1.2.1

- **Split by Material**: a part with faces in two or more materials comes
  in as one object for each material, from a STEP file and from
  SolidWorks. A refresh keeps the objects and the materials you gave them.
- **An assembly that you moved stays together**: put a send under an empty
  of your own and move it. Refresh Model brings a new part in with the
  others, and the rig stays under your empty.

The full list is in the [release notes](docs/RELEASE_1.2.1.md).

## New in 1.2.0

- **Configurations side by side**: each configuration of an assembly is a
  send of its own, in `<assembly>_<configuration>` with its own rig. A
  send of another configuration, or of another assembly, no longer
  replaces the one before.
- **Send several configurations at once**: select **Multiple
  configurations** in the Export Options of CADder Bridge, and pick the
  configurations at each send.
- **Linked parts**: a part that is already in the scene, from any send,
  uses the mesh that is there. A part with another shape or appearance
  gets its own.
- **Copies**: **Append as a new copy** puts an assembly in the scene again,
  with its own collection and rig, linked to the parts of the first.
- **Refresh Model and Rebuild from CAD know the configuration**: Refresh
  Model asks which configurations to refresh, and Rebuild from CAD asks
  for each configuration on its own.
- **A list of the rigs** in the Rig panel, to set the mechanism inputs of
  each configuration.

CADder 1.2 needs CADder Bridge 1.2. The full list is in the
[release notes](docs/RELEASE_1.2.0.md) and the
[version history](docs/GUIDE.md#version-history).

## Features

**Import**
- STEP, IGES and BREP, read by the OpenCASCADE kernel. No conversion step.
- Smooth shading from the true surface, with sharp edges where the CAD has them.
- Quality presets in real units, background import, drag and drop.

**Mesh and UVs**
- Triangles to quads, without crossing a material, seam or sharp edge.
- Lock the geometry of a part, and a rebuild or a refresh keeps your
  changes to its mesh.
- UVs from the CAD surfaces: a plane, a cylinder and a cone are exact, at
  real world scale, and sheet metal unfolds to its flat pattern.
- Island packing and UDIM tiles.

**Materials**
- STEP colours and SolidWorks appearances become Blender materials.
- A material database swaps CAD material names for your own shaders on
  every import.
- Lock the materials of a part, and a refresh from the CAD application or
  the database leaves them as they are.

<p align="center">
  <img src="docs/images/mesh-quality.png" alt="The Mesh Quality panel, and a part before and after Defeature" width="48%">
  <img src="docs/images/uv-maps.png" alt="A checker texture across an assembly" width="48%">
</p>

Everything, with the details: **[the CADder guide](docs/GUIDE.md)**.

## Install

You need **Blender 5.1** or later. On Windows you also need the
[Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170).

1. Download the `.zip` for your platform from
   [Releases](https://github.com/Peak-Design/CADder/releases/latest).
2. Drag the `.zip` into Blender, or use **Edit > Preferences > Get
   Extensions > Install from Disk**.
3. To link Blender with SolidWorks: open **Edit > Preferences > Add-ons**, select **CADder**, and tick **SolidWorks Bridge** in the CADder
   preferences. Then download [CADder Bridge](https://github.com/Peak-Design/CADder-SW-Bridge)
   and run its `setup.exe`to install the add-in insdide SolidWorks. The CADder Bridge `.zip` is not a
   Blender add-on. SolidWorks runs only on Windows, so the macOS and Linux
   versions do not have this option.

The **CADder** tab is in the 3D View sidebar (N). Windows is tested.
macOS and Linux builds are made by CI but are untested.

### Upgrading from STEPper NEXT

1. Remove **STEPper NEXT** in **Edit > Preferences > Add-ons**, and
   restart Blender.
2. Install CADder as above.
3. Set your preferences again, for example the material database folder.
   Blender stores preferences by add-on name, so they do not carry over.

CADder is not on extensions.blender.org, because it ships a compiled
module that gives it its speed. It tells you in the sidebar when a new
release is out.

## Credits and license

Created by **ambi** (Tommi Hyppänen) as STEPper. Maintained by
**Peak Design** (Oskaras Spalvys).

Free and open source under the [GPL v3](LICENSE). If CADder saves you
time, a tip helps keep it going:

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/oskarasspalvys)

Found a problem? [Open an issue](https://github.com/Peak-Design/CADder/issues),
and attach the file if you can.
