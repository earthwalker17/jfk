from pathlib import Path

(Path(__file__).resolve().parent.parent / "build").mkdir(exist_ok=True)
# Clean architecture plates. Exclude the entire people and escort collections.
import bpy, os, sys, json
from pathlib import Path
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view

here = Path(__file__).resolve().parent
s = bpy.context.scene
R = json.loads((here.parent / "data" / "validation" / "checks.json").read_text())
for c in bpy.data.collections:
    if c.name[:2] in ["11", "12", "13", "15"]:
        c.hide_render = True
s.cycles.samples = 5
s.render.resolution_x = 1440
s.render.resolution_y = 1080
s.render.threads_mode = "FIXED"
s.render.threads = 4
s.render.use_persistent_data = True
for name, p, q, lens in [
    ("Plaza", (-99, -98, 83), (17, 23, 12), 45),
    ("Elevation", (48, -78, 21), (48, 54.8, 21), 29.5),
]:
    c = bpy.data.objects[name]
    s.camera = c
    if name == "Plaza":
        c.data.type = "PERSP"
        c.data.lens = lens
    else:
        c.data.ortho_scale = lens
    c.location = p
    c.rotation_euler = (V(q) - V(p)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.view_layer.update()

    def proj(v):
        x, y, z = world_to_camera_view(s, c, V(v))
        return [x * 1440, (1 - y) * 1080]

    arr = {n: proj(R[n]) for n in ("ref", "published", "common", "camera_m")}
    arr["origin"] = proj((0, 0, 1.2192))
    arr["scale_px_per_m"] = 1440 / lens
    (here.parent / "build" / (name + "Projection.json")).write_text(json.dumps(arr))
    s.render.filepath = str(here.parent / "build" / (name + "Plate.png"))
    bpy.ops.render.render(write_still=True)
