"""
PHASE DCC-02F: EVIDENCE RENDERING & METRIC AUDIT
Renders 10 required camera profiles in Workbench/Eevee and generates verification metrics:
1. DCC02F_Head_Front.png (Front Orthographic, Shaded)
2. DCC02F_Head_Profile.png (Side Profile Orthographic, Shaded)
3. DCC02F_Head_ThreeQuarter.png (Three-Quarter Perspective, Shaded)
4. DCC02F_Head_Rear.png (Rear Perspective, Shaded)
5. DCC02F_Head_Closeup.png (Macro Face Framing, Shaded)
6. DCC02F_Head_Distance_Silhouette.png (Gameplay Distance Silhouette)
7. DCC02F_Head_Wireframe.png (Wireframe Diagnostic)
8. DCC02F_Neck_Interface_Diagnostic.png (Bottom Neck Ring Verification)
9. DCC02F_Clay_Front.png (Neutral Gray Clay Front)
10. DCC02F_Clay_Profile.png (Neutral Gray Clay Profile)
11. DCC02F_Clay_ThreeQuarter.png (Neutral Gray Clay 3/4)
"""

import bpy
import bmesh
import math
import os
import json
import hashlib
from mathutils import Vector, Euler

BASE_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
BLEND_FILE = os.path.join(BASE_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_DCC_02F_Working.blend")
GLB_FILE = os.path.join(BASE_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_DCC_02F_QuadHead.glb")
CAPTURES_DIR = os.path.join(BASE_DIR, "Docs", "Reports", "Captures", "DCC02F")
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def setup_camera_and_lighting():
    scene = bpy.context.scene
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.engine = 'BLENDER_WORKBENCH'
    
    # Workbench settings for crisp stylized anime studio review
    wb = scene.display.shading
    wb.light = 'STUDIO'
    wb.studio_light = 'Default'
    wb.color_type = 'MATERIAL'
    wb.show_cavity = True
    wb.cavity_type = 'BOTH'
    wb.curvature_ridge_factor = 1.2
    wb.curvature_valley_factor = 0.8
    wb.cavity_valley_factor = 1.0
    wb.cavity_ridge_factor = 1.0
    wb.show_specular_highlight = True
    
    # Camera
    cam_data = bpy.data.cameras.new("DCC_Camera")
    cam_obj = bpy.data.objects.new("DCC_Camera_Obj", cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj
    return cam_obj, cam_data

def set_camera_view(cam_obj, cam_data, mode, loc, rot_deg, lens=85, ortho_scale=38.0):
    cam_data.type = mode
    cam_obj.location = loc
    cam_obj.rotation_euler = Euler((math.radians(rot_deg[0]), math.radians(rot_deg[1]), math.radians(rot_deg[2])), 'XYZ')
    if mode == 'ORTHO':
        cam_data.ortho_scale = ortho_scale
    else:
        cam_data.lens = lens

def render_frame(output_name):
    scene = bpy.context.scene
    out_path = os.path.join(CAPTURES_DIR, output_name)
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {out_path}")
    
    # Also copy to artifact dir for direct preview
    art_path = os.path.join(ARTIFACT_DIR, output_name)
    try:
        import shutil
        shutil.copyfile(out_path, art_path)
    except Exception as e:
        print(f"Artifact copy warning: {e}")

def run_render_suite():
    bpy.ops.wm.open_mainfile(filepath=BLEND_FILE)
    scene = bpy.context.scene
    
    cam_obj, cam_data = setup_camera_and_lighting()
    center_z = 125.0 # facial center height
    
    # -------------------------------------------------------------------------
    # 1. SHADED ANIME MATERIAL RENDERS
    # -------------------------------------------------------------------------
    scene.display.shading.color_type = 'MATERIAL'
    
    # 1A. Front Orthographic
    set_camera_view(cam_obj, cam_data, 'ORTHO', (0.0, 50.0, center_z), (90.0, 0.0, 180.0), ortho_scale=38.0)
    render_frame("DCC02F_Head_Front.png")
    
    # 1B. Side Profile Orthographic (Left Lateral)
    set_camera_view(cam_obj, cam_data, 'ORTHO', (-50.0, 0.0, center_z), (90.0, 0.0, -90.0), ortho_scale=38.0)
    render_frame("DCC02F_Head_Profile.png")
    
    # 1C. Three-Quarter Perspective (Front-Left)
    dist = 45.0
    ang = math.radians(40.0)
    set_camera_view(cam_obj, cam_data, 'PERSP', (-dist * math.sin(ang), dist * math.cos(ang), center_z + 4.0), (84.0, 0.0, -140.0), lens=85)
    render_frame("DCC02F_Head_ThreeQuarter.png")
    
    # 1D. Rear Perspective
    set_camera_view(cam_obj, cam_data, 'PERSP', (0.0, -50.0, center_z + 2.0), (92.0, 0.0, 0.0), lens=85)
    render_frame("DCC02F_Head_Rear.png")
    
    # 1E. Close-Up Facial Framing
    set_camera_view(cam_obj, cam_data, 'PERSP', (-4.0, 24.0, 122.0), (88.0, 0.0, -170.0), lens=105)
    render_frame("DCC02F_Head_Closeup.png")
    
    # 1F. Gameplay Distance Silhouette
    set_camera_view(cam_obj, cam_data, 'PERSP', (0.0, 160.0, center_z + 10.0), (86.0, 0.0, 180.0), lens=50)
    render_frame("DCC02F_Head_Distance_Silhouette.png")
    
    # -------------------------------------------------------------------------
    # 2. NEUTRAL GRAY CLAY RENDERS (Single-Color Sculptural Review)
    # -------------------------------------------------------------------------
    scene.display.shading.color_type = 'SINGLE'
    scene.display.shading.single_color = (0.75, 0.75, 0.75)
    
    # 2A. Neutral Clay Front
    set_camera_view(cam_obj, cam_data, 'ORTHO', (0.0, 50.0, center_z), (90.0, 0.0, 180.0), ortho_scale=38.0)
    render_frame("DCC02F_Clay_Front.png")
    
    # 2B. Neutral Clay Profile
    set_camera_view(cam_obj, cam_data, 'ORTHO', (-50.0, 0.0, center_z), (90.0, 0.0, -90.0), ortho_scale=38.0)
    render_frame("DCC02F_Clay_Profile.png")
    
    # 2C. Neutral Clay Three-Quarter
    set_camera_view(cam_obj, cam_data, 'PERSP', (-dist * math.sin(ang), dist * math.cos(ang), center_z + 4.0), (84.0, 0.0, -140.0), lens=85)
    render_frame("DCC02F_Clay_ThreeQuarter.png")
    
    # -------------------------------------------------------------------------
    # 3. TECHNICAL WIREFRAME & NECK INTERFACE
    # -------------------------------------------------------------------------
    scene.display.shading.color_type = 'MATERIAL'
    scene.display.shading.show_xray_wireframe = True
    
    # 3A. Wireframe Diagnostic
    set_camera_view(cam_obj, cam_data, 'PERSP', (-dist * math.sin(ang), dist * math.cos(ang), center_z + 4.0), (84.0, 0.0, -140.0), lens=85)
    render_frame("DCC02F_Head_Wireframe.png")
    
    scene.display.shading.show_xray_wireframe = False
    
    # 3B. Neck Interface Diagnostic (Looking directly up at bottom rim Z=104)
    set_camera_view(cam_obj, cam_data, 'ORTHO', (0.0, -0.5, 80.0), (0.0, 0.0, 0.0), ortho_scale=22.0)
    render_frame("DCC02F_Neck_Interface_Diagnostic.png")

def audit_metrics():
    bpy.ops.wm.open_mainfile(filepath=BLEND_FILE)
    
    metrics = {
        "milestone": "DCC-02F",
        "objects": {},
        "totals": {
            "vertices": 0,
            "edges": 0,
            "polygons": 0,
            "quads": 0,
            "tris": 0,
            "ngons": 0
        },
        "neck_interface": {
            "target_z": 104.0,
            "target_radius": 5.2,
            "vertex_count": 0,
            "mean_z": 0.0,
            "max_z_deviation": 0.0,
            "mean_radius": 0.0,
            "max_radius_deviation": 0.0,
            "verified": False
        },
        "shape_keys": {}
    }
    
    for obj in bpy.data.objects:
        if obj.type == 'MESH':
            m = obj.data
            verts = len(m.vertices)
            edges = len(m.edges)
            polys = len(m.polygons)
            quads = sum(1 for p in m.polygons if len(p.vertices) == 4)
            tris = sum(1 for p in m.polygons if len(p.vertices) == 3)
            ngons = sum(1 for p in m.polygons if len(p.vertices) > 4)
            
            bbox = [obj.matrix_world @ v.co for v in m.vertices]
            min_x = min(v.x for v in bbox) if bbox else 0
            max_x = max(v.x for v in bbox) if bbox else 0
            min_y = min(v.y for v in bbox) if bbox else 0
            max_y = max(v.y for v in bbox) if bbox else 0
            min_z = min(v.z for v in bbox) if bbox else 0
            max_z = max(v.z for v in bbox) if bbox else 0
            
            sk_names = [kb.name for kb in m.shape_keys.key_blocks] if m.shape_keys else []
            
            metrics["objects"][obj.name] = {
                "vertices": verts,
                "edges": edges,
                "polygons": polys,
                "quads": quads,
                "triangles": tris,
                "ngons": ngons,
                "bounds": {
                    "min": [round(min_x, 3), round(min_y, 3), round(min_z, 3)],
                    "max": [round(max_x, 3), round(max_y, 3), round(max_z, 3)],
                    "dim": [round(max_x - min_x, 3), round(max_y - min_y, 3), round(max_z - min_z, 3)]
                },
                "materials": [mat.name for mat in m.materials if mat],
                "shape_keys": sk_names
            }
            
            metrics["totals"]["vertices"] += verts
            metrics["totals"]["edges"] += edges
            metrics["totals"]["polygons"] += polys
            metrics["totals"]["quads"] += quads
            metrics["totals"]["tris"] += tris
            metrics["totals"]["ngons"] += ngons
            
            if obj.name == "SK_Naruto_Genin_Head_Production":
                metrics["shape_keys"] = sk_names
                neck_v = []
                for v in m.vertices:
                    wco = obj.matrix_world @ v.co
                    if abs(wco.z - 104.0) < 0.05:
                        neck_v.append(wco)
                metrics["neck_interface"]["vertex_count"] = len(neck_v)
                if neck_v:
                    zs = [v.z for v in neck_v]
                    mean_z = sum(zs) / len(zs)
                    max_z_dev = max(abs(z - 104.0) for z in zs)
                    
                    # Radius from center (0.0, -0.50)
                    radii = [math.sqrt(v.x**2 + (v.y - (-0.50))**2) for v in neck_v]
                    mean_r = sum(radii) / len(radii)
                    max_r_dev = max(abs(r - 5.20) for r in radii)
                    
                    metrics["neck_interface"]["mean_z"] = round(mean_z, 4)
                    metrics["neck_interface"]["max_z_deviation"] = round(max_z_dev, 6)
                    metrics["neck_interface"]["mean_radius"] = round(mean_r, 4)
                    metrics["neck_interface"]["max_radius_deviation"] = round(max_r_dev, 6)
                    metrics["neck_interface"]["verified"] = (len(neck_v) == 16 and max_z_dev < 1e-4 and max_r_dev < 1e-4)

    # Save metrics JSON
    metrics_path = os.path.join(BASE_DIR, "Docs", "Reports", "DCC_02F_VERIFICATION_METRICS.json")
    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    print(f"Saved verification metrics to: {metrics_path}")
    
    # Hashes CSV
    csv_path = os.path.join(BASE_DIR, "Docs", "Reports", "DCC_02F_ASSET_HASHES.csv")
    with open(csv_path, "w", encoding="utf-8") as f:
        f.write("Asset,SHA256,SizeBytes\n")
        for p in [BLEND_FILE, GLB_FILE]:
            if os.path.exists(p):
                with open(p, "rb") as bf:
                    h = hashlib.sha256(bf.read()).hexdigest().upper()
                sz = os.path.getsize(p)
                f.write(f"{os.path.basename(p)},{h},{sz}\n")
    print(f"Saved asset hashes to: {csv_path}")

if __name__ == "__main__":
    run_render_suite()
    audit_metrics()

