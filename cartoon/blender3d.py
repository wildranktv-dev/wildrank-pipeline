#!/usr/bin/env python3
"""3D version of an episode, built and rendered with Blender's Python module (pip install bpy).

Characters are modelled from primitives (rounded fridge, ice-cream tub, googly eyes, stick arms), mouths open with
the voice, bodies squash/stretch, hop on exclamations, blink, look at whoever talks, camera cuts wide/close-ups.

Usage: python cartoon/blender3d.py <timeline.json> <mix.wav> <out_dir> [--res 540x960] [--fps 24] [--samples 12]
       [--frames a:b]  (render only a frame range, for tests)
Writes PNG frames to <out_dir>/frames/ ; cartoon/finish3d.py adds captions + audio.
"""
import json
import math
import random
import sys
import wave
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

args = sys.argv[1:]
TL, WAV, OUT = Path(args[0]), Path(args[1]), Path(args[2])
opt = {args[i][2:]: args[i + 1] for i in range(3, len(args) - 1, 2) if args[i].startswith("--")}
RW, RH = (int(v) for v in opt.get("res", "540x960").split("x"))
FPS = int(opt.get("fps", 24))
SAMPLES = int(opt.get("samples", 12))

timeline = json.loads(TL.read_text())
with wave.open(str(WAV)) as w:
    SR = w.getframerate()
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
TOTAL = len(audio) / SR
NF = int(TOTAL * FPS)
hop = SR // FPS
rms = np.array([np.sqrt(np.mean(audio[i * hop:(i + 1) * hop] ** 2) + 1e-9) for i in range(NF)])
rms_s = np.convolve(rms, np.ones(2) / 2, mode="same")
peak = np.percentile(rms_s, 95) or 0.1


def speaker_at(t):
    for s in timeline:
        if s["start"] - 0.04 <= t <= s["end"] + 0.08:
            return s
    return None


# ---------------- scene setup ----------------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.cycles.device = "CPU"
sc.render.resolution_x, sc.render.resolution_y = RW, RH
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, NF
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.film_transparent = False
world = bpy.data.worlds.new("w"); sc.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.06, 0.12, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.6


def mat(name, color, rough=0.45, emit=None, metal=0.0, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat:
        b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*emit[0], 1)
        b.inputs["Emission Strength"].default_value = emit[1]
    return m


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


M = {
    "white": mat("white", srgb("#f2f0ea"), 0.3, coat=0.4), "pupil": mat("pupil", srgb("#141218"), 0.2),
    "eyewhite": mat("eyewhite", srgb("#ffffff"), 0.15, coat=0.6), "mouth": mat("mouth", srgb("#3a1018"), 0.6),
    "tongue": mat("tongue", srgb("#e0607a"), 0.5), "lid_red": mat("lid", srgb("#e0483f"), 0.35, coat=0.5),
    "label": mat("label", srgb("#f6d39b"), 0.5), "labeltxt": mat("labeltxt", srgb("#b0173f"), 0.4),
    "metal": mat("metal", srgb("#b9c0c8"), 0.25, metal=0.9), "yellow": mat("yellow", srgb("#ffcf3a"), 0.4),
    "green": mat("green", srgb("#36c98a"), 0.4), "fridgeskin": mat("fridgeskin", srgb("#a9dcd6"), 0.22, coat=0.7),
    "lidgrey": mat("lidgrey", srgb("#7fbdb6"), 0.35), "seam": mat("seam", srgb("#5c6670"), 0.5),
    "floor_a": mat("fa", srgb("#3b3566"), 0.35), "floor_b": mat("fb", srgb("#2a2550"), 0.35),
    "wall": mat("wall", srgb("#2b3264"), 0.8), "hand": mat("hand", srgb("#f2f0ea"), 0.4),
    "ink": mat("ink", srgb("#202028"), 0.5),
}


def add(obj_op, name, material=None, **kw):
    obj_op(**kw)
    o = bpy.context.active_object
    o.name = name
    if material:
        o.data.materials.append(material)
    return o


def smooth(o, bevel=None, sub=2):
    if bevel:
        m = o.modifiers.new("bev", "BEVEL"); m.width = bevel; m.segments = 6
    m = o.modifiers.new("sub", "SUBSURF"); m.levels = sub; m.render_levels = sub
    for p in o.data.polygons:
        p.use_smooth = True


def parent(child, par):
    child.parent = par
    child.matrix_parent_inverse = par.matrix_world.inverted()


# floor: checker made of tiles (real geometry -> nice reflections)
for i in range(-6, 7):
    for j in range(-2, 9):
        t = add(bpy.ops.mesh.primitive_cube_add, f"tile{i}_{j}", M["floor_a"] if (i + j) % 2 == 0 else M["floor_b"],
                size=1, location=(i * 0.8, j * 0.8 - 1.0, -0.02))
        t.scale = (0.79, 0.79, 0.04)
wall = add(bpy.ops.mesh.primitive_plane_add, "wall", M["wall"], size=20, location=(0, 5.2, 4), rotation=(math.radians(90), 0, 0))
# a window with moonlight
win = add(bpy.ops.mesh.primitive_plane_add, "window", mat("win", srgb("#9ec8ff"), 0.3, emit=(srgb("#9ec8ff"), 2.5)),
          size=1, location=(-2.4, 5.15, 3.0), rotation=(math.radians(90), 0, 0))
win.scale = (1.4, 1.0, 1)


# ---------------- characters ----------------
def eyes(par, x0, z0, y0, r, spacing, lid=False):
    out = []
    for sx in (-1, 1):
        e = add(bpy.ops.mesh.primitive_uv_sphere_add, "eye", M["eyewhite"], radius=r, location=(x0 + sx * spacing, y0, z0))
        smooth(e, sub=1)
        p = add(bpy.ops.mesh.primitive_uv_sphere_add, "pupil", M["pupil"], radius=r * 0.48,
                location=(x0 + sx * spacing, y0 - r * 0.93, z0))
        smooth(p, sub=1)
        p.scale = (1, 0.45, 1)
        parent(p, e)
        lidobj = None
        if lid:
            lidobj = add(bpy.ops.mesh.primitive_uv_sphere_add, "lid", M["lidgrey"], radius=r * 1.06,
                         location=(x0 + sx * spacing, y0, z0))
            smooth(lidobj, sub=1)
            # keep only the top half look: flatten into a cap by scaling and moving up
            lidobj.scale = (1, 1, 0.55)
            lidobj.location.z += r * 0.5
            parent(lidobj, e)
        parent(e, par)
        out.append({"eye": e, "pupil": p, "lid": lidobj, "base_scale": e.scale.copy(), "phome": p.location.copy(), "r": r})
    return out


def arm(par, side, x, z, y, length=0.55):
    pivot = bpy.data.objects.new("armpivot", None); sc.collection.objects.link(pivot)
    pivot.location = (x, y, z)
    a = add(bpy.ops.mesh.primitive_cylinder_add, "arm", M["ink"], radius=0.035, depth=length,
            location=(x + side * length / 2, y, z), rotation=(0, math.radians(90), 0))
    h = add(bpy.ops.mesh.primitive_uv_sphere_add, "hand", M["hand"], radius=0.09, location=(x + side * length, y, z))
    smooth(h, sub=1)
    parent(a, pivot); parent(h, pivot)
    parent(pivot, par)
    return pivot


def build_fridge():
    root = bpy.data.objects.new("geladeira", None); sc.collection.objects.link(root)
    root.location = (0.95, 0.6, 0)
    body = add(bpy.ops.mesh.primitive_cube_add, "fridge_body", M["fridgeskin"], size=1, location=(0.95, 0.6, 1.45))
    body.scale = (1.15, 0.85, 2.9)
    bpy.ops.object.transform_apply(scale=True)
    smooth(body, bevel=0.12, sub=1)
    seam = add(bpy.ops.mesh.primitive_cube_add, "seam", M["seam"], size=1, location=(0.95, 0.17, 2.05))
    seam.scale = (1.1, 0.02, 0.025)
    h1 = add(bpy.ops.mesh.primitive_cylinder_add, "handle1", M["metal"], radius=0.035, depth=0.5, location=(1.38, 0.13, 2.4))
    h2 = add(bpy.ops.mesh.primitive_cylinder_add, "handle2", M["metal"], radius=0.035, depth=0.8, location=(1.38, 0.13, 1.4))
    mg = add(bpy.ops.mesh.primitive_cube_add, "magnet", M["yellow"], size=1, location=(0.6, 0.15, 1.55), rotation=(0, 0.12, 0))
    mg.scale = (0.22, 0.04, 0.17); smooth(mg, bevel=0.02, sub=1)
    mg2 = add(bpy.ops.mesh.primitive_uv_sphere_add, "magnet2", M["green"], radius=0.09, location=(1.05, 0.14, 0.9))
    for o in (body, seam, h1, h2, mg, mg2):
        parent(o, root)
    ey = eyes(root, 0.92, 2.45, 0.12, 0.17, 0.24, lid=True)
    mouth = add(bpy.ops.mesh.primitive_uv_sphere_add, "mouth", M["mouth"], radius=0.13, location=(0.92, 0.15, 2.17))
    mouth.scale = (1.4, 0.35, 0.18); parent(mouth, root)
    arms = [arm(root, -1, 0.38, 1.7, 0.6), arm(root, 1, 1.52, 1.7, 0.6)]
    return {"root": root, "eyes": ey, "mouth": mouth, "arms": arms, "home": Vector(root.location), "head_z": 2.45,
            "mouth_closed_z": 0.18, "mouth_open_z": 0.75}


def build_tub():
    root = bpy.data.objects.new("pote", None); sc.collection.objects.link(root)
    root.location = (-0.75, 0.2, 0)
    body = add(bpy.ops.mesh.primitive_cone_add, "tub", M["white"], vertices=48, radius1=0.42, radius2=0.52, depth=0.95,
               location=(-0.75, 0.2, 0.5))
    smooth(body, bevel=0.03, sub=1)
    lid = add(bpy.ops.mesh.primitive_cylinder_add, "lid", M["lid_red"], vertices=48, radius=0.56, depth=0.16,
              location=(-0.75, 0.2, 1.03))
    smooth(lid, bevel=0.04, sub=1)
    band = add(bpy.ops.mesh.primitive_cone_add, "band", M["label"], vertices=48, radius1=0.445, radius2=0.49, depth=0.3,
               location=(-0.75, 0.2, 0.5))
    bpy.ops.object.text_add(location=(-0.75, -0.27, 0.46), rotation=(math.radians(90), 0, 0))
    txt = bpy.context.active_object
    txt.data.body = "SORVETE"; txt.data.align_x = "CENTER"; txt.data.size = 0.17; txt.data.extrude = 0.01
    txt.data.materials.append(M["labeltxt"])
    for o in (body, lid, band, txt):
        parent(o, root)
    ey = eyes(root, -0.75, 0.8, -0.24, 0.12, 0.16)
    mouth = add(bpy.ops.mesh.primitive_uv_sphere_add, "mouth", M["mouth"], radius=0.08, location=(-0.75, -0.3, 0.24))
    mouth.scale = (1.3, 0.35, 0.25); parent(mouth, root)
    arms = [arm(root, -1, -1.2, 0.55, 0.2, 0.4), arm(root, 1, -0.3, 0.55, 0.2, 0.35)]
    return {"root": root, "eyes": ey, "mouth": mouth, "arms": arms, "home": Vector(root.location), "head_z": 0.8,
            "mouth_closed_z": 0.22, "mouth_open_z": 0.95}


CH = {"geladeira": build_fridge(), "pote": build_tub()}

# lights: warm fridge glow, cool moon key, rim
bpy.ops.object.light_add(type="AREA", location=(0.9, -1.4, 2.2)); L = bpy.context.active_object
L.data.energy = 260; L.data.color = (1.0, 0.92, 0.75); L.data.size = 1.5; L.rotation_euler = (math.radians(70), 0, 0)
bpy.ops.object.light_add(type="AREA", location=(-3, -2.5, 4)); L2 = bpy.context.active_object
L2.data.energy = 420; L2.data.color = (0.65, 0.75, 1.0); L2.data.size = 3
L2.rotation_euler = (math.radians(55), 0, math.radians(-45))
bpy.ops.object.light_add(type="AREA", location=(2.5, 3.5, 3.5)); L3 = bpy.context.active_object
L3.data.energy = 300; L3.data.color = (0.9, 0.6, 1.0); L3.data.size = 2
L3.rotation_euler = (math.radians(-60), 0, math.radians(150))

# camera
bpy.ops.object.camera_add(); cam = bpy.context.active_object; sc.camera = cam
cam.data.lens = 32
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.8
SHOTS = {
    "wide": (Vector((0.05, -5.6, 1.7)), Vector((0.1, 0.5, 1.15))),
    "pote": (Vector((-0.9, -2.7, 0.95)), Vector((-0.75, 0.2, 0.65))),
    "geladeira": (Vector((0.95, -3.0, 2.4)), Vector((0.92, 0.6, 2.15))),
    "low": (Vector((0.0, -3.2, 0.35)), Vector((0.2, 0.6, 1.6))),
}


def look_at(obj, target):
    d = target - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


# ---------------- animation ----------------
rnd = random.Random(3)
blinks = {n: [] for n in CH}
for n in CH:
    t = rnd.uniform(0.4, 1.8)
    while t < TOTAL:
        blinks[n].append(t); t += rnd.uniform(2.2, 4.2)

# shot plan: first line wide, then alternate speaker close-ups with a wide every 3rd line; offscreen shout = low + shake
plan = []
for i, s in enumerate(timeline):
    if s["who"] not in CH:
        plan.append("low")
    elif i == 0 or i % 3 == 2:
        plan.append("wide")
    else:
        plan.append(s["who"])


def shot_at(t):
    idx = 0
    for i, s in enumerate(timeline):
        if t >= s["start"] - 0.1:
            idx = i
    return plan[idx], timeline[idx]


def ease(x):
    return x * x * (3 - 2 * x)


prev_shot, shot_t0 = None, 0
for f in range(1, NF + 1):
    t = (f - 1) / FPS
    cur = speaker_at(t)
    who = cur["who"] if cur else None
    loud = min(1.0, rms_s[min(f - 1, NF - 1)] / peak)
    shout = who is not None and who not in CH
    exclaim = cur is not None and cur["text"].strip().endswith(("!", "?!"))
    for n, c in CH.items():
        root = c["root"]
        talking = who == n
        base = c["home"].copy()
        # idle breathing + talking bounce, hop on exclamations, flinch on the shout
        bounce = 0.0
        if talking:
            bounce = 0.05 * abs(math.sin(t * 11)) * (0.4 + loud)
            if exclaim:
                k = (t - cur["start"]) / max(0.2, cur["end"] - cur["start"])
                bounce += 0.35 * math.sin(min(1.0, k * 2.5) * math.pi) if k < 0.4 else 0
        if shout:
            k = (t - cur["start"])
            bounce += 0.25 * math.exp(-k * 3) * abs(math.sin(k * 18))
        root.location = base + Vector((0, 0, bounce))
        sq = 1 + (0.06 * math.sin(t * 11) * loud if talking else 0.015 * math.sin(t * 2.2 + len(n)))
        root.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
        # lean toward the other character while talking
        other = [o for o in CH if o != n][0]
        lean = (0.07 if talking else 0.0) * (1 if CH[other]["home"].x > c["home"].x else -1)
        root.rotation_euler = (0, -lean, 0.06 * math.sin(t * 1.3 + len(n)))
        root.keyframe_insert("location", frame=f); root.keyframe_insert("scale", frame=f)
        root.keyframe_insert("rotation_euler", frame=f)
        # mouth
        m = c["mouth"]
        open_amt = loud if talking else 0.0
        m.scale.z = c["mouth_closed_z"] + (c["mouth_open_z"] - c["mouth_closed_z"]) * open_amt * (0.6 + 0.4 * abs(math.sin(t * 17)))
        m.keyframe_insert("scale", frame=f)
        # eyes: blink, look at the talker (or up at the shout)
        blink = any(b <= t < b + 0.12 for b in blinks[n])
        look_x = 0.0
        if who and who != n and who in CH:
            look_x = 0.35 if CH[who]["home"].x > c["home"].x else -0.35
        look_z = 0.35 if shout else 0.0
        for e in c["eyes"]:
            e["eye"].scale = (1, 1, 0.08 if blink else (1.15 if shout else 1.0))
            e["eye"].keyframe_insert("scale", frame=f)
            e["pupil"].location = e["phome"] + Vector((look_x * e["r"] * 0.9, 0, look_z * e["r"] * 0.9))
            e["pupil"].keyframe_insert("location", frame=f)
        # arms wave while talking
        for k, a in enumerate(c["arms"]):
            side = -1 if k == 0 else 1
            amp = (0.6 + 0.4 * loud) if talking else 0.08
            a.rotation_euler = (0, side * (0.4 + amp * 0.5 * math.sin(t * 7 + k)), 0)
            if shout:
                a.rotation_euler = (0, side * -1.1, 0)
            a.keyframe_insert("rotation_euler", frame=f)
    # camera
    shot, seg = shot_at(t)
    if shot != prev_shot:
        prev_shot, shot_t0 = shot, t
        if f > 1:
            # hard cut: no interpolation from the previous shot
            pass
    pos, tgt = SHOTS[shot]
    k = min(1.0, (t - shot_t0) / 2.5)
    push = 0.35 * ease(k)  # slow push-in inside each shot
    d = (tgt - pos).normalized()
    p = pos + d * push
    p += Vector((0.03 * math.sin(t * 1.7), 0, 0.02 * math.sin(t * 2.3)))  # handheld drift
    if shout:
        p += Vector((rnd.uniform(-0.06, 0.06), 0, rnd.uniform(-0.05, 0.05)))
    cam.location = p
    look_at(cam, tgt)
    cam.data.dof.focus_distance = (tgt - p).length
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    cam.data.dof.keyframe_insert("focus_distance", frame=f)

# constant interpolation for the camera so cuts are cuts
for fc in (cam.animation_data.action.fcurves if hasattr(cam.animation_data.action, "fcurves") else []):
    for kp in fc.keyframe_points:
        kp.interpolation = "CONSTANT"

frames = OUT / "frames"; frames.mkdir(parents=True, exist_ok=True)
a, b = (int(x) for x in opt.get("frames", f"1:{NF}").split(":"))
sc.render.image_settings.file_format = "PNG"
for f in range(a, b + 1):
    sc.frame_set(f)
    sc.render.filepath = str(frames / f"f{f:05d}.png")
    bpy.ops.render.render(write_still=True)
    if f % 24 == 0:
        print(f"frame {f}/{b}", flush=True)
(OUT / "meta.json").write_text(json.dumps({"fps": FPS, "frames": NF, "total": TOTAL}))
print("done")
