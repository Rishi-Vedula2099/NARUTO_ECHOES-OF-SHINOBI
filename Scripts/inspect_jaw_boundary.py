"""
Inspect the exact open boundary perimeter of Island 1 (Facial Core).
"""
import bpy, bmesh

obj = bpy.data.objects['SK_Naruto_Genin_Head_Quad_Production']
bm = bmesh.new()
bm.from_mesh(obj.data)
bm.verts.ensure_lookup_table()
bm.edges.ensure_lookup_table()

# Find all boundary edges in Island 1 (vertices with Z <= 126 and part of facial core)
island1_boundary_edges = [e for e in bm.edges if e.is_boundary and any(v.co.z < 125.0 for v in e.verts) and all(abs(v.co.x) < 7.0 for v in e.verts) and all(v.co.z > 109.0 for v in e.verts)]

print("Candidate lower rim boundary edges in Island 1:", len(island1_boundary_edges))
for e in island1_boundary_edges:
    v1, v2 = e.verts
    print(f"Edge ({v1.index} <-> {v2.index}): ({v1.co.x:.2f}, {v1.co.y:.2f}, {v1.co.z:.2f}) to ({v2.co.x:.2f}, {v2.co.y:.2f}, {v2.co.z:.2f})")

bm.free()

