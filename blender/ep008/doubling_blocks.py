"""e4 / e11 · 'every extra bit doubles the work' (16 s): one brass cube, then 2, 4, 8 ... 2048 small cubes, each new
group appearing in a block beside the last (bits 0 to 11), while the camera keeps pulling back and up to fit them.
At the end it keeps rising into the dark: the blocks for bit 256 would never fit."""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402

F = 480
sc = lib.reset(F)
lib.world_color(sc, lib.BG8, 1.0)
lib.glare(sc, size=7, threshold=0.75, mix=-0.65)
lib.floor(0.0, (0.04, 0.045, 0.06), 0.35, size=400)

S = 0.2  # cube size
GAP = 0.04
brass = lib.metal("brass", lib.BRASS, 0.32)
bpy.ops.mesh.primitive_cube_add(size=S, location=(0, 0, -10))
proto = bpy.context.active_object
b = proto.modifiers.new("b", "BEVEL")
b.width = 0.012
b.segments = 2
proto.data.materials.append(brass)
proto.hide_render = True

x0 = 0.0
lit = lib.emission("lit", (1.0, 0.85, 0.5), 3.0)
for n in range(12):
    count = 2 ** n
    # arrange 2^n cubes as a near-square slab: cols x rows x layers
    a = n // 3
    cols = 2 ** (a + (1 if n % 3 >= 1 else 0))
    rows = 2 ** (a + (1 if n % 3 >= 2 else 0))
    layers = count // (cols * rows)
    f0 = 20 + int(36 * n ** 1.05)
    wx = cols * (S + GAP)
    for c in range(cols):
        for r in range(rows):
            for l in range(layers):
                o = proto.copy()
                sc.collection.objects.link(o)
                o.hide_render = False
                o.location = (x0 + c * (S + GAP), r * (S + GAP), S / 2 + l * (S + GAP))
                lib.show(o, [f0 + (c + r) % 6])
    x0 += wx + 0.6

lib.spot((x0 / 2, -6, 18), (math.radians(18), 0, 0), 9000, 70, 0.6, (1.0, 0.9, 0.75))
lib.area_light((x0 / 2, -20, 10), (math.radians(60), 0, 0), 30, 2500, (0.75, 0.85, 1.0))

cam, tgt = lib.camera((0.2, -2.0, 1.0), (0.1, 0, 0.1), lens=40)
pathpts = [(1, (0.6, -1.8, 0.9), (0.1, 0.0, 0.1)),
           (120, (2.0, -4.0, 2.0), (1.2, 0.3, 0.3)),
           (260, (5.0, -9.0, 5.0), (4.0, 1.0, 1.0)),
           (380, (9.0, -16.0, 9.0), (7.5, 2.0, 1.5)),
           (F, (12.0, -20.0, 22.0), (9.0, 2.5, 12.0))]
for f, c, t in pathpts:
    lib.key(cam, "location", f, c)
    lib.key(tgt, "location", f, t)
lib.smooth_all()
