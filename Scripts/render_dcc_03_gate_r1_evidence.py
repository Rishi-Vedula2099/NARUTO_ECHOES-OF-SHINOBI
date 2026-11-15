import bpy
import os
import shutil
import math

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_RefFirst_Setup.blend"
CAPTURES_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR1"
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def setup_render_engine():
    scene = bpy.context.scene
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.engine = 'BLENDER_WORKBENCH'
    wb = scene.display.shading
    wb.light = 'FLAT'
    wb.color_type = 'TEXTURE'
    wb.show_cavity = False
    wb.show_specular_highlight = False

def render_view(cam_name, out_filename, hide_ghost=True, hide_fullbody=True):
    scene = bpy.context.scene
    cam_obj = bpy.data.objects.get(cam_name)
    if not cam_obj:
        print(f"ERROR: Camera {cam_name} not found!")
        return
        
    scene.camera = cam_obj
    
    # Toggle visibility
    col_ghost = bpy.data.collections.get("04_HISTORICAL_A2R3_GHOST")
    if col_ghost:
        col_ghost.hide_render = hide_ghost
        
    plane_full = bpy.data.objects.get("Ref_Plane_FullBody_Turnaround")
    if plane_full:
        plane_full.hide_render = hide_fullbody
        
    out_path = os.path.join(CAPTURES_DIR, out_filename)
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {out_path}")
    
    # Copy to artifact directory
    try:
        art_path = os.path.join(ARTIFACT_DIR, f"GATE_R1_{out_filename}")
        shutil.copyfile(out_path, art_path)
    except Exception as e:
        print(f"Error copying to artifact: {e}")

def run_gate_r1_renders():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    setup_render_engine()
    
    # 01. Front Calibrated Reference View
    render_view("Cam_Front_Ortho", "01_Front_Calibrated_Plane.png", hide_ghost=True, hide_fullbody=True)
    
    # 02. Side Profile Calibrated Reference View
    render_view("Cam_Side_Ortho", "02_Side_Calibrated_Plane.png", hide_ghost=True, hide_fullbody=True)
    
    # 03. Rear Calibrated Reference View
    render_view("Cam_Rear_Ortho", "03_Rear_Calibrated_Plane.png", hide_ghost=True, hide_fullbody=True)
    
    # 04. Three-Quarter Perspective Viewport
    render_view("Cam_ThreeQuarter_Persp", "04_ThreeQuarter_Viewport_Setup.png", hide_ghost=True, hide_fullbody=True)
    
    # 05. Full Studio 3D Spatial Overview
    render_view("Cam_Studio_Overview", "05_Studio_Overview_3D.png", hide_ghost=True, hide_fullbody=False)
    
    # 06. Full-Body Turnaround Calibration
    render_view("Cam_FullBody_Front", "06_FullBody_Turnaround_Calibration.png", hide_ghost=True, hide_fullbody=False)
    
    # 07. A2R3 Comparison Ghost Discrepancy Audit (Front)
    render_view("Cam_Front_Ortho", "07_A2R3_Ghost_Discrepancy_Front.png", hide_ghost=False, hide_fullbody=True)
    
    # 08. A2R3 Comparison Ghost Discrepancy Audit (Profile)
    render_view("Cam_Side_Ortho", "08_A2R3_Ghost_Discrepancy_Profile.png", hide_ghost=False, hide_fullbody=True)
    
    print("\n=== GATE R1 Evidence Renders Completed Successfully! ===")

if __name__ == "__main__":
    run_gate_r1_renders()
