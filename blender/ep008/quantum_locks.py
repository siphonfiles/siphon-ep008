"""f2-f7 · 'fifteen bits against two hundred and fifty-six' (14 s): a cloud of small glowing spheres (qubits) circles a
tiny padlock; it flashes and its shackle springs open. The camera pans right and up: beside it stands a giant padlock,
closed, the same cloud drifting around its base like dust."""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from padlock_common import build_lock  # noqa: E402

F = 420
sc = lib.reset(F)
lib.world_color(sc, lib.BG8, 1.0)
lib.glare(sc, size=8, threshold=0.6, mix=-0.5)
rnd = random.Random(15)

small, sbody = build_lock(sc, chain=False)
small.scale = (0.18, 0.18, 0.18)
small.location = (0, 0, 0.18)
# open the small lock's shackle: it is the CURVE child
sh = [o for o in small.children if o.type == "CURVE"][0]
lib.key(sh, "location", 150, (0, 0, 0))
lib.key(sh, "location", 160, (0, 0, 0.45))
lib.key(sh, "rotation_euler", 160, (0, 0, 0))
lib.key(sh, "rotation_euler", 175, (0, 0, math.radians(70)))

big, bbody = build_lock(sc, chain=False)
big.scale = (3.2, 3.2, 3.2)
big.location = (6.0, 2.5, 3.2)

lib.floor(0.0, (0.04, 0.045, 0.06), 0.4, size=120)

cyan = (0.55, 0.85, 1.0)
for k in range(70):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.025, segments=12, ring_count=8)
    q = bpy.context.active_object
    q.data.materials.append(lib.emission(f"q{k}", cyan, 6.0))
    r = rnd.uniform(0.35, 0.9)
    z = rnd.uniform(0.05, 0.6)
    ph = rnd.uniform(0, 2 * math.pi)
    w = rnd.uniform(0.6, 1.6) * rnd.choice((-1, 1))
    for f in range(1, F + 1, 15):
        t = f / 30
        if f < 200:
            cx, cy, rr = 0, 0, r
        else:  # the cloud drifts over to the big lock and stays small at its feet
            u = min(1, (f - 200) / 120)
            cx, cy, rr = 6.0 * u, 2.5 * u, r * (1 + 2.4 * u)
        q.location = (cx + rr * math.cos(ph + w * t), cy + rr * math.sin(ph + w * t), z)
        q.keyframe_insert("location", frame=f)

# flash on the small lock as it opens
fl = lib.area_light((0, -0.3, 0.5), (math.radians(80), 0, 0), 0.4, 0, (0.7, 0.9, 1.0))
for fr, e in ((1, 0), (148, 0), (155, 600), (185, 40), (F, 20)):
    fl.data.energy = e
    fl.data.keyframe_insert("energy", frame=fr)

lib.spot((6, -2, 12), (math.radians(20), 0, 0), 5000, 40, 0.5, (1.0, 0.88, 0.7))
lib.area_light((-4, -6, 4), (math.radians(60), 0, math.radians(-30)), 6, 220, (0.7, 0.8, 1.0))

cam, tgt = lib.camera((0.3, -2.2, 0.8), (0, 0, 0.25), lens=45)
lib.key(cam, "location", 1, (0.6, -2.4, 0.9))
lib.key(cam, "location", 180, (0.2, -1.7, 0.6))
lib.key(cam, "location", F, (2.5, -15.0, 3.0))
lib.key(tgt, "location", 1, (0, 0, 0.25))
lib.key(tgt, "location", 180, (0, 0, 0.3))
lib.key(tgt, "location", F, (5.0, 2.5, 3.6))
lib.smooth_all()
