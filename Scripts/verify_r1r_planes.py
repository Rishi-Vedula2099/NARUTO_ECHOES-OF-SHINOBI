import bpy
import math
import os
from mathutils import Vector

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R1R_Calibration.blend"

def audit_r1r():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    print("=" * 80)
    print("VERIFICATION OF REMEDIATED REFERENCE PLANES IN R1R CALIBRATION SCENE")
    print("=" * 80)
    
    planes = [
        ("R1R_Plane_Front_Neutral", (0, -1, 0)),  # Camera view direction is (0, -1, 0), so plane normal should be (0, 1, 0)
        ("R1R_Plane_Side_Profile", (1, 0, 0)),   # Camera view direction is (1, 0, 0), so plane normal should be (-1, 0, 0)
        ("R1R_Plane_Rear_Head", (0, 1, 0)),      # Camera view direction is (0, 1, 0), so plane normal should be (0, -1, 0)
        ("R1R_Plane_ThreeQuarter", None),
        ("R1R_Plane_FullBody_Turnaround", (0, -1, 0)),
    ]
    
    for name, cam_dir in planes:
        obj = bpy.data.objects.get(name)
        if not obj:
            print(f"FAILED: {name} not found!")
            continue
        print(f"\nPlane: {obj.name}")
        print(f"  Location: ({obj.location.x:.2f}, {obj.location.y:.2f}, {obj.location.z:.2f}) cm")
        print(f"  Dimensions: Width={obj.dimensions.x:.2f} cm, Depth={obj.dimensions.y:.2f} cm, Height={obj.dimensions.z:.2f} cm")
        
        # Check world space face normal
        face = obj.data.polygons[0]
        norm = (obj.matrix_world.to_3x3() @ face.normal).normalized()
        print(f"  Face Normal: ({norm.x:.4f}, {norm.y:.4f}, {norm.z:.4f})")
        
        # Verify alignment with camera viewing direction
        if cam_dir:
            # dot product of normal and camera view direction should be negative (facing each other)
            dot = norm.x * cam_dir[0] + norm.y * cam_dir[1] + norm.z * cam_dir[2]
            print(f"  Alignment with Camera View: dot={dot:.4f} (Expected -1.0000 for direct facing)")
            if dot < -0.99:
                print("  Status: PERFECT DIRECT FACING")
            else:
                print("  Status: MISALIGNED OR EDGE ON")
                
        # Material check
        if obj.data.materials:
            mat = obj.data.materials[0]
            tex = [n for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE'][0]
            print(f"  Material: {mat.name} | Image: {os.path.basename(tex.image.filepath)} ({tex.image.size[0]}x{tex.image.size[1]} px)")

if __name__ == "__main__":
    audit_r1r()
