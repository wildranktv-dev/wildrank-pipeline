#!/usr/bin/env python3
"""'A geladeira da vó' — 3D episode inside a fridge, built with Blender's Python module (pip install bpy).

Realistic materials (glass shelves, egg shell, lemon peel, PET bottle with soda) + cartoon faces (glossy eyes,
brows, mouths synced to the voice), rubber-hose arms, reactions (look at the speaker, freeze when the door opens,
everyone turns to the guilty one), camera cuts / push-ins / shake, door light that floods the fridge.

Usage: python cartoon/fridge3d.py <timeline.json> <mix.wav> <out_dir> [--res 540x960] [--fps 24] [--samples 24]
       [--frames a:b]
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
SAMPLES = int(opt.get("samples", 24))

timeline = json.loads(TL.read_text())
with wave.open(str(WAV)) as w:
    SR = w.getframerate()
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
TOTAL = len(audio) / SR
NF = int(TOTAL * FPS)
hop = SR // FPS
rms = np.array([np.sqrt(np.mean(audio[i * hop:(i + 1) * hop] ** 2) + 1e-9) for i in range(NF)])
rms = np.convolve(rms, np.ones(2) / 2, mode="same")
PEAK = float(np.percentile(rms, 96)) or 0.1
rnd = random.Random(11)

# ---------------- scene ----------------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
cy = sc.cycles
cy.samples = SAMPLES; cy.use_denoising = True; cy.device = "CPU"
cy.max_bounces = 6; cy.diffuse_bounces = 2; cy.glossy_bounces = 3; cy.transmission_bounces = 8
cy.caustics_reflective = False; cy.caustics_refractive = False
cy.blur_glossy = 1.0
sc.render.resolution_x, sc.render.resolution_y = RW, RH
sc.render.fps = FPS
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
world = bpy.data.worlds.new("w"); sc.world = world
world.use_nodes = True
bgn = world.node_tree.nodes["Background"]
bgn.inputs[0].default_value = (0.03, 0.045, 0.09, 1); bgn.inputs[1].default_value = 1.0


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def mat(name, color, rough=0.4, metal=0.0, coat=0.0, trans=0.0, ior=1.45, sss=0.0, emit=None, bump=None, speck=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["IOR"].default_value = ior
    if coat: b.inputs["Coat Weight"].default_value = coat
    if trans: b.inputs["Transmission Weight"].default_value = trans
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.3, 0.2, 0.1)
    if emit:
        b.inputs["Emission Color"].default_value = (*emit[0], 1); b.inputs["Emission Strength"].default_value = emit[1]
    if bump or speck:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = (bump or speck)[0]
        nz.inputs["Detail"].default_value = 8
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump[1]
            nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
        if speck:
            ramp = nt.nodes.new("ShaderNodeValToRGB")
            ramp.color_ramp.elements[0].position = 0.62; ramp.color_ramp.elements[0].color = (*color, 1)
            ramp.color_ramp.elements[1].position = 0.7; ramp.color_ramp.elements[1].color = (*speck[1], 1)
            nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    return m


M = dict(
    plastic=mat("plastic", srgb("#eef3f7"), 0.32, coat=0.3),
    ridge=mat("ridge", srgb("#dfe7ee"), 0.4),
    glass=mat("glass", srgb("#e6fff5"), 0.03, trans=1.0, ior=1.45),
    trim=mat("trim", srgb("#f7f9fb"), 0.25, coat=0.5),
    egg=mat("egg", srgb("#e9cfa6"), 0.55, sss=0.15, speck=(55, srgb("#c9a57a"))),
    lemon=mat("lemon", srgb("#4f9a1e"), 0.42, sss=0.08, bump=(55, 0.35)),
    tub=mat("tub", srgb("#f4f1ea"), 0.28, coat=0.5, sss=0.05),
    lid=mat("lid", srgb("#d63a33"), 0.3, coat=0.6),
    label=mat("label", srgb("#f3cf8e"), 0.5),
    labeltxt=mat("labeltxt", srgb("#9e1b32"), 0.4),
    pet=mat("pet", srgb("#eafff0"), 0.04, trans=1.0, ior=1.5),
    soda=mat("soda", srgb("#c8641a"), 0.05, trans=0.92, ior=1.33),
    cap=mat("cap", srgb("#1f8f3a"), 0.35, coat=0.4),
    sodalabel=mat("sodalabel", srgb("#ff8a1c"), 0.45),
    sodatxt=mat("sodatxt", srgb("#ffffff"), 0.4),
    sclera=mat("sclera", srgb("#ffffff"), 0.12, coat=1.0),
    pupil=mat("pupil", srgb("#121016"), 0.15, coat=1.0),
    shine=mat("shine", (1, 1, 1), 0.1, emit=((1, 1, 1), 6.0)),
    brow=mat("brow", srgb("#3b2a20"), 0.6),
    mouth=mat("mouth", srgb("#4a1018"), 0.5),
    tongue=mat("tongue", srgb("#e46a7f"), 0.45),
    glove=mat("glove", srgb("#ffffff"), 0.45, sss=0.1),
    hose=mat("hose", srgb("#202024"), 0.5),
    plate=mat("plate", srgb("#ffffff"), 0.2, coat=0.6),
    caramel=mat("caramel", srgb("#8a4a12"), 0.15, coat=0.8),
    butter=mat("butter", srgb("#f2e08a"), 0.4),
    jar=mat("jar", srgb("#ffffff"), 0.05, trans=1.0, ior=1.5),
    jam=mat("jam", srgb("#8c1028"), 0.3, trans=0.4),
    blush=mat("blush", srgb("#ff7a8a"), 0.6),
)


def add(op, name, material=None, **kw):
    op(**kw); o = bpy.context.active_object; o.name = name
    if material: o.data.materials.append(material)
    return o


def smooth(o, bevel=None, sub=2):
    if bevel:
        m = o.modifiers.new("bev", "BEVEL"); m.width = bevel; m.segments = 5
    if sub:
        m = o.modifiers.new("sub", "SUBSURF"); m.levels = 1; m.render_levels = sub
    for p in o.data.polygons: p.use_smooth = True
    return o


def parent(c, p):
    c.parent = p; c.matrix_parent_inverse = p.matrix_world.inverted()


def box(name, material, loc, size, bevel=0.03):
    o = add(bpy.ops.mesh.primitive_cube_add, name, material, size=1, location=loc)
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    return smooth(o, bevel=bevel, sub=0) if bevel else o


# ---- set: "scene" in the episode JSON picks the environment (built once here, reused by every episode) ----
EPISODE = json.loads(Path(opt["episode"]).read_text()) if opt.get("episode") else None
SCENE = (EPISODE or {}).get("scene", "fridge")


def build_fridge():
    """Fridge interior: walls, ridges, glass shelves, background food."""
    box("back", M["plastic"], (0, 2.4, 2.0), (8.4, 0.2, 16.0), 0)
    box("left", M["plastic"], (-4.1, -6.0, 2.0), (0.2, 18, 16.0), 0)
    box("right", M["plastic"], (4.1, -6.0, 2.0), (0.2, 18, 16.0), 0)
    box("ceiling", M["plastic"], (0, -6.0, 8.0), (8.4, 18, 0.2), 0)
    box("bottom", M["plastic"], (0, -6.0, -4.2), (8.4, 18, 0.2), 0)
    box("shelf3", M["glass"], (0, 0.2, 6.65), (8.0, 4.4, 0.1), 0.01)
    box("shelf3trim", M["trim"], (0, -2.02, 6.65), (8.0, 0.12, 0.2), 0.03)
    for z in (1.0, 2.0, 3.0, 5.2, 6.2):
        box(f"ridge{z}", M["ridge"], (0, 2.28, z), (8.0, 0.06, 0.08), 0.01)
    for z, nm in ((0.0, "shelf0"), (4.4, "shelf1"), (-2.6, "shelf2")):
        box(nm, M["glass"], (0, 0.2, z - 0.05), (8.0, 4.4, 0.1), 0.01)
        box(nm + "trim", M["trim"], (0, -2.02, z - 0.05), (8.0, 0.12, 0.2), 0.03)
    # drawer below
    box("drawer", M["glass"], (0, 0.2, -1.3), (7.4, 4.0, 2.2), 0.08)
    for i, x in enumerate((-2.4, -1.2, 0.3, 1.8)):  # blurry veggies in the drawer
        s = add(bpy.ops.mesh.primitive_uv_sphere_add, f"veg{i}", mat(f"veg{i}", srgb(["#3f8f2a", "#d9471f", "#e0a020", "#5aa83a"][i]), 0.45),
                radius=0.55, location=(x, 0.6, -1.5))
        smooth(s, sub=1)
    # top shelf: jam jar + butter + egg carton (out of focus)
    jar = add(bpy.ops.mesh.primitive_cylinder_add, "jar", M["jar"], radius=0.55, depth=1.2, location=(-2.2, 1.0, 5.0)); smooth(jar, bevel=0.05, sub=1)
    jam = add(bpy.ops.mesh.primitive_cylinder_add, "jam", M["jam"], radius=0.5, depth=0.9, location=(-2.2, 1.0, 4.9))
    jl = add(bpy.ops.mesh.primitive_cylinder_add, "jarlid", M["cap"], radius=0.57, depth=0.18, location=(-2.2, 1.0, 5.65)); smooth(jl, bevel=0.03, sub=1)
    bt = box("butter", M["butter"], (0.6, 1.0, 4.75), (1.6, 1.0, 0.6), 0.08)
    bl = box("butterlid", M["lid"], (0.6, 1.0, 5.1), (1.7, 1.1, 0.12), 0.05)
    for i in range(3):
        e = add(bpy.ops.mesh.primitive_uv_sphere_add, f"bgegg{i}", M["egg"], radius=0.3, location=(2.4 + i * 0.55, 1.2, 4.75))
        e.scale = (1, 1, 1.3); smooth(e, sub=1)

    # pudim plate (empty, caramel smear) — the evidence
    pl = add(bpy.ops.mesh.primitive_cylinder_add, "plate", M["plate"], vertices=48, radius=0.75, depth=0.06, location=(1.55, -1.1, 0.03))
    smooth(pl, bevel=0.03, sub=1)
    cm = add(bpy.ops.mesh.primitive_cylinder_add, "caramel", M["caramel"], vertices=32, radius=0.32, depth=0.02, location=(1.62, -1.12, 0.07))
    cm.scale = (1.3, 0.8, 1); smooth(cm, sub=1)
    for i in range(4):
        cr = add(bpy.ops.mesh.primitive_ico_sphere_add, f"crumb{i}", M["caramel"], radius=0.05, location=(1.3 + i * 0.18, -1.3 + (i % 2) * 0.2, 0.08))




def build_forno():
    """Inside grandma's (switched-off) oven: dark speckled enamel, wire rack the cast stands on, a fan cover on the back
    wall, the little oven bulb, and the baking pans grandma stores in there. The 'door' event = the oven door opening
    (kitchen light floods in), same mechanics as the fridge door."""
    enamel = mat("enamel", srgb("#26262c"), 0.35, coat=0.6, speck=(90, srgb("#5a5a66")))
    steel = mat("ovensteel", srgb("#9aa0a8"), 0.3, metal=1.0)
    box("back", enamel, (0, 2.4, 1.2), (8.4, 0.2, 8.0), 0)
    box("left", enamel, (-4.1, -6.0, 1.2), (0.2, 18, 8.0), 0)
    box("right", enamel, (4.1, -6.0, 1.2), (0.2, 18, 8.0), 0)
    box("ceiling", enamel, (0, -6.0, 4.9), (8.4, 18, 0.2), 0)
    box("bottom", enamel, (0, -6.0, -2.6), (8.4, 18, 0.2), 0)
    for x in (-4.0, 4.0):  # rack rails on the side walls
        for z in (-0.12, 2.6):
            box(f"rail{x}{z}", steel, (x * 0.99, 0.0, z), (0.12, 4.6, 0.08), 0.02)
    for z0, nm in ((-0.06, "rack"), (-1.9, "rack2")):  # wire racks
        for k in range(17):
            y = -2.0 + k * 0.26
            o = add(bpy.ops.mesh.primitive_cylinder_add, f"{nm}w{k}", steel, vertices=10, radius=0.025, depth=7.9,
                    location=(0, y, z0), rotation=(0, math.radians(90), 0))
        for x in (-3.9, 0.0, 3.9):
            add(bpy.ops.mesh.primitive_cylinder_add, f"{nm}f{x}", steel, vertices=10, radius=0.035, depth=4.4,
                location=(x, 0.1, z0 - 0.04), rotation=(math.radians(90), 0, 0))
    # fan cover on the back wall (concentric rings)
    for k, r in enumerate((1.3, 1.0, 0.7, 0.4)):
        rg = add(bpy.ops.mesh.primitive_torus_add, f"fanring{k}", steel, major_radius=r, minor_radius=0.03,
                 location=(0, 2.25, 2.0), rotation=(math.radians(90), 0, 0))
    # oven bulb (dim, warm) top right of the back wall
    add(bpy.ops.mesh.primitive_uv_sphere_add, "ovenbulb", mat("bulbglass", srgb("#ffe8b0"), 0.1, emit=(srgb("#ffd890"), 2.0)),
        radius=0.18, location=(3.2, 2.2, 4.2))
    # what grandma keeps in the oven: a stack of baking pans on the lower rack + a cake tin behind the cast
    alu = mat("alu", srgb("#c8ccd2"), 0.42, metal=1.0)
    for k in range(3):
        box(f"assadeira{k}", alu, (0.2 + k * 0.08, 0.8, -1.75 + k * 0.16), (5.0 - k * 0.3, 2.6, 0.14), 0.04)
    ring = add(bpy.ops.mesh.primitive_cylinder_add, "forma", alu, vertices=48, radius=0.75, depth=0.5, location=(-2.9, 1.6, 0.22))
    smooth(ring, bevel=0.03, sub=1)
    hole = add(bpy.ops.mesh.primitive_cylinder_add, "formahole", alu, vertices=24, radius=0.2, depth=0.7, location=(-2.9, 1.6, 0.3))


{"fridge": build_fridge, "forno": build_forno}.get(SCENE, build_fridge)()


# ---------------- characters ----------------
def face(root, cx, cy_, cz, eye_r, gap, brow_w=None, iris=None, lids=False, blush=True, mouth_dz=-0.35, mouth_w=0.22):
    """Glossy cartoon eyes with highlight, brows, mouth + tongue, optional blush."""
    eyes = []
    for sx in (-1, 1):
        x = cx + sx * gap
        e = add(bpy.ops.mesh.primitive_uv_sphere_add, "eye", M["sclera"], radius=eye_r, location=(x, cy_, cz))
        smooth(e, sub=1)
        pu = add(bpy.ops.mesh.primitive_uv_sphere_add, "pupil", M["pupil"], radius=eye_r * 0.52, location=(x, cy_ - eye_r * 0.86, cz))
        pu.scale = (1, 0.35, 1); smooth(pu, sub=1)
        sh = add(bpy.ops.mesh.primitive_uv_sphere_add, "shine", M["shine"], radius=eye_r * 0.14,
                 location=(x - eye_r * 0.2, cy_ - eye_r * 1.0, cz + eye_r * 0.25))
        parent(sh, pu); parent(pu, e)
        br = add(bpy.ops.mesh.primitive_cylinder_add, "brow", M["brow"], radius=eye_r * 0.16, depth=(brow_w or eye_r * 1.5),
                 location=(x, cy_ - eye_r * 0.55, cz + eye_r * 1.35), rotation=(0, math.radians(90), 0))
        smooth(br, sub=1)
        parent(e, root); parent(br, root)
        eyes.append(dict(eye=e, pupil=pu, brow=br, side=sx, phome=pu.location.copy(), bhome=br.location.copy(),
                         brot=br.rotation_euler.copy(), r=eye_r))
    mo = add(bpy.ops.mesh.primitive_uv_sphere_add, "mouth", M["mouth"], radius=mouth_w, location=(cx, cy_ - eye_r * 0.4, cz + mouth_dz))
    mo.scale = (1.0, 0.35, 0.15); smooth(mo, sub=1); parent(mo, root)
    tg = add(bpy.ops.mesh.primitive_uv_sphere_add, "tongue", M["tongue"], radius=mouth_w * 0.42,
             location=(cx, cy_ - eye_r * 0.42, cz + mouth_dz - mouth_w * 0.06))
    tg.scale = (1, 0.3, 0.35); parent(tg, mo)
    if blush:
        for sx in (-1, 1):
            b = add(bpy.ops.mesh.primitive_uv_sphere_add, "blush", M["blush"], radius=eye_r * 0.35,
                    location=(cx + sx * (gap + eye_r * 0.6), cy_ - eye_r * 0.2, cz + mouth_dz * 0.45))
            b.scale = (1, 0.15, 0.6); parent(b, root)
    return eyes, mo


def arms(root, pts, y):
    out = []
    for (x, z, side) in pts:
        piv = bpy.data.objects.new("armpivot", None); sc.collection.objects.link(piv)
        piv.location = (x, y, z)
        hose = add(bpy.ops.mesh.primitive_cylinder_add, "hose", M["hose"], radius=0.04, depth=0.55,
                   location=(x + side * 0.27, y, z), rotation=(0, math.radians(90), 0))
        glove = add(bpy.ops.mesh.primitive_uv_sphere_add, "glove", M["glove"], radius=0.12, location=(x + side * 0.58, y, z))
        glove.scale = (1, 0.8, 1.1); smooth(glove, sub=1)
        parent(hose, piv); parent(glove, piv); parent(piv, root)
        out.append(dict(p=piv, side=side))
    return out


def new_root(name, loc):
    r = bpy.data.objects.new(name, None); sc.collection.objects.link(r); r.location = loc; return r


def build_egg(loc):
    r = new_root("ovo", loc)
    b = add(bpy.ops.mesh.primitive_uv_sphere_add, "egg", M["egg"], segments=48, ring_count=32, radius=0.55, location=(loc[0], loc[1], 0.72))
    b.scale = (1, 1, 1.32)
    t = b.modifiers.new("taper", "SIMPLE_DEFORM"); t.deform_method = "TAPER"; t.factor = -0.32; t.deform_axis = "Z"
    smooth(b, sub=1); parent(b, r)
    eyes, mo = face(r, loc[0], loc[1] - 0.56, 0.95, 0.16, 0.19, mouth_dz=-0.33, mouth_w=0.14)
    a = arms(r, [(loc[0] - 0.5, 0.65, -1), (loc[0] + 0.5, 0.65, 1)], loc[1])
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=1.45)


def build_lemon(loc):
    r = new_root("limao", loc)
    b = add(bpy.ops.mesh.primitive_uv_sphere_add, "lemon", M["lemon"], segments=48, ring_count=32, radius=0.62, location=(loc[0], loc[1], 0.6))
    b.scale = (1.0, 0.95, 0.92); smooth(b, sub=1); parent(b, r)
    tip = add(bpy.ops.mesh.primitive_cone_add, "tip", M["lemon"], radius1=0.12, radius2=0.03, depth=0.16, location=(loc[0], loc[1], 1.18))
    parent(tip, r)
    eyes, mo = face(r, loc[0], loc[1] - 0.5, 0.75, 0.15, 0.19, brow_w=0.34, mouth_dz=-0.33, mouth_w=0.15, blush=False)
    # grumpy old man: bushy brows tilted, a small white moustache
    for e in eyes:
        e["brot"] = (e["brot"][0], e["brot"][1], e["brot"][2])
    ms = add(bpy.ops.mesh.primitive_uv_sphere_add, "moustache", M["glove"], radius=0.14, location=(loc[0], loc[1] - 0.63, 0.5))
    ms.scale = (1.6, 0.45, 0.45); smooth(ms, sub=1); parent(ms, r)
    a = arms(r, [(loc[0] - 0.58, 0.55, -1), (loc[0] + 0.58, 0.55, 1)], loc[1])
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=1.25, grumpy=True)


def build_tub(loc):
    r = new_root("pote", loc)
    b = add(bpy.ops.mesh.primitive_cone_add, "tub", M["tub"], vertices=64, radius1=0.78, radius2=0.92, depth=1.5, location=(loc[0], loc[1], 0.75))
    smooth(b, bevel=0.04, sub=1); parent(b, r)
    lid = add(bpy.ops.mesh.primitive_cylinder_add, "lid", M["lid"], vertices=64, radius=0.97, depth=0.2, location=(loc[0], loc[1], 1.58))
    smooth(lid, bevel=0.05, sub=1); parent(lid, r)
    band = add(bpy.ops.mesh.primitive_cone_add, "band", M["label"], vertices=64, radius1=0.81, radius2=0.86, depth=0.42, location=(loc[0], loc[1], 0.62))
    parent(band, r)
    bpy.ops.object.text_add(location=(loc[0], loc[1] - 0.86, 0.55), rotation=(math.radians(90), 0, 0))
    tx = bpy.context.active_object; tx.data.body = "SORVETE"; tx.data.align_x = "CENTER"; tx.data.size = 0.26
    tx.data.extrude = 0.012; tx.data.materials.append(M["labeltxt"]); parent(tx, r)
    bpy.ops.object.text_add(location=(loc[0], loc[1] - 0.85, 0.4), rotation=(math.radians(90), 0, 0))
    t2 = bpy.context.active_object; t2.data.body = "creme"; t2.data.align_x = "CENTER"; t2.data.size = 0.13
    t2.data.materials.append(M["labeltxt"]); parent(t2, r)
    eyes, mo = face(r, loc[0], loc[1] - 0.86, 1.15, 0.17, 0.25, mouth_dz=-0.25, mouth_w=0.14)
    a = arms(r, [(loc[0] - 0.85, 0.85, -1), (loc[0] + 0.85, 0.85, 1)], loc[1])
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=1.7)


def build_bottle(loc):
    r = new_root("garrafa", loc)
    x, y = loc[0], loc[1]
    parts = []
    body = add(bpy.ops.mesh.primitive_cylinder_add, "pet", M["pet"], vertices=64, radius=0.5, depth=2.0, location=(x, y, 1.05)); parts.append(body)
    sh = add(bpy.ops.mesh.primitive_cone_add, "shoulder", M["pet"], vertices=64, radius1=0.5, radius2=0.2, depth=0.7, location=(x, y, 2.4)); parts.append(sh)
    nk = add(bpy.ops.mesh.primitive_cylinder_add, "neck", M["pet"], vertices=48, radius=0.2, depth=0.3, location=(x, y, 2.9)); parts.append(nk)
    for p in parts:
        smooth(p, bevel=0.05, sub=1); parent(p, r)
    liq = add(bpy.ops.mesh.primitive_cylinder_add, "soda", M["soda"], vertices=48, radius=0.46, depth=1.85, location=(x, y, 1.0))
    smooth(liq, bevel=0.04, sub=1); parent(liq, r)
    cap = add(bpy.ops.mesh.primitive_cylinder_add, "cap", M["cap"], vertices=32, radius=0.23, depth=0.22, location=(x, y, 3.12))
    smooth(cap, bevel=0.03, sub=1); parent(cap, r)
    lb = add(bpy.ops.mesh.primitive_cylinder_add, "sodalabel", M["sodalabel"], vertices=64, radius=0.515, depth=0.6, location=(x, y, 1.0))
    parent(lb, r)
    bpy.ops.object.text_add(location=(x, y - 0.53, 0.92), rotation=(math.radians(90), 0, 0))
    tx = bpy.context.active_object; tx.data.body = "REFRI"; tx.data.align_x = "CENTER"; tx.data.size = 0.24
    tx.data.extrude = 0.01; tx.data.materials.append(M["sodatxt"]); parent(tx, r)
    # bubbles rising inside (animated later)
    bubbles = []
    for i in range(14):
        bb = add(bpy.ops.mesh.primitive_ico_sphere_add, f"bubble{i}", M["pet"], radius=rnd.uniform(0.025, 0.05),
                 location=(x + rnd.uniform(-0.3, 0.3), y + rnd.uniform(-0.3, 0.3), rnd.uniform(0.1, 1.8)))
        parent(bb, r); bubbles.append((bb, bb.location.copy(), rnd.uniform(0.5, 1.4)))
    eyes, mo = face(r, x, y - 0.5, 1.9, 0.15, 0.2, mouth_dz=-0.32, mouth_w=0.14)
    a = arms(r, [(x - 0.52, 1.55, -1), (x + 0.52, 1.55, 1)], y)
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=3.2, bubbles=bubbles, head=2.05)




def build_tomato(loc):
    r = new_root("tomate", loc)
    b = add(bpy.ops.mesh.primitive_uv_sphere_add, "tomato", mat("tomato", srgb("#d8281c"), 0.25, coat=0.6, sss=0.1),
            segments=48, ring_count=32, radius=0.62, location=(loc[0], loc[1], 0.56))
    b.scale = (1.08, 1.0, 0.88); smooth(b, sub=1); parent(b, r)
    for k in range(5):  # green calyx
        a = math.radians(72 * k)
        lf = add(bpy.ops.mesh.primitive_cone_add, "leaf", mat("calyx", srgb("#2f7d22"), 0.5), radius1=0.06, radius2=0.0,
                 depth=0.32, location=(loc[0] + 0.12 * math.cos(a), loc[1] + 0.12 * math.sin(a), 1.1),
                 rotation=(math.radians(80) * math.sin(a), math.radians(80) * -math.cos(a) * -1, 0))
        parent(lf, r)
    eyes, mo = face(r, loc[0], loc[1] - 0.6, 0.72, 0.15, 0.2, mouth_dz=-0.3, mouth_w=0.15)
    a = arms(r, [(loc[0] - 0.62, 0.5, -1), (loc[0] + 0.62, 0.5, 1)], loc[1])
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=1.2)


def build_pudim(loc):
    r = new_root("pudim", loc)
    pl = add(bpy.ops.mesh.primitive_cylinder_add, "pudplate", M["plate"], vertices=48, radius=0.95, depth=0.06, location=(loc[0], loc[1], 0.03))
    smooth(pl, bevel=0.03, sub=1); parent(pl, r)
    b = add(bpy.ops.mesh.primitive_cone_add, "pud", mat("pud", srgb("#f0c060"), 0.2, coat=0.9, sss=0.3), vertices=64,
            radius1=0.78, radius2=0.6, depth=0.85, location=(loc[0], loc[1], 0.5))
    smooth(b, bevel=0.08, sub=1); parent(b, r)
    top = add(bpy.ops.mesh.primitive_cylinder_add, "pudtop", M["caramel"], vertices=64, radius=0.6, depth=0.12, location=(loc[0], loc[1], 0.95))
    smooth(top, bevel=0.05, sub=1); parent(top, r)
    hole = add(bpy.ops.mesh.primitive_cylinder_add, "pudhole", M["mouth"], vertices=32, radius=0.16, depth=0.14, location=(loc[0], loc[1], 0.97))
    parent(hole, r)
    eyes, mo = face(r, loc[0], loc[1] - 0.66, 0.62, 0.14, 0.2, mouth_dz=-0.25, mouth_w=0.14)
    a = arms(r, [(loc[0] - 0.72, 0.45, -1), (loc[0] + 0.72, 0.45, 1)], loc[1])
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=1.0, diva=True)


def build_butter(loc):
    r = new_root("manteiga", loc)
    b = add(bpy.ops.mesh.primitive_cube_add, "butterbox", mat("buttertub", srgb("#f7f3e6"), 0.3, coat=0.4), size=1, location=(loc[0], loc[1], 0.42))
    b.scale = (1.5, 1.1, 0.8); bpy.ops.object.transform_apply(scale=True); smooth(b, bevel=0.1, sub=1); parent(b, r)
    lid = add(bpy.ops.mesh.primitive_cube_add, "butterlid2", mat("butterlid2", srgb("#f2c230"), 0.3, coat=0.5), size=1, location=(loc[0], loc[1], 0.86))
    lid.scale = (1.58, 1.18, 0.1); bpy.ops.object.transform_apply(scale=True); smooth(lid, bevel=0.04, sub=1); parent(lid, r)
    eyes, mo = face(r, loc[0], loc[1] - 0.57, 0.58, 0.13, 0.22, mouth_dz=-0.24, mouth_w=0.13)
    a = arms(r, [(loc[0] - 0.75, 0.45, -1), (loc[0] + 0.75, 0.45, 1)], loc[1])
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=0.95, close_d=4.3)  # pull back so the box reads as a butter tub


def melon_mat():
    """Watermelon rind: dark green with light, slightly wavy stripes running pole to pole."""
    m = mat("melonrind", srgb("#1f5e1f"), 0.35, coat=0.5, sss=0.05)
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    gr = nt.nodes.new("ShaderNodeTexGradient"); gr.gradient_type = "RADIAL"
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 4
    nt.links.new(tc.outputs["Object"], gr.inputs["Vector"]); nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    wob = nt.nodes.new("ShaderNodeMath"); wob.operation = "MULTIPLY_ADD"
    wob.inputs[1].default_value = 0.035
    nt.links.new(nz.outputs["Fac"], wob.inputs[0]); nt.links.new(gr.outputs["Fac"], wob.inputs[2])
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = 2 * math.pi * 11
    nt.links.new(wob.outputs[0], mul.inputs[0])
    sn = nt.nodes.new("ShaderNodeMath"); sn.operation = "SINE"; nt.links.new(mul.outputs[0], sn.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.35; ramp.color_ramp.elements[0].color = (*srgb("#1d4f17"), 1)
    ramp.color_ramp.elements[1].position = 0.6; ramp.color_ramp.elements[1].color = (*srgb("#7fbf4a"), 1)
    half = nt.nodes.new("ShaderNodeMapRange")
    nt.links.new(sn.outputs[0], half.inputs["Value"]); half.inputs["From Min"].default_value = -1
    nt.links.new(half.outputs["Result"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    return m


def build_melancia(loc):
    """A whole watermelon: big, round, striped, a little curly stem; friendly round face."""
    r = new_root("melancia", loc)
    b = add(bpy.ops.mesh.primitive_uv_sphere_add, "melon", melon_mat(), segments=64, ring_count=40, radius=0.85,
            location=(loc[0], loc[1], 0.8))
    b.scale = (1.12, 1.0, 0.94); smooth(b, sub=1); parent(b, r)
    st = add(bpy.ops.mesh.primitive_cylinder_add, "melonstem", mat("melonstem", srgb("#6b4a1f"), 0.6), vertices=16,
             radius=0.05, depth=0.2, location=(loc[0] + 0.04, loc[1], 1.62), rotation=(0, math.radians(18), 0))
    smooth(st, bevel=0.02, sub=1); parent(st, r)
    eyes, mo = face(r, loc[0], loc[1] - 0.83, 1.0, 0.18, 0.27, mouth_dz=-0.36, mouth_w=0.2)
    a = arms(r, [(loc[0] - 0.95, 0.75, -1), (loc[0] + 0.95, 0.75, 1)], loc[1])
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=1.6, head=1.0)  # aim at the face so captions miss the mouth


def build_panela(loc):
    """Pressure cooker: brushed-steel pot, lid with a little dome, the valve with its weight on top, long black
    handles on pot and lid (pointing back so they never poke the neighbours); grumpy-but-sweet face on the front."""
    r = new_root("panela", loc)
    x, y = loc[0], loc[1]
    steel = mat("steel", srgb("#aab0b9"), 0.34, metal=1.0)
    blk = mat("bakelite", srgb("#1c1c1f"), 0.45, coat=0.3)
    pot = add(bpy.ops.mesh.primitive_cylinder_add, "pot", steel, vertices=64, radius=0.78, depth=1.05, location=(x, y, 0.53))
    smooth(pot, bevel=0.06, sub=1); parent(pot, r)
    lid = add(bpy.ops.mesh.primitive_cylinder_add, "potlid", steel, vertices=64, radius=0.82, depth=0.12, location=(x, y, 1.1))
    smooth(lid, bevel=0.04, sub=1); parent(lid, r)
    dome = add(bpy.ops.mesh.primitive_uv_sphere_add, "potdome", steel, segments=48, ring_count=24, radius=0.7, location=(x, y, 1.12))
    dome.scale = (1, 1, 0.22); smooth(dome, sub=1); parent(dome, r)
    stem = add(bpy.ops.mesh.primitive_cylinder_add, "valve", steel, vertices=24, radius=0.05, depth=0.2, location=(x, y, 1.35))
    parent(stem, r)
    wt = add(bpy.ops.mesh.primitive_cylinder_add, "valveweight", blk, vertices=32, radius=0.11, depth=0.12, location=(x, y, 1.48))
    smooth(wt, bevel=0.03, sub=1); parent(wt, r)
    for nm, z in (("lidhandle", 1.17), ("pothandle", 1.0)):
        hd = add(bpy.ops.mesh.primitive_cube_add, nm, blk, size=1, location=(x + 0.55, y + 0.95, z),
                 rotation=(0, 0, math.radians(55)))
        hd.scale = (0.95, 0.16, 0.09); bpy.ops.object.transform_apply(scale=True); smooth(hd, bevel=0.04, sub=1); parent(hd, r)
    for sx in (-1, 1):  # small side grips
        g = add(bpy.ops.mesh.primitive_cube_add, "grip", blk, size=1, location=(x + sx * 0.86, y, 0.98))
        g.scale = (0.16, 0.3, 0.08); bpy.ops.object.transform_apply(scale=True); smooth(g, bevel=0.03, sub=1); parent(g, r)
    eyes, mo = face(r, x, y - 0.78, 0.66, 0.15, 0.22, brow_w=0.3, mouth_dz=-0.3, mouth_w=0.15)
    a = arms(r, [(x - 0.8, 0.5, -1), (x + 0.8, 0.5, 1)], y)
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=1.55, head=0.72, close_d=4.2)  # pull back: the lid and valve must stay in frame


def build_margarina(loc):
    """Margarine tub that has held everything except margarine for years: squat round white tub, yellow lid,
    yellow label band with a generic 'MARGARINA' (no brand) and a scribbled masking-tape note on the lid."""
    r = new_root("margarina", loc)
    x, y = loc[0], loc[1]
    body = add(bpy.ops.mesh.primitive_cone_add, "margtub", mat("margtub", srgb("#f6f4ee"), 0.3, coat=0.4), vertices=64,
               radius1=0.8, radius2=0.88, depth=1.0, location=(x, y, 0.5))
    smooth(body, bevel=0.04, sub=1); parent(body, r)
    lid = add(bpy.ops.mesh.primitive_cylinder_add, "marglid", mat("marglid", srgb("#f5c400"), 0.3, coat=0.6), vertices=64,
              radius=0.93, depth=0.16, location=(x, y, 1.06))
    smooth(lid, bevel=0.05, sub=1); parent(lid, r)
    band = add(bpy.ops.mesh.primitive_cone_add, "margband", mat("margband", srgb("#ffd84a"), 0.45), vertices=64,
               radius1=0.815, radius2=0.84, depth=0.3, location=(x, y, 0.3))
    parent(band, r)
    bpy.ops.object.text_add(location=(x, y - 0.84, 0.25), rotation=(math.radians(90), 0, 0))
    tx = bpy.context.active_object; tx.data.body = "MARGARINA"; tx.data.align_x = "CENTER"; tx.data.size = 0.17
    tx.data.extrude = 0.01; tx.data.materials.append(mat("margtxt", srgb("#1f5fa8"), 0.4)); parent(tx, r)
    tape = add(bpy.ops.mesh.primitive_cube_add, "margtape", mat("tape", srgb("#efe3c2"), 0.7), size=1,
               location=(x + 0.25, y - 0.2, 1.15), rotation=(0, 0, math.radians(-12)))
    tape.scale = (0.6, 0.22, 0.02); parent(tape, r)
    eyes, mo = face(r, x, y - 0.84, 0.72, 0.15, 0.24, mouth_dz=-0.23, mouth_w=0.14)
    a = arms(r, [(x - 0.86, 0.6, -1), (x + 0.86, 0.6, 1)], y)
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=1.15, head=0.72, close_d=3.4)


def build_pao(loc):
    """Pão francês (yesterday's bread roll): golden crust, the light 'pestana' slash along the top, crumbs; lies on its
    side with the face on the front of the crust."""
    r = new_root("pao", loc)
    x, y = loc[0], loc[1]
    crust = mat("crust", srgb("#c98a3c"), 0.62, sss=0.05, bump=(40, 0.45))
    b = add(bpy.ops.mesh.primitive_uv_sphere_add, "pao", crust, segments=48, ring_count=32, radius=0.62, location=(x, y, 0.5))
    b.scale = (1.55, 0.82, 0.72); smooth(b, sub=1); parent(b, r)
    for k, (dx, rot) in enumerate(((-0.35, 14), (0.05, 14), (0.45, 14))):  # the slash (pestana), lighter crumb inside
        sl = add(bpy.ops.mesh.primitive_uv_sphere_add, f"pestana{k}", mat(f"crumb{k}", srgb("#ecc98a"), 0.75), radius=0.2,
                 location=(x + dx, y + 0.1, 0.88), rotation=(0, 0, math.radians(rot)))
        sl.scale = (1.3, 0.34, 0.12); smooth(sl, sub=1); parent(sl, r)
    for k in range(5):
        cr = add(bpy.ops.mesh.primitive_ico_sphere_add, f"breadcrumb{k}", crust, radius=0.035,
                 location=(x - 0.8 + k * 0.4, y - 0.55 + (k % 2) * 0.12, 0.03))
        parent(cr, r)
    eyes, mo = face(r, x, y - 0.5, 0.58, 0.14, 0.22, mouth_dz=-0.22, mouth_w=0.13)
    a = arms(r, [(x - 0.95, 0.45, -1), (x + 0.95, 0.45, 1)], y)
    return dict(root=r, eyes=eyes, mouth=mo, arms=a, home=Vector(loc), height=0.95, head=0.6, close_d=3.4)


BUILDERS = {"limao": build_lemon, "pote": build_tub, "ovo": build_egg, "garrafa": build_bottle,
            "tomate": build_tomato, "pudim": build_pudim, "manteiga": build_butter, "melancia": build_melancia,
            "panela": build_panela, "margarina": build_margarina, "pao": build_pao}
cast = [n for n, c in (EPISODE or {}).get("characters", {}).items() if not c.get("offscreen") and n in BUILDERS] \
    or ["limao", "pote", "ovo", "garrafa"]
# layout: spread across the shelf, alternate depth so nobody hides anybody
xs = np.linspace(-2.55, 2.45, len(cast)) if len(cast) > 2 else ([-1.5, 1.5] if len(cast) == 2 else [0.0])
CH = {}
for k, n in enumerate(cast):
    y = [0.55, 0.05, -0.35, 0.55, 0.0][k % 5] if n != "garrafa" else 0.55
    CH[n] = BUILDERS[n]((float(xs[k]), y, 0))

# ---------------- lights ----------------
def area(name, loc, rot, energy, color, size):
    bpy.ops.object.light_add(type="AREA", location=loc); L = bpy.context.active_object; L.name = name
    L.data.energy = energy; L.data.color = color; L.data.size = size; L.rotation_euler = rot
    return L


L_fill = area("fill", (-3, -7, 3.5), (math.radians(70), 0, math.radians(-20)), 260, (0.55, 0.7, 1.0), 4)
L_rim = area("rim", (3, 2.0, 3.8), (math.radians(-55), 0, math.radians(160)), 160, (0.7, 0.8, 1.0), 2)
L_door = area("door", (0, -9, 2.2), (math.radians(90), 0, 0), 0, (1.0, 0.95, 0.85), 9)
if SCENE == "forno":  # inside a switched-off oven: warm kitchen light through the glass door, warm rim from the bulb
    L_fill.data.color = (1.0, 0.82, 0.62); L_rim.data.color = (1.0, 0.8, 0.55); L_rim.data.energy = 120
    L_rim.location = (3, 1.2, 2.6)
    bgn.inputs[0].default_value = (0.05, 0.035, 0.025, 1)
bpy.ops.object.light_add(type="POINT", location=(0, 1.2, 3.9)); L_bulb = bpy.context.active_object
L_bulb.data.energy = 0; L_bulb.data.color = (1.0, 0.96, 0.88); L_bulb.data.shadow_soft_size = 0.5

# ---------------- camera ----------------
bpy.ops.object.camera_add(); cam = bpy.context.active_object; sc.camera = cam
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.2


def shot(kind, who=None):
    if kind == "wide":
        return Vector((0.0, -6.6, 1.7)), Vector((0.0, 0.3, 1.3)), 22
    c = CH[who]; h = c["home"]
    head = h.z + c.get("head", c["height"] * 0.78)  # the bottle's face sits low: aim at the face, not the cap
    if kind == "close":
        return Vector((h.x * 0.97, h.y - c.get("close_d", 3.0), head + 0.25)), Vector((h.x, h.y, head - 0.15)), 42
    if kind == "medium":
        return Vector((h.x * 0.7, h.y - 5.0, head + 0.4)), Vector((h.x * 0.85, h.y, head - 0.35)), 30
    if kind == "low":
        return Vector((h.x * 0.8, h.y - 2.6, 0.35)), Vector((h.x, h.y, head)), 30


STAR = (EPISODE or {}).get("star") or ("pote" if "pote" in CH else list(CH)[0])
plan = []
spoken = 0
for i, s in enumerate(timeline):
    if s.get("event") in ("door",):
        plan.append(("wide", None))
    elif s.get("event") == "turn":
        plan.append(("medium", s.get("target", STAR)))
    elif "who" in s and s["who"] not in CH:
        plan.append(("wide", None))
    else:
        kind = ["close", "medium", "close", "low", "close"][spoken % 5]
        if s["text"].strip().endswith("!") and spoken > 0:
            kind = "close"
        plan.append((kind, s["who"])); spoken += 1


def seg_at(t):
    idx = 0
    for i, s in enumerate(timeline):
        if t >= s["start"] - 0.12:
            idx = i
    return idx


def look_at(obj, target):
    obj.rotation_euler = (target - obj.location).to_track_quat("-Z", "Y").to_euler()


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


blinks = {n: [] for n in CH}
for n in CH:
    t = rnd.uniform(0.3, 1.5)
    while t < TOTAL:
        blinks[n].append(t); t += rnd.uniform(2.0, 4.0)

# door state over time
door_open = np.zeros(NF)
stay = False
for s in timeline:
    if s.get("event") == "door":
        a, b = int(s["start"] * FPS), int(s["end"] * FPS)
        door_open[a:b] = 1
        if s.get("stay_open"):
            door_open[a:] = 1
turn_start = next((s["start"] for s in timeline if s.get("event") == "turn"), None)
TURN_TO = next((s.get("target") for s in timeline if s.get("event") == "turn" and s.get("target")), STAR)
final_pote = [s for s in timeline if s.get("who") in CH][-1]

KEYED = []
for f in range(1, NF + 1):
    t = (f - 1) / FPS
    fi = min(f - 1, NF - 1)
    i = seg_at(t)
    seg = timeline[i]
    talking_who = seg.get("who") if seg.get("start", 0) - 0.04 <= t <= seg.get("end", 0) + 0.1 else None
    loud = min(1.0, float(rms[fi]) / PEAK)
    opened = door_open[fi] > 0
    # door just opened in this event (freeze time)
    freeze = opened and seg.get("event") == "door"
    for n, c in CH.items():
        root = c["root"]; h = c["home"]
        talking = talking_who == n
        z = 0.0; jx = 0.0
        sq = 1 + 0.012 * math.sin(t * 2.3 + len(n))
        if talking and not freeze:
            z += 0.05 * abs(math.sin(t * 10)) * (0.4 + loud)
            sq = 1 + 0.05 * math.sin(t * 10) * loud
            if seg.get("text", "").strip().endswith("!"):
                lt = t - seg["start"]
                if lt < 0.42:
                    z += 0.45 * math.sin(math.pi * lt / 0.42)
        if freeze:
            sq = 1.0
            if n == "ovo":
                jx = 0.02 * math.sin(t * 70)
        if talking and seg is final_pote:
            jx = 0.06 * math.sin(t * 55)
        # facing: listeners turn toward the speaker; everyone turns to the tub during 'turn'
        face_target = None
        if talking_who in CH and talking_who != n:
            face_target = CH[talking_who]["home"]
        # after the turn everyone stares at the guilty one, except whoever is speaking (faces the camera, so the
        # closing line is never delivered in profile)
        if turn_start is not None and t >= turn_start and n != TURN_TO and not talking:
            face_target = CH[TURN_TO]["home"]
        rz = 0.0
        if face_target is not None and not freeze:
            dx = face_target.x - h.x
            rz = max(-0.45, min(0.45, dx * 0.18))
            if turn_start is not None and t >= turn_start and n != TURN_TO:
                rz *= ease((t - turn_start) / 1.0)
        root.location = h + Vector((jx, 0, z))
        root.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
        root.rotation_euler = (0, 0, rz)
        # mouth
        m = c["mouth"]
        op = loud * (0.6 + 0.4 * abs(math.sin(t * 17))) if talking else 0.0
        if freeze:
            op = 0.35  # gasp
        m.scale = (1.0 - 0.25 * op, 0.35, 0.15 + 0.85 * op)
        # eyes / brows
        blink = any(b <= t < b + 0.11 for b in blinks[n]) and not freeze
        for e in c["eyes"]:
            es = 1.25 if freeze else 1.0
            e["eye"].scale = (es, es, 0.08 if blink else es)
            look = Vector((0, 0, 0))
            if face_target is not None:
                look.x = (0.35 if face_target.x > h.x else -0.35) * e["r"]
            if freeze:
                look.z = 0.0
            e["pupil"].location = e["phome"] + look
            ps = 0.6 if freeze else 1.0
            e["pupil"].scale = (ps, 0.35, ps)
            up = 0.0; tilt = 0.0
            if freeze: up = 0.18
            elif talking and seg.get("text", "").strip().endswith(("!", "?")): up = 0.1
            if (turn_start is not None and t >= turn_start and n != TURN_TO) or c.get("grumpy"):
                tilt = 0.35 * e["side"]  # angry / grumpy V
                up -= 0.02
            if talking and seg is final_pote and seg["text"].strip().endswith("!"):
                tilt = 0.45 * e["side"]
            e["brow"].location = e["bhome"] + Vector((0, 0, up))
            e["brow"].rotation_euler = (e["brot"][0], e["brot"][1], tilt)
        # arms
        for a in c["arms"]:
            s_ = a["side"]
            if freeze:
                ang = s_ * 1.2
            elif talking:
                ang = s_ * (0.3 + (0.5 + 0.5 * loud) * math.sin(t * 7 + s_))
            else:
                ang = s_ * (0.9 + 0.05 * math.sin(t * 2 + s_))
            a["p"].rotation_euler = (0, ang, 0)
        # soda bubbles rise (faster when the bottle talks / panics)
        for bb, home, sp in c.get("bubbles", []):
            k = sp * (2.5 if (talking or freeze) else 1.0)
            zz = (home.z + t * k * 0.6) % 1.8 + 0.1
            bb.location = Vector((home.x, home.y, zz))
    # lights
    # close-ups with the door open were washing out white/steel characters (Pote, Panela): dim the door light there
    close_up = plan[i][0] == "close"
    k_set = 0.4 if SCENE == "forno" else 1.0  # the small dark oven blew out to grey with the fridge's door light
    L_door.data.energy = k_set * (1500 if close_up else 3800) if opened else 0
    L_bulb.data.energy = k_set * (150 if close_up else 280) if opened else 0
    L_fill.data.energy = 120 if opened else 260
    # camera
    kind, who = plan[i]
    pos, tgt, lens = shot(kind, who)
    st = seg.get("start", 0)
    push = 0.45 * ease((t - st) / 3.0)
    d = (tgt - pos).normalized()
    p = pos + d * push + Vector((0.04 * math.sin(t * 1.3), 0, 0.03 * math.sin(t * 1.9)))
    if seg is final_pote and seg["text"].strip().endswith("!"):
        p += Vector((rnd.uniform(-0.08, 0.08), 0, rnd.uniform(-0.06, 0.06)))
    if opened and seg.get("event") == "door" and t - st < 0.3:
        p += Vector((rnd.uniform(-0.05, 0.05), 0, rnd.uniform(-0.04, 0.04)))
    cam.location = p; look_at(cam, tgt)
    cam.data.lens = lens
    cam.data.dof.focus_distance = (tgt - p).length
    # write keys
    for n, c in CH.items():
        c["root"].keyframe_insert("location", frame=f); c["root"].keyframe_insert("scale", frame=f)
        c["root"].keyframe_insert("rotation_euler", frame=f)
        c["mouth"].keyframe_insert("scale", frame=f)
        for e in c["eyes"]:
            e["eye"].keyframe_insert("scale", frame=f); e["pupil"].keyframe_insert("location", frame=f)
            e["pupil"].keyframe_insert("scale", frame=f); e["brow"].keyframe_insert("location", frame=f)
            e["brow"].keyframe_insert("rotation_euler", frame=f)
        for a in c["arms"]:
            a["p"].keyframe_insert("rotation_euler", frame=f)
        for bb, _, _ in c.get("bubbles", []):
            bb.keyframe_insert("location", frame=f)
    for L in (L_door, L_bulb, L_fill):
        L.data.keyframe_insert("energy", frame=f)
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    cam.data.keyframe_insert("lens", frame=f); cam.data.dof.keyframe_insert("focus_distance", frame=f)

sc.frame_start, sc.frame_end = 1, NF
if opt.get("still"):
    # channel art: everyone lit by the open door, front camera
    kind = opt["still"]
    f0 = int(next(s["start"] for s in timeline if s.get("who") == "vo") * FPS) + 10
    sc.frame_set(f0)
    cam.animation_data_clear(); cam.data.animation_data_clear()
    for n, c in CH.items():  # neutral happy pose facing camera
        c["root"].animation_data_clear(); c["root"].location = c["home"]; c["root"].rotation_euler = (0, 0, 0)
        c["root"].scale = (1, 1, 1)
        c["mouth"].animation_data_clear(); c["mouth"].scale = (1.35, 0.35, 0.42)
        for e in c["eyes"]:
            for o in (e["eye"], e["pupil"], e["brow"]): o.animation_data_clear()
            e["eye"].scale = (1.1, 1.1, 1.1); e["pupil"].location = e["phome"]; e["pupil"].scale = (1, 0.35, 1)
            e["brow"].location = e["bhome"] + Vector((0, 0, 0.08)); e["brow"].rotation_euler = e["brot"]
        for a in c["arms"]:
            a["p"].animation_data_clear(); a["p"].rotation_euler = (0, a["side"] * -0.6, 0)
    for L in (L_door, L_bulb, L_fill): L.data.animation_data_clear()
    L_door.data.energy = 1700; L_bulb.data.energy = 200; L_fill.data.energy = 160
    if kind == "banner":
        cam.location = Vector((0, -9.0, 1.6)); cam.data.lens = float(opt.get("lens", 19)); look_at(cam, Vector((0, 0.3, 1.6)))
        cam.data.shift_x = float(opt.get("shiftx", -0.24)); cam.data.shift_y = float(opt.get("shifty", -0.02))
    else:  # avatar: the tub
        h = CH[STAR]["home"]; cam.location = Vector((h.x, h.y - 3.4, 1.15)); cam.data.lens = 40
        look_at(cam, Vector((h.x, h.y, 1.0)))
    cam.data.dof.focus_distance = 6.5 if kind == "banner" else 3.3
    sc.render.filepath = str(OUT / f"{kind}.png")
    bpy.ops.render.render(write_still=True)
    print("still", kind); sys.exit(0)
frames = OUT / "frames"; frames.mkdir(parents=True, exist_ok=True)
fr = opt.get("frames", f"1:{NF}")
if "," in fr:  # explicit list of frames (local QA stills), e.g. --frames 24,72,120
    todo = [int(x) for x in fr.split(",")]; b = todo[-1]
else:
    a, b = (int(x) for x in fr.split(":")); todo = range(a, b + 1)
sc.render.image_settings.file_format = "PNG"
for f in todo:
    sc.frame_set(f)
    sc.render.filepath = str(frames / f"f{f:05d}.png")
    bpy.ops.render.render(write_still=True)
    if f % 24 == 0:
        print(f"frame {f}/{b}", flush=True)
print("done", NF)
