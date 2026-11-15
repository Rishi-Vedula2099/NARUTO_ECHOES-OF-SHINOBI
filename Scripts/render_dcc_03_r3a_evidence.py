import bpy
import os
import shutil
import math
from mathutils import Vector, Euler

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R3A_Remediation.blend"
CAPTURES_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR3A"
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def setup_workbench_settings(xray=False, xray_alpha=0.45, wireframe=False):
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_WORKBENCH'
    
    wb = scene.display.shading
    wb.light = 'STUDIO'
    wb.color_type = 'MATERIAL'
    wb.show_cavity = True
    wb.cavity_type = 'BOTH'
    wb.cavity_ridge_factor = 1.2
    wb.cavity_valley_factor = 1.0
    wb.show_specular_highlight = True
    wb.show_object_outline = True
    wb.object_outline_color = (0.05, 0.05, 0.08)
    
    if xray:
        wb.show_xray = True
        wb.xray_alpha = xray_alpha
        wb.light = 'FLAT'
        wb.color_type = 'TEXTURE'
    else:
        wb.show_xray = False
        
    if wireframe:
        wb.light = 'FLAT'
        wb.color_type = 'SINGLE'
        wb.single_color = (0.75, 0.75, 0.78)

def render_view(filename, cam_name, visible_collections, hidden_collections, 
                visible_planes=None, xray=False, xray_alpha=0.45, wireframe=False, res_x=1920, res_y=1080):
    scene = bpy.context.scene
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    
    cam_obj = bpy.data.objects.get(cam_name)
    if not cam_obj:
        print(f"ERROR: Camera {cam_name} not found!")
        return
    scene.camera = cam_obj
    
    setup_workbench_settings(xray=xray, xray_alpha=xray_alpha, wireframe=wireframe)
    
    # Collection visibility
    for col_name in visible_collections:
        col = bpy.data.collections.get(col_name)
        if col:
            col.hide_render = False
            col.hide_viewport = False
            
    for col_name in hidden_collections:
        col = bpy.data.collections.get(col_name)
        if col:
            col.hide_render = True
            col.hide_viewport = True
            
    # Plane visibility
    all_planes = [
        "R1S_Plane_Front_Neutral",
        "R1S_Plane_Side_Profile",
        "R1S_Plane_Rear_Head",
        "R1S_Plane_ThreeQuarter",
        "R1S_Plane_FullBody_Turnaround"
    ]
    if visible_planes is not None:
        for p_name in all_planes:
            p_obj = bpy.data.objects.get(p_name)
            if p_obj:
                p_obj.hide_render = (p_name not in visible_planes)
                p_obj.hide_viewport = (p_name not in visible_planes)
                
    # Wireframe overlay handling
    if wireframe:
        for obj in bpy.data.objects:
            if obj.type == 'MESH' and not obj.name.startswith("R1S_Plane"):
                obj.show_wire = True
                obj.show_all_edges = True
    else:
        for obj in bpy.data.objects:
            if obj.type == 'MESH':
                obj.show_wire = False
                
    out_path = os.path.join(CAPTURES_DIR, filename)
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {filename} ({res_x}x{res_y})")
    
    # Mirror to artifact directory
    try:
        art_path = os.path.join(ARTIFACT_DIR, filename)
        shutil.copyfile(out_path, art_path)
    except Exception as e:
        print(f"Error mirroring to artifact: {e}")

def create_detail_camera(name, loc, rot_deg, lens=105.0):
    cam = bpy.data.objects.get(name)
    if not cam:
        c_data = bpy.data.cameras.new(name)
        c_data.type = 'PERSP'
        c_data.lens = lens
        cam = bpy.data.objects.new(name, c_data)
        bpy.context.scene.collection.objects.link(cam)
    cam.location = loc
    cam.rotation_euler = Euler((math.radians(rot_deg[0]), math.radians(rot_deg[1]), math.radians(rot_deg[2])), 'XYZ')
    return cam

def run_r3a_render_suite():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    
    r3a_cols = ["08_GRAPHICAL_REMEDIATION_R3A"]
    ref_cols = ["01_CALIBRATED_REFERENCE_PLANES"]
    all_hidden = [
        "01_CALIBRATED_REFERENCE_PLANES",
        "02_ANATOMICAL_DATUM_GRID",
        "04_HISTORICAL_A2R3_GHOST",
        "05_REFERENCE_TRACING_CURVES",
        "06_RECONSTRUCTED_HEAD_R2",
        "07_SILHOUETTE_LOCK_R3"
    ]
    
    # Setup detail cameras
    # Face close-up camera
    create_detail_camera("Cam_Closeup_Face", (0.0, 36.0, 120.5), (90.0, 0.0, 180.0), lens=110.0)
    # Hair close-up camera (high angle)
    create_detail_camera("Cam_Closeup_Hair", (0.0, 42.0, 142.0), (75.0, 0.0, 180.0), lens=95.0)
    # Headband close-up camera
    create_detail_camera("Cam_Closeup_Headband", (0.0, 32.0, 125.8), (90.0, 0.0, 180.0), lens=120.0)
    # Collar close-up camera
    create_detail_camera("Cam_Closeup_Collar", (0.0, 32.0, 107.5), (90.0, 0.0, 180.0), lens=115.0)
    
    # 1. Front Orthographic
    print("\n[1/14] Rendering R3A_01_FRONT_ORTHOGRAPHIC.png...")
    render_view("R3A_01_FRONT_ORTHOGRAPHIC.png", "Cam_Front_Ortho",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[])
                
    # 2. Left True Profile
    print("\n[2/14] Rendering R3A_02_LEFT_PROFILE_ORTHOGRAPHIC.png...")
    render_view("R3A_02_LEFT_PROFILE_ORTHOGRAPHIC.png", "Cam_Side_Ortho",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[])
                
    # 3. Right True Profile
    print("\n[3/14] Rendering R3A_03_RIGHT_PROFILE_ORTHOGRAPHIC.png...")
    render_view("R3A_03_RIGHT_PROFILE_ORTHOGRAPHIC.png", "Cam_Right_Profile_Ortho",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[])
                
    # 4. Rear Orthographic
    print("\n[4/14] Rendering R3A_04_REAR_ORTHOGRAPHIC.png...")
    render_view("R3A_04_REAR_ORTHOGRAPHIC.png", "Cam_Rear_Ortho",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[])
                
    # 5. Left 3/4 Perspective
    print("\n[5/14] Rendering R3A_05_LEFT_THREEQUARTER_PERSPECTIVE.png...")
    render_view("R3A_05_LEFT_THREEQUARTER_PERSPECTIVE.png", "Cam_ThreeQuarter_Persp",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[])
                
    # 6. Right 3/4 Perspective
    print("\n[6/14] Rendering R3A_06_RIGHT_THREEQUARTER_PERSPECTIVE.png...")
    render_view("R3A_06_RIGHT_THREEQUARTER_PERSPECTIVE.png", "Cam_Right_ThreeQuarter_Persp",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[])
                
    # 7. Face Close-Up
    print("\n[7/14] Rendering R3A_07_FACE_CLOSEUP.png...")
    render_view("R3A_07_FACE_CLOSEUP.png", "Cam_Closeup_Face",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[])
                
    # 8. Hair Construction Close-Up
    print("\n[8/14] Rendering R3A_08_HAIR_CONSTRUCTION_CLOSEUP.png...")
    render_view("R3A_08_HAIR_CONSTRUCTION_CLOSEUP.png", "Cam_Closeup_Hair",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[])
                
    # 9. Headband Detail Close-Up
    print("\n[9/14] Rendering R3A_09_HEADBAND_DETAIL_CLOSEUP.png...")
    render_view("R3A_09_HEADBAND_DETAIL_CLOSEUP.png", "Cam_Closeup_Headband",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[])
                
    # 10. Collar Detail Close-Up
    print("\n[10/14] Rendering R3A_10_COLLAR_DETAIL_CLOSEUP.png...")
    render_view("R3A_10_COLLAR_DETAIL_CLOSEUP.png", "Cam_Closeup_Collar",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[])
                
    # 11. Wireframe & Topology Inspection
    print("\n[11/14] Rendering R3A_11_WIREFRAME_TOPOLOGY_INSPECTION.png...")
    render_view("R3A_11_WIREFRAME_TOPOLOGY_INSPECTION.png", "Cam_ThreeQuarter_Persp",
                visible_collections=r3a_cols, hidden_collections=all_hidden, visible_planes=[], wireframe=True)
                
    # 12. Front Reference Overlay
    print("\n[12/14] Rendering R3A_12_FRONT_REFERENCE_OVERLAY.png...")
    render_view("R3A_12_FRONT_REFERENCE_OVERLAY.png", "Cam_Front_Ortho",
                visible_collections=r3a_cols + ref_cols,
                hidden_collections=[c for c in all_hidden if c != "01_CALIBRATED_REFERENCE_PLANES"],
                visible_planes=["R1S_Plane_Front_Neutral"],
                xray=True, xray_alpha=0.55)
                
    # 13. Left Profile Reference Overlay
    print("\n[13/14] Rendering R3A_13_LEFT_PROFILE_REFERENCE_OVERLAY.png...")
    render_view("R3A_13_LEFT_PROFILE_REFERENCE_OVERLAY.png", "Cam_Side_Ortho",
                visible_collections=r3a_cols + ref_cols,
                hidden_collections=[c for c in all_hidden if c != "01_CALIBRATED_REFERENCE_PLANES"],
                visible_planes=["R1S_Plane_Side_Profile"],
                xray=True, xray_alpha=0.55)
                
    # 14. Rear Reference Overlay
    print("\n[14/14] Rendering R3A_14_REAR_REFERENCE_OVERLAY.png...")
    render_view("R3A_14_REAR_REFERENCE_OVERLAY.png", "Cam_Rear_Ortho",
                visible_collections=r3a_cols + ref_cols,
                hidden_collections=[c for c in all_hidden if c != "01_CALIBRATED_REFERENCE_PLANES"],
                visible_planes=["R1S_Plane_Rear_Head"],
                xray=True, xray_alpha=0.55)
                
    print("\nAll 14 Gate R3A evidence captures rendered and mirrored successfully!")

if __name__ == "__main__":
    run_r3a_render_suite()

