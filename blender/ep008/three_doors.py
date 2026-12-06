"""b10 · 'three doors, no broken lock' (12 s): three tall doors in a dark corridor open one after another, each
spilling red light (Mt. Gox, Bitfinex, Bybit). In front of them, on a plinth, the padlock stays closed under a
brass spotlight; the camera ends on it."""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from padlock_common import build_lock  # noqa: E402

F = 360
sc = lib.reset(F)
lib.world_color(sc, lib.BG8, 1.0)
lib.glare(sc, size=8, threshold=0.7, mix=-0.6)

lock, body = build_lock(sc, chain=False)
lock.scale = (0.45, 0.45, 0.45)
lock.location = (0, -1.0, 1.55)

lib.floor(0.0, (0.045, 0.05, 0.065), 0.4)
wallm = lib.matte("wall", (0.07, 0.075, 0.09), 0.75)
doorm = lib.matte("door", (0.12, 0.10, 0.09), 0.5)
brass = lib.metal("brass", lib.BRASS, 0.3)

bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 4.0, 3))
w = bpy.context.active_object
w.scale = (16, 0.4, 6)
cutters = []
for i, x in enumerate((-3.2, 0, 3.2)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 4.0, 1.5))
    c = bpy.context.active_object
    c.scale = (1.5, 1.0, 3.0)
    c.hide_render = True
    m = w.modifiers.new(f"c{i}", "BOOLEAN")
    m.object = c
    m.operation = "DIFFERENCE"
w.data.materials.append(wallm)

for i, x in enumerate((-3.2, 0, 3.2)):
    # light behind each doorway (red), off until the door opens
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, 4.9, 1.5), rotation=(math.pi / 2, 0, 0))
    gl = bpy.context.active_object
    gl.scale = (1.5, 3.0, 1)
    gm = lib.emission(f"g{i}", lib.RED, 0.0)
    gl.data.materials.append(gm)
    f0 = 40 + i * 70
    st = gm.node_tree.nodes["Emission"].inputs[1]
    for fr, v in ((1, 0.0), (f0, 0.0), (f0 + 20, 4.0), (F, 3.2)):
        st.default_value = v
        st.keyframe_insert("default_value", frame=fr)
    hinge = bpy.data.objects.new(f"h{i}", None)
    sc.collection.objects.link(hinge)
    hinge.location = (x - 0.75, 3.8, 0)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.75, 0, 1.5))
    d = bpy.context.active_object
    d.scale = (1.48, 0.1, 2.98)
    d.data.materials.append(doorm)
    d.parent = hinge
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=(1.3, -0.1, 1.4))
    k = bpy.context.active_object
    k.data.materials.append(brass)
    k.parent = hinge
    lib.key(hinge, "rotation_euler", f0, (0, 0, 0))
    lib.key(hinge, "rotation_euler", f0 + 26, (0, 0, math.radians(-100)))

# plinth under the lock
bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=1.2, location=(0, -1.0, 0.6))
bpy.context.active_object.data.materials.append(lib.matte("plinth", (0.1, 0.1, 0.12), 0.4))
lib.spot((0, -1.6, 5), (math.radians(8), 0, 0), 700, 16, 0.35, (1.0, 0.85, 0.6))
lib.area_light((0, -7, 4), (math.radians(65), 0, 0), 6, 120, (0.75, 0.85, 1.0))

cam, tgt = lib.camera((0, -9, 2.5), (0, 3, 1.6), lens=30)
lib.key(cam, "location", 1, (-1.5, -9.5, 2.8))
lib.key(cam, "location", 230, (1.0, -8.5, 2.2))
lib.key(cam, "location", F, (0.6, -3.6, 1.9))
lib.key(tgt, "location", 1, (0, 3, 1.6))
lib.key(tgt, "location", 230, (0, 2, 1.5))
lib.key(tgt, "location", F, (0, -1.0, 1.7))
lib.smooth_all()
