import bpy
import math
import os
from mathutils import Vector

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_RefFirst_Setup.blend"

def diagnose_original_setup():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    print("=" * 80)
    print("FORENSIC AUDIT OF ORIGINAL DCC_03 REFERENCE SETUP FILE")
    print("=" * 80)
    
    # 1. Reference Planes
    print("\n--- REFERENCE PLANES AUDIT ---")
    plane_names = [
        "Ref_Plane_Front_Neutral",
        "Ref_Plane_Side_Profile",
        "Ref_Plane_Rear_Head",
        "Ref_Plane_FullBody_Turnaround"
    ]
    
    for name in plane_names:
        obj = bpy.data.objects.get(name)
        if not obj:
            print(f"Object NOT FOUND: {name}")
            continue
            
        print(f"\nObject Name: {obj.name}")
        print(f"  Location (X, Y, Z): ({obj.location.x:.2f}, {obj.location.y:.2f}, {obj.location.z:.2f}) cm")
        rot_deg = [math.degrees(a) for a in obj.rotation_euler]
        print(f"  Rotation (X, Y, Z): ({rot_deg[0]:.2f} deg, {rot_deg[1]:.2f} deg, {rot_deg[2]:.2f} deg)")
        print(f"  Scale (X, Y, Z): ({obj.scale.x:.4f}, {obj.scale.y:.4f}, {obj.scale.z:.4f})")
        print(f"  Object Dimensions (X, Y, Z): ({obj.dimensions.x:.4f}, {obj.dimensions.y:.4f}, {obj.dimensions.z:.4f}) cm")
        
        # Calculate world-space face normal
        if obj.type == 'MESH' and len(obj.data.polygons) > 0:
            face = obj.data.polygons[0]
            mat_world = obj.matrix_world
            norm_world = (mat_world.to_3x3() @ face.normal).normalized()
            print(f"  Face Normal (World Space): ({norm_world.x:.4f}, {norm_world.y:.4f}, {norm_world.z:.4f})")
            
        # Material and Image Texture
        if len(obj.data.materials) > 0:
            mat = obj.data.materials[0]
            print(f"  Material: {mat.name}")
            tex_nodes = [n for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE']
            if tex_nodes and tex_nodes[0].image:
                img = tex_nodes[0].image
                aspect = img.size[0] / img.size[1] if img.size[1] != 0 else 0
                print(f"  Image Path: {img.filepath}")
                print(f"  Image Pixel Size: {img.size[0]} x {img.size[1]} px (Aspect Ratio: {aspect:.4f})")
            else:
                print("  Image: NONE or Not assigned")
        else:
            print("  Material: NONE")
            
    # 2. Cameras Audit
    print("\n--- CAMERAS AUDIT ---")
    cams = [
        "Cam_Front_Ortho",
        "Cam_Side_Ortho",
        "Cam_Rear_Ortho",
        "Cam_ThreeQuarter_Persp",
        "Cam_FullBody_Front",
        "Cam_Studio_Overview"
    ]
    for cname in cams:
        obj = bpy.data.objects.get(cname)
        if not obj:
            print(f"Camera NOT FOUND: {cname}")
            continue
        c_data = obj.data
        rot_deg = [math.degrees(a) for a in obj.rotation_euler]
        print(f"\nCamera Name: {obj.name}")
        print(f"  Type: {c_data.type}")
        print(f"  Location (X, Y, Z): ({obj.location.x:.2f}, {obj.location.y:.2f}, {obj.location.z:.2f}) cm")
        print(f"  Rotation (X, Y, Z): ({rot_deg[0]:.2f} deg, {rot_deg[1]:.2f} deg, {rot_deg[2]:.2f} deg)")
        # Forward vector (viewing direction: -Z in camera local space)
        fwd_world = (obj.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized()
        print(f"  Viewing Direction (World): ({fwd_world.x:.4f}, {fwd_world.y:.4f}, {fwd_world.z:.4f})")
        if c_data.type == 'ORTHO':
            print(f"  Ortho Scale: {c_data.ortho_scale:.2f}")
        else:
            print(f"  Focal Length: {c_data.lens:.2f} mm")
        print(f"  Clip Range: {c_data.clip_start:.2f} cm to {c_data.clip_end:.2f} cm")

if __name__ == "__main__":
    diagnose_original_setup()

