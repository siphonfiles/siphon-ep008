"""b3-b4 · 'not cracked, copied' (11 s): an old brass key lies on dark felt under a spotlight. A second, identical key
made of light slides out of it and drifts away into the dark. The original never moves."""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402

F = 330
sc = lib.reset(F)
lib.world_color(sc, lib.BG8, 1.0)
lib.glare(sc, size=8, threshold=0.6, mix=-0.55)

lib.floor(0.0, (0.03, 0.06, 0.05), 0.85)  # dark green felt
brass = lib.metal("brass", lib.BRASS, 0.28)


def build_key(mat):
    parts = []
    bpy.ops.mesh.primitive_torus_add(major_radius=0.38, minor_radius=0.08, location=(-1.05, 0, 0.09))
    parts.append(bpy.context.active_object)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=2.0, location=(0.25, 0, 0.09), rotation=(0, math.pi / 2, 0))
    parts.append(bpy.context.active_object)
    for i, (x, h) in enumerate(((0.75, 0.32), (0.95, 0.22), (1.12, 0.38))):  # bit teeth
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0, 0.09 - h / 2))
        o = bpy.context.active_object
        o.scale = (0.12, 0.09, h)
        parts.append(o)
    for o in parts:
        o.data.materials.append(mat)
    root = bpy.data.objects.new("key", None)
    sc.collection.objects.link(root)
    for o in parts:
        o.parent = root
    return root


orig = build_key(brass)
orig.rotation_euler = (math.radians(90), 0, math.radians(-12))
orig.location = (0, 0, 0.0)

ghost_mat = lib.emission("ghost", (1.0, 0.82, 0.45), 0.0)
ghost = build_key(ghost_mat)
ghost.rotation_euler = orig.rotation_euler
s = ghost_mat.node_tree.nodes["Emission"].inputs[1]
for fr, v in ((1, 0.0), (70, 0.0), (95, 5.5), (250, 3.0), (F, 1.2)):
    s.default_value = v
    s.keyframe_insert("default_value", frame=fr)
lib.key(ghost, "location", 1, (0, 0, 0.0))
lib.key(ghost, "location", 95, (0, 0, 0.02))
lib.key(ghost, "location", 160, (0.4, 0.6, 0.45))
lib.key(ghost, "location", F, (1.8, 2.6, 1.0))
lib.key(ghost, "rotation_euler", 95, (math.radians(90), 0, math.radians(-12)))
lib.key(ghost, "rotation_euler", F, (math.radians(70), math.radians(25), math.radians(40)))
lib.show(ghost, [72])

lib.spot((0.3, -0.8, 4.2), (math.radians(10), 0, 0), 900, 24, 0.45, (1.0, 0.9, 0.75))
lib.area_light((2.5, 3, 2), (math.radians(-60), 0, math.radians(140)), 3, 90, (0.6, 0.75, 1.0))
lib.area_light((-1.5, -2.5, 2.5), (math.radians(55), 0, math.radians(-30)), 3, 160, (1.0, 0.9, 0.75))

cam, tgt = lib.camera((0.4, -3.4, 2.2), (0.1, 0, 0.1), lens=50)
lib.key(cam, "location", 1, (0.9, -3.6, 2.4))
lib.key(cam, "location", F, (0.2, -4.2, 2.2))
lib.key(tgt, "location", 1, (0.1, 0, 0.1))
lib.key(tgt, "location", 220, (0.4, 0.6, 0.3))
lib.key(tgt, "location", F, (0.7, 1.0, 0.4))
cam.data.dof.use_dof = True
cam.data.dof.focus_object = orig
cam.data.dof.aperture_fstop = 2.0
lib.smooth_all()
