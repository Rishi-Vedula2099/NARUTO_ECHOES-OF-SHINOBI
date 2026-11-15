import bpy
import os
import shutil
import math
from mathutils import Vector

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R1S_Calibration.blend"
CAPTURES_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR1S"
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def setup_workbench_settings(xray=False):
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_WORKBENCH'
    
    wb = scene.display.shading
    wb.light = 'FLAT'
    wb.color_type = 'TEXTURE'
    wb.show_cavity = False
    wb.show_specular_highlight = False
    if xray:
        wb.show_xray = True
        wb.xray_alpha = 0.50
    else:
        wb.show_xray = False

def render_capture(filename, cam_name, visible_planes, show_ghost=False, show_datum=True, xray=False, res_x=1920, res_y=1080):
    scene = bpy.context.scene
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    
    cam_obj = bpy.data.objects.get(cam_name)
    if not cam_obj:
        print(f"ERROR: Camera {cam_name} not found!")
        return
        
    scene.camera = cam_obj
    setup_workbench_settings(xray=xray)
    
    all_planes = [
        "R1S_Plane_Front_Neutral",
        "R1S_Plane_Side_Profile",
        "R1S_Plane_Rear_Head",
        "R1S_Plane_ThreeQuarter",
        "R1S_Plane_FullBody_Turnaround"
    ]
    
    for p_name in all_planes:
        obj = bpy.data.objects.get(p_name)
        if obj:
            obj.hide_render = (p_name not in visible_planes)
            
    col_ghost = bpy.data.collections.get("04_HISTORICAL_A2R3_GHOST")
    if col_ghost:
        col_ghost.hide_render = not show_ghost
        
    col_datum = bpy.data.collections.get("02_ANATOMICAL_DATUM_GRID")
    if col_datum:
        col_datum.hide_render = not show_datum
        
    out_path = os.path.join(CAPTURES_DIR, filename)
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {out_path} ({res_x}x{res_y})")
    
    # Mirror to artifact directory
    try:
        art_path = os.path.join(ARTIFACT_DIR, filename)
        shutil.copyfile(out_path, art_path)
    except Exception as e:
        print(f"Error copying to artifact: {e}")

def run_r1s_render_suite():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    
    # 1. R1S_01_FRONT_REFERENCE_ONLY.png
    print("\n[1/9] Rendering R1S_01_FRONT_REFERENCE_ONLY.png...")
    render_capture("R1S_01_FRONT_REFERENCE_ONLY.png", "Cam_Front_Ortho", 
                   ["R1S_Plane_Front_Neutral"], show_ghost=False, show_datum=True, xray=False)
    
    # 2. R1S_02_FRONT_MODEL_AND_REFERENCE.png (50% Translucent Clay + Wireframe Overlay)
    print("\n[2/9] Rendering R1S_02_FRONT_MODEL_AND_REFERENCE.png...")
    render_capture("R1S_02_FRONT_MODEL_AND_REFERENCE.png", "Cam_Front_Ortho", 
                   ["R1S_Plane_Front_Neutral"], show_ghost=True, show_datum=True, xray=True)
    
    # 3. R1S_03_SIDE_REFERENCE_ONLY.png
    print("\n[3/9] Rendering R1S_03_SIDE_REFERENCE_ONLY.png...")
    render_capture("R1S_03_SIDE_REFERENCE_ONLY.png", "Cam_Side_Ortho", 
                   ["R1S_Plane_Side_Profile"], show_ghost=False, show_datum=True, xray=False)
    
    # 4. R1S_04_SIDE_MODEL_AND_REFERENCE.png
    print("\n[4/9] Rendering R1S_04_SIDE_MODEL_AND_REFERENCE.png...")
    render_capture("R1S_04_SIDE_MODEL_AND_REFERENCE.png", "Cam_Side_Ortho", 
                   ["R1S_Plane_Side_Profile"], show_ghost=True, show_datum=True, xray=True)
    
    # 5. R1S_05_REAR_REFERENCE_ONLY.png
    print("\n[5/9] Rendering R1S_05_REAR_REFERENCE_ONLY.png...")
    render_capture("R1S_05_REAR_REFERENCE_ONLY.png", "Cam_Rear_Ortho", 
                   ["R1S_Plane_Rear_Head"], show_ghost=False, show_datum=True, xray=False)
    
    # 6. R1S_06_REAR_MODEL_AND_REFERENCE.png
    print("\n[6/9] Rendering R1S_06_REAR_MODEL_AND_REFERENCE.png...")
    render_capture("R1S_06_REAR_MODEL_AND_REFERENCE.png", "Cam_Rear_Ortho", 
                   ["R1S_Plane_Rear_Head"], show_ghost=True, show_datum=True, xray=True)
    
    # 7. R1S_07_THREEQUARTER_REFERENCE_AND_MODEL.png
    print("\n[7/9] Rendering R1S_07_THREEQUARTER_REFERENCE_AND_MODEL.png...")
    render_capture("R1S_07_THREEQUARTER_REFERENCE_AND_MODEL.png", "Cam_ThreeQuarter_Persp", 
                   ["R1S_Plane_ThreeQuarter"], show_ghost=True, show_datum=True, xray=False)
    
    # 8. R1S_08_LANDMARK_REGISTRATION_DIAGRAM.png
    print("\n[8/9] Rendering R1S_08_LANDMARK_REGISTRATION_DIAGRAM.png...")
    render_capture("R1S_08_LANDMARK_REGISTRATION_DIAGRAM.png", "Cam_Front_Ortho", 
                   ["R1S_Plane_Front_Neutral"], show_ghost=True, show_datum=True, xray=True)
    
    # 9. R1S_09_SHARED_COORDINATE_CAMERA_CALIBRATION.png
    print("\n[9/9] Rendering R1S_09_SHARED_COORDINATE_CAMERA_CALIBRATION.png...")
    render_capture("R1S_09_SHARED_COORDINATE_CAMERA_CALIBRATION.png", "Cam_Studio_Overview", 
                   ["R1S_Plane_Front_Neutral", "R1S_Plane_Side_Profile", "R1S_Plane_Rear_Head"], 
                   show_ghost=True, show_datum=True, xray=False)
    
    print("\nAll 9 view captures successfully rendered!")

if __name__ == "__main__":
    run_r1s_render_suite()

