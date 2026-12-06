"""g5-g6 · 'they took the keys' (12 s): the closed padlock on the table, slow orbit. Beside it, a brass key hook on a
small board: the hooks are empty, only faint pale outlines where three keys used to hang. The camera settles on the
lock as the light dims."""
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
lib.glare(sc, size=7, threshold=0.85, mix=-0.75)

lock, body = build_lock(sc, chain=False)
lock.scale = (0.4, 0.4, 0.4)
lock.location = (0, 0, 0.4)
lock.rotation_euler = (0, 0, math.radians(-20))

lib.floor(0.0, (0.10, 0.07, 0.05), 0.5)  # wooden table top
brass = lib.metal("brass", lib.BRASS, 0.3)
# key board standing behind on the right
bpy.ops.mesh.primitive_cube_add(size=1, location=(1.4, 0.9, 0.7))
bd = bpy.context.active_object
bd.scale = (1.3, 0.08, 1.4)
bd.data.materials.append(lib.matte("board", (0.16, 0.11, 0.07), 0.55))
ghost = lib.emission("outline", (0.85, 0.82, 0.75), 0.35)
for i, x in enumerate((1.0, 1.4, 1.8)):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.025, depth=0.18, location=(x, 0.78, 1.15), rotation=(math.pi / 2, 0, 0))
    bpy.context.active_object.data.materials.append(brass)
    # faint outline of the missing key (thin ring + shaft)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.09, minor_radius=0.006, location=(x, 0.845, 1.04), rotation=(math.pi / 2, 0, 0))
    bpy.context.active_object.data.materials.append(ghost)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.006, depth=0.42, location=(x, 0.845, 0.74))
    bpy.context.active_object.data.materials.append(ghost)

key_light = lib.spot((0.4, -1.2, 3.2), (math.radians(20), 0, 0), 700, 24, 0.4, (1.0, 0.86, 0.62))
for fr, e in ((1, 700), (260, 700), (F, 260)):
    key_light.data.energy = e
    key_light.data.keyframe_insert("energy", frame=fr)
lib.area_light((3, 2, 2), (math.radians(-60), 0, math.radians(130)), 3, 90, (0.6, 0.75, 1.0))

cam, tgt = lib.camera((2.6, -2.8, 1.4), (0.3, 0.3, 0.5), lens=45)
for f, a in ((1, -20), (F, 35)):
    r = 3.6
    lib.key(cam, "location", f, (r * math.sin(math.radians(a)), -r * math.cos(math.radians(a)), 1.3 if f == 1 else 0.9))
lib.key(tgt, "location", 1, (0.7, 0.5, 0.6))
lib.key(tgt, "location", F, (0.05, 0.0, 0.42))
cam.data.dof.use_dof = True
cam.data.dof.focus_object = body
cam.data.dof.aperture_fstop = 2.4
lib.smooth_all()
