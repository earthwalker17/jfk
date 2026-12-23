from pathlib import Path

(Path(__file__).resolve().parent.parent / "build").mkdir(exist_ok=True)
import bpy
from pathlib import Path

s = bpy.context.scene
c = bpy.data.objects["Plan"]
s.camera = c
c.location = (10, -20, 320)
c.rotation_euler = (0, 0, 0)
c.data.ortho_scale = 244
s.render.resolution_x = 2000
s.render.resolution_y = 2000
s.render.threads_mode = "FIXED"
s.render.threads = 5
s.cycles.samples = 4
s.render.filepath = str(Path(__file__).resolve().parent.parent / "build" / "Top.png")
bpy.ops.render.render(write_still=True)
