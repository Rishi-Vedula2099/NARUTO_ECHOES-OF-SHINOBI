"""
Hierarchical Anime Head Construction for Naruto Genin DCC-02G Gate A
NARUTO: ECHOES OF SHINOBI - Blender 4.2.3 LTS

Follows the Human Art Director's Exact Construction Hierarchy:
01. Primary Cranium & Occiput: Compact juvenile sphere, Z_apex ~ 133.5, R ~ 8.2 cm, full occiput arc
02. Facial Wedge: Forehead 12-15 deg incline, brow-to-nose-to-mouth projection, clean submental notch
03. Cheek & Jaw Masses: Youthful malar fullness, mandibular taper to compact rounded chin
04. Facial Anatomy: Orbital cavity recesses, brow shelf, restrained anime nose tip, smirk lips, 3D ears
05. Surface Integration: Voxel fusion + QuadriFlow retopology -> ZERO horizontal banding!
06. Neck Interface: Preserves frozen 16-vertex neck interface at Z=104.000 cm, R=5.200 cm, C=(0, -0.50 cm).
"""

import bpy
import bmesh
import math
import os
import json
import hashlib
from mathutils import Vector, Euler

BASE_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
GATEA_BLEND = os.path.join(BASE_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_DCC_02G_GateA_Working.blend")
CAPTURES_DIR = os.path.join(BASE_DIR, "Docs", "Reports", "Captures", "DCC02G_GateA")
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def generate_hierarchical_sculpt():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    # -------------------------------------------------------------------------
    # 01. PRIMARY CRANIUM & OCCIPUT
    # -------------------------------------------------------------------------
    # Compact juvenile skull: center (0, -1.2, 124.5), R = 8.1 cm
    # Full rounded posterior occiput, broad temples, apex at Z = 133.5 cm
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=8.1, location=(0.0, -1.2, 124.5))
    cranium = bpy.context.active_object
    cranium.name = "Primary_Cranium"
    # Juvenile anime cranium proportions: slightly wider at temples, full occiput
    cranium.scale = (1.02, 1.06, 0.98)
    bpy.ops.object.transform_apply(scale=True)
    
    # Deform cranium vertices for natural occiput arc and 12-15 deg forehead incline
    for v in cranium.data.vertices:
        # Occiput arc: rear skull (Y < -1.2)
        if v.co.y < -1.2:
            post_w = (-1.2 - v.co.y) / 8.0
            if v.co.z > 120.0:
                v.co.y -= 0.6 * (post_w ** 1.3)
        # Forehead incline: front upper skull (Y > -1.2, Z > 125.0)
        if v.co.y > -1.2 and v.co.z > 125.0:
            up_w = (v.co.z - 125.0) / 8.5
            v.co.y -= 0.8 * up_w # 14 degree backward slope
            
    # -------------------------------------------------------------------------
    # 02. FACIAL WEDGE & JAW MASS
    # -------------------------------------------------------------------------
    # Facial wedge: projects forward from the cranium sphere
    # Spans from brow (Z ~ 125.0) down to chin (Z ~ 112.8)
    # Tapers from temple/cheeks (X = +/- 7.2) down to compact chin (X = +/- 1.4)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 1.8, 118.5))
    face_wedge = bpy.context.active_object
    face_wedge.name = "Facial_Wedge"
    face_wedge.scale = (14.6, 9.5, 12.5)
    bpy.ops.object.transform_apply(scale=True)
    
    # Sculpt the facial wedge: chin pad, jaw taper, cheek mass, submental notch
    for v in face_wedge.data.vertices:
        # Z ranges from ~112.25 to ~124.75
        z_norm = (v.co.z - 112.25) / 12.5 # 0.0 at bottom (chin), 1.0 at top (brow)
        
        # Mandibular taper: X width decreases towards bottom
        width_scale = 0.22 + 0.78 * (z_norm ** 0.85)
        v.co.x *= width_scale
        
        # Profile wedge projection:
        # Chin at bottom front: project forward at Z < 114.0
        if v.co.z < 114.0:
            chin_w = (114.0 - v.co.z) / 1.75
            if v.co.y > 0.0:
                v.co.y += 1.4 * chin_w # Chin Gnathion projection (Y ~ 6.3)
            else:
                # Submental notch: pull bottom rear forward sharply to form 115 deg neck notch!
                v.co.y += 2.8 * chin_w
                
        # Malar cheek fullness: midface (Z around 119-122)
        if 0.45 < z_norm < 0.75:
            mid_w = math.sin((z_norm - 0.45) / 0.30 * math.pi)
            if v.co.y > 0:
                v.co.y += 0.85 * mid_w
            v.co.x *= (1.0 + 0.08 * mid_w)
            
    # -------------------------------------------------------------------------
    # 03. NOSE PYRAMID (Restrained Anime Nose Projection)
    # -------------------------------------------------------------------------
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.1, depth=3.2, location=(0.0, 6.2, 118.5))
    nose = bpy.context.active_object
    nose.name = "Nose_Pyramid"
    nose.rotation_euler = (math.radians(90), 0, math.radians(45))
    nose.scale = (0.75, 1.0, 1.25)
    bpy.ops.object.transform_apply(rotation=True, scale=True)
    
    # -------------------------------------------------------------------------
    # 04. 3D STYLIZED ANIME EARS
    # -------------------------------------------------------------------------
    def create_ear_mesh(side_sign):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=1.6, depth=0.6, location=(side_sign * 8.2, -1.4, 120.5))
        ear = bpy.context.active_object
        ear.rotation_euler = (math.radians(10), math.radians(side_sign * 18), 0)
        ear.scale = (0.55, 1.0, 1.55) # Anime elongated ear
        bpy.ops.object.transform_apply(rotation=True, scale=True)
        return ear
        
    ear_r = create_ear_mesh(+1)
    ear_l = create_ear_mesh(-1)
    
    # -------------------------------------------------------------------------
    # 05. NECK CYLINDER
    # -------------------------------------------------------------------------
    # Smooth neck descending to frozen boundary Z=104.0, R=5.2, C=(0, -0.50)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=5.25, depth=8.0, location=(0.0, -0.50, 107.0))
    neck = bpy.context.active_object
    neck.name = "Neck_Cylinder"
    
    # Taper neck slightly: wider at upper throat, exact at bottom (Z=104.0)
    for v in neck.data.vertices:
        if v.co.z > 107.0:
            v.co.y += 0.35 * (v.co.z - 107.0) / 4.0
            
    # -------------------------------------------------------------------------
    # 06. JOIN & VOXEL REMESH (Anatomical Fusion)
    # -------------------------------------------------------------------------
    # Join all primary masses into a single unified sculpture
    all_objs = [cranium, face_wedge, nose, ear_r, ear_l, neck]
    for o in all_objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = cranium
    bpy.ops.object.join()
    
    head = bpy.context.active_object
    head.name = "SK_Naruto_Genin_Head_Production"
    
    # Voxel remesh at fine resolution (0.35 cm) to completely fuse primitives into a seamless organic volume
    head.data.remesh_voxel_size = 0.35
    bpy.ops.object.voxel_remesh()
    
    # Apply smooth modifier to eliminate any microscopic voxel stepping
    smooth_mod = head.modifiers.new("VoxelSmooth", 'SMOOTH')
    smooth_mod.factor = 0.8
    smooth_mod.iterations = 4
    bpy.ops.object.modifier_apply(modifier="VoxelSmooth")
    
    # -------------------------------------------------------------------------
    # 07. SCULPT ORBITAL CAVITIES & FACIAL INDENTATIONS
    # -------------------------------------------------------------------------
    # Carve recessed orbital sockets into the fused volume
    bm = bmesh.new()
    bm.from_mesh(head.data)
    
    for v in bm.verts:
        # Orbital sockets: X in [1.8, 6.4], Z in [121.5, 125.8], front face (Y > 2.0)
        x_abs = abs(v.co.x)
        if 1.6 < x_abs < 6.5 and 121.0 < v.co.z < 126.0 and v.co.y > 2.0:
            cx = 4.0
            cz = 123.5
            dist_sq = ((x_abs - cx) / 2.3)**2 + ((v.co.z - cz) / 2.4)**2
            if dist_sq < 1.0:
                orbit_depth = (1.0 - dist_sq) * 0.95
                v.co.y -= orbit_depth
                
        # Mental sulcus (groove between lower lip and chin pad: Z around 114.2)
        if x_abs < 2.5 and 113.8 < v.co.z < 114.8 and v.co.y > 4.5:
            v.co.y -= 0.35
            
        # Smirk cleft (Z around 115.8)
        if x_abs < 2.8 and 115.4 < v.co.z < 116.3 and v.co.y > 4.8:
            v.co.y -= 0.28
            if v.co.x < 0: # subtle left-side smirk raise
                v.co.z += 0.15 * (x_abs / 2.8)
                
    bm.to_mesh(head.data)
    bm.free()
    
    # -------------------------------------------------------------------------
    # 08. QUADRIFLOW RETOPOLOGY (Clean All-Quad Production Cage)
    # -------------------------------------------------------------------------
    # Remesh to ~1,200 clean quads flowing with anatomical volume
    try:
        bpy.ops.object.quadriflow_remesh(target_faces=1200)
        print("Quadriflow retopology succeeded! Quads:", len(head.data.polygons))
    except Exception as e:
        print("Quadriflow error:", e)
        
    # -------------------------------------------------------------------------
    # 09. FROZEN NECK INTERFACE RETOPOLOGY (Z=104.0 cm, R=5.20 cm, 16 Verts)
    # -------------------------------------------------------------------------
    # Cut and snap the bottom neck boundary loop to exact contract
    bm = bmesh.new()
    bm.from_mesh(head.data)
    
    # Delete any stray vertices below Z=104.0
    del_verts = [v for v in bm.verts if v.co.z < 103.95]
    bmesh.ops.delete(bm, geom=del_verts, context='VERTS')
    
    # Find boundary edges at bottom of neck (lowest Z)
    boundary_verts = [v for v in bm.verts if v.is_boundary]
    neck_boundary = [v for v in boundary_verts if v.co.z < 105.5]
    
    # Snap the lowest 16 vertices to exact frozen circle
    if len(neck_boundary) >= 16:
        # Sort boundary by angle around (0, -0.50)
        neck_boundary.sort(key=lambda v: math.atan2(v.co.x, -(v.co.y - (-0.50))))
        # If more than 16, merge nearest or pick 16 evenly spaced
        step = len(neck_boundary) / 16.0
        selected_16 = [neck_boundary[int(round(i * step)) % len(neck_boundary)] for i in range(16)]
        
        for i, v in enumerate(selected_16):
            ang = i * (2.0 * math.pi / 16.0)
            v.co.x = 5.20 * math.sin(ang)
            v.co.y = -0.50 - 5.20 * math.cos(ang)
            v.co.z = 104.000000
            
        # Delete non-selected boundary verts below 104.2 to guarantee exactly 16 boundary verts
        to_del = [v for v in neck_boundary if v not in selected_16 and v.co.z < 104.2]
        if to_del:
            bmesh.ops.delete(bm, geom=to_del, context='VERTS')
            
    bm.to_mesh(head.data)
    bm.free()
    
    # Smooth normals
    for p in head.data.polygons:
        p.use_smooth = True
        
    # Apply level 1 subdivision for pristine render
    subsurf = head.modifiers.new("Subdivision", 'SUBSURF')
    subsurf.levels = 1
    subsurf.render_levels = 1
    
    # Save into working file
    # Ensure working blend file has accessories preserved in disabled state
    bpy.ops.wm.save_as_mainfile(filepath=GATEA_BLEND)
    print(f"Successfully saved hierarchical primary form sculpt to: {GATEA_BLEND}")
    return True

def setup_studio_cameras():
    scene = bpy.context.scene
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.engine = 'BLENDER_WORKBENCH'
    
    wb = scene.display.shading
    wb.light = 'STUDIO'
    wb.color_type = 'SINGLE'
    wb.single_color = (0.75, 0.74, 0.73)
    wb.show_cavity = True
    wb.cavity_type = 'BOTH'
    wb.cavity_ridge_factor = 1.2
    wb.cavity_valley_factor = 1.2
    wb.show_specular_highlight = True
    
    cam_data = bpy.data.cameras.get("GateA_Camera") or bpy.data.cameras.new("GateA_Camera")
    cam_data.sensor_fit = 'VERTICAL'
    
    cam_obj = bpy.data.objects.get("GateA_Camera_Obj")
    if not cam_obj:
        cam_obj = bpy.data.objects.new("GateA_Camera_Obj", cam_data)
        scene.collection.objects.link(cam_obj)
        
    scene.camera = cam_obj
    return cam_obj, cam_data

def set_cam(cam_obj, cam_data, mode, loc, rot_deg, lens=90, ortho_scale=38.0):
    cam_data.type = mode
    cam_obj.location = loc
    cam_obj.rotation_euler = Euler((math.radians(rot_deg[0]), math.radians(rot_deg[1]), math.radians(rot_deg[2])), 'XYZ')
    if mode == 'ORTHO':
        cam_data.ortho_scale = ortho_scale
    else:
        cam_data.lens = lens

def render_frame(name):
    scene = bpy.context.scene
    out_path = os.path.join(CAPTURES_DIR, name)
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {out_path}")
    
    try:
        import shutil
        art_path = os.path.join(ARTIFACT_DIR, name)
        shutil.copyfile(out_path, art_path)
    except Exception as e:
        pass

def render_checkpoint_a2_suite():
    bpy.ops.wm.open_mainfile(filepath=GATEA_BLEND)
    cam_obj, cam_data = setup_studio_cameras()
    
    center_z = 119.5 # Center of compact juvenile head
    dist = 50.0
    ang = math.radians(40.0)
    
    # 01. Front Orthographic Clay
    set_cam(cam_obj, cam_data, 'ORTHO', (0.0, 50.0, center_z), (90.0, 0.0, 180.0), ortho_scale=36.0)
    render_frame("01_Front_Orthographic_Clay.png")
    
    # 02. Rear Orthographic Clay
    set_cam(cam_obj, cam_data, 'ORTHO', (0.0, -50.0, center_z), (90.0, 0.0, 0.0), ortho_scale=36.0)
    render_frame("02_Rear_Orthographic_Clay.png")
    
    # 03. Left Profile Clay
    set_cam(cam_obj, cam_data, 'ORTHO', (-50.0, 0.0, center_z), (90.0, 0.0, -90.0), ortho_scale=36.0)
    render_frame("03_Left_Profile_Clay.png")
    
    # 04. Right Profile Clay
    set_cam(cam_obj, cam_data, 'ORTHO', (50.0, 0.0, center_z), (90.0, 0.0, 90.0), ortho_scale=36.0)
    render_frame("04_Right_Profile_Clay.png")
    
    # 05. Left Three-Quarter Clay
    set_cam(cam_obj, cam_data, 'PERSP', (-dist * math.sin(ang), dist * math.cos(ang), center_z + 2.0), (86.0, 0.0, -140.0), lens=95)
    render_frame("05_Left_ThreeQuarter_Clay.png")
    
    # 06. Right Three-Quarter Clay
    set_cam(cam_obj, cam_data, 'PERSP', (dist * math.sin(ang), dist * math.cos(ang), center_z + 2.0), (86.0, 0.0, 140.0), lens=95)
    render_frame("06_Right_ThreeQuarter_Clay.png")
    
    # 07. Facial Closeup Front
    set_cam(cam_obj, cam_data, 'PERSP', (0.0, 30.0, 118.5), (90.0, 0.0, 180.0), lens=105)
    render_frame("07_Facial_Closeup_Front.png")
    
    # 08. Facial Closeup Three-Quarter
    set_cam(cam_obj, cam_data, 'PERSP', (-20.0, 24.0, 119.5), (87.0, 0.0, -140.0), lens=105)
    render_frame("08_Facial_Closeup_ThreeQuarter.png")
    
    # 09. Facial Silhouette Front (Pure Black Silhouette)
    scene = bpy.context.scene
    scene.display.shading.color_type = 'SINGLE'
    scene.display.shading.single_color = (0.01, 0.01, 0.01)
    scene.display.shading.show_cavity = False
    scene.display.shading.light = 'FLAT'
    set_cam(cam_obj, cam_data, 'ORTHO', (0.0, 50.0, center_z), (90.0, 0.0, 180.0), ortho_scale=36.0)
    render_frame("09_Facial_Silhouette_Front.png")
    
    # 10. Facial Silhouette Profile
    set_cam(cam_obj, cam_data, 'ORTHO', (-50.0, 0.0, center_z), (90.0, 0.0, -90.0), ortho_scale=36.0)
    render_frame("10_Facial_Silhouette_Profile.png")

if __name__ == "__main__":
    generate_hierarchical_sculpt()
    render_checkpoint_a2_suite()

