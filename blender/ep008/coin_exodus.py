"""a2-a3 · 'twenty minutes' (12 s): rows of brass coins stacked in a dark hall (hot wallets). Wave after wave, the
stacks lift and stream out through a single lit doorway on the left, faster and faster, until the hall is almost bare.
Coins that leave turn red at the door."""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402

F = 360
sc = lib.reset(F)
lib.world_color(sc, lib.BG8, 1.0)
lib.glare(sc, size=7, threshold=0.75, mix=-0.65)
rnd = random.Random(29)

lib.floor(0.0, (0.04, 0.045, 0.06), 0.35)
brass = lib.metal("brass", lib.BRASS, 0.25)
red = lib.emission("red", lib.RED, 3.0)

# the doorway: a bright slit in a dark wall on the left
bpy.ops.mesh.primitive_cube_add(size=1, location=(-7.0, 0, 2.5))
wall = bpy.context.active_object
wall.scale = (0.3, 30, 5)
wall.data.materials.append(lib.matte("wall", (0.05, 0.055, 0.07), 0.8))
bpy.ops.mesh.primitive_plane_add(size=1, location=(-6.84, 0, 1.3), rotation=(0, math.pi / 2, 0))
dl = bpy.context.active_object
dl.scale = (2.6, 1.3, 1)
dl.data.materials.append(lib.emission("door", (1.0, 0.95, 0.9), 6.0))

# a coin mesh to copy (linked data keeps it light)
bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=0.05, vertices=32, location=(0, 0, -5))
proto = bpy.context.active_object
proto.data.materials.append(brass)
bpy.ops.object.shade_smooth()

coins = []
for gx in range(9):
    for gy in range(5):
        h = rnd.randint(6, 14)
        x, y = -3.5 + gx * 1.0, -2.2 + gy * 1.1
        start = 30 + int((9 - gx) * 18 * rnd.uniform(0.6, 1.0)) + gy * 6  # nearest the door leave first
        start = int(30 + (start - 30) * 0.75)
        for k in range(h):
            c = proto.copy()
            sc.collection.objects.link(c)
            c.location = (x, y, 0.03 + k * 0.055)
            coins.append((c, start + k * 2, x, y))
proto.hide_render = True

for c, f0, x, y in coins:
    if f0 > F - 25:
        continue
    lib.key(c, "location", f0, tuple(c.location))
    lib.key(c, "location", f0 + 8, (x + rnd.uniform(-0.1, 0.1), y + rnd.uniform(-0.1, 0.1), c.location.z + 0.9))
    dur = max(14, int(46 - (f0 - 30) * 0.09))  # later waves move faster
    lib.key(c, "location", f0 + 8 + dur, (-7.2, rnd.uniform(-0.9, 0.9), rnd.uniform(0.4, 2.2)))
    lib.key(c, "rotation_euler", f0, (0, 0, 0))
    lib.key(c, "rotation_euler", f0 + 8 + dur, (rnd.uniform(-6, 6), rnd.uniform(-6, 6), 0))
    c.data = c.data  # linked mesh
    lib.show(c, [1], [f0 + 9 + dur])

lib.spot((0, -2, 7), (0, 0, 0), 2200, 60, 0.5, (1.0, 0.88, 0.7))
lib.area_light((-6.5, 0, 1.4), (0, math.radians(-90), 0), 2.6, 900, (1.0, 0.95, 0.9))
lib.area_light((4, -6, 4), (math.radians(55), 0, math.radians(35)), 4, 140, (0.7, 0.8, 1.0))

cam, tgt = lib.camera((3.5, -9.5, 4.2), (-1.0, 0, 0.8), lens=32)
lib.key(cam, "location", 1, (4.5, -9.8, 4.6))
lib.key(cam, "location", F, (1.5, -8.0, 3.0))
lib.key(tgt, "location", 1, (0.0, 0, 0.6))
lib.key(tgt, "location", F, (-3.0, 0, 0.9))
lib.smooth_all()
