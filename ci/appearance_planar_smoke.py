# SPDX-License-Identifier: GPL-3.0-or-later
"""A projected appearance image is centred on its centre point.

    blender -b --factory-startup --python-exit-code 1 -P ci/appearance_planar_smoke.py

Keep --python-exit-code. Without it Blender exits 0 even when the
script raises, and a test that crashed reads as a test that passed.

SolidWorks places a projected (planar) image with its middle on the
appearance's centre point. CADder measured the image from that point, so a
label as large as its face started in the middle of the face and showed as
four quarters (22 labels of a live assembly, 2026-11-28). This builds the
material of one such label and follows its node chain, by hand, for the
corners of the face: they must land on the corners of the image, the
right way round.
"""
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))
bpy.ops.preferences.addon_enable(module="CADder")
from CADder.rig import appearance  # noqa: E402

FAILS = []


def check(ok, msg):
    print("   ok:" if ok else "   FAIL:", msg)
    if not ok:
        FAILS.append(msg)


# A 300 x 65 mm label on a face centred on the part origin, as SolidWorks
# gives it: U is -X with the width mirrored, V is +Y.
img = bpy.data.images.new("label", 8, 4)
path = os.path.join(bpy.app.tempdir, "label.png")
img.filepath_raw = path
img.file_format = "PNG"
img.save()
spec = {"colour": [1, 1, 1], "texture": path,
        "mapping": {"type": appearance.PLANAR, "width": 0.3, "height": 0.065,
                    "rotation": 0, "x": 0, "y": 0, "width_mirror": True,
                    "height_mirror": False, "u": [-1, 0, 0], "v": [0, 1, 0],
                    "centre": [0, 0, 0]}}
mat = bpy.data.materials.new("label")
appearance.build(mat, spec, (1, 1, 1, 1))
nodes = mat.node_tree.nodes
tex = next(n for n in nodes if n.type == "TEX_IMAGE")


def value(socket, p):
    """The value a socket takes for the object point p, by following the
    nodes this test expects: texture coordinate, vector maths, maths and
    Combine XYZ."""
    if not socket.is_linked:
        return socket.default_value
    link = socket.links[0]
    node, out = link.from_node, link.from_socket
    if node.type == "TEX_COORD":
        return tuple(p)
    if node.type == "VECT_MATH":
        a = value(node.inputs[0], p)
        b = value(node.inputs[1], p)
        if node.operation == "SUBTRACT":
            return tuple(a[i] - b[i] for i in range(3))
        if node.operation == "DOT_PRODUCT":
            return sum(a[i] * b[i] for i in range(3))
    if node.type == "MATH":
        a = value(node.inputs[0], p)
        b = value(node.inputs[1], p)
        return {"DIVIDE": lambda: a / b, "ADD": lambda: a + b,
                "MULTIPLY": lambda: a * b, "SUBTRACT": lambda: a - b}[node.operation]()
    if node.type == "COMBXYZ":
        return tuple(value(node.inputs[i], p) for i in range(3))
    raise AssertionError("unexpected node " + node.type)


for (x, y), want in (((-0.15, -0.0325), (0, 0)), ((0.15, -0.0325), (1, 0)),
                     ((-0.15, 0.0325), (0, 1)), ((0.0, 0.0), (0.5, 0.5))):
    u, v, _w = value(tex.inputs["Vector"], (x, y, 0.0))
    check(abs(u - want[0]) < 1e-6 and abs(v - want[1]) < 1e-6,
          "the point (%g, %g) mm reads the image at (%.3f, %.3f), wanted %s"
          % (x * 1000, y * 1000, u, v, want))

if FAILS:
    sys.exit(1)
print("all checks passed")
