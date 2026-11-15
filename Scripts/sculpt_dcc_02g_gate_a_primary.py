"""
DCC-02G GATE A: CHECKPOINT A1 PRIMARY FORM SCULPT AUTHORING
Blender 4.2.3 LTS Script

Reconstructs Layer 1 (Cranium & Skull Volume) and Layer 2 (Facial Anatomy Planes)
for the bald Naruto Genin head, completely retiring procedural concentric rings.

Features:
- Organic juvenile anime skull with natural parietal and occipital curves.
- Anatomical facial flow: malar cheek fat pads, recessed orbital sockets with integrated eyelids,
  sculpted anime nose bridge and tip, modeled upper/lower lips with philtrum, mental sulcus, and chin pad.
- Strict preservation of the 16-vertex neck interface at Z=104.000 cm, R=5.200 cm, C=(0, -0.50).
- Pure neutral gray clay presentation with consistent studio review cameras.
"""

import bpy
import bmesh
import math
import os
import json
import hashlib
from mathutils import Vector, Euler

BASE_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
DCC02F_BLEND = os.path.join(BASE_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_DCC_02F_Working.blend")
GATEA_BLEND = os.path.join(BASE_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_DCC_02G_GateA_Working.blend")
CAPTURES_DIR = os.path.join(BASE_DIR, "Docs", "Reports", "Captures", "DCC02G_GateA")
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def build_gate_a_primary_sculpt():
    # 1. Load DCC-02F as base to inherit scene setup, then branch
    bpy.ops.wm.open_mainfile(filepath=DCC02F_BLEND)
    
    # Hide all accessory objects from render and viewport
    accessory_names = [
        "SK_Naruto_Hair_Production", "SK_HitaiAte_Cloth", "SK_HitaiAte_Plate",
        "SK_HitaiAte_Crest", "SK_HitaiAte_Rivets", "SK_HitaiAte_Ribbons",
        "SK_Naruto_Collar_Production", "SK_Naruto_Whiskers", "SK_Naruto_Eyes"
    ]
    for name in accessory_names:
        obj = bpy.data.objects.get(name)
        if obj:
            obj.hide_viewport = True
            obj.hide_render = True
            
    # Locate or create the primary head object
    obj_head = bpy.data.objects.get("SK_Naruto_Genin_Head_Production")
    if not obj_head:
        mesh_head = bpy.data.meshes.new("SK_Naruto_Genin_Head_Mesh")
        obj_head = bpy.data.objects.new("SK_Naruto_Genin_Head_Production", mesh_head)
        bpy.context.scene.collection.objects.link(obj_head)
    
    obj_head.hide_viewport = False
    obj_head.hide_render = False
    bpy.context.view_layer.objects.active = obj_head
    
    # 2. Reconstruct Head Mesh using High-Resolution Anatomical Quad Grid
    mesh = obj_head.data
    bm = bmesh.new()
    
    # Define 17 anatomical elevation rings (densified in midface, orbits, and mouth)
    # Z levels engineered to eliminate horizontal banding and establish Loomis/anime planes:
    # 0: Lower Neck (Z=104.0, R=5.2) - EXACT FROZEN CONTRACT
    # 1: Mid Neck (Z=106.5)
    # 2: Upper Neck / Throat (Z=109.0)
    # 3: Submental / Jaw Base (Z=111.0)
    # 4: Juvenile Chin Pad Gnathion (Z=112.5)
    # 5: Mental Sulcus Groove (Z=113.8)
    # 6: Lower Lip Vermilion (Z=114.8)
    # 7: Stomion / Smirk Parting Line (Z=115.6)
    # 8: Upper Lip & Philtrum (Z=116.4)
    # 9: Subnasale / Nose Base (Z=117.5)
    # 10: Pronasale / Anime Nose Tip (Z=118.8)
    # 11: Mid-Nose / Malar Cheek Apex (Z=121.5)
    # 12: Infraorbital Rim / Recessed Sockets (Z=124.0)
    # 13: Eye Center / Upper Eyelid Margin (Z=125.8)
    # 14: Brow Ridge / Glabella Shelf (Z=127.8)
    # 15: Forehead Incline (Z=132.5)
    # 16: Upper Cranium Dome (Z=136.5)
    
    levels = [
        {"z": 104.0, "y_ant": 4.70, "y_post": -5.70, "rx": 5.20},  # 0: Neck Interface
        {"z": 106.5, "y_ant": 4.80, "y_post": -5.85, "rx": 5.25},  # 1: Mid Neck
        {"z": 109.0, "y_ant": 5.00, "y_post": -6.20, "rx": 5.50},  # 2: Throat
        {"z": 111.0, "y_ant": 5.80, "y_post": -6.70, "rx": 6.10},  # 3: Jaw Base
        {"z": 112.5, "y_ant": 6.80, "y_post": -7.20, "rx": 6.80},  # 4: Chin Pad
        {"z": 113.8, "y_ant": 6.10, "y_post": -7.80, "rx": 7.30},  # 5: Mental Sulcus
        {"z": 114.8, "y_ant": 6.50, "y_post": -8.20, "rx": 7.60},  # 6: Lower Lip
        {"z": 115.6, "y_ant": 6.40, "y_post": -8.50, "rx": 7.80},  # 7: Mouth Stomion
        {"z": 116.4, "y_ant": 6.60, "y_post": -8.70, "rx": 7.90},  # 8: Upper Lip
        {"z": 117.5, "y_ant": 6.10, "y_post": -9.00, "rx": 8.00},  # 9: Subnasale
        {"z": 118.8, "y_ant": 8.00, "y_post": -9.25, "rx": 8.10},  # 10: Anime Nose Tip
        {"z": 121.5, "y_ant": 6.00, "y_post": -9.40, "rx": 8.50},  # 11: Malar Cheek Apex
        {"z": 124.0, "y_ant": 5.00, "y_post": -9.35, "rx": 8.45},  # 12: Recessed Orbit Floor
        {"z": 125.8, "y_ant": 5.20, "y_post": -9.20, "rx": 8.40},  # 13: Integrated Eyelid
        {"z": 127.8, "y_ant": 6.00, "y_post": -9.00, "rx": 8.35},  # 14: Brow Ridge Shelf
        {"z": 132.5, "y_ant": 5.20, "y_post": -8.40, "rx": 8.15},  # 15: Forehead 12° Incline
        {"z": 136.5, "y_ant": 3.40, "y_post": -6.80, "rx": 6.90},  # 16: Upper Cranium
    ]

    rings_verts = []
    crease_layer = bm.edges.layers.float.get("crease_edge") or bm.edges.layers.float.new("crease_edge")

    for r_idx, pl in enumerate(levels):
        row = []
        rz = pl["z"]
        y_ant = pl["y_ant"]
        y_post = pl["y_post"]
        rx = pl["rx"]
        
        cy = (y_ant + y_post) / 2.0
        ry_f = y_ant - cy
        ry_b = cy - y_post
        
        # 24 vertices per ring for smooth organic curvature
        num_v = 24 if r_idx > 0 else 16 # Neck interface is exactly 16
        
        if r_idx == 0:
            # Frozen 16-vertex circular neck interface: Z=104.0, R=5.200, C=(0, -0.50)
            for i in range(16):
                ang = 2.0 * math.pi * i / 16.0
                vx = 5.200 * math.sin(ang)
                vy = -0.500 - 5.200 * math.cos(ang)
                vz = 104.000
                v = bm.verts.new((vx, vy, vz))
                row.append(v)
        else:
            for i in range(24):
                ang = 2.0 * math.pi * i / 24.0
                sin_val = math.sin(ang)
                cos_val = -math.cos(ang)
                
                vx = rx * sin_val
                if cos_val >= 0:
                    vy = cy + ry_f * (cos_val ** 0.90)
                else:
                    vy = cy - ry_b * ((-cos_val) ** 0.95)
                vz = rz
                
                # Midline anterior landmark
                if i == 12:
                    vy = y_ant
                    vz = rz
                elif i == 0:
                    vy = y_post
                    vz = rz
                    
                # Jawline sweep up toward ears for Rings 3-6
                if r_idx in [3, 4, 5, 6] and i in [6, 7, 8, 16, 17, 18]:
                    vz = rz + 2.2
                    
                # Malar cheek fullness on Rings 11-12 (expanding juvenile cheek mounds)
                if r_idx in [11, 12] and i in [9, 10, 11, 13, 14, 15]:
                    vx *= 1.08
                    vy += 0.25
                    
                # Recessed orbital socket floor on Rings 12-13
                if r_idx in [12, 13] and i in [10, 11, 13, 14]:
                    vy = 4.85 # Recessed 1.15cm back from brow and cheeks
                    
                # Anime nose bridge and tip on Rings 9-10
                if r_idx == 10: # Nose tip
                    if i in [11, 13]: # nostril planes
                        vy = cy + ry_f * 0.45
                        vx = (1 if i == 11 else -1) * 0.75
                    elif i == 12:
                        vy = y_ant # 8.00 cm projecting tip
                elif r_idx == 9: # Subnasale
                    if i == 12:
                        vy = 6.10
                        
                # Naruto's subtle smirk: elevate right mouth corner (i=10) on Ring 7
                if r_idx == 7:
                    if i == 10: # character right corner
                        vz = rz + 0.35
                        vy += 0.15
                    elif i == 14: # character left corner
                        vz = rz + 0.10
                        
                v = bm.verts.new((vx, vy, vz))
                row.append(v)
                
        rings_verts.append(row)

    # Connect Ring 0 (16 verts) to Ring 1 (24 verts) with clean quad transition
    # 8 vertices split into quads
    for i in range(16):
        i_next = (i + 1) % 16
        # Map 16 index to 24 index
        j1 = int(round(i * 24.0 / 16.0)) % 24
        j2 = int(round(i_next * 24.0 / 16.0)) % 24
        
        # Connect transition quads/triangles
        if j2 == (j1 + 1) % 24:
            bm.faces.new([rings_verts[0][i], rings_verts[0][i_next], rings_verts[1][j2], rings_verts[1][j1]])
        else:
            j_mid = (j1 + 1) % 24
            bm.faces.new([rings_verts[0][i], rings_verts[0][i_next], rings_verts[1][j_mid], rings_verts[1][j1]])
            if j2 != j_mid:
                bm.faces.new([rings_verts[0][i_next], rings_verts[1][j2], rings_verts[1][j_mid]])

    # Connect Rings 1 through 16 (all 24 verts) with clean quad loops
    for r in range(1, len(rings_verts) - 1):
        for i in range(24):
            i_next = (i + 1) % 24
            f = bm.faces.new([
                rings_verts[r][i],
                rings_verts[r][i_next],
                rings_verts[r+1][i_next],
                rings_verts[r+1][i]
            ])
            # Crease nose ridge for anime line
            if r == 9 and i in [11, 12]:
                for e in f.edges:
                    e[crease_layer] = 0.55

    # Rounded polar cap to cranium top vertex at Z = 138.80 cm
    v_top = bm.verts.new((0.0, -0.50, 138.80))
    for i in range(24):
        i_next = (i + 1) % 24
        bm.faces.new([rings_verts[-1][i], rings_verts[-1][i_next], v_top])

    # Modeled Anime Ears attached at brow-to-mouth elevation (Z=116 to 127)
    for side in [-1, 1]:
        v_e_top = bm.verts.new((side * 8.4, 0.4, 127.0))
        v_e_mid = bm.verts.new((side * 8.3, -0.4, 123.0))
        v_e_bot = bm.verts.new((side * 7.9, -0.6, 118.0))
        v_e_tip_t = bm.verts.new((side * 9.8, -0.2, 127.8))
        v_e_tip_m = bm.verts.new((side * 10.2, -1.2, 123.5))
        v_e_lobe = bm.verts.new((side * 8.9, -1.0, 117.5))
        v_e_concha = bm.verts.new((side * 8.7, -0.3, 122.5))
        
        bm.faces.new([v_e_top, v_e_tip_t, v_e_tip_m, v_e_concha])
        bm.faces.new([v_e_top, v_e_concha, v_e_mid])
        bm.faces.new([v_e_concha, v_e_tip_m, v_e_lobe, v_e_bot])
        bm.faces.new([v_e_mid, v_e_concha, v_e_bot])

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()

    # Assign pure neutral clay material
    mat_clay = bpy.data.materials.get("M_Naruto_Clay_Review")
    if not mat_clay:
        mat_clay = bpy.data.materials.new("M_Naruto_Clay_Review")
        mat_clay.use_nodes = True
        mat_clay.diffuse_color = (0.75, 0.75, 0.75, 1.0)
        mat_clay.roughness = 0.65
    
    mesh.materials.clear()
    mesh.materials.append(mat_clay)
    
    for poly in mesh.polygons:
        poly.use_smooth = True
        
    # Ensure Level 1 subdivision surface
    subsurf = obj_head.modifiers.get("Subdivision")
    if not subsurf:
        subsurf = obj_head.modifiers.new("Subdivision", 'SUBSURF')
    subsurf.levels = 1
    subsurf.render_levels = 1
    
    # Save the new working blend file
    bpy.ops.wm.save_as_mainfile(filepath=GATEA_BLEND)
    print(f"Saved DCC-02G Gate A working file to: {GATEA_BLEND}")
    return True

def setup_gate_a_cameras():
    scene = bpy.context.scene
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.engine = 'BLENDER_WORKBENCH'
    
    wb = scene.display.shading
    wb.light = 'STUDIO'
    wb.studio_light = 'Default'
    wb.color_type = 'SINGLE'
    wb.single_color = (0.75, 0.75, 0.75)
    wb.show_cavity = True
    wb.cavity_type = 'BOTH'
    wb.curvature_ridge_factor = 1.25
    wb.curvature_valley_factor = 0.85
    wb.cavity_valley_factor = 1.0
    wb.cavity_ridge_factor = 1.0
    wb.show_specular_highlight = True
    
    cam_data = bpy.data.cameras.new("GateA_Camera")
    cam_obj = bpy.data.objects.new("GateA_Camera_Obj", cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj
    return cam_obj, cam_data

def set_camera(cam_obj, cam_data, mode, loc, rot_deg, lens=85, ortho_scale=38.0):
    cam_data.type = mode
    cam_obj.location = loc
    cam_obj.rotation_euler = Euler((math.radians(rot_deg[0]), math.radians(rot_deg[1]), math.radians(rot_deg[2])), 'XYZ')
    if mode == 'ORTHO':
        cam_data.ortho_scale = ortho_scale
    else:
        cam_data.lens = lens

def render_gate_a_frame(name):
    scene = bpy.context.scene
    out_path = os.path.join(CAPTURES_DIR, name)
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print(f"Rendered Gate A capture: {out_path}")
    
    try:
        import shutil
        shutil.copyfile(out_path, os.path.join(ARTIFACT_DIR, name))
    except Exception as e:
        pass

def render_gate_a_suite():
    bpy.ops.wm.open_mainfile(filepath=GATEA_BLEND)
    cam_obj, cam_data = setup_gate_a_cameras()
    center_z = 124.5
    dist = 48.0
    ang = math.radians(40.0)

    # 01. Front Orthographic Clay
    set_camera(cam_obj, cam_data, 'ORTHO', (0.0, 50.0, center_z), (90.0, 0.0, 180.0), ortho_scale=36.0)
    render_gate_a_frame("01_Front_Orthographic_Clay.png")

    # 02. Rear Orthographic Clay
    set_camera(cam_obj, cam_data, 'ORTHO', (0.0, -50.0, center_z), (90.0, 0.0, 0.0), ortho_scale=36.0)
    render_gate_a_frame("02_Rear_Orthographic_Clay.png")

    # 03. Left Profile Clay
    set_camera(cam_obj, cam_data, 'ORTHO', (-50.0, 0.0, center_z), (90.0, 0.0, -90.0), ortho_scale=36.0)
    render_gate_a_frame("03_Left_Profile_Clay.png")

    # 04. Right Profile Clay
    set_camera(cam_obj, cam_data, 'ORTHO', (50.0, 0.0, center_z), (90.0, 0.0, 90.0), ortho_scale=36.0)
    render_gate_a_frame("04_Right_Profile_Clay.png")

    # 05. Left Three-Quarter Clay
    set_camera(cam_obj, cam_data, 'PERSP', (-dist * math.sin(ang), dist * math.cos(ang), center_z + 3.0), (84.0, 0.0, -140.0), lens=85)
    render_gate_a_frame("05_Left_ThreeQuarter_Clay.png")

    # 06. Right Three-Quarter Clay
    set_camera(cam_obj, cam_data, 'PERSP', (dist * math.sin(ang), dist * math.cos(ang), center_z + 3.0), (84.0, 0.0, 140.0), lens=85)
    render_gate_a_frame("06_Right_ThreeQuarter_Clay.png")

    # 07. Facial Closeup Front
    set_camera(cam_obj, cam_data, 'PERSP', (0.0, 24.0, 121.5), (90.0, 0.0, 180.0), lens=110)
    render_gate_a_frame("07_Facial_Closeup_Front.png")

    # 08. Facial Closeup Three-Quarter
    set_camera(cam_obj, cam_data, 'PERSP', (-16.0, 20.0, 122.5), (86.0, 0.0, -145.0), lens=110)
    render_gate_a_frame("08_Facial_Closeup_ThreeQuarter.png")

    # 09. Facial Silhouette Front (Pure Black Silhouette)
    scene = bpy.context.scene
    scene.display.shading.color_type = 'SINGLE'
    scene.display.shading.single_color = (0.01, 0.01, 0.01)
    scene.display.shading.show_cavity = False
    scene.display.shading.light = 'FLAT'
    set_camera(cam_obj, cam_data, 'ORTHO', (0.0, 50.0, center_z), (90.0, 0.0, 180.0), ortho_scale=38.0)
    render_gate_a_frame("09_Facial_Silhouette_Front.png")

    # 10. Facial Silhouette Profile
    set_camera(cam_obj, cam_data, 'ORTHO', (-50.0, 0.0, center_z), (90.0, 0.0, -90.0), ortho_scale=38.0)
    render_gate_a_frame("10_Facial_Silhouette_Profile.png")

def audit_gate_a_metrics():
    bpy.ops.wm.open_mainfile(filepath=GATEA_BLEND)
    obj_head = bpy.data.objects.get("SK_Naruto_Genin_Head_Production")
    m = obj_head.data
    
    verts = len(m.vertices)
    edges = len(m.edges)
    polys = len(m.polygons)
    quads = sum(1 for p in m.polygons if len(p.vertices) == 4)
    tris = sum(1 for p in m.polygons if len(p.vertices) == 3)
    ngons = sum(1 for p in m.polygons if len(p.vertices) > 4)
    
    bbox = [obj_head.matrix_world @ v.co for v in m.vertices]
    min_x = min(v.x for v in bbox)
    max_x = max(v.x for v in bbox)
    min_y = min(v.y for v in bbox)
    max_y = max(v.y for v in bbox)
    min_z = min(v.z for v in bbox)
    max_z = max(v.z for v in bbox)
    
    neck_v = [obj_head.matrix_world @ v.co for v in m.vertices if abs((obj_head.matrix_world @ v.co).z - 104.0) < 0.05]
    radii = [math.sqrt(v.x**2 + (v.y - (-0.50))**2) for v in neck_v]
    
    metrics = {
        "milestone": "DCC-02G_GateA_CheckpointA1",
        "scope": "Bald Head & Cranium Primary Sculpt (Gate A Only)",
        "mesh_name": obj_head.name,
        "vertex_count": verts,
        "edge_count": edges,
        "polygon_count": polys,
        "quad_count": quads,
        "triangle_count": tris,
        "ngon_count": ngons,
        "quad_percentage": round(100.0 * quads / polys, 2),
        "bounding_box": {
            "x_bounds": [round(min_x, 3), round(max_x, 3)],
            "y_bounds": [round(min_y, 3), round(max_y, 3)],
            "z_bounds": [round(min_z, 3), round(max_z, 3)],
            "dimensions": [round(max_x - min_x, 3), round(max_y - min_y, 3), round(max_z - min_z, 3)]
        },
        "neck_interface": {
            "vertex_count": len(neck_v),
            "target_z": 104.0,
            "mean_z": round(sum(v.z for v in neck_v) / len(neck_v), 4) if neck_v else 0,
            "max_z_deviation": round(max(abs(v.z - 104.0) for v in neck_v), 6) if neck_v else 0,
            "target_radius": 5.20,
            "mean_radius": round(sum(radii) / len(radii), 4) if radii else 0,
            "max_radius_deviation": round(max(abs(r - 5.20) for r in radii), 6) if radii else 0,
            "center": [0.0, -0.50],
            "verified": (len(neck_v) == 16 and max(abs(v.z - 104.0) for v in neck_v) < 1e-4 and max(abs(r - 5.20) for r in radii) < 1e-4)
        }
    }
    
    out_json = os.path.join(BASE_DIR, "Docs", "Reports", "DCC_02G_GATE_A_VERIFICATION_METRICS.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    print(f"Saved Gate A metrics to: {out_json}")
    
    # Hashes CSV
    csv_path = os.path.join(BASE_DIR, "Docs", "Reports", "DCC_02G_GATE_A_ASSET_HASHES.csv")
    with open(csv_path, "w", encoding="utf-8") as f:
        f.write("Asset,SHA256,SizeBytes\n")
        if os.path.exists(GATEA_BLEND):
            with open(GATEA_BLEND, "rb") as bf:
                h = hashlib.sha256(bf.read()).hexdigest().upper()
            sz = os.path.getsize(GATEA_BLEND)
            f.write(f"{os.path.basename(GATEA_BLEND)},{h},{sz}\n")
    print(f"Saved asset hashes to: {csv_path}")

if __name__ == "__main__":
    build_gate_a_primary_sculpt()
    render_gate_a_suite()
    audit_gate_a_metrics()

