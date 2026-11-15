import bpy
import bmesh
import math
from mathutils import Vector

def test_a2r3_mesh():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    # Neck boundary target: 16 vertices, radius 5.2 cm, center (0.0, -0.5, 104.0)
    neck_half = []
    for i in range(9):
        ang = i * (math.pi / 8.0)
        nx = 5.2 * math.sin(ang)
        ny = -0.5 + 5.2 * math.cos(ang)
        neck_half.append(Vector((nx, ny, 104.000000)))

    # A2R3 Refined Grid (18 rows x 9 cols for X >= 0)
    # Row 0: Apex (Z = 133.50)
    row0 = []
    for i in range(9):
        ang = i * (math.pi / 8.0)
        rx = 1.4 * math.sin(ang)
        ry = -1.0 + 1.6 * math.cos(ang)
        rz = 133.46 + 0.04 * math.cos(ang * 2)
        row0.append(Vector((rx, ry, rz)))
        
    grid = [
        row0,
        # Row 1: Sub-Apex Cranium Vault (Z = 132.30) - Broader than A2R2!
        [Vector((0.0, 1.4, 132.30)), Vector((2.4, 1.0, 132.28)), Vector((4.5, 0.0, 132.25)), Vector((6.0, -1.0, 132.25)), Vector((6.2, -2.6, 132.24)), Vector((5.2, -4.2, 132.25)), Vector((3.8, -5.3, 132.26)), Vector((2.0, -5.9, 132.28)), Vector((0.0, -6.2, 132.30))],
        # Row 2: Upper Cranium & Parietal Fullness (Z = 130.40) - Broader parietal dome!
        [Vector((0.0, 2.8, 130.40)), Vector((3.6, 2.4, 130.38)), Vector((6.4, 1.2, 130.35)), Vector((7.8, -0.6, 130.35)), Vector((8.2, -2.6, 130.32)), Vector((7.2, -5.0, 130.33)), Vector((5.5, -6.8, 130.35)), Vector((3.0, -7.6, 130.38)), Vector((0.0, -8.0, 130.40))],
        # Row 3: Hairline / Upper Forehead (Z = 128.20) - Wide forehead!
        [Vector((0.0, 3.9, 128.20)), Vector((3.8, 3.6, 128.18)), Vector((6.8, 2.4, 128.15)), Vector((8.4, 0.4, 128.15)), Vector((8.8, -1.6, 128.10)), Vector((8.0, -4.8, 128.12)), Vector((6.4, -7.0, 128.15)), Vector((3.5, -8.1, 128.18)), Vector((0.0, -8.45, 128.20))],
        # Row 4: Mid-Forehead & Temple Curve (Z = 126.50)
        [Vector((0.0, 4.45, 126.50)), Vector((3.8, 4.2, 126.48)), Vector((6.8, 2.9, 126.45)), Vector((8.4, 0.8, 126.42)), Vector((8.7, -1.4, 126.40)), Vector((8.2, -5.0, 126.42)), Vector((6.6, -7.4, 126.45)), Vector((3.6, -8.5, 126.48)), Vector((0.0, -8.80, 126.50))],
        # Row 5: Glabella / Supraorbital Brow Shelf (Z = 125.00)
        [Vector((0.0, 4.70, 125.00)), Vector((3.7, 4.45, 124.98)), Vector((6.6, 3.10, 124.95)), Vector((8.2, 1.00, 124.92)), Vector((8.5, -1.20, 124.90)), Vector((8.1, -5.10, 124.92)), Vector((6.5, -7.50, 124.95)), Vector((3.6, -8.60, 124.98)), Vector((0.0, -8.90, 125.00))],
        # Row 6: Nasion Depression & Upper Orbital Rim (Z = 123.60) - Subtle smooth nasion!
        [Vector((0.0, 4.25, 123.60)), Vector((2.6, 3.80, 123.60)), Vector((5.0, 3.40, 123.60)), Vector((7.0, 3.25, 123.60)), Vector((8.3, -0.50, 123.60)), Vector((8.0, -4.80, 123.60)), Vector((6.3, -7.30, 123.60)), Vector((3.5, -8.40, 123.60)), Vector((0.0, -8.75, 123.60))],
        # Row 7: Eye Center / Recessed Orbital Bed (Z = 122.00)
        [Vector((0.0, 5.00, 122.00)), Vector((2.2, 3.20, 122.00)), Vector((4.8, 3.00, 122.00)), Vector((7.0, 3.40, 122.00)), Vector((8.4, -0.20, 122.00)), Vector((7.9, -4.40, 122.00)), Vector((6.1, -7.00, 122.00)), Vector((3.4, -8.10, 122.00)), Vector((0.0, -8.45, 122.00))],
        # Row 8: Infraorbital Margin & Nasal Dorsum (Z = 120.50)
        [Vector((0.0, 5.85, 120.50)), Vector((2.0, 3.90, 120.50)), Vector((4.8, 4.10, 120.50)), Vector((7.4, 4.40, 120.50)), Vector((8.5, 0.00, 120.50)), Vector((7.7, -3.80, 120.50)), Vector((5.8, -6.40, 120.50)), Vector((3.2, -7.50, 120.50)), Vector((0.0, -7.90, 120.50))],
        # Row 9: Pronasale (Nose Tip) & Malar Cheek Fullness (Z = 118.80) - Plumper juvenile cheeks!
        [Vector((0.0, 6.95, 118.80)), Vector((1.6, 5.25, 118.80)), Vector((4.6, 5.00, 118.80)), Vector((7.8, 5.10, 118.80)), Vector((8.2, 0.20, 118.80)), Vector((7.2, -3.00, 118.80)), Vector((5.4, -5.70, 118.80)), Vector((3.0, -6.70, 118.80)), Vector((0.0, -7.10, 118.80))],
        # Row 10: Subnasale / Upper Lip Base / Jaw Taper (Z = 117.20)
        [Vector((0.0, 5.35, 117.20)), Vector((1.5, 4.95, 117.20)), Vector((4.2, 4.90, 117.20)), Vector((7.2, 4.50, 117.20)), Vector((7.7, -0.50, 117.20)), Vector((6.6, -2.60, 117.20)), Vector((5.0, -5.00, 117.20)), Vector((2.8, -6.00, 117.20)), Vector((0.0, -6.30, 117.20))],
        # Row 11: Philtrum / Upper Lip Vermilion (Z = 115.80)
        [Vector((0.0, 5.45, 115.80)), Vector((1.1, 5.35, 115.80)), Vector((3.4, 4.75, 115.80)), Vector((6.2, 4.00, 115.80)), Vector((7.1, -0.30, 115.80)), Vector((6.0, -2.30, 115.80)), Vector((4.6, -4.40, 115.80)), Vector((2.5, -5.30, 115.80)), Vector((0.0, -5.70, 115.80))],
        # Row 12: Stomion / Lower Lip Vermilion (Z = 114.60)
        [Vector((0.0, 5.20, 114.60)), Vector((1.1, 5.15, 114.60)), Vector((3.0, 4.60, 114.60)), Vector((5.4, 3.50, 114.60)), Vector((6.5, -0.20, 114.60)), Vector((5.6, -2.00, 114.60)), Vector((4.3, -4.00, 114.60)), Vector((2.4, -4.90, 114.60)), Vector((0.0, -5.30, 114.60))],
        # Row 13: Mental Sulcus & Mandibular Ridge (Z = 113.50)
        [Vector((0.0, 4.70, 113.50)), Vector((1.3, 4.65, 113.50)), Vector((2.8, 4.35, 113.50)), Vector((4.7, 3.00, 113.50)), Vector((5.9, 0.00, 113.50)), Vector((5.2, -1.70, 113.50)), Vector((4.0, -3.60, 113.50)), Vector((2.2, -4.60, 113.50)), Vector((0.0, -5.10, 113.50))],
        # Row 14: Juvenile Chin Pad (Pogonion) & Submandibular Ridge (Z = 112.40)
        [Vector((0.0, 5.85, 112.40)), Vector((1.4, 5.65, 112.40)), Vector((2.2, 4.95, 112.40)), Vector((3.9, 2.50, 112.40)), Vector((5.5, 0.10, 112.40)), Vector((4.9, -1.50, 112.40)), Vector((3.8, -3.30, 112.40)), Vector((2.1, -4.30, 112.40)), Vector((0.0, -4.90, 112.40))],
        # Row 15: Lower Chin (Gnathion) & Submental Sweep (Z = 111.00)
        [Vector((0.0, 4.80, 111.00)), Vector((1.4, 4.50, 111.00)), Vector((2.3, 3.90, 111.00)), Vector((3.7, 2.20, 111.00)), Vector((5.1, 0.20, 111.00)), Vector((4.6, -1.30, 111.00)), Vector((3.6, -3.00, 111.00)), Vector((2.0, -4.00, 111.00)), Vector((0.0, -4.80, 111.00))],
        # Row 16: Submental Throat Notch & Upper Neck Transition (Z = 108.50)
        [Vector((0.0, 2.80, 108.50)), Vector((1.5, 2.85, 108.50)), Vector((2.7, 2.50, 108.50)), Vector((3.9, 1.60, 108.50)), Vector((4.8, -0.10, 108.50)), Vector((4.5, -1.50, 108.50)), Vector((3.5, -3.00, 108.50)), Vector((1.9, -4.20, 108.50)), Vector((0.0, -5.00, 108.50))],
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
                l_row.append(v)
            else:
                v_r = bm.verts.new(pt)
                v_l = bm.verts.new(Vector((-pt.x, pt.y, pt.z)))
                r_row.append(v_r)
                l_row.append(v_l)
        right_verts.append(r_row)
        left_verts.append(l_row)
        
    apex_loop = [right_verts[0][c] for c in range(8)] + [right_verts[0][8]] + [left_verts[0][c] for c in range(7, 0, -1)]
    v_apex = bm.verts.new(Vector((0.0, -1.0, 133.50)))
    for i in range(16):
        next_i = (i + 1) % 16
        bm.faces.new([v_apex, apex_loop[next_i], apex_loop[i]])
        
    for r in range(len(grid) - 1):
        r_cur = right_verts[r]
        r_nxt = right_verts[r + 1]
        l_cur = left_verts[r]
        l_nxt = left_verts[r + 1]
        
        for c in range(8):
            bm.faces.new([r_cur[c], r_nxt[c], r_nxt[c+1], r_cur[c+1]])
        for c in range(8):
            bm.faces.new([l_cur[c+1], l_nxt[c+1], l_nxt[c], l_cur[c]])
            
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    
    mesh = bpy.data.meshes.new("SK_Naruto_Genin_Head_A2R3")
    bm.to_mesh(mesh)
    bm.free()
    
    obj = bpy.data.objects.new("SK_Naruto_Genin_Head_A2R3", mesh)
    bpy.context.scene.collection.objects.link(obj)
    
    # Audit mesh
    bm_audit = bmesh.new()
    bm_audit.from_mesh(mesh)
    bm_audit.verts.ensure_lookup_table()
    bm_audit.edges.ensure_lookup_table()
    bm_audit.faces.ensure_lookup_table()
    
    non_manifold_edges = [e for e in bm_audit.edges if not e.is_manifold and not e.is_boundary]
    boundary_edges = [e for e in bm_audit.edges if e.is_boundary]
    loose_verts = [v for v in bm_audit.verts if not v.link_edges]
    
    print(f"Mesh Audit:")
    print(f"  Total Vertices: {len(mesh.vertices)}")
    print(f"  Total Polygons: {len(mesh.polygons)}")
    print(f"  Quads: {sum(1 for p in mesh.polygons if len(p.vertices) == 4)}")
    print(f"  Triangles: {sum(1 for p in mesh.polygons if len(p.vertices) == 3)}")
    print(f"  Non-manifold edges (excluding boundary): {len(non_manifold_edges)}")
    print(f"  Boundary edges (neck ring): {len(boundary_edges)} (Expected: 16)")
    print(f"  Loose vertices: {len(loose_verts)}")
    
    # Check subdivision
    mod_sub = obj.modifiers.new("Subsurf", 'SUBSURF')
    mod_sub.levels = 1
    mod_sub.render_levels = 1
    
    depsgraph = bpy.context.evaluated_depsgraph_get()
    eval_obj = obj.evaluated_get(depsgraph)
    eval_mesh = eval_obj.data
    print(f"Subdivision Level 1: {len(eval_mesh.vertices)} vertices, {len(eval_mesh.polygons)} polygons")
    
    mod_sub.levels = 2
    depsgraph = bpy.context.evaluated_depsgraph_get()
    eval_obj2 = obj.evaluated_get(depsgraph)
    eval_mesh2 = eval_obj2.data
    print(f"Subdivision Level 2: {len(eval_mesh2.vertices)} vertices, {len(eval_mesh2.polygons)} polygons")
    
    bm_audit.free()

if __name__ == "__main__":
    test_a2r3_mesh()
