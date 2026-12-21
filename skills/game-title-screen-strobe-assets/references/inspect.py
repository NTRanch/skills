import bpy
import sys

argv = sys.argv[sys.argv.index("--") + 1:]
target = argv[0]

bpy.ops.wm.read_factory_settings(use_empty=True)
low = target.lower()
if low.endswith(".blend"):
    bpy.ops.wm.open_mainfile(filepath=target)
elif low.endswith(".glb") or low.endswith(".gltf"):
    bpy.ops.import_scene.gltf(filepath=target)
elif low.endswith(".fbx"):
    bpy.ops.import_scene.fbx(filepath=target)
elif low.endswith(".obj"):
    bpy.ops.wm.obj_import(filepath=target)

print("INSPECT-BEGIN", target)
total_tris = 0
for ob in bpy.data.objects:
    if ob.type == "ARMATURE":
        bones = [b.name for b in ob.data.bones]
        print("ARMATURE", ob.name, "bones=", len(bones))
        print("BONES", ",".join(bones[:80]))
    elif ob.type == "MESH":
        me = ob.data
        tris = sum(len(p.vertices) - 2 for p in me.polygons)
        total_tris += tris
        keys = []
        if me.shape_keys:
            keys = [k.name for k in me.shape_keys.key_blocks]
        print("MESH", ob.name, "verts=", len(me.vertices), "tris=", tris,
              "shapekeys=", len(keys))
        if keys:
            print("KEYS", ",".join(keys[:60]))
print("TOTAL_TRIS", total_tris)
acts = [a.name for a in bpy.data.actions]
print("ACTIONS", len(acts), ",".join(acts[:20]))
print("IMAGES", len(bpy.data.images), "MATERIALS", len(bpy.data.materials))
print("INSPECT-END")
