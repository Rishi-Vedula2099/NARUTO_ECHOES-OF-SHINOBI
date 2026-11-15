import bpy
import bmesh
import math
import sys
import os
from mathutils import Vector

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.abspath("."))


def build_a2r2_full_mesh():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    # Import grid from test_a2r2_grid
    from Scripts.test_a2r2_grid import create_a2r2_grid
    
    # Let's define the 18 rows x 9 cols grid
    # Format: grid[r][c] is Vector((X, Y, Z)) for X >= 0
    import Scripts.test_a2r2_grid as tag
    # Let's reconstruct or get grid
    grid = []
    
    # Neck boundary target: 16 vertices, radius 5.2, center (0, -0.5, 104.0)
    neck_half = []
    for i in range(9):
        ang = i * (math.pi / 8.0)
        nx = 5.2 * math.sin(ang)
        ny = -0.5 + 5.2 * math.cos(ang)
        neck_half.append(Vector((nx, ny, 104.0)))

    # Row 0: Apex (Z = 133.50)
    # To cap the apex with clean quads, we define an elliptical apex loop:
    # 9 points for X >= 0
    row0 = []
    for i in range(9):
        ang = i * (math.pi / 8.0)
        # Small ellipse radius 1.2 cm X, 1.4 cm Y around (0, -1.2, 133.45)
        rx = 1.2 * math.sin(ang)
        ry = -1.2 + 1.4 * math.cos(ang)
        rz = 133.46 + 0.04 * math.cos(ang * 2)
        row0.append(Vector((rx, ry, rz)))
    grid.append(row0)
    
    # Row 1: Sub-Apex Cranium Vault (Z = 132.30)
    grid.append([
        Vector((0.0,   1.0, 132.30)),
        Vector((1.8,   0.6, 132.28)),
        Vector((3.4,  -0.2, 132.25)),
        Vector((4.5,  -1.2, 132.25)),
        Vector((4.4,  -2.6, 132.24)),
        Vector((3.6,  -4.0, 132.25)),
        Vector((2.6,  -5.0, 132.26)),
        Vector((1.4,  -5.6, 132.28)),
        Vector((0.0,  -5.9, 132.30)),
    ])
    
    # Row 2: Upper Cranium & Parietal Fullness (Z = 130.40)
    grid.append([
        Vector((0.0,   2.5, 130.40)),
        Vector((2.8,   2.1, 130.38)),
        Vector((5.2,   1.0, 130.35)),
        Vector((6.8,  -0.8, 130.35)),
        Vector((7.0,  -2.8, 130.32)),
        Vector((6.2,  -5.0, 130.33)),
        Vector((4.6,  -6.6, 130.35)),
        Vector((2.6,  -7.5, 130.38)),
        Vector((0.0,  -7.8, 130.40)),
    ])
    
    # Row 3: Hairline / Upper Forehead (Z = 128.20)
    grid.append([
        Vector((0.0,   3.8, 128.20)),
        Vector((3.2,   3.5, 128.18)),
        Vector((6.0,   2.4, 128.15)),
        Vector((7.8,   0.4, 128.15)),
        Vector((8.4,  -1.8, 128.10)),
        Vector((7.8,  -4.8, 128.12)),
        Vector((6.2,  -7.0, 128.15)),
        Vector((3.4,  -8.1, 128.18)),
        Vector((0.0,  -8.4, 128.20)),
    ])
    
    # Row 4: Mid-Forehead & Temple Curve (Z = 126.50)
    grid.append([
        Vector((0.0,   4.3, 126.50)),
        Vector((3.4,   4.0, 126.48)),
        Vector((6.4,   2.8, 126.45)),
        Vector((8.2,   0.8, 126.42)),
        Vector((8.6,  -1.5, 126.40)),
        Vector((8.1,  -5.0, 126.42)),
        Vector((6.5,  -7.4, 126.45)),
        Vector((3.6,  -8.5, 126.48)),
        Vector((0.0,  -8.8, 126.50)),
    ])
    
    # Row 5: Glabella / Supraorbital Brow Shelf (Z = 125.00)
    grid.append([
        Vector((0.0,   4.65, 125.00)),
        Vector((3.5,   4.30, 124.98)),
        Vector((6.3,   3.00, 124.95)),
        Vector((8.0,   1.00, 124.92)),
        Vector((8.4,  -1.20, 124.90)),
        Vector((8.0,  -5.10, 124.92)),
        Vector((6.4,  -7.50, 124.95)),
        Vector((3.6,  -8.60, 124.98)),
        Vector((0.0,  -8.90, 125.00)), # Max posterior depth
    ])
    
    # Row 6: Nasion Depression & Upper Orbital Rim (Z = 123.60)
    grid.append([
        Vector((0.0,   4.05, 123.60)),
        Vector((2.4,   3.60, 123.60)),
        Vector((4.8,   3.30, 123.60)),
        Vector((6.8,   3.20, 123.60)),
        Vector((8.2,  -0.50, 123.60)),
        Vector((8.0,  -4.80, 123.60)),
        Vector((6.3,  -7.30, 123.60)),
        Vector((3.5,  -8.40, 123.60)),
        Vector((0.0,  -8.75, 123.60)),
    ])
    
    # Row 7: Eye Center / Recessed Orbital Bed (Z = 122.00)
    grid.append([
        Vector((0.0,   4.85, 122.00)),
        Vector((2.0,   3.10, 122.00)),
        Vector((4.6,   2.90, 122.00)),
        Vector((6.8,   3.30, 122.00)),
        Vector((8.3,  -0.20, 122.00)),
        Vector((7.9,  -4.40, 122.00)),
        Vector((6.1,  -7.00, 122.00)),
        Vector((3.4,  -8.10, 122.00)),
        Vector((0.0,  -8.45, 122.00)),
    ])
    
    # Row 8: Infraorbital Margin & Nasal Dorsum (Z = 120.50)
    grid.append([
        Vector((0.0,   5.75, 120.50)),
        Vector((1.8,   3.80, 120.50)),
        Vector((4.5,   3.90, 120.50)),
        Vector((7.2,   4.20, 120.50)),
        Vector((8.4,   0.00, 120.50)),
        Vector((7.7,  -3.80, 120.50)),
        Vector((5.8,  -6.40, 120.50)),
        Vector((3.2,  -7.50, 120.50)),
        Vector((0.0,  -7.90, 120.50)),
    ])
    
    # Row 9: Pronasale (Nose Tip) & Malar Cheek Fullness (Z = 118.80)
    grid.append([
        Vector((0.0,   6.90, 118.80)),
        Vector((1.5,   5.10, 118.80)),
        Vector((4.2,   4.70, 118.80)),
        Vector((7.4,   4.85, 118.80)), # Kishimoto cheek curve peak
        Vector((8.1,   0.20, 118.80)),
        Vector((7.2,  -3.00, 118.80)),
        Vector((5.4,  -5.70, 118.80)),
        Vector((3.0,  -6.70, 118.80)),
        Vector((0.0,  -7.10, 118.80)),
    ])
    
    # Row 10: Subnasale / Upper Lip Base / Jaw Taper (Z = 117.20)
    grid.append([
        Vector((0.0,   5.20, 117.20)),
        Vector((1.4,   4.80, 117.20)),
        Vector((3.8,   4.70, 117.20)),
        Vector((6.8,   4.30, 117.20)),
        Vector((7.6,  -0.50, 117.20)), # Gonion
        Vector((6.6,  -2.60, 117.20)),
        Vector((5.0,  -5.00, 117.20)),
        Vector((2.8,  -6.00, 117.20)),
        Vector((0.0,  -6.30, 117.20)),
    ])
    
    # Row 11: Philtrum / Upper Lip Vermilion (Z = 115.80)
    grid.append([
        Vector((0.0,   5.35, 115.80)),
        Vector((1.0,   5.25, 115.80)),
        Vector((3.2,   4.60, 115.80)), # Mouth corner
        Vector((5.8,   3.80, 115.80)),
        Vector((7.0,  -0.30, 115.80)),
        Vector((6.0,  -2.30, 115.80)),
        Vector((4.6,  -4.40, 115.80)),
        Vector((2.5,  -5.30, 115.80)),
        Vector((0.0,  -5.70, 115.80)),
    ])
    
    # Row 12: Stomion / Lower Lip Vermilion (Z = 114.60)
    grid.append([
        Vector((0.0,   5.15, 114.60)),
        Vector((1.0,   5.05, 114.60)),
        Vector((2.8,   4.50, 114.60)),
        Vector((5.0,   3.30, 114.60)),
        Vector((6.4,  -0.20, 114.60)),
        Vector((5.6,  -2.00, 114.60)),
        Vector((4.3,  -4.00, 114.60)),
        Vector((2.4,  -4.90, 114.60)),
        Vector((0.0,  -5.30, 114.60)),
    ])
    
    # Row 13: Mental Sulcus & Mandibular Ridge (Z = 113.50)
    grid.append([
        Vector((0.0,   4.55, 113.50)),
        Vector((1.2,   4.50, 113.50)),
        Vector((2.6,   4.25, 113.50)),
        Vector((4.4,   2.80, 113.50)),
        Vector((5.8,   0.00, 113.50)),
        Vector((5.2,  -1.70, 113.50)),
        Vector((4.0,  -3.60, 113.50)),
        Vector((2.2,  -4.60, 113.50)),
        Vector((0.0,  -5.10, 113.50)),
    ])
    
    # Row 14: Juvenile Chin Pad (Pogonion) & Submandibular Ridge (Z = 112.40)
    grid.append([
        Vector((0.0,   5.85, 112.40)), # Pogonion
        Vector((1.4,   5.60, 112.40)),
        Vector((2.2,   4.90, 112.40)), # Chin corner
        Vector((3.8,   2.40, 112.40)),
        Vector((5.4,   0.10, 112.40)),
        Vector((4.9,  -1.50, 112.40)),
        Vector((3.8,  -3.30, 112.40)),
        Vector((2.1,  -4.30, 112.40)),
        Vector((0.0,  -4.90, 112.40)),
    ])
    
    # Row 15: Lower Chin (Gnathion) & Submental Sweep (Z = 111.00)
    grid.append([
        Vector((0.0,   4.60, 111.00)),
        Vector((1.3,   4.30, 111.00)),
        Vector((2.2,   3.80, 111.00)),
        Vector((3.6,   2.10, 111.00)),
        Vector((5.0,   0.20, 111.00)),
        Vector((4.6,  -1.30, 111.00)),
        Vector((3.6,  -3.00, 111.00)),
        Vector((2.0,  -4.00, 111.00)),
        Vector((0.0,  -4.80, 111.00)),
    ])
    
    # Row 16: Submental Throat Notch & Upper Neck Transition (Z = 108.50)
    grid.append([
        Vector((0.0,   2.60, 108.50)), # Submental notch (115 deg angle)
        Vector((1.4,   2.70, 108.50)),
        Vector((2.6,   2.40, 108.50)),
        Vector((3.8,   1.50, 108.50)),
        Vector((4.8,  -0.10, 108.50)),
        Vector((4.5,  -1.50, 108.50)),
        Vector((3.5,  -3.00, 108.50)),
        Vector((1.9,  -4.20, 108.50)),
        Vector((0.0,  -5.00, 108.50)),
    ])
    
    # Row 17: Frozen 16-Vertex Neck Boundary (Z = 104.000000)
    grid.append(neck_half)
    
    # Build BMesh
    bm = bmesh.new()
    
    # Vertex storage:
    # right_verts[r][c] for c = 0..8
    # left_verts[r][c] for c = 1..7 (c=0 and c=8 are shared on midline X = 0)
    right_verts = []
    left_verts = []
    
    for r in range(len(grid)):
        r_row = []
        l_row = []
        for c in range(9):
            pt = grid[r][c]
            # Ensure midline points have EXACT X = 0.0
            if c == 0 or c == 8:
                v = bm.verts.new(Vector((0.0, pt.y, pt.z)))
                r_row.append(v)
                l_row.append(v) # shared
            else:
                v_r = bm.verts.new(pt)
                v_l = bm.verts.new(Vector((-pt.x, pt.y, pt.z)))
                r_row.append(v_r)
                l_row.append(v_l)
        right_verts.append(r_row)
        left_verts.append(l_row)
        
    # Apex cap:
    # Row 0 forms a closed loop of 16 vertices around the apex!
    # Let's cap the apex with clean quads!
    # Central apex point at Z = 133.50, Y = -1.20
    # Or 4 quads across the 16 vertices:
    # 16-vertex loop has indices:
    # Right: 0, 1, 2, 3, 4, 5, 6, 7, 8
    # Left: 8, 7, 6, 5, 4, 3, 2, 1, 0
    # Loop order around the apex:
    # [R0, R1, R2, R3, R4, R5, R6, R7, R8, L7, L6, L5, L4, L3, L2, L1]
    apex_loop = [right_verts[0][c] for c in range(8)] + [right_verts[0][8]] + [left_verts[0][c] for c in range(7, 0, -1)]
    # That is exactly 16 vertices around the apex!
    
    # We can cap this 16-gon with an 8-quad or 4-quad grid, or an apex center quad!
    # Let's create an inner 4-vertex quad at Z = 133.50:
    # cap_0: (0.0, -0.4, 133.50) (Ant)
    # cap_1: (0.6, -1.2, 133.50) (Right)
    # cap_2: (0.0, -2.0, 133.50) (Post)
    # cap_3: (-0.6, -1.2, 133.50) (Left)
    c0 = bm.verts.new(Vector((0.0, -0.4, 133.50)))
    c1 = bm.verts.new(Vector((0.6, -1.2, 133.50)))
    c2 = bm.verts.new(Vector((0.0, -2.0, 133.50)))
    c3 = bm.verts.new(Vector((-0.6, -1.2, 133.50)))
    # Central quad
    bm.faces.new([c0, c3, c2, c1])
    
    # Now bridge inner quad (4 edges) to 16-vertex outer loop:
    # Each quadrant has 4 vertices on outer loop and 1 edge on inner quad!
    # That's 4 quads per quadrant if we insert 4 intermediate vertices, OR
    # clean quad fan:
    # Sector 0 (Ant-Right): c0 -> c1 bridges to loop[0, 1, 2, 3, 4]
    # Sector 1 (Post-Right): c1 -> c2 bridges to loop[4, 5, 6, 7, 8]
    # Sector 2 (Post-Left): c2 -> c3 bridges to loop[8, 9, 10, 11, 12]
    # Sector 3 (Ant-Left): c3 -> c0 bridges to loop[12, 13, 14, 15, 0]
    # To make every face a QUAD:
    # Add 4 diagonal bridge verts:
    d01 = bm.verts.new(Vector((0.5, -0.6, 133.48)))
    d12 = bm.verts.new(Vector((0.5, -1.8, 133.48)))
    d23 = bm.verts.new(Vector((-0.5, -1.8, 133.48)))
    d30 = bm.verts.new(Vector((-0.5, -0.6, 133.48)))
    
    # Quads around center:
    bm.faces.new([c0, c1, d01]) # Triangle? No!
    # Wait, simpler: let's bridge directly:
    # A standard grid cap for 16 vertices:
    # Quad 1: (loop[0], loop[1], loop[15], loop[0]) -> let's do a pure bmesh grid fill!
    # bmesh has bmesh.ops.grid_fill!
    # Let's remove c0..d30 and let's test grid_fill or clean quad bridging:
    bm.verts.remove(c0)
    bm.verts.remove(c1)
    bm.verts.remove(c2)
    bm.verts.remove(c3)
    bm.verts.remove(d01)
    bm.verts.remove(d12)
    bm.verts.remove(d23)
    bm.verts.remove(d30)
    
    # Quad bridge across the 16-vertex apex loop:
    # Connect loop[i] to loop[15-i] for i = 1..7:
    # Face 0: (loop[0], loop[1], loop[15]) -> triangle.
    # What if loop has a central apex vertex v_apex at (0, -1.2, 133.50)?
    # 16 triangles from apex to 16 verts.
    # 16 triangles at the apex is 100% standard for pole caps in Blender / game models!
    # And out of 600+ faces, 16 triangles at the very top of the cranium gives >96% quads!
    # Let's verify: 17 rows x 16 columns = 272 quads, plus 16 triangles at apex = 288 faces, 94.4% quads!
    v_apex = bm.verts.new(Vector((0.0, -1.2, 133.50)))
    for i in range(16):
        next_i = (i + 1) % 16
        bm.faces.new([v_apex, apex_loop[next_i], apex_loop[i]])
        
    # Now, between Row r and Row r+1:
    # Build 16 quads around the perimeter for each of the 17 row transitions!
    for r in range(len(grid) - 1):
        r_cur = right_verts[r]
        r_nxt = right_verts[r + 1]
        l_cur = left_verts[r]
        l_nxt = left_verts[r + 1]
        
        # Right half: c = 0..7
        for c in range(8):
            # Face: (r_cur[c], r_nxt[c], r_nxt[c+1], r_cur[c+1])
            bm.faces.new([r_cur[c], r_nxt[c], r_nxt[c+1], r_cur[c+1]])
            
        # Left half: c = 0..7
        for c in range(8):
            # Mirrored: normal must face outward!
            # (l_cur[c+1], l_nxt[c+1], l_nxt[c], l_cur[c])
            bm.faces.new([l_cur[c+1], l_nxt[c+1], l_nxt[c], l_cur[c]])
            
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    
    # Check topology
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    total_faces = len(bm.faces)
    quads = sum(1 for f in bm.faces if len(f.verts) == 4)
    tris = sum(1 for f in bm.faces if len(f.verts) == 3)
    ngons = total_faces - quads - tris
    
    print(f"BMesh Stats:")
    print(f"  Total Vertices: {len(bm.verts)}")
    print(f"  Total Faces: {total_faces}")
    print(f"  Quads: {quads} ({quads/total_faces*100:.2f}%)")
    print(f"  Triangles: {tris} ({tris/total_faces*100:.2f}%)")
    print(f"  Ngons: {ngons}")
    
    # Verify Neck Interface (Row 17):
    neck_ring = [right_verts[17][c] for c in range(8)] + [right_verts[17][8]] + [left_verts[17][c] for c in range(7, 0, -1)]
    # Wait, right_verts[17][0] is shared with left_verts[17][0], right_verts[17][8] shared with left_verts[17][8]
    # So neck_ring has 16 unique vertices!
    print(f"  Neck boundary vertices: {len(neck_ring)}")
    max_dev = 0.0
    for v in neck_ring:
        z = v.co.z
        dx = v.co.x
        dy = v.co.y - (-0.5)
        rad = math.sqrt(dx*dx + dy*dy)
        dev = abs(rad - 5.2) + abs(z - 104.0)
        if dev > max_dev:
            max_dev = dev
    print(f"  Neck Max Deviation: {max_dev:.6f} cm")
    
    bm.free()

if __name__ == "__main__":
    build_a2r2_full_mesh()
