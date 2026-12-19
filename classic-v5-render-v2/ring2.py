"""Classic Jewellery v5 concept render.
Reconstruction of the white three-stone halo ring Classic Jewellery published
(Design Gallery, 6172235_orig.jpg). Units: millimetres. Engine: Blender Cycles.
Usage: python3 ring.py OUT.png [width height samples angle_deg]
"""
import sys, math
import bpy, bmesh
from mathutils import Vector, Matrix

OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/ring.png"
W = int(sys.argv[2]) if len(sys.argv) > 2 else 960
H = int(sys.argv[3]) if len(sys.argv) > 3 else 720
SAMPLES = int(sys.argv[4]) if len(sys.argv) > 4 else 96
ANGLE = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
MODE = sys.argv[6] if len(sys.argv) > 6 else "full"
CROP = sys.argv[7] if len(sys.argv) > 7 else ""

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---------------------------------------------------------------- materials
def diamond_mat():
    m = bpy.data.materials.new("Diamond")
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (0.90, 0.86, 1.0, 1)   # balances the warm cast Cycles dispersion adds
    p.inputs["Roughness"].default_value = 0.0
    p.inputs["IOR"].default_value = 2.417                       # diamond
    p.inputs["Transmission Weight"].default_value = 1.0
    p.inputs["Transmission Dispersion Abbe Number"].default_value = 55.3   # diamond
    p.inputs["Transmission Dispersion Scale"].default_value = 1.25         # physical is 1.0; lifted for visible fire
    return m

def metal_mat():
    m = bpy.data.materials.new("WhiteGold")
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (0.90, 0.90, 0.92, 1)  # rhodium-plated white gold, neutral cool
    p.inputs["Metallic"].default_value = 1.0
    p.inputs["Roughness"].default_value = 0.07
    return m

def emit_mat(name, strength, col=(1, 1, 1)):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*col, 1)
    e.inputs["Strength"].default_value = strength
    nt.links.new(e.outputs[0], out.inputs[0])
    return m

DIA = diamond_mat(); METAL = metal_mat()
ROOT = bpy.data.objects.new("Ring", None); scene.collection.objects.link(ROOT)

def obj_from(name, verts, faces, mat, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces); me.update()
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = smooth
    me.materials.append(mat)
    o = bpy.data.objects.new(name, me); scene.collection.objects.link(o)
    o.parent = ROOT
    return o

def place(o, loc, rot=Matrix.Identity(3)):
    o.matrix_world = Matrix.Translation(loc) @ rot.to_4x4()
    return o

# ---------------------------------------------------- round brilliant (57 facets)
def brilliant_mesh(diam):
    R = diam / 2; rt = 0.57 * R
    ca, pa = math.radians(34.5), math.radians(40.8)
    hc = (R - rt) * math.tan(ca); gt = 0.03 * R; hp = R * math.tan(pa)
    v = []
    def P(r, a, z):
        v.append((r * math.cos(a), r * math.sin(a), z)); return len(v) - 1
    d = math.pi / 8
    T = [P(rt, 2 * d * k, hc) for k in range(8)]
    rS = rt + 0.5 * (R - rt)
    S = [P(rS * math.cos(d) / math.cos(d) , 2 * d * k + d, (R - rS) * math.tan(ca) * 0.98) for k in range(8)]
    G = [P(R, d * k, 0) for k in range(16)]          # top girdle, mains at even idx
    Gb = [P(R, d * k, -gt) for k in range(16)]
    rL = 0.23 * R
    L = [P(rL, 2 * d * k + d, -gt - hp * (1 - rL / R)) for k in range(8)]
    C = P(0, 0, -gt - hp)
    f = [tuple(T)]
    for k in range(8):
        k1 = (k + 1) % 8
        f.append((T[k], T[k1], S[k]))                       # star
        f.append((T[k], S[k - 1], G[2 * k]));  f.append((T[k], G[2 * k], S[k]))  # kite
        f.append((S[k], G[2 * k], G[2 * k + 1])); f.append((S[k], G[2 * k + 1], G[(2 * k + 2) % 16]))
        f.append((C, L[k - 1], Gb[2 * k])); f.append((C, Gb[2 * k], L[k]))       # pavilion main
        f.append((L[k], Gb[2 * k], Gb[2 * k + 1])); f.append((L[k], Gb[2 * k + 1], Gb[(2 * k + 2) % 16]))
    for i in range(16):
        j = (i + 1) % 16; f.append((G[i], G[j], Gb[j], Gb[i]))
    return v, f, hc

def brilliant(name, diam):
    v, f, hc = brilliant_mesh(diam)
    return obj_from(name, v, f, DIA)

# ------------------------------------------------------------- trillion cut
def trillion(name, side):
    Rt = side / math.sqrt(3)
    ring = []
    for c in range(3):
        a0 = math.radians(90 + 120 * c); a1 = math.radians(90 + 120 * (c + 1))
        p0 = Vector((Rt * math.cos(a0), Rt * math.sin(a0), 0)); p1 = Vector((Rt * math.cos(a1), Rt * math.sin(a1), 0))
        mid = (p0 + p1) / 2; out = mid.normalized()
        for s in range(5):
            t = s / 5; p = p0.lerp(p1, t) + out * (0.07 * side * math.sin(math.pi * t))
            ring.append(p)
    n = len(ring); hc = 0.22 * Rt; gt = 0.025 * Rt; hp = 0.72 * Rt
    v = []
    def add(p):
        v.append(tuple(p)); return len(v) - 1
    G = [add(p) for p in ring]; Gb = [add(p + Vector((0, 0, -gt))) for p in ring]
    M = [add(ring[i].lerp(ring[(i + 1) % n], 0.5) * 0.80 + Vector((0, 0, hc * 0.55))) for i in range(n)]
    Tb = [add(p * 0.56 + Vector((0, 0, hc))) for p in ring]
    PM = [add(ring[i].lerp(ring[(i + 1) % n], 0.5) * 0.48 + Vector((0, 0, -gt - hp * 0.52))) for i in range(n)]
    C = add((0, 0, -gt - hp))
    f = [tuple(Tb)]
    for i in range(n):
        j = (i + 1) % n
        f += [(G[i], G[j], M[i]), (G[j], Tb[j], M[i]), (G[i], M[i], Tb[i]), (Tb[i], M[i], Tb[j])]
        f += [(Gb[i], Gb[j], PM[i]), (Gb[i], PM[i], PM[i - 1]), (PM[i], C, PM[i - 1])]
        f.append((G[i], G[j], Gb[j], Gb[i]))
    return obj_from(name, v, f, DIA), ring

# ------------------------------------------------------------------ metal
def cyl(name, a, b, r, seg=20):
    a, b = Vector(a), Vector(b); axis = b - a; L = axis.length
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg, radius=r, depth=L)
    o = bpy.context.active_object; o.name = name
    o.matrix_world = Matrix.Translation((a + b) / 2) @ axis.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    o.data.materials.append(METAL); o.parent = ROOT
    for p in o.data.polygons: p.use_smooth = True
    return o

def sphere(name, c, r):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=r, location=c)
    o = bpy.context.active_object; o.name = name; o.data.materials.append(METAL); o.parent = ROOT
    for p in o.data.polygons: p.use_smooth = True
    return o

def torus(name, c, R, r, sz=1.0):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=96, minor_segments=16, location=c)
    o = bpy.context.active_object; o.name = name; o.scale.z = sz
    o.data.materials.append(METAL); o.parent = ROOT
    for p in o.data.polygons: p.use_smooth = True
    return o

def band():
    N, M = 180, 28; v = []; f = []
    for i in range(N):
        t = 2 * math.pi * i / N; ct = max(0.0, math.cos(t))
        Rm = 9.5 + 1.6 * ct ** 6
        Wd = 1.2 + 1.5 * ct ** 4; Th = 0.85 + 0.45 * ct ** 3
        n = Vector((math.sin(t), 0, math.cos(t)))
        for j in range(M):
            s = 2 * math.pi * j / M; cs, ss = math.cos(s), math.sin(s)
            y = Wd * math.copysign(abs(cs) ** 0.5, cs); r = Th * math.copysign(abs(ss) ** 0.5, ss)
            p = n * (Rm + r) + Vector((0, y, 0)); v.append(tuple(p))
    for i in range(N):
        for j in range(M):
            a = i * M + j; b = ((i + 1) % N) * M + j; c = ((i + 1) % N) * M + (j + 1) % M; d = i * M + (j + 1) % M
            f.append((a, b, c, d))
    return obj_from("Band", v, f, METAL, smooth=True)

# ------------------------------------------------------------------ build
band()
ZC = 13.4                     # centre stone girdle height
CD = 9.0                      # centre stone diameter (about 3 ct)
c = brilliant("Centre", CD); place(c, Vector((0, 0, ZC)))
# basket and four double claws
torus("Gallery", (0, 0, ZC - 3.2), 2.6, 0.45)
for k in range(4):
    for off in (-9, 9):
        a = math.radians(45 + 90 * k + off)
        base = Vector((3.0 * math.cos(a), 3.0 * math.sin(a), ZC - 4.2))
        mid = Vector((4.75 * math.cos(a), 4.75 * math.sin(a), ZC - 0.2))
        tip = Vector((4.4 * math.cos(a), 4.4 * math.sin(a), ZC + 0.42))
        cyl("Claw", base, mid, 0.36); cyl("Claw2", mid, tip, 0.34)
        sphere("ClawK", mid, 0.36); sphere("ClawTip", tip, 0.40)
# halo
HR, HS = 5.65, 1.5
nh = int(2 * math.pi * HR / (HS * 1.06))
torus("HaloRim", (0, 0, ZC - 1.75), HR, 1.0, 0.8)
torus("HaloOuter", (0, 0, ZC - 0.45), HR + 0.9, 0.2)
torus("HaloInner", (0, 0, ZC - 0.6), HR - 0.85, 0.16)
for i in range(nh):
    a = 2 * math.pi * i / nh
    s = brilliant("Halo", HS); place(s, Vector((HR * math.cos(a), HR * math.sin(a), ZC - 0.2)))
    b = 2 * math.pi * (i + 0.5) / nh
    sphere("Bead", (HR * math.cos(b), HR * math.sin(b), ZC - 0.12), 0.15)
# trillions with pave edges, one each side along the band (X axis)
for sgn in (1, -1):
    tilt = Matrix.Rotation(math.radians(36 * sgn), 3, 'Y')
    face = Matrix.Rotation(math.radians(0 if sgn > 0 else 180), 3, 'Z')
    rot = tilt @ face
    centre = Vector((sgn * 8.15, 0, ZC - 2.7))
    t, ring = trillion("Trillion", 5.3)
    # point the apex outward: ring corner 0 is at +Y, rotate so apex faces +X
    rot = rot @ Matrix.Rotation(math.radians(-90), 3, 'Z')
    place(t, centre, rot)
    corners = [ring[0], ring[5], ring[10]]
    pl = rot @ Vector((0, 0, -2.2))
    cyl("TrBasket", centre + pl, centre + rot @ Vector((0, 0, -0.6)), 1.8, 40)
    for q in corners:
        tip = centre + rot @ (q * 1.02 + Vector((0, 0, 0.35)))
        sphere("TrClaw", tip, 0.36)
    # pave rows along the two outer edges (the edges that do not face the halo)
    for e0, e1 in ((corners[0], corners[1]), (corners[2], corners[0])):
        A = rot @ e0; B = rot @ e1
        outward = ((A + B) / 2).normalized()
        cyl("PaveRail", centre + A + outward * 0.85 + rot @ Vector((0, 0, -0.7)), centre + B + outward * 0.85 + rot @ Vector((0, 0, -0.7)), 0.34)
        for k in range(7):
            tt = (k + 0.5) / 7
            p = centre + A.lerp(B, tt) + outward * 0.85 + rot @ Vector((0, 0, -0.18))
            s = brilliant("Pave", 0.9); place(s, p, rot)
            if k < 6:
                q = centre + A.lerp(B, (k + 1) / 7) + outward * 0.85 + rot @ Vector((0, 0, 0.12))
                sphere("PaveBead", q, 0.13)

ROOT.rotation_euler = (0, 0, math.radians(ANGLE))

# ------------------------------------------------------------------ studio
def panel(name, loc, size, strength, look=(0, 0, 10)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc)
    o = bpy.context.active_object; o.name = name; o.scale = (size[0], size[1], 1)
    d = Vector(look) - Vector(loc); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    o.data.materials.append(emit_mat(name, strength)); o.visible_camera = False
    return o

panel("TopSoftbox", (-8, 25, 80), (30, 18), 10)
for k in range(8):
    th = 2 * math.pi * k / 8 + 0.2
    panel(f"Dome{k}", (62 * math.cos(th), 62 * math.sin(th), 62), (6, 44), 11)
panel("LeftStrip", (-55, 10, 25), (10, 70), 10)
panel("RightStrip", (55, 10, 25), (10, 70), 10)
panel("BackRim", (0, 60, 30), (80, 8), 9)
panel("FrontLow", (-10, -60, 2), (60, 5), 3)
panel("BehindCam", (95, -40, 70), (40, 20), 3)
panel("FloorCard", (0, 0, -40), (90, 90), 1.1, look=(0, 0, 0))
import random
random.seed(7)
spk = []
for i in range(34):
    th = random.uniform(0, 2*math.pi); el = random.uniform(math.radians(20), math.radians(80))
    spk.append((70*math.cos(el)*math.cos(th), 70*math.cos(el)*math.sin(th), 10 + 70*math.sin(el)))
for i, (x, y, z) in enumerate(spk):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.8, location=(x, y, z))
    o = bpy.context.active_object; o.visible_camera = False
    o.data.materials.append(emit_mat(f"Spark{i}", 900))

world = bpy.data.worlds.new("Stage"); scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.009, 0.009, 0.0095, 1)   # neutral dark for reflections; the page supplies the #1E1A12 stage
bg.inputs["Strength"].default_value = 1.0

cam_data = bpy.data.cameras.new("Cam"); cam_data.lens = 135
cam_data.dof.use_dof = True; cam_data.dof.aperture_fstop = 11
cam = bpy.data.objects.new("Cam", cam_data); scene.collection.objects.link(cam)
target = Vector((0, 0, 6.2))
cam.location = Vector((30, -52, 104))
cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam_data.dof.focus_distance = (Vector((0, 0, ZC)) - cam.location).length
scene.camera = cam

r = scene.render
r.engine = 'CYCLES'; r.resolution_x = W; r.resolution_y = H; r.resolution_percentage = 100
r.film_transparent = True
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.color_depth = '8'
scene.view_settings.view_transform = 'AgX'
try:
    scene.view_settings.look = 'AgX - Medium High Contrast'
except Exception:
    pass
cy = scene.cycles
cy.device = 'CPU'; cy.samples = SAMPLES; cy.use_denoising = True
cy.max_bounces = 24; cy.transmission_bounces = 24; cy.glossy_bounces = 12; cy.diffuse_bounces = 2
cy.transparent_max_bounces = 8; cy.caustics_reflective = False; cy.caustics_refractive = False
cy.blur_glossy = 0.2
if MODE == "mask":
    flat = emit_mat("Flat", 1.0, (1, 1, 1))
    for o in scene.objects:
        if o.type == 'MESH' and o.visible_camera and o.parent == ROOT:
            o.data.materials.clear(); o.data.materials.append(flat)
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, 0))
    hp = bpy.context.active_object
    d = cam.location - Vector((0, 0, 0)); d.z = 0
    hp.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    hm = bpy.data.materials.new("Hold"); hm.use_nodes = True
    hn = hm.node_tree; hn.nodes.clear(); ho = hn.nodes.new("ShaderNodeOutputMaterial"); hh = hn.nodes.new("ShaderNodeHoldout")
    hn.links.new(hh.outputs[0], ho.inputs[0]); hp.data.materials.append(hm)
    cy.samples = 8; cy.use_denoising = False; cam_data.dof.use_dof = False
if MODE == "dia":
    flat = emit_mat("Flat", 1.0, (1, 1, 1))
    hm = bpy.data.materials.new("Hold"); hm.use_nodes = True
    hn = hm.node_tree; hn.nodes.clear(); ho = hn.nodes.new("ShaderNodeOutputMaterial"); hh = hn.nodes.new("ShaderNodeHoldout")
    hn.links.new(hh.outputs[0], ho.inputs[0])
    for o in scene.objects:
        if o.type == 'MESH' and o.visible_camera and o.parent == ROOT:
            isd = any(ms and ms.name == "Diamond" for ms in o.data.materials)
            o.data.materials.clear(); o.data.materials.append(flat if isd else hm)
    cy.samples = 8; cy.use_denoising = False; cam_data.dof.use_dof = False
if CROP:
    x0, x1, y0, y1 = map(float, CROP.split(","))
    r.use_border = True; r.use_crop_to_border = False
    r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, y0, y1
r.filepath = OUT
bpy.ops.render.render(write_still=True)
print("WROTE", OUT)
