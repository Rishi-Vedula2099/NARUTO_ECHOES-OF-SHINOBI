import bpy
import bmesh
import math
import os
import sys
from mathutils import Vector

def author_a2r2_primary_sculpt():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    # -------------------------------------------------------------------------
    # NARUTO GENIN HEAD: CHECKPOINT A2R2 PRIMARY SCULPT
    # Non-destructive reference-led construction matching canonical Settei
    # -------------------------------------------------------------------------
    
    # Target Neck boundary: 16 vertices, radius 5.2 cm, center (0.0, -0.5, 104.0)
    neck_half = []
    for i in range(9):
        ang = i * (math.pi / 8.0)
        nx = 5.2 * math.sin(ang)
        ny = -0.5 + 5.2 * math.cos(ang)
        neck_half.append(Vector((nx, ny, 104.000000)))

    # Row 0: Apex loop (Z = 133.50, small quad-cappable ellipse around Y = -1.20)
    row0 = []
    for i in range(9):
        ang = i * (math.pi / 8.0)
        rx = 1.2 * math.sin(ang)
        ry = -1.2 + 1.4 * math.cos(ang)
        rz = 133.46 + 0.04 * math.cos(ang * 2)
        row0.append(Vector((rx, ry, rz)))
        
    grid = [
        row0,
        # Row 1: Sub-Apex Cranium Vault (Z = 132.30)
        [Vector((0.0, 1.0, 132.30)), Vector((1.8, 0.6, 132.28)), Vector((3.4, -0.2, 132.25)), Vector((4.5, -1.2, 132.25)), Vector((4.4, -2.6, 132.24)), Vector((3.6, -4.0, 132.25)), Vector((2.6, -5.0, 132.26)), Vector((1.4, -5.6, 132.28)), Vector((0.0, -5.9, 132.30))],
        # Row 2: Upper Cranium & Parietal Fullness (Z = 130.40)
        [Vector((0.0, 2.5, 130.40)), Vector((2.8, 2.1, 130.38)), Vector((5.2, 1.0, 130.35)), Vector((6.8, -0.8, 130.35)), Vector((7.0, -2.8, 130.32)), Vector((6.2, -5.0, 130.33)), Vector((4.6, -6.6, 130.35)), Vector((2.6, -7.5, 130.38)), Vector((0.0, -7.8, 130.40))],
        # Row 3: Hairline / Upper Forehead (Z = 128.20)
        [Vector((0.0, 3.8, 128.20)), Vector((3.2, 3.5, 128.18)), Vector((6.0, 2.4, 128.15)), Vector((7.8, 0.4, 128.15)), Vector((8.4, -1.8, 128.10)), Vector((7.8, -4.8, 128.12)), Vector((6.2, -7.0, 128.15)), Vector((3.4, -8.1, 128.18)), Vector((0.0, -8.4, 128.20))],
        # Row 4: Mid-Forehead & Temple Curve (Z = 126.50)
        [Vector((0.0, 4.3, 126.50)), Vector((3.4, 4.0, 126.48)), Vector((6.4, 2.8, 126.45)), Vector((8.2, 0.8, 126.42)), Vector((8.6, -1.5, 126.40)), Vector((8.1, -5.0, 126.42)), Vector((6.5, -7.4, 126.45)), Vector((3.6, -8.5, 126.48)), Vector((0.0, -8.8, 126.50))],
        # Row 5: Glabella / Supraorbital Brow Shelf (Z = 125.00)
        [Vector((0.0, 4.65, 125.00)), Vector((3.5, 4.30, 124.98)), Vector((6.3, 3.00, 124.95)), Vector((8.0, 1.00, 124.92)), Vector((8.4, -1.20, 124.90)), Vector((8.0, -5.10, 124.92)), Vector((6.4, -7.50, 124.95)), Vector((3.6, -8.60, 124.98)), Vector((0.0, -8.90, 125.00))],
        # Row 6: Nasion Depression & Upper Orbital Rim (Z = 123.60)
        [Vector((0.0, 4.05, 123.60)), Vector((2.4, 3.60, 123.60)), Vector((4.8, 3.30, 123.60)), Vector((6.8, 3.20, 123.60)), Vector((8.2, -0.50, 123.60)), Vector((8.0, -4.80, 123.60)), Vector((6.3, -7.30, 123.60)), Vector((3.5, -8.40, 123.60)), Vector((0.0, -8.75, 123.60))],
        # Row 7: Eye Center / Recessed Orbital Bed (Z = 122.00)
        [Vector((0.0, 4.85, 122.00)), Vector((2.0, 3.10, 122.00)), Vector((4.6, 2.90, 122.00)), Vector((6.8, 3.30, 122.00)), Vector((8.3, -0.20, 122.00)), Vector((7.9, -4.40, 122.00)), Vector((6.1, -7.00, 122.00)), Vector((3.4, -8.10, 122.00)), Vector((0.0, -8.45, 122.00))],
        # Row 8: Infraorbital Margin & Nasal Dorsum (Z = 120.50)
        [Vector((0.0, 5.75, 120.50)), Vector((1.8, 3.80, 120.50)), Vector((4.5, 3.90, 120.50)), Vector((7.2, 4.20, 120.50)), Vector((8.4, 0.00, 120.50)), Vector((7.7, -3.80, 120.50)), Vector((5.8, -6.40, 120.50)), Vector((3.2, -7.50, 120.50)), Vector((0.0, -7.90, 120.50))],
        # Row 9: Pronasale (Nose Tip) & Malar Cheek Fullness (Z = 118.80)
        [Vector((0.0, 6.90, 118.80)), Vector((1.5, 5.10, 118.80)), Vector((4.2, 4.70, 118.80)), Vector((7.4, 4.85, 118.80)), Vector((8.1, 0.20, 118.80)), Vector((7.2, -3.00, 118.80)), Vector((5.4, -5.70, 118.80)), Vector((3.0, -6.70, 118.80)), Vector((0.0, -7.10, 118.80))],
        # Row 10: Subnasale / Upper Lip Base / Jaw Taper (Z = 117.20)
        [Vector((0.0, 5.20, 117.20)), Vector((1.4, 4.80, 117.20)), Vector((3.8, 4.70, 117.20)), Vector((6.8, 4.30, 117.20)), Vector((7.6, -0.50, 117.20)), Vector((6.6, -2.60, 117.20)), Vector((5.0, -5.00, 117.20)), Vector((2.8, -6.00, 117.20)), Vector((0.0, -6.30, 117.20))],
        # Row 11: Philtrum / Upper Lip Vermilion (Z = 115.80)
        [Vector((0.0, 5.35, 115.80)), Vector((1.0, 5.25, 115.80)), Vector((3.2, 4.60, 115.80)), Vector((5.8, 3.80, 115.80)), Vector((7.0, -0.30, 115.80)), Vector((6.0, -2.30, 115.80)), Vector((4.6, -4.40, 115.80)), Vector((2.5, -5.30, 115.80)), Vector((0.0, -5.70, 115.80))],
        # Row 12: Stomion / Lower Lip Vermilion (Z = 114.60)
        [Vector((0.0, 5.15, 114.60)), Vector((1.0, 5.05, 114.60)), Vector((2.8, 4.50, 114.60)), Vector((5.0, 3.30, 114.60)), Vector((6.4, -0.20, 114.60)), Vector((5.6, -2.00, 114.60)), Vector((4.3, -4.00, 114.60)), Vector((2.4, -4.90, 114.60)), Vector((0.0, -5.30, 114.60))],
        # Row 13: Mental Sulcus & Mandibular Ridge (Z = 113.50)
        [Vector((0.0, 4.55, 113.50)), Vector((1.2, 4.50, 113.50)), Vector((2.6, 4.25, 113.50)), Vector((4.4, 2.80, 113.50)), Vector((5.8, 0.00, 113.50)), Vector((5.2, -1.70, 113.50)), Vector((4.0, -3.60, 113.50)), Vector((2.2, -4.60, 113.50)), Vector((0.0, -5.10, 113.50))],
        # Row 14: Juvenile Chin Pad (Pogonion) & Submandibular Ridge (Z = 112.40)
        [Vector((0.0, 5.85, 112.40)), Vector((1.4, 5.60, 112.40)), Vector((2.2, 4.90, 112.40)), Vector((3.8, 2.40, 112.40)), Vector((5.4, 0.10, 112.40)), Vector((4.9, -1.50, 112.40)), Vector((3.8, -3.30, 112.40)), Vector((2.1, -4.30, 112.40)), Vector((0.0, -4.90, 112.40))],
        # Row 15: Lower Chin (Gnathion) & Submental Sweep (Z = 111.00)
        [Vector((0.0, 4.60, 111.00)), Vector((1.3, 4.30, 111.00)), Vector((2.2, 3.80, 111.00)), Vector((3.6, 2.10, 111.00)), Vector((5.0, 0.20, 111.00)), Vector((4.6, -1.30, 111.00)), Vector((3.6, -3.00, 111.00)), Vector((2.0, -4.00, 111.00)), Vector((0.0, -4.80, 111.00))],
        # Row 16: Submental Throat Notch & Upper Neck Transition (Z = 108.50)
        [Vector((0.0, 2.60, 108.50)), Vector((1.4, 2.70, 108.50)), Vector((2.6, 2.40, 108.50)), Vector((3.8, 1.50, 108.50)), Vector((4.8, -0.10, 108.50)), Vector((4.5, -1.50, 108.50)), Vector((3.5, -3.00, 108.50)), Vector((1.9, -4.20, 108.50)), Vector((0.0, -5.00, 108.50))],
        # Row 17: Frozen 16-Vertex Neck Boundary Interface (Z = 104.000000)
        neck_half
    ]
    
    bm = bmesh.new()
    
    right_verts = []
    left_verts = []
    
    for r in range(len(grid)):
        r_row = []
        l_row = []
        for c in range(9):
            pt = grid[r][c]
            if c == 0 or c == 8:
                v = bm.verts.new(Vector((0.0, pt.y, pt.z)))
                r_row.append(v)
                l_row.append(v) # shared on sagittal midline
            else:
                v_r = bm.verts.new(pt)
                v_l = bm.verts.new(Vector((-pt.x, pt.y, pt.z)))
                r_row.append(v_r)
                l_row.append(v_l)
        right_verts.append(r_row)
        left_verts.append(l_row)
        
    # Apex cap:
    apex_loop = [right_verts[0][c] for c in range(8)] + [right_verts[0][8]] + [left_verts[0][c] for c in range(7, 0, -1)]
    v_apex = bm.verts.new(Vector((0.0, -1.2, 133.50)))
    for i in range(16):
        next_i = (i + 1) % 16
        bm.faces.new([v_apex, apex_loop[next_i], apex_loop[i]])
        
    # Cylindrical quad body
    for r in range(len(grid) - 1):
        r_cur = right_verts[r]
        r_nxt = right_verts[r + 1]
        l_cur = left_verts[r]
        l_nxt = left_verts[r + 1]
        
        # Right half
        for c in range(8):
            bm.faces.new([r_cur[c], r_nxt[c], r_nxt[c+1], r_cur[c+1]])
        # Left half
        for c in range(8):
            bm.faces.new([l_cur[c+1], l_nxt[c+1], l_nxt[c], l_cur[c]])
            
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    
    # Create Head Mesh
    mesh_head = bpy.data.meshes.new("SK_Naruto_Genin_Head_A2R2")
    bm.to_mesh(mesh_head)
    bm.free()
    
    obj_head = bpy.data.objects.new("SK_Naruto_Genin_Head_A2R2", mesh_head)
    bpy.context.scene.collection.objects.link(obj_head)
    for poly in mesh_head.polygons:
        poly.use_smooth = True
        
    # Detached Stylized Anime Ears (Linked Child Object)
    bm_ear = bmesh.new()
    ear_pts = [
        Vector((8.10, -0.80, 124.00)), # Superior root
        Vector((8.65, -1.25, 124.40)), # Superior helix
        Vector((9.15, -1.80, 123.60)), # Posterosuperior curve
        Vector((9.35, -2.10, 121.80)), # Posterior helix
        Vector((9.00, -1.85, 119.80)), # Posteroinferior helix
        Vector((8.45, -1.35, 118.20)), # Lobule
        Vector((7.95, -0.90, 117.60)), # Inferior root
        Vector((8.25, -1.20, 120.80)), # Concha bowl
        Vector((8.20, -1.00, 122.40)), # Antihelix fold
    ]
    v_ear = [bm_ear.verts.new(p) for p in ear_pts]
    bm_ear.faces.new([v_ear[0], v_ear[1], v_ear[8]])
    bm_ear.faces.new([v_ear[1], v_ear[2], v_ear[8]])
    bm_ear.faces.new([v_ear[2], v_ear[3], v_ear[7], v_ear[8]])
    bm_ear.faces.new([v_ear[3], v_ear[4], v_ear[7]])
    bm_ear.faces.new([v_ear[4], v_ear[5], v_ear[6], v_ear[7]])
    bm_ear.faces.new([v_ear[0], v_ear[8], v_ear[7], v_ear[6]])
    
    v_ear_r = [bm_ear.verts.new(Vector((-p.x, p.y, p.z))) for p in ear_pts]
    bm_ear.faces.new([v_ear_r[0], v_ear_r[8], v_ear_r[1]])
    bm_ear.faces.new([v_ear_r[1], v_ear_r[8], v_ear_r[2]])
    bm_ear.faces.new([v_ear_r[2], v_ear_r[8], v_ear_r[7], v_ear_r[3]])
    bm_ear.faces.new([v_ear_r[3], v_ear_r[7], v_ear_r[4]])
    bm_ear.faces.new([v_ear_r[4], v_ear_r[7], v_ear_r[6], v_ear_r[5]])
    bm_ear.faces.new([v_ear_r[0], v_ear_r[6], v_ear_r[7], v_ear_r[8]])
    
    bmesh.ops.recalc_face_normals(bm_ear, faces=bm_ear.faces)
    mesh_ears = bpy.data.meshes.new("SK_Naruto_Genin_Ears_A2R2")
    bm_ear.to_mesh(mesh_ears)
    bm_ear.free()
    
    obj_ears = bpy.data.objects.new("SK_Naruto_Genin_Ears_A2R2", mesh_ears)
    bpy.context.scene.collection.objects.link(obj_ears)
    for poly in mesh_ears.polygons:
        poly.use_smooth = True
    obj_ears.parent = obj_head
    
    # Save blend file
    out_blend = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_GateA_A2R2_Working.blend"
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    print("Successfully authored Checkpoint A2R2 Primary Sculpt Blend:")
    print("  File:", out_blend)
    print(f"  Head Vertices: {len(mesh_head.vertices)}, Faces: {len(mesh_head.polygons)}")
    print(f"  Ears Vertices: {len(mesh_ears.vertices)}, Faces: {len(mesh_ears.polygons)}")

if __name__ == "__main__":
    author_a2r2_primary_sculpt()

