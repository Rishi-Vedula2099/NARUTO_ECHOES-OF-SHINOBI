import bpy
import bmesh
import math
import os

BLEND_A2R2 = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_GateA_A2R2_Working.blend"
BLEND_02E = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02E_Working.blend"
BLEND_02F = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02F_Working.blend"

def inspect_neck(blend_path, obj_name=None):
    bpy.ops.wm.open_mainfile(filepath=blend_path)
    if obj_name:
        obj = bpy.data.objects.get(obj_name)
    else:
        # find head object
        obj = [o for o in bpy.data.objects if "Head" in o.name][0]
        
    mesh = obj.data
    verts = mesh.vertices
    # find neck verts (Z near 104.0)
    neck = [v for v in verts if abs(v.co.z - 104.0) < 0.05]
    print(f"File: {os.path.basename(blend_path)} | Object: {obj.name}")
    print(f"  Neck Vertices Count: {len(neck)}")
    # sort by angle around center (0, -0.5, 104.0)
    def get_ang(v):
        return math.atan2(v.co.x, v.co.y - (-0.5))
    neck_sorted = sorted(neck, key=get_ang)
    for idx, v in enumerate(neck_sorted):
        dx = v.co.x
        dy = v.co.y - (-0.5)
        rad = math.sqrt(dx*dx + dy*dy)
        print(f"    v[{idx:02d}]: X={v.co.x:9.6f}, Y={v.co.y:9.6f}, Z={v.co.z:9.6f} | R={rad:8.6f}")
    return neck_sorted

if __name__ == "__main__":
    print("--- Preserved Source 02E ---")
    neck_02e = inspect_neck(BLEND_02E, "SK_Naruto_Genin_Head_Production")
    print("\n--- Preserved Source 02F ---")
    neck_02f = inspect_neck(BLEND_02F, "SK_Naruto_Genin_Head_Production")
    print("\n--- Checkpoint A2R2 ---")
    neck_a2r2 = inspect_neck(BLEND_A2R2, "SK_Naruto_Genin_Head_A2R2")

