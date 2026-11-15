import bpy
import bmesh
import os
import shutil
import math
import numpy as np
from mathutils import Vector, Euler

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R3B_Reconstruction.blend"
CAPTURES_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR3B"
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def setup_workbench_settings(mode='SHADED', wireframe=False):
    """
    Configures Workbench shading parameters for high-definition anime character review.
    Modes:
      'SHADED': High-fidelity studio lighting with cavity ridge/valley and outline
      'FLAT_TEXTURE': Flat unlit texture display for reference planes
      'WIREFRAME': Pure wireframe topology inspection
    """
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_WORKBENCH'
    wb = scene.display.shading
    
    if mode == 'SHADED':
        wb.light = 'STUDIO'
        wb.color_type = 'MATERIAL'
        wb.show_cavity = True
        wb.cavity_type = 'BOTH'
        wb.cavity_ridge_factor = 1.25
        wb.cavity_valley_factor = 1.0
        wb.show_specular_highlight = True
        wb.show_object_outline = True
        wb.object_outline_color = (0.05, 0.05, 0.08)
        wb.show_xray = False
    elif mode == 'FLAT_TEXTURE':
        wb.light = 'FLAT'
        wb.color_type = 'TEXTURE'
        wb.show_cavity = False
        wb.show_specular_highlight = False
        wb.show_object_outline = False
        wb.show_xray = False
    elif mode == 'WIREFRAME':
        wb.light = 'STUDIO'
        wb.color_type = 'MATERIAL'
        wb.show_cavity = True
        wb.cavity_type = 'BOTH'
        wb.show_specular_highlight = True
        wb.show_object_outline = True
        wb.show_xray = False

def render_capture(filename, cam_name, mode='SHADED', 
                   visible_collections=None, hidden_collections=None,
                   visible_objects=None, hidden_objects=None,
                   wireframe=False, res_x=1920, res_y=1080):
    scene = bpy.context.scene
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    
    cam_obj = bpy.data.objects.get(cam_name)
    if not cam_obj:
        raise RuntimeError(f"Camera {cam_name} not found in blend file!")
    scene.camera = cam_obj
    
    setup_workbench_settings(mode=mode)
    
    # Collection visibility
    if visible_collections:
        for c_name in visible_collections:
            col = bpy.data.collections.get(c_name)
            if col:
                col.hide_render = False
                col.hide_viewport = False
                
    if hidden_collections:
        for c_name in hidden_collections:
            col = bpy.data.collections.get(c_name)
            if col:
                col.hide_render = True
                col.hide_viewport = True
                
    # Object visibility overrides
    if visible_objects:
        for o_name in visible_objects:
            obj = bpy.data.objects.get(o_name)
            if obj:
                obj.hide_render = False
                obj.hide_viewport = False
                
    if hidden_objects:
        for o_name in hidden_objects:
            obj = bpy.data.objects.get(o_name)
            if obj:
                obj.hide_render = True
                obj.hide_viewport = True
                
    # Wireframe overlay handling
    for obj in bpy.data.objects:
        if obj.type == 'MESH':
            if wireframe and not obj.name.startswith("Canon_Plane"):
                obj.show_wire = True
                obj.show_all_edges = True
            else:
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
        print(f"Artifact mirror error: {e}")
        
    return out_path

def blend_images(model_path, ref_path, out_path, alpha_ref=0.45):
    """
    Blends the clean shaded 3D model render with the 1:1 calibrated Pierrot drawing render.
    Both images share identical camera framing and resolution.
    """
    img_m = bpy.data.images.load(model_path)
    img_r = bpy.data.images.load(ref_path)
    
    w, h = img_m.size
    arr_m = np.array(img_m.pixels, dtype=np.float32).reshape((h, w, 4))
    arr_r = np.array(img_r.pixels, dtype=np.float32).reshape((h, w, 4))
    
    # 50/50 linear blend for precise silhouette & contour verification
    arr_blend = arr_m * (1.0 - alpha_ref) + arr_r * alpha_ref
    arr_blend[:, :, 3] = 1.0 # Keep alpha opaque
    
    out_img = bpy.data.images.new("Overlay_Temp", width=w, height=h, alpha=True, float_buffer=True)
    out_img.pixels.foreach_set(arr_blend.ravel())
    out_img.filepath_raw = out_path
    out_img.file_format = 'PNG'
    out_img.save()
    
    # Clean up temporary images in bpy
    bpy.data.images.remove(img_m)
    bpy.data.images.remove(img_r)
    bpy.data.images.remove(out_img)
    
    # Mirror overlay to artifact directory
    filename = os.path.basename(out_path)
    try:
        art_path = os.path.join(ARTIFACT_DIR, filename)
        shutil.copyfile(out_path, art_path)
    except Exception as e:
        print(f"Artifact mirror error for overlay {filename}: {e}")
        
    print(f"Composited 1:1 Reference Overlay: {filename}")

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

def run_r3b_render_suite():
    print("=" * 80)
    print("STARTING DCC-03 GATE R3B VISUAL EVIDENCE RENDERING SUITE")
    print("=" * 80)
    
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    
    r3b_col = ["10_RECONSTRUCTED_CHARACTER_R3B"]
    canon_col = ["09_CANON_PIERROT_REFERENCE_PLANES"]
    all_historical = [
        "01_CALIBRATED_REFERENCE_PLANES",
        "02_ANATOMICAL_DATUM_GRID",
        "04_HISTORICAL_A2R3_GHOST",
        "05_REFERENCE_TRACING_CURVES",
        "06_RECONSTRUCTED_HEAD_R2",
        "07_SILHOUETTE_LOCK_R3",
        "08_GRAPHICAL_REMEDIATION_R3A"
    ]
    
    # Detail cameras configuration
    # 1. Face close-up camera: focused on eyes, whiskers, nose, mouth (Z=119.5, Y=34.0, rot=(90, 0, 180))
    create_detail_camera("Cam_Closeup_Face", (0.0, 34.0, 119.5), (90.0, 0.0, 180.0), lens=110.0)
    
    # 2. Hair close-up camera: 3/4 high angle looking at sculpted manga locks (Z=140.0, Y=38.0, X=-15.0, rot=(72, 0, 160))
    create_detail_camera("Cam_Closeup_Hair", (-15.0, 38.0, 140.0), (72.0, 0.0, 160.0), lens=95.0)
    
    # 3. Headband detail camera: focused on curved metal plate, Leaf crest, rivets, ribbons (Z=124.5, Y=30.0, rot=(90, 0, 180))
    create_detail_camera("Cam_Closeup_Headband", (0.0, 30.0, 124.5), (90.0, 0.0, 180.0), lens=125.0)
    
    # 4. Collar detail camera: focused on continuous fleece torus, accordion folds, orange zipper (Z=107.5, Y=30.0, rot=(90, 0, 180))
    create_detail_camera("Cam_Closeup_Collar", (0.0, 30.0, 107.5), (90.0, 0.0, 180.0), lens=120.0)
    
    # Save cameras in blend
    bpy.ops.wm.save_mainfile()
    
    # -------------------------------------------------------------------------
    # CORE TURNAROUND & PERSPECTIVE VIEWS
    # -------------------------------------------------------------------------
    print("\n[1/14] Rendering R3B_01_FRONT_ORTHOGRAPHIC.png...")
    f_front = render_capture("R3B_01_FRONT_ORTHOGRAPHIC.png", "Cam_Front_Ortho",
                             mode='SHADED', visible_collections=r3b_col,
                             hidden_collections=all_historical + canon_col)
                             
    print("\n[2/14] Rendering R3B_02_LEFT_PROFILE_ORTHOGRAPHIC.png...")
    f_side = render_capture("R3B_02_LEFT_PROFILE_ORTHOGRAPHIC.png", "Cam_Side_Ortho",
                            mode='SHADED', visible_collections=r3b_col,
                            hidden_collections=all_historical + canon_col)
                            
    print("\n[3/14] Rendering R3B_03_RIGHT_PROFILE_ORTHOGRAPHIC.png...")
    render_capture("R3B_03_RIGHT_PROFILE_ORTHOGRAPHIC.png", "Cam_Right_Profile_Ortho",
                   mode='SHADED', visible_collections=r3b_col,
                   hidden_collections=all_historical + canon_col)
                   
    print("\n[4/14] Rendering R3B_04_REAR_ORTHOGRAPHIC.png...")
    f_rear = render_capture("R3B_04_REAR_ORTHOGRAPHIC.png", "Cam_Rear_Ortho",
                            mode='SHADED', visible_collections=r3b_col,
                            hidden_collections=all_historical + canon_col)
                            
    print("\n[5/14] Rendering R3B_05_LEFT_THREEQUARTER_PERSPECTIVE.png...")
    render_capture("R3B_05_LEFT_THREEQUARTER_PERSPECTIVE.png", "Cam_ThreeQuarter_Persp",
                   mode='SHADED', visible_collections=r3b_col,
                   hidden_collections=all_historical + canon_col)
                   
    print("\n[6/14] Rendering R3B_06_RIGHT_THREEQUARTER_PERSPECTIVE.png...")
    render_capture("R3B_06_RIGHT_THREEQUARTER_PERSPECTIVE.png", "Cam_Right_ThreeQuarter_Persp",
                   mode='SHADED', visible_collections=r3b_col,
                   hidden_collections=all_historical + canon_col)
                   
    # -------------------------------------------------------------------------
    # DETAIL MACRO CLOSE-UPS
    # -------------------------------------------------------------------------
    print("\n[7/14] Rendering R3B_07_FACE_CLOSEUP.png...")
    render_capture("R3B_07_FACE_CLOSEUP.png", "Cam_Closeup_Face",
                   mode='SHADED', visible_collections=r3b_col,
                   hidden_collections=all_historical + canon_col)
                   
    print("\n[8/14] Rendering R3B_08_HAIR_CONSTRUCTION_CLOSEUP.png...")
    render_capture("R3B_08_HAIR_CONSTRUCTION_CLOSEUP.png", "Cam_Closeup_Hair",
                   mode='SHADED', visible_collections=r3b_col,
                   hidden_collections=all_historical + canon_col)
                   
    print("\n[9/14] Rendering R3B_09_HEADBAND_DETAIL_CLOSEUP.png...")
    render_capture("R3B_09_HEADBAND_DETAIL_CLOSEUP.png", "Cam_Closeup_Headband",
                   mode='SHADED', visible_collections=r3b_col,
                   hidden_collections=all_historical + canon_col)
                   
    print("\n[10/14] Rendering R3B_10_COLLAR_DETAIL_CLOSEUP.png...")
    render_capture("R3B_10_COLLAR_DETAIL_CLOSEUP.png", "Cam_Closeup_Collar",
                   mode='SHADED', visible_collections=r3b_col,
                   hidden_collections=all_historical + canon_col)
                   
    # -------------------------------------------------------------------------
    # TOPOLOGY & WIREFRAME INSPECTION
    # -------------------------------------------------------------------------
    print("\n[11/14] Rendering R3B_11_WIREFRAME_TOPOLOGY_INSPECTION.png...")
    render_capture("R3B_11_WIREFRAME_TOPOLOGY_INSPECTION.png", "Cam_ThreeQuarter_Persp",
                   mode='WIREFRAME', visible_collections=r3b_col,
                   hidden_collections=all_historical + canon_col,
                   wireframe=True)
                   
    # -------------------------------------------------------------------------
    # 1:1 CANONICAL REFERENCE OVERLAYS
    # -------------------------------------------------------------------------
    print("\n[12/14] Rendering and Compositing R3B_12_FRONT_REFERENCE_OVERLAY.png...")
    # Render pure reference plane front view
    f_ref_front_raw = os.path.join(CAPTURES_DIR, "RAW_REF_FRONT.png")
    render_capture("RAW_REF_FRONT.png", "Cam_Front_Ortho",
                   mode='FLAT_TEXTURE', visible_collections=canon_col,
                   hidden_collections=all_historical + r3b_col,
                   visible_objects=["Canon_Plane_Front"],
                   hidden_objects=["Canon_Plane_Side", "Canon_Plane_Rear"])
    f_overlay_front = os.path.join(CAPTURES_DIR, "R3B_12_FRONT_REFERENCE_OVERLAY.png")
    blend_images(f_front, f_ref_front_raw, f_overlay_front, alpha_ref=0.45)
    
    print("\n[13/14] Rendering and Compositing R3B_13_LEFT_PROFILE_REFERENCE_OVERLAY.png...")
    # Render pure reference plane side view
    f_ref_side_raw = os.path.join(CAPTURES_DIR, "RAW_REF_SIDE.png")
    render_capture("RAW_REF_SIDE.png", "Cam_Side_Ortho",
                   mode='FLAT_TEXTURE', visible_collections=canon_col,
                   hidden_collections=all_historical + r3b_col,
                   visible_objects=["Canon_Plane_Side"],
                   hidden_objects=["Canon_Plane_Front", "Canon_Plane_Rear"])
    f_overlay_side = os.path.join(CAPTURES_DIR, "R3B_13_LEFT_PROFILE_REFERENCE_OVERLAY.png")
    blend_images(f_side, f_ref_side_raw, f_overlay_side, alpha_ref=0.45)
    
    print("\n[14/14] Rendering and Compositing R3B_14_REAR_REFERENCE_OVERLAY.png...")
    # Render pure reference plane rear view
    f_ref_rear_raw = os.path.join(CAPTURES_DIR, "RAW_REF_REAR.png")
    render_capture("RAW_REF_REAR.png", "Cam_Rear_Ortho",
                   mode='FLAT_TEXTURE', visible_collections=canon_col,
                   hidden_collections=all_historical + r3b_col,
                   visible_objects=["Canon_Plane_Rear"],
                   hidden_objects=["Canon_Plane_Front", "Canon_Plane_Side"])
    f_overlay_rear = os.path.join(CAPTURES_DIR, "R3B_14_REAR_REFERENCE_OVERLAY.png")
    blend_images(f_rear, f_ref_rear_raw, f_overlay_rear, alpha_ref=0.45)
    
    print("\n" + "=" * 80)
    print("ALL 14 DCC-03 GATE R3B VISUAL EVIDENCE RENDERS COMPLETED SUCCESSFULLY!")
    print("=" * 80)

if __name__ == "__main__":
    run_r3b_render_suite()

