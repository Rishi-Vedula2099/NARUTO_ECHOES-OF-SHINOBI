import bpy
import os
import shutil
import math
from mathutils import Vector

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R1R_Calibration.blend"
CAPTURES_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR1R"
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def setup_render_settings():
    scene = bpy.context.scene
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.engine = 'BLENDER_WORKBENCH'
    
    wb = scene.display.shading
    wb.light = 'FLAT'
    wb.color_type = 'TEXTURE'
    wb.show_cavity = False
    wb.show_specular_highlight = False

def render_capture(filename, cam_name, visible_objects, show_ghost=False):
    scene = bpy.context.scene
    cam_obj = bpy.data.objects.get(cam_name)
    if not cam_obj:
        print(f"ERROR: Camera {cam_name} not found!")
        return
        
    scene.camera = cam_obj
    
    # Configure object visibility
    all_planes = [
        "R1R_Plane_Front_Neutral",
        "R1R_Plane_Side_Profile",
        "R1R_Plane_Rear_Head",
        "R1R_Plane_ThreeQuarter",
        "R1R_Plane_FullBody_Turnaround"
    ]
    
    for p_name in all_planes:
        obj = bpy.data.objects.get(p_name)
        if obj:
            obj.hide_render = (p_name not in visible_objects)
            
    col_ghost = bpy.data.collections.get("04_HISTORICAL_A2R3_GHOST")
    if col_ghost:
        col_ghost.hide_render = not show_ghost
        
    out_path = os.path.join(CAPTURES_DIR, filename)
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {out_path}")
    
    # Mirror to artifact directory
    try:
        art_path = os.path.join(ARTIFACT_DIR, filename)
        shutil.copyfile(out_path, art_path)
    except Exception as e:
        print(f"Error copying to artifact: {e}")

def run_r1r_render_suite():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    setup_render_settings()
    
    # 1. R1R_FRONT_REFERENCE_ONLY.png
    print("\n[1/9] Rendering R1R_FRONT_REFERENCE_ONLY.png...")
    render_capture("R1R_FRONT_REFERENCE_ONLY.png", "Cam_Front_Ortho", ["R1R_Plane_Front_Neutral"], show_ghost=False)
    
    # 2. R1R_FRONT_MODEL_AND_REFERENCE.png
    print("\n[2/9] Rendering R1R_FRONT_MODEL_AND_REFERENCE.png...")
    render_capture("R1R_FRONT_MODEL_AND_REFERENCE.png", "Cam_Front_Ortho", ["R1R_Plane_Front_Neutral"], show_ghost=True)
    
    # 3. R1R_SIDE_REFERENCE_ONLY.png
    print("\n[3/9] Rendering R1R_SIDE_REFERENCE_ONLY.png...")
    render_capture("R1R_SIDE_REFERENCE_ONLY.png", "Cam_Side_Ortho", ["R1R_Plane_Side_Profile"], show_ghost=False)
    
    # 4. R1R_SIDE_MODEL_AND_REFERENCE.png
    print("\n[4/9] Rendering R1R_SIDE_MODEL_AND_REFERENCE.png...")
    render_capture("R1R_SIDE_MODEL_AND_REFERENCE.png", "Cam_Side_Ortho", ["R1R_Plane_Side_Profile"], show_ghost=True)
    
    # 5. R1R_REAR_REFERENCE_ONLY.png
    print("\n[5/9] Rendering R1R_REAR_REFERENCE_ONLY.png...")
    render_capture("R1R_REAR_REFERENCE_ONLY.png", "Cam_Rear_Ortho", ["R1R_Plane_Rear_Head"], show_ghost=False)
    
    # 6. R1R_REAR_MODEL_AND_REFERENCE.png
    print("\n[6/9] Rendering R1R_REAR_MODEL_AND_REFERENCE.png...")
    render_capture("R1R_REAR_MODEL_AND_REFERENCE.png", "Cam_Rear_Ortho", ["R1R_Plane_Rear_Head"], show_ghost=True)
    
    # 7. R1R_THREEQUARTER_REFERENCE_AND_MODEL.png
    print("\n[7/9] Rendering R1R_THREEQUARTER_REFERENCE_AND_MODEL.png...")
    render_capture("R1R_THREEQUARTER_REFERENCE_AND_MODEL.png", "Cam_ThreeQuarter_Persp", ["R1R_Plane_ThreeQuarter"], show_ghost=True)
    
    # 8. R1R_REFERENCE_PLANE_ORIENTATION_DIAGNOSTIC.png
    # Studio 3D overview showing planes standing upright (matching user's reference image)
    print("\n[8/9] Rendering R1R_REFERENCE_PLANE_ORIENTATION_DIAGNOSTIC.png...")
    render_capture("R1R_REFERENCE_PLANE_ORIENTATION_DIAGNOSTIC.png", "Cam_Studio_Overview", 
                   ["R1R_Plane_Front_Neutral", "R1R_Plane_Side_Profile", "R1R_Plane_Rear_Head"], show_ghost=True)
    
    # 9. R1R_CAMERA_ALIGNMENT_DIAGNOSTIC.png
    # Wide studio overview showing camera frustums, datum lines and full-body plane
    print("\n[9/9] Rendering R1R_CAMERA_ALIGNMENT_DIAGNOSTIC.png...")
    # Add a top-angle diagnostic camera to show the perpendicular sightlines
    cam_diag_data = bpy.data.cameras.new("Cam_Diag_TopAngle")
    cam_diag_data.lens = 40
    cam_diag_obj = bpy.data.objects.new("Cam_Diag_TopAngle", cam_diag_data)
    cam_diag_obj.location = (-120.0, 130.0, 190.0)
    tt = cam_diag_obj.constraints.new('TRACK_TO')
    tt.target = bpy.data.objects.get("R1R_Cam_Target")
    tt.track_axis = 'TRACK_NEGATIVE_Z'
    tt.up_axis = 'UP_Y'
    bpy.context.scene.collection.objects.link(cam_diag_obj)
    
    render_capture("R1R_CAMERA_ALIGNMENT_DIAGNOSTIC.png", "Cam_Diag_TopAngle",
                   ["R1R_Plane_Front_Neutral", "R1R_Plane_Side_Profile", "R1R_Plane_FullBody_Turnaround"], show_ghost=True)
    
    print("\n=== All 9 Base R1R Validation Captures Rendered Successfully! ===")

if __name__ == "__main__":
    run_r1r_render_suite()

