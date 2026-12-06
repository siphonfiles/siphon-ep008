"""d2-d3 · 'the overflow' (13 s): a mechanical counter of brass digit drums, like an old odometer, rolls upward faster
and faster as the outputs are added; the leftmost drums blur, then every drum flips at once and the whole counter
flares red (the number no longer fits). Digits are real text on the drums."""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402

F = 390
sc = lib.reset(F)
lib.world_color(sc, lib.BG8, 1.0)
lib.glare(sc, size=8, threshold=0.7, mix=-0.55)

N = 12  # drums
R = 0.62
W = 0.62
drum_m = lib.matte("drum", (0.08, 0.085, 0.1), 0.35)
digit_m = lib.emission("digit", (1.0, 0.86, 0.55), 1.6)
dm = digit_m.node_tree.nodes["Emission"]
for fr, col, st in ((1, (1.0, 0.86, 0.55), 1.6), (300, (1.0, 0.86, 0.55), 1.6), (312, lib.RED, 7.0), (F, lib.RED, 3.5)):
    dm.inputs[0].default_value = (*lib.srgb_to_lin(col), 1)
    dm.inputs[1].default_value = st
    dm.inputs[0].keyframe_insert("default_value", frame=fr)
    dm.inputs[1].keyframe_insert("default_value", frame=fr)
brass = lib.metal("brass", lib.BRASS, 0.3)

drums = []
for i in range(N):
    x = (i - (N - 1) / 2) * (W + 0.06)
    root = bpy.data.objects.new(f"d{i}", None)
    sc.collection.objects.link(root)
    root.location = (x, 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=R, depth=W, vertices=40, location=(x, 0, 0), rotation=(0, math.pi / 2, 0))
    cyl = bpy.context.active_object
    cyl.data.materials.append(drum_m)
    bpy.ops.object.shade_smooth()
    cyl.parent = root
    cyl.matrix_parent_inverse = root.matrix_world.inverted()
    for d in range(10):
        a = d * 2 * math.pi / 10
        t = lib.text(str(d), (0, 0, 0), size=0.5, mat=digit_m, extrude=0.01)
        t.parent = root
        t.location = (0, -R * math.cos(a) - 0.005, R * math.sin(a))
        t.rotation_euler = (math.pi / 2 + a, 0, 0)
    drums.append(root)
    # brass separators
    bpy.ops.mesh.primitive_cylinder_add(radius=R + 0.06, depth=0.03, vertices=40, location=(x + W / 2 + 0.03, 0, 0),
                                        rotation=(0, math.pi / 2, 0))
    bpy.context.active_object.data.materials.append(brass)

# housing: a window frame around the visible row
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.35, 0))
h = bpy.context.active_object
h.scale = (N * (W + 0.06) + 0.6, 0.2, 1.7)
h.data.materials.append(lib.metal("housing", (0.15, 0.16, 0.19), 0.4))

# rolling: drum i turns at 10^(N-1-i) times a slow base speed, so only the right-hand drums visibly move at first;
# the base speed ramps up (outputs being added), then at the overflow every drum snaps a full step at once.
step = 2 * math.pi / 10
for i, root in enumerate(drums):
    place = N - 1 - i
    pts = []
    for f in range(1, 301, 6):
        u = (f / 300) ** 3
        value = u * 10 ** (min(N, 11.3) * (0.35 + 0.65 * u))  # counter value grows explosively
        turns = (value / 10 ** place)
        pts.append((f, turns * step))
    for f, ang in pts:
        root.rotation_euler = (ang, 0, 0)
        root.keyframe_insert("rotation_euler", frame=f, index=0)
    end = pts[-1][1]
    root.rotation_euler = (end + 5 * step, 0, 0)
    root.keyframe_insert("rotation_euler", frame=312, index=0)
    root.rotation_euler = (end + 5 * step, 0, 0)
    root.keyframe_insert("rotation_euler", frame=F, index=0)
    for fc in root.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"

lib.area_light((0, -5, 2.5), (math.radians(70), 0, 0), 8, 260, (0.9, 0.92, 1.0))
lib.spot((0, -3, 4), (math.radians(35), 0, 0), 800, 50, 0.6, (1.0, 0.85, 0.65))
cam, tgt = lib.camera((0, -7.5, 0.6), (0, 0, 0), lens=45)
lib.key(cam, "location", 1, (2.6, -6.8, 0.9))
lib.key(cam, "location", 300, (-0.6, -6.2, 0.3))
lib.key(cam, "location", F, (0, -7.6, 0.5))
lib.key(tgt, "location", 1, (2.0, 0, 0))
lib.key(tgt, "location", 300, (-1.0, 0, 0))
lib.key(tgt, "location", F, (0, 0, 0))
for o in (cam, tgt):
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.easing = "AUTO"
