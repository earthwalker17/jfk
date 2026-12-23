def lin(s):
    v = int(s, 16) / 255.0
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


mats = {}
for k, (he, me, ro, al, gl) in matinfo.items():
    rgba = tuple(lin(he[t : t + 2]) for t in (0, 2, 4)) + (1.0,)
    m = bpy.data.materials.new(k)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    for node, val in [
        ("Base Color", rgba),
        ("Metallic", me),
        ("Roughness", ro),
        ("Alpha", al),
        ("Emission Color", rgba),
        ("Emission Strength", gl),
    ]:
        bs.inputs[node].default_value = val
    if k in [
        "brick",
        "brickB",
        "brickC",
        "concrete",
        "limestone",
        "marble",
        "lane",
        "laneB",
        "laneC",
        "lime",
        "oak",
        "plaza",
        "lawn",
        "lawn2",
        "hill",
        "leaf",
        "olive",
        "deep",
        "path",
        "buff",
        "tan",
        "sand",
        "walk",
        "worn",
        "terra",
        "red",
    ]:
        nodes = m.node_tree.nodes
        links = m.node_tree.links
        tc = nodes.new("ShaderNodeTexCoord")
        tc.location = (-850, 80)
        tx = nodes.new("ShaderNodeTexNoise")
        tx.location = (-650, 60)
        tx.inputs["Scale"].default_value = (
            2.9 if k not in ["hill", "lawn", "plaza", "lawn2"] else 0.52
        )
        tx.inputs["Detail"].default_value = 5.0
        tx.inputs["Roughness"].default_value = 0.75
        links.new(tc.outputs["Object"], tx.inputs["Vector"])
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.location = (-430, 150)
        for e, v, pos in zip(ramp.color_ramp.elements, [0.56, 1.39], [0.19, 0.79]):
            e.position = pos
            e.color = (*(min(1, p * v) for p in rgba[:3]), 1.0)
        links.new(tx.outputs["Fac"], ramp.inputs[0])
        links.new(ramp.outputs[0], bs.inputs["Base Color"])
        bump = nodes.new("ShaderNodeBump")
        bump.location = (-370, -120)
        bump.inputs["Strength"].default_value = 0.33
        bump.inputs["Distance"].default_value = 0.033
        links.new(tx.outputs["Fac"], bump.inputs["Height"])
        links.new(bump.outputs[0], bs.inputs["Normal"])
    m.diffuse_color = (*rgba[:3], al)
    m.metallic = me
    m.roughness = ro
    if al < 1:
        m.surface_render_method = "BLENDED"
    mats[k] = m
cc = {}


def coll(name):
    name = name.split(" /")[0]
    if name not in cc:
        cc[name] = bpy.data.collections.new(name)
        scene.collection.children.link(cc[name])
    return cc[name]


for key, (pts, fs, mm, ss) in B.items():
    if not pts:
        continue
    me = bpy.data.meshes.new(key)
    me.from_pydata(pts, [], fs)
    mi = {name: i for i, name in enumerate(dict.fromkeys(mm))}
    for name in mi:
        me.materials.append(mats[name])
    me.polygons.foreach_set("material_index", [mi[name] for name in mm])
    me.polygons.foreach_set("use_smooth", ss)
    me.update()
    ob = bpy.data.objects.new(key.split(" / ")[-1], me)
    coll(key).objects.link(ob)
    if key.startswith("15"):
        ob.hide_render = True
    if key.startswith("15"):
        ob.hide_set(True)
print(
    "Meshes",
    len(B),
    "faces",
    sum(len(v[1]) for v in B.values()),
    time.time() - t0,
    flush=True,
)
B.clear()
for key, lst in special.items():
    for word, matrix, sz, col, extr in lst:
        curve = bpy.data.curves.new(word, "FONT")
        curve.body = word
        curve.size = sz
        curve.extrude = extr
        curve.align_x = "CENTER"
        curve.align_y = "CENTER"
        curve.resolution_u = 4
        curve.materials.append(mats[col])
        ob = bpy.data.objects.new(word, curve)
        coll(key).objects.link(ob)
        ob.matrix_world = matrix
        bpy.context.view_layer.objects.active = ob
        ob.select_set(True)
        bpy.ops.object.convert(target="MESH")
        ob.select_set(False)
# 22 Nov 1963, ~12:30 CST. Approximate daylight, not a photometric reconstruction.
world = bpy.data.worlds.new("Noon over Dallas")
world.use_nodes = True
scene.world = world
bg = world.node_tree.nodes.get("Background")
bg.inputs[0].default_value = (0.66, 0.78, 0.96, 1)
bg.inputs[1].default_value = 0.62
sun = bpy.data.lights.new("Winter sunshine", "SUN")
sun.energy = 3.95
sun.color = (1, 0.90, 0.77)
sun.angle = radians(2.2)
so = bpy.data.objects.new("Sun • 37 degrees", sun)
coll("16 Cameras").objects.link(so)
so.rotation_euler = V((0.25, 0.77, -0.62)).to_track_quat("-Z", "Y").to_euler()
cams = {}


def cam(name, p, q, f, ortho=0):
    ca = bpy.data.cameras.new(name)
    ca.lens = f
    ca.clip_start = 0.045
    ca.clip_end = 1200
    if ortho:
        ca.type = "ORTHO"
        ca.ortho_scale = ortho
    ob = bpy.data.objects.new(name, ca)
    coll("16 Cameras").objects.link(ob)
    ob.location = p
    ob.rotation_euler = (V(q) - V(p)).to_track_quat("-Z", "Y").to_euler()
    cams[name] = ob


cam("Aerial", (-169, -188, 167), (5, -17, 6), 38)
cam("Scene", (-112, -96, 78), (10, 14, 15), 39)
cam("Plaza", (5, -18, 282), (5, -18, 0), 45, 469)
cam("South", (-23, -33, 19), (41, 52, 17), 62)
cam("Facade", (41, -4, 21), (42, 55, 20.6), 55)
cam("Car", (-6.6, 7.35, 4.11), (-0.47, -1.15, 0.86), 43)
cam("Seats", (-1.35, 3.22, 2.04), (0.24, 0.12, 1.04), 59)
cam("Pedestal", Z, (-0.54, -0.7, 0.77), 95)
cams["Pedestal"].data.clip_start = 0.85
cam("Passage", (-11.3, -4.6, 2.8), (1.5, 0.58, 1.33), 38)
cam("Terrace", (23, -21, 19), (-7.2, 8.7, 2.5), 46)
cam("Elevation", (42, -88, 16), (42, 56, 16), 45, 44)
cam("Interchange", (-39, -122, 50), (27, 10, 3), 34)
cam("Plan", (5, -20, 248), (5, -20, 0), 45, 246)
cam("Motorcade", (-15, -1, 6.85), (1, 0.1, 1.05), 35)
cam("Roof", (28, -7.5, 32.5), (46, 57, 19.6), 49)
cam("Front", (-7.3, -5.9, 2.19), (-0.63, -0.72, 1.05), 32)
scene.camera = cams["Scene"]
scene.render.resolution_x = 2560
scene.render.resolution_y = 1440
scene.cycles.samples = 20
scene.render.filepath = "//Plaza.png"
scene["Notes"] = (
    "Static architectural study. Orientation and distances are approximate. The colored comparison geometry is hidden for clean plates. See the accompanying guide."
)
for scr in bpy.data.screens:
    for area in scr.areas:
        if area.type == "VIEW_3D":
            sp = area.spaces.active
            sp.overlay.show_overlays = False
            sp.shading.type = "SOLID"
            sp.shading.color_type = "MATERIAL"
            sp.shading.light = "STUDIO"
            sp.shading.show_cavity = True
            sp.shading.cavity_type = "WORLD"
            sp.clip_end = 1100
            sp.clip_start = 0.05
            sp.region_3d.view_perspective = "CAMERA"
            sp.region_3d.view_camera_zoom = 8
bpy.context.preferences.filepaths.save_version = 0
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
if "final" in args:
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "Dealey-1963.blend"), compress=True)
    print("SAVED", time.time() - t0, flush=True)
if "export" in args:
    saved_links = []
    for matl in mats.values():
        tree = matl.node_tree
        for name in ("Base Color", "Normal"):
            slot = tree.nodes.get("Principled BSDF").inputs[name]
            for link in list(slot.links):
                saved_links.append((tree, link.from_socket, slot))
                tree.links.remove(link)
    for ob in bpy.data.objects:
        if ob.type == "MESH" and not ob.name.startswith("Evidence"):
            ob.select_set(True)
    bpy.ops.export_scene.gltf(
        filepath=str(OUT / "Dealey-1963.glb"),
        export_format="GLB",
        use_selection=True,
        export_animations=False,
        export_cameras=False,
        export_lights=False,
        export_texcoords=False,
        export_yup=True,
        export_attributes=False,
    )
    for tree, s1, s2 in saved_links:
        tree.links.new(s1, s2)
    print("EXPORTED", time.time() - t0, flush=True)
if "preview" in args:
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "draft.blend"), compress=True)
for arg in args:
    if arg.split(":")[0] in cams:
        name, res, smp = arg.split(":")
        scene.camera = cams[name]
        scene.render.resolution_x = int(res)
        scene.render.resolution_y = round(int(res) * 9 / 16)
        scene.cycles.samples = int(smp)
        scene.render.filepath = str(OUT / (name + res + ".png"))
        bpy.ops.render.render(write_still=True)
        print("DONE", arg, time.time() - t0, flush=True)
