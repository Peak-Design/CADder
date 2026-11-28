# SPDX-License-Identifier: GPL-3.0-or-later
"""Labels on SolidWorks' generic "texture" appearance get names of their own.

    blender -b --factory-startup --python-exit-code 1 -P ci/material_label_names_smoke.py

Keep --python-exit-code. Without it Blender exits 0 even when the
script raises, and a test that crashed reads as a test that passed.

Every label of an assembly uses the one library appearance "texture" with
an image of the user's own. Named "SW texture" each, a material database
entry for that name put the material of one label on all of them (a live
assembly, 2026-11-28). The material name now carries the image's name. A
texture of the SolidWorks library (galvanized) keeps the appearance name,
because a database maps it on purpose.
"""
import json
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))
bpy.ops.preferences.addon_enable(module="CADder")
from CADder.rig import native_import, swmesh  # noqa: E402

FAILS = []


def check(ok, msg):
    print("   ok:" if ok else "   FAIL:", msg)
    if not ok:
        FAILS.append(msg)


def spec(name, texture):
    data = {"name": name, "colour": [1, 1, 1], "texture": texture,
            "mapping": {"type": 1, "width": 0.1, "height": 0.05, "u": [-1, 0, 0],
                        "v": [0, 1, 0], "centre": [0, 0, 0]}}
    m = swmesh.Material(name=name, rgba=(1, 1, 1, 1), roughness=0.5, metallic=0.0,
                        texture=texture)
    m.appearance_json = json.dumps(data)
    return m


label_a = native_import._material(spec("texture", r"D:\Artwork\Fill_warning_170x180.png"), "SW ")
label_b = native_import._material(spec("texture", r"D:\Artwork\Gauge_70x22.png"), "SW ")
galv = native_import._material(spec(
    "plain galvanized",
    r"C:\Program Files\SOLIDWORKS 2025\SOLIDWORKS\data\Images\textures\metal\galvanized\galvanized.jpg"), "SW ")

check(label_a.name == "SW texture Fill_warning_170x180",
      "a label is named after its image (%s)" % label_a.name)
check(label_b.name == "SW texture Gauge_70x22",
      "another label gets another name (%s)" % label_b.name)
check(label_a.get("SWMESH_appearance_name") != label_b.get("SWMESH_appearance_name"),
      "a material database can tell the two apart")
check(galv.name == "SW plain galvanized",
      "a library texture keeps the appearance name (%s)" % galv.name)
again = native_import._material(spec("texture", r"D:\Artwork\Gauge_70x22.png"), "SW ")
check(again == label_b, "the same label again reuses its material")

if FAILS:
    sys.exit(1)
print("all checks passed")
