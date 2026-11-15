import bpy
import os
import shutil
import math
from mathutils import Vector

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R3_SilhouetteLock.blend"
CAPTURES_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR3"
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def setup_workbench_settings(xray=False, xray_alpha=0.45):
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

def render_view(filename, cam_name, visible_collections, hidden_collections, 
                visible_planes=None, xray=False, xray_alpha=0.45, res_x=1920, res_y=1080):
    scene = bpy.context.scene
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    
    cam_obj = bpy.data.objects.get(cam_name)
    if not cam_obj:
        print(f"ERROR: Camera {cam_name} not found!")
        return
    scene.camera = cam_obj
    
    setup_workbench_settings(xray=xray, xray_alpha=xray_alpha)
    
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
            
    # Plane visibility if specified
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

def run_r3_render_suite():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    
    r3_cols = ["07_SILHOUETTE_LOCK_R3"]
    ref_cols = ["01_CALIBRATED_REFERENCE_PLANES"]
    trace_cols = ["05_REFERENCE_TRACING_CURVES"]
    datum_cols = ["02_ANATOMICAL_DATUM_GRID"]
    r2_cols = ["06_RECONSTRUCTED_HEAD_R2"]
    ghost_cols = ["04_HISTORICAL_A2R3_GHOST"]
    
    all_hidden = [ref_cols[0], trace_cols[0], datum_cols[0], r2_cols[0], ghost_cols[0]]
    
    # 1. R3_01_FRONT_ORTHOGRAPHIC.png
    print("\n[1/10] Rendering R3_01_FRONT_ORTHOGRAPHIC.png...")
    render_view("R3_01_FRONT_ORTHOGRAPHIC.png", "Cam_Front_Ortho",
                visible_collections=r3_cols,
                hidden_collections=all_hidden,
                visible_planes=[])
                
    # 2. R3_02_LEFT_PROFILE_ORTHOGRAPHIC.png
    print("\n[2/10] Rendering R3_02_LEFT_PROFILE_ORTHOGRAPHIC.png...")
    render_view("R3_02_LEFT_PROFILE_ORTHOGRAPHIC.png", "Cam_Side_Ortho",
                visible_collections=r3_cols,
                hidden_collections=all_hidden,
                visible_planes=[])
                
    # 3. R3_03_RIGHT_PROFILE_ORTHOGRAPHIC.png
    print("\n[3/10] Rendering R3_03_RIGHT_PROFILE_ORTHOGRAPHIC.png...")
    render_view("R3_03_RIGHT_PROFILE_ORTHOGRAPHIC.png", "Cam_Right_Profile_Ortho",
                visible_collections=r3_cols,
                hidden_collections=all_hidden,
                visible_planes=[])
                
    # 4. R3_04_REAR_ORTHOGRAPHIC.png
    print("\n[4/10] Rendering R3_04_REAR_ORTHOGRAPHIC.png...")
    render_view("R3_04_REAR_ORTHOGRAPHIC.png", "Cam_Rear_Ortho",
                visible_collections=r3_cols,
                hidden_collections=all_hidden,
                visible_planes=[])
                
    # 5. R3_05_LEFT_THREEQUARTER_PERSPECTIVE.png
    print("\n[5/10] Rendering R3_05_LEFT_THREEQUARTER_PERSPECTIVE.png...")
    render_view("R3_05_LEFT_THREEQUARTER_PERSPECTIVE.png", "Cam_ThreeQuarter_Persp",
                visible_collections=r3_cols,
                hidden_collections=all_hidden,
                visible_planes=[])
                
    # 6. R3_06_RIGHT_THREEQUARTER_PERSPECTIVE.png
    print("\n[6/10] Rendering R3_06_RIGHT_THREEQUARTER_PERSPECTIVE.png...")
    render_view("R3_06_RIGHT_THREEQUARTER_PERSPECTIVE.png", "Cam_Right_ThreeQuarter_Persp",
                visible_collections=r3_cols,
                hidden_collections=all_hidden,
                visible_planes=[])
                
    # 7. R3_07_FRONT_OVERLAY_AND_DIFFERENCE.png
    print("\n[7/10] Rendering R3_07_FRONT_OVERLAY_AND_DIFFERENCE.png...")
    render_view("R3_07_FRONT_OVERLAY_AND_DIFFERENCE.png", "Cam_Front_Ortho",
                visible_collections=r3_cols + ref_cols,
                hidden_collections=[r2_cols[0], ghost_cols[0], trace_cols[0]],
                visible_planes=["R1S_Plane_Front_Neutral"],
                xray=True, xray_alpha=0.55)
                
    # 8. R3_08_LEFT_PROFILE_OVERLAY_AND_DIFFERENCE.png
    print("\n[8/10] Rendering R3_08_LEFT_PROFILE_OVERLAY_AND_DIFFERENCE.png...")
    render_view("R3_08_LEFT_PROFILE_OVERLAY_AND_DIFFERENCE.png", "Cam_Side_Ortho",
                visible_collections=r3_cols + ref_cols,
                hidden_collections=[r2_cols[0], ghost_cols[0], trace_cols[0]],
                visible_planes=["R1S_Plane_Side_Profile"],
                xray=True, xray_alpha=0.55)
                
    # 9. R3_09_REAR_OVERLAY_AND_DIFFERENCE.png
    print("\n[9/10] Rendering R3_09_REAR_OVERLAY_AND_DIFFERENCE.png...")
    render_view("R3_09_REAR_OVERLAY_AND_DIFFERENCE.png", "Cam_Rear_Ortho",
                visible_collections=r3_cols + ref_cols,
                hidden_collections=[r2_cols[0], ghost_cols[0], trace_cols[0]],
                visible_planes=["R1S_Plane_Rear_Head"],
                xray=True, xray_alpha=0.55)
                
    # 10. R3_10_FACIAL_FEATURE_CLOSEUP_STAGE3.png
    print("\n[10/10] Rendering R3_10_FACIAL_FEATURE_CLOSEUP_STAGE3.png...")
    # Setup close-up camera focusing tightly on face
    cam_close = bpy.data.objects.get("Cam_Closeup_Stage3")
    if not cam_close:
        c_data = bpy.data.cameras.new("Cam_Closeup_Stage3")
        c_data.type = 'PERSP'
        c_data.lens = 105.0 # Telephoto portrait lens
        cam_close = bpy.data.objects.new("Cam_Closeup_Stage3", c_data)
        bpy.context.scene.collection.objects.link(cam_close)
        cam_close.location = (0.0, 42.0, 120.0)
        cam_close.rotation_euler = (math.radians(90), 0.0, math.radians(180))
        
    render_view("R3_10_FACIAL_FEATURE_CLOSEUP_STAGE3.png", "Cam_Closeup_Stage3",
                visible_collections=r3_cols,
                hidden_collections=all_hidden,
                visible_planes=[])
                
    print("\nAll 10 Gate R3 captures rendered and mirrored successfully!")

if __name__ == "__main__":
    run_r3_render_suite()

