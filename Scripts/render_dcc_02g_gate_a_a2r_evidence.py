import bpy
import os
import math
from mathutils import Euler, Vector

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_GateA_A2R_Working.blend"
CAPTURES_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC02G_GateA"
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def setup_studio():
    scene = bpy.context.scene
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.engine = 'BLENDER_WORKBENCH'
    
    wb = scene.display.shading
    wb.light = 'STUDIO'
    wb.color_type = 'SINGLE'
    wb.single_color = (0.76, 0.75, 0.74)
    wb.show_cavity = True
    wb.cavity_type = 'BOTH'
    wb.cavity_ridge_factor = 1.3
    wb.cavity_valley_factor = 1.3
    wb.show_specular_highlight = True
    
    cam_data = bpy.data.cameras.get("GateA_A2R_Cam") or bpy.data.cameras.new("GateA_A2R_Cam")
    cam_data.sensor_fit = 'VERTICAL'
    
    cam_obj = bpy.data.objects.get("GateA_A2R_CamObj")
    if not cam_obj:
        cam_obj = bpy.data.objects.new("GateA_A2R_CamObj", cam_data)
        scene.collection.objects.link(cam_obj)
        
    scene.camera = cam_obj
    
    target = bpy.data.objects.get("GateA_A2R_Target")
    if not target:
        target = bpy.data.objects.new("GateA_A2R_Target", None)
        scene.collection.objects.link(target)
    target.location = (0.0, -0.50, 118.8)
    
    return cam_obj, cam_data, target

def set_camera(cam_obj, cam_data, target, mode, loc, rot_deg=None, lens=85, ortho_scale=38.0):
    cam_data.type = mode
    cam_obj.location = loc
    cam_obj.constraints.clear()
    
    if mode == 'ORTHO':
        cam_data.ortho_scale = ortho_scale
        if rot_deg:
            cam_obj.rotation_euler = Euler((math.radians(rot_deg[0]), math.radians(rot_deg[1]), math.radians(rot_deg[2])), 'XYZ')
    else:
        cam_data.lens = lens
        tt = cam_obj.constraints.new('TRACK_TO')
        tt.target = target
        tt.track_axis = 'TRACK_NEGATIVE_Z'
        tt.up_axis = 'UP_Y'

def render_image(filename):
    scene = bpy.context.scene
    out_path = os.path.join(CAPTURES_DIR, filename)
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {out_path}")
    
    try:
        import shutil
        art_path = os.path.join(ARTIFACT_DIR, filename)
        shutil.copyfile(out_path, art_path)
    except Exception as e:
        pass

def run_render_suite():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    cam_obj, cam_data, target = setup_studio()
    
    obj_head = bpy.data.objects.get("SK_Naruto_Genin_Head_A2R")
    obj_ears = bpy.data.objects.get("SK_Naruto_Genin_Ears_A2R")
    
    center_z = 118.8
    
    # -------------------------------------------------------------
    # CLAY RENDERS (Studio Workbench Cavity)
    # -------------------------------------------------------------
    if obj_ears:
        obj_ears.hide_render = False
        
    wb = bpy.context.scene.display.shading
    wb.light = 'STUDIO'
    wb.color_type = 'SINGLE'
    wb.single_color = (0.76, 0.75, 0.74)
    wb.show_cavity = True
    
    # 01. Front Orthographic Clay
    set_camera(cam_obj, cam_data, target, 'ORTHO', (0.0, 50.0, center_z), (90.0, 0.0, 180.0), ortho_scale=38.0)
    render_image("01_Front_Orthographic_Clay.png")
    
    # 02. Rear Orthographic Clay
    set_camera(cam_obj, cam_data, target, 'ORTHO', (0.0, -50.0, center_z), (90.0, 0.0, 0.0), ortho_scale=38.0)
    render_image("02_Rear_Orthographic_Clay.png")
    
    # 03. Left Profile Clay (PRIMARY BENCHMARK)
    set_camera(cam_obj, cam_data, target, 'ORTHO', (-50.0, 0.0, center_z), (90.0, 0.0, -90.0), ortho_scale=38.0)
    render_image("03_Left_Profile_Clay.png")
    
    # 04. Right Profile Clay
    set_camera(cam_obj, cam_data, target, 'ORTHO', (50.0, 0.0, center_z), (90.0, 0.0, 90.0), ortho_scale=38.0)
    render_image("04_Right_Profile_Clay.png")
    
    # 05. Left Three-Quarter Clay (PRIMARY BENCHMARK)
    dist = 125.0
    ang = math.radians(40.0)
    set_camera(cam_obj, cam_data, target, 'PERSP', (-dist * math.sin(ang), dist * math.cos(ang), 121.5), lens=85)
    render_image("05_Left_ThreeQuarter_Clay.png")
    
    # 06. Right Three-Quarter Clay
    set_camera(cam_obj, cam_data, target, 'PERSP', (dist * math.sin(ang), dist * math.cos(ang), 121.5), lens=85)
    render_image("06_Right_ThreeQuarter_Clay.png")
    
    # 07. Facial Closeup Front
    set_camera(cam_obj, cam_data, target, 'PERSP', (0.0, 85.0, 119.5), lens=85)
    render_image("07_Facial_Closeup_Front.png")
    
    # 08. Facial Closeup Three-Quarter
    set_camera(cam_obj, cam_data, target, 'PERSP', (-55.0, 65.0, 120.5), lens=85)
    render_image("08_Facial_Closeup_ThreeQuarter.png")
    
    # -------------------------------------------------------------
    # WIREFRAME DIAGNOSTICS
    # -------------------------------------------------------------
    wb.show_xray_wireframe = True
    scene = bpy.context.scene
    # In Blender 4.2 Workbench, show wireframe via overlay or object display
    obj_head.show_wire = True
    obj_head.show_all_edges = True
    if obj_ears:
        obj_ears.show_wire = True
        
    set_camera(cam_obj, cam_data, target, 'ORTHO', (0.0, 50.0, center_z), (90.0, 0.0, 180.0), ortho_scale=38.0)
    render_image("13_Wireframe_Diagnostic_Front.png")
    
    set_camera(cam_obj, cam_data, target, 'ORTHO', (-50.0, 0.0, center_z), (90.0, 0.0, -90.0), ortho_scale=38.0)
    render_image("14_Wireframe_Diagnostic_Profile.png")
    
    obj_head.show_wire = False
    if obj_ears:
        obj_ears.show_wire = False
        
    # -------------------------------------------------------------
    # HIGH-CONTRAST SILHOUETTES
    # CRITICAL ART DIRECTION FIX: Solid Black mesh against LIGHT studio background
    # -------------------------------------------------------------
    wb.light = 'FLAT'
    wb.color_type = 'SINGLE'
    wb.single_color = (0.01, 0.01, 0.01) # Pitch black silhouette
    wb.show_cavity = False
    
    # In Blender Workbench, ensure world exists and set background color to light white
    if not scene.world:
        scene.world = bpy.data.worlds.new("StudioWorld")
    scene.world.color = (0.92, 0.92, 0.94)
    
    # 09 & 10: Cranium-Only Silhouettes (Ears HIDDEN for pure cranium outline)
    if obj_ears:
        obj_ears.hide_render = True
        
    set_camera(cam_obj, cam_data, target, 'ORTHO', (0.0, 50.0, center_z), (90.0, 0.0, 180.0), ortho_scale=38.0)
    render_image("09_Cranium_Silhouette_Front.png")
    
    set_camera(cam_obj, cam_data, target, 'ORTHO', (-50.0, 0.0, center_z), (90.0, 0.0, -90.0), ortho_scale=38.0)
    render_image("10_Cranium_Silhouette_Profile.png")
    
    # 11 & 12: Complete Head Silhouettes (Ears ACTIVE)
    if obj_ears:
        obj_ears.hide_render = False
        
    set_camera(cam_obj, cam_data, target, 'ORTHO', (0.0, 50.0, center_z), (90.0, 0.0, 180.0), ortho_scale=38.0)
    render_image("11_Complete_Silhouette_Front.png")
    
    set_camera(cam_obj, cam_data, target, 'ORTHO', (-50.0, 0.0, center_z), (90.0, 0.0, -90.0), ortho_scale=38.0)
    render_image("12_Complete_Silhouette_Profile.png")
    
    print("A2R evidence render suite completed successfully.")

if __name__ == "__main__":
    run_render_suite()
