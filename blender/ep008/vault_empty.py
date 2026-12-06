"""t1-t2 / g5 · 'the empty vault' (12 s): a round vault door stands wide open, the shelves behind it are bare.
In the foreground, on a table, the padlock lies on its side: closed, untouched. The camera drifts from the vault
to the lock and racks focus onto it."""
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
lib.glare(sc, size=7, threshold=0.8, mix=-0.75)
# the lock first: build_lock parents every mesh that already exists
lock, body = build_lock(sc, chain=False)
lock.scale = (0.32, 0.32, 0.32)
lock.location = (0.9, -0.8, 1.11)
lock.rotation_euler = (0, math.radians(90), math.radians(25))

steel = lib.metal("vault", (0.52, 0.55, 0.6), 0.32)
dark = lib.matte("wall", (0.06, 0.07, 0.09), 0.7)
brass = lib.metal("brass", lib.BRASS, 0.3)

lib.floor(0.0, (0.045, 0.05, 0.065), 0.5)
# back wall with the vault opening
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 6.0, 3.0))
w = bpy.context.active_object
w.scale = (20, 0.6, 6)
bpy.ops.mesh.primitive_cylinder_add(radius=1.9, depth=2, location=(0, 6.0, 2.2), rotation=(math.pi / 2, 0, 0))
hole = bpy.context.active_object
bo = w.modifiers.new("b", "BOOLEAN")
bo.object = hole
bo.operation = "DIFFERENCE"
hole.hide_render = True
w.data.materials.append(dark)
# frame ring
bpy.ops.mesh.primitive_torus_add(major_radius=1.95, minor_radius=0.12, location=(0, 5.68, 2.2), rotation=(math.pi / 2, 0, 0))
bpy.context.active_object.data.materials.append(steel)
# the door: thick disc hinged on the right edge, swung open ~105 degrees
hinge = bpy.data.objects.new("hinge", None)
sc.collection.objects.link(hinge)
hinge.location = (1.95, 5.6, 2.2)
bpy.ops.mesh.primitive_cylinder_add(radius=1.85, depth=0.5, location=(-1.95, -0.25, 0), rotation=(math.pi / 2, 0, 0))
door = bpy.context.active_object
door.parent = hinge
b = door.modifiers.new("bv", "BEVEL")
b.width = 0.06
b.segments = 4
door.data.materials.append(steel)
bpy.ops.object.shade_smooth()
for k in range(8):  # locking bolts around the rim
    a = k * math.pi / 4
    bpy.ops.mesh.primitive_cylinder_add(radius=0.11, depth=0.5, location=(-1.95 + 1.95 * math.cos(a), -0.25, 1.95 * math.sin(a)),
                                        rotation=(0, math.pi / 2, a))
    bolt = bpy.context.active_object
    bolt.parent = hinge
    bolt.data.materials.append(brass)
bpy.ops.mesh.primitive_torus_add(major_radius=0.45, minor_radius=0.05, location=(-1.95, -0.55, 0), rotation=(math.pi / 2, 0, 0))
wheel = bpy.context.active_object
wheel.parent = hinge
wheel.data.materials.append(brass)
hinge.rotation_euler = (0, 0, math.radians(-105))

# inside: bare shelves, faint cold light
for z in (1.2, 2.2, 3.2):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 7.6, z))
    s = bpy.context.active_object
    s.scale = (3.2, 1.6, 0.06)
    s.data.materials.append(steel)
lib.area_light((0, 7.0, 4.0), (0, 0, 0), 2.5, 300, (0.75, 0.85, 1.0))

# foreground table and the lock lying on its side
bpy.ops.mesh.primitive_cube_add(size=1, location=(0.6, -0.6, 0.45))
t = bpy.context.active_object
t.scale = (3.4, 1.8, 0.9)
t.data.materials.append(lib.matte("table", (0.11, 0.075, 0.05), 0.55))

lib.spot((1.2, -1.6, 3.6), (math.radians(20), math.radians(6), 0), 900, 26, 0.4, (1.0, 0.86, 0.66))
lib.area_light((-3, -4, 3), (math.radians(60), 0, math.radians(-35)), 4, 120, (0.8, 0.88, 1.0))

cam, tgt = lib.camera((0, -6, 2.4), (0, 6, 2.2), lens=35)
lib.key(cam, "location", 1, (-0.6, -5.8, 2.6))
lib.key(cam, "location", F, (1.7, -3.1, 1.35))
lib.key(tgt, "location", 1, (0, 6, 2.2))
lib.key(tgt, "location", 170, (0.4, 3.0, 1.6))
lib.key(tgt, "location", F, (0.9, -0.8, 1.0))
cam.data.dof.use_dof = True
fp = bpy.data.objects.new("focus", None)
sc.collection.objects.link(fp)
lib.key(fp, "location", 1, (0, 6, 2.2))
lib.key(fp, "location", 200, (0.9, -0.8, 1.0))
lib.key(fp, "location", F, (0.9, -0.8, 1.0))
cam.data.dof.focus_object = fp
cam.data.dof.aperture_fstop = 2.2
lib.smooth_all()
