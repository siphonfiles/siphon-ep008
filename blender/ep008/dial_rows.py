"""c5 / e12 · 'forty bits against two hundred and fifty-six' (15 s): a short row of 40 combination rings spins and
snaps into place one ring at a time, each lighting brass as it locks; the row is solved. The camera then pulls back
and sideways: beyond it runs a much longer row of 256 rings, all still spinning, vanishing into the dark."""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402

F = 450
sc = lib.reset(F)
lib.world_color(sc, lib.BG8, 1.0)
lib.glare(sc, size=7, threshold=0.7, mix=-0.6)
rnd = random.Random(40)

steel = lib.metal("steel", (0.6, 0.63, 0.68), 0.3)
lib.floor(-0.6, (0.04, 0.045, 0.06), 0.4)

PITCH = 0.15


def ring(x, y, mat):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=0.12, vertices=10, location=(x, y, 0), rotation=(0, math.pi / 2, 0))
    o = bpy.context.active_object
    o.data.materials.append(mat)
    return o


# short row: 40 rings that lock one by one (each gets its own lit material)
for i in range(40):
    m = lib.metal(f"s{i}", (0.6, 0.63, 0.68), 0.3)
    o = ring(i * PITCH, 0, m)
    f_lock = 40 + i * 4
    lib.key(o, "rotation_euler", 1, (rnd.uniform(0, 6), math.pi / 2, 0))
    lib.key(o, "rotation_euler", f_lock, (rnd.uniform(30, 60), math.pi / 2, 0))
    o.rotation_euler = (math.radians(round(math.degrees(o.rotation_euler[0]) / 36) * 36), math.pi / 2, 0)
    o.keyframe_insert("rotation_euler", frame=f_lock + 1)
    p = m.node_tree.nodes["Principled BSDF"]
    bc = p.inputs["Base Color"]
    for fr, c in ((1, (0.6, 0.63, 0.68)), (f_lock, (0.6, 0.63, 0.68)), (f_lock + 3, lib.BRASS)):
        bc.default_value = (*lib.srgb_to_lin(c), 1)
        bc.keyframe_insert("default_value", frame=fr)
    es = p.inputs["Emission Strength"]
    p.inputs["Emission Color"].default_value = (*lib.srgb_to_lin(lib.BRASS), 1)
    for fr, v in ((1, 0.0), (f_lock, 0.0), (f_lock + 3, 2.0), (f_lock + 20, 0.25)):
        es.default_value = v
        es.keyframe_insert("default_value", frame=fr)

# long row: 256 rings, all spinning, never solved
for i in range(256):
    o = ring(i * PITCH, 2.4, steel)
    sp = rnd.uniform(4, 9) * rnd.choice((-1, 1))
    lib.key(o, "rotation_euler", 1, (rnd.uniform(0, 6), math.pi / 2, 0))
    lib.key(o, "rotation_euler", F, (o.rotation_euler[0] + sp * F / 30, math.pi / 2, 0))
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"

lib.spot((3.4, -3, 5), (math.radians(30), 0, 0), 1500, 45, 0.5, (1.0, 0.9, 0.75))
lib.area_light((20, 6, 5), (math.radians(-50), 0, math.radians(150)), 12, 500, (0.6, 0.75, 1.0))
lib.area_light((-3, -5, 3), (math.radians(60), 0, math.radians(-40)), 4, 150, (0.85, 0.9, 1.0))
for k in range(5):   # a line of cold lights over the long row, so it reads all the way into the dark
    lib.area_light((4 + k * 8, 1.6, 2.2), (math.radians(20), 0, 0), 5, 260 - k * 40, (0.6, 0.75, 1.0))

cam, tgt = lib.camera((3.4, -4.0, 1.4), (3.4, 0, 0), lens=40)
lib.key(cam, "location", 1, (1.5, -4.6, 1.4))
lib.key(cam, "location", 200, (5.5, -5.0, 1.8))
lib.key(cam, "location", 300, (-1.2, -3.2, 1.3))
lib.key(cam, "location", F, (-2.2, -1.8, 1.0))
lib.key(tgt, "location", 1, (2.0, 0, 0))
lib.key(tgt, "location", 200, (6.5, 0.4, 0))
lib.key(tgt, "location", 300, (8.0, 1.6, 0))
lib.key(tgt, "location", F, (22.0, 2.4, 0))
lib.smooth_all()
# keep the endless spin linear after smoothing
for o in sc.objects:
    if o.animation_data and o.location.y > 2 and o.type == "MESH":
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
