import bpy
import bmesh
import math
import os
from mathutils import Vector

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_A2R3_Working.blend"

def audit_a2r3():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    
    obj_head = bpy.data.objects.get("SK_Naruto_Genin_Head_A2R3")
    obj_ears = bpy.data.objects.get("SK_Naruto_Genin_Ears_A2R3")
    
    if not obj_head:
        print("ERROR: SK_Naruto_Genin_Head_A2R3 not found!")
        return
        
    mesh = obj_head.data
    verts = mesh.vertices
    polys = mesh.polygons
    
    num_verts = len(verts)
    num_polys = len(polys)
    quads = sum(1 for p in polys if len(p.vertices) == 4)
    tris = sum(1 for p in polys if len(p.vertices) == 3)
    ngons = sum(1 for p in polys if len(p.vertices) > 4)
    
    print(f"--- MESH TOPOLOGY AUDIT ---")
    print(f"Total Vertices: {num_verts}")
    print(f"Total Polygons: {num_polys} (Quads: {quads} [{quads/num_polys*100:.2f}%], Tris: {tris} [{tris/num_polys*100:.2f}%], Ngons: {ngons})")
    
    # Check Non-manifold and boundary edges
    bm = bmesh.new()
    bm.from_mesh(mesh)
    non_manifold_edges = [e for e in bm.edges if not e.is_manifold and not e.is_boundary]
    boundary_edges = [e for e in bm.edges if e.is_boundary]
    boundary_verts = [v for v in bm.verts if v.is_boundary]
    bm.free()
    
    print(f"Non-manifold Interior Edges: {len(non_manifold_edges)}")
    print(f"Boundary Edges: {len(boundary_edges)} (Expected 16 at neck)")
    print(f"Boundary Vertices: {len(boundary_verts)} (Expected 16 at neck)")
    
    # Neck Boundary Verification
    print(f"\n--- NECK BOUNDARY VERIFICATION (Z = 104.000000 cm) ---")
    neck_verts = [v for v in verts if abs(v.co.z - 104.0) < 0.001]
    print(f"Neck Vertices found at Z=104: {len(neck_verts)}")
    max_radius_err = 0.0
    max_z_err = 0.0
    for v in neck_verts:
        # Expected radius 5.2 cm from center (0.0, -0.5)
        dx = v.co.x - 0.0
        dy = v.co.y - (-0.5)
        rad = math.sqrt(dx*dx + dy*dy)
        rad_err = abs(rad - 5.2)
        z_err = abs(v.co.z - 104.0)
        if rad_err > max_radius_err:
            max_radius_err = rad_err
        if z_err > max_z_err:
            max_z_err = z_err
    print(f"Max Neck Radius Deviation: {max_radius_err:.6f} cm")
    print(f"Max Neck Z Deviation: {max_z_err:.6f} cm")
    
    # Key Landmarks Extraction
    print(f"\n--- ANATOMICAL LANDMARKS & ENVELOPE ---")
    # Cranium Apex
    v_apex = max(verts, key=lambda v: v.co.z)
    print(f"Cranium Apex: {v_apex.co}")
    
    # Chin Pad (Pogonion) - anterior most near Z = 112.4
    chin_candidates = [v for v in verts if 111.8 <= v.co.z <= 113.0 and v.co.y > 0]
    v_chin = max(chin_candidates, key=lambda v: v.co.y) if chin_candidates else None
    if v_chin:
        print(f"Chin Pad (Pogonion): {v_chin.co}")
        cranial_bone_height = v_apex.co.z - v_chin.co.z
        print(f"Cranial Bone Height (Apex to Chin): {cranial_bone_height:.2f} cm")
        
    # Pronasale (Nose Tip)
    nose_candidates = [v for v in verts if 117.5 <= v.co.z <= 120.0 and v.co.y > 0]
    v_nose = max(nose_candidates, key=lambda v: v.co.y) if nose_candidates else None
    if v_nose:
        print(f"Pronasale (Nose Tip): {v_nose.co}")
        
    # Nasion (Depression above nose)
    nasion_candidates = [v for v in verts if 122.5 <= v.co.z <= 124.5 and abs(v.co.x) < 0.01 and v.co.y > 0]
    v_nasion = min(nasion_candidates, key=lambda v: v.co.y) if nasion_candidates else None
    if v_nasion:
        print(f"Nasion (Nasal Notch): {v_nasion.co}")
        
    # Glabella (Brow Ridge)
    glabella_candidates = [v for v in verts if 124.5 <= v.co.z <= 125.8 and abs(v.co.x) < 0.01 and v.co.y > 0]
    v_glabella = max(glabella_candidates, key=lambda v: v.co.y) if glabella_candidates else None
    if v_glabella:
        print(f"Glabella (Brow Shelf): {v_glabella.co}")
        
    # Hairline / Upper Forehead
    hairline_candidates = [v for v in verts if 127.5 <= v.co.z <= 129.0 and abs(v.co.x) < 0.01 and v.co.y > 0]
    v_hairline = max(hairline_candidates, key=lambda v: v.co.y) if hairline_candidates else None
    if v_hairline:
        print(f"Hairline / Upper Forehead: {v_hairline.co}")
        
    # Max Cranium Width (Parietal / Temples)
    max_x_vert = max(verts, key=lambda v: v.co.x)
    print(f"Maximum Cranial Half-Width: {max_x_vert.co.x:.2f} cm at Z = {max_x_vert.co.z:.2f} cm (Full Width = {max_x_vert.co.x * 2:.2f} cm)")
    
    # Malar Cheek Width (Z around 118-120)
    cheek_verts = [v for v in verts if 118.0 <= v.co.z <= 121.0 and v.co.y > 2.0]
    if cheek_verts:
        max_cheek_x = max(cheek_verts, key=lambda v: v.co.x)
        print(f"Maximum Malar Cheek Half-Width: {max_cheek_x.co.x:.2f} cm at Z = {max_cheek_x.co.z:.2f} cm, Y = {max_cheek_x.co.y:.2f} cm")
        
    # Angles
    if v_glabella and v_hairline:
        dz = v_hairline.co.z - v_glabella.co.z
        dy = v_hairline.co.y - v_glabella.co.y
        forehead_ang = math.degrees(math.atan2(abs(dy), dz))
        print(f"Forehead Incline Angle: {forehead_ang:.2f} deg from vertical")
        
    if v_nasion and v_nose:
        dz = v_nose.co.z - v_nasion.co.z
        dy = v_nose.co.y - v_nasion.co.y
        nasal_ang = math.degrees(math.atan2(abs(dy), abs(dz)))
        print(f"Nasal Bridge Angle: {nasal_ang:.2f} deg from vertical")
        
    # Submental Throat Angle
    submental_candidates = [v for v in verts if 107.5 <= v.co.z <= 109.5 and abs(v.co.x) < 0.01 and v.co.y > 0]
    v_submental = submental_candidates[0] if submental_candidates else None
    if v_chin and v_submental:
        print(f"Submental Throat Notch: {v_submental.co}")
        v_chin_to_sub = v_submental.co - v_chin.co
        throat_ang = math.degrees(math.atan2(abs(v_chin_to_sub.y), abs(v_chin_to_sub.z)))
        print(f"Chin to Submental Angle: {throat_ang:.2f} deg")

if __name__ == "__main__":
    audit_a2r3()

