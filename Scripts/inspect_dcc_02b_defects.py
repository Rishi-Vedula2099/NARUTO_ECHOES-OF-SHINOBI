"""
NARUTO: ECHOES OF SHINOBI
PHASE DCC-02B: IN-DEPTH DEFECT INSPECTION
Script executed via Blender 4.2.3 LTS:
  blender.exe -b Content/SourceMeshes/SK_Naruto_Genin_DCC_02B_Working.blend --python Scripts/inspect_dcc_02b_defects.py

Analyzes:
1. Exact coordinates and connections of the loose vertex.
2. Exact boundary loop structure of the lower jaw vs upper neck rim.
3. Hair clump base geometry and cranium relationship.
"""

import os
import sys
import json
import math
import bpy
import bmesh
from mathutils import Vector

PROJECT_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
BLEND_FILE = os.path.join(PROJECT_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_DCC_02B_Working.blend")

def inspect_defects():
    obj = bpy.data.objects.get("SK_Naruto_Genin_Head_Quad_Production")
    if not obj:
        print("ERROR: Target object not found!")
        sys.exit(1)

    mesh = obj.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()

    print("=" * 60)
    print("INSPECTING DEFECT 01: LOOSE VERTEX")
    print("=" * 60)
    loose_verts = [v for v in bm.verts if len(v.link_edges) == 0]
    print(f"Total loose vertices found: {len(loose_verts)}")
    for lv in loose_verts:
        print(f"Loose vertex ID={lv.index}: co=({lv.co.x:.4f}, {lv.co.y:.4f}, {lv.co.z:.4f}), linked edges={len(lv.link_edges)}, linked faces={len(lv.link_faces)}")

    print("\n" + "=" * 60)
    print("INSPECTING DEFECT 02: JAW AND NECK BOUNDARY LOOPS")
    print("=" * 60)
    
    # Isolate Island 1 (Facial core) and Island 3 (Neck)
    # Identify neck vertices: Z <= 109.0 and radius around 5 cm
    neck_verts = [v for v in bm.verts if v.co.z <= 109.0 and abs(v.co.x) <= 6.0 and abs(v.co.y) <= 6.0 and v.co.z >= 103.5]
    print(f"Neck component candidate vertices: {len(neck_verts)}")
    
    neck_upper_boundary = [v for v in neck_verts if abs(v.co.z - 108.5) < 0.1 and any(e.is_boundary for e in v.link_edges)]
    neck_lower_boundary = [v for v in neck_verts if abs(v.co.z - 104.0) < 0.1 and any(e.is_boundary for e in v.link_edges)]
    
    print(f"Neck Lower Interface (Z=104.0 cm) boundary vertices: {len(neck_lower_boundary)}")
    print(f"Neck Upper Boundary (Z=108.5 cm) boundary vertices: {len(neck_upper_boundary)}")
    
    # Sort neck upper boundary in angular order around center (0, -0.3, 108.5)
    neck_upper_boundary.sort(key=lambda v: math.atan2(v.co.y - (-0.3), v.co.x))
    print("Neck Upper Boundary Vertices (ordered):")
    for i, nv in enumerate(neck_upper_boundary):
        print(f"  NeckUpper[{i}]: ID={nv.index}, co=({nv.co.x:.2f}, {nv.co.y:.2f}, {nv.co.z:.2f})")

    # Now inspect the lower jaw / submental boundary vertices of the facial core
    # Facial core lower vertices near Z=111 to 117 cm
    face_lower_verts = [v for v in bm.verts if v.co.z >= 111.0 and v.co.z <= 118.0 and any(e.is_boundary for e in v.link_edges) and v.co.y > -2.0]
    print(f"\nFacial Core Lower Boundary Candidate Vertices: {len(face_lower_verts)}")
    for fv in face_lower_verts:
        print(f"  FaceLower: ID={fv.index}, co=({fv.co.x:.2f}, {fv.co.y:.2f}, {fv.co.z:.2f}), boundary_edges={sum(1 for e in fv.link_edges if e.is_boundary)}")

    # Trace contiguous boundary edges around the jaw
    jaw_boundary_edges = [e for e in bm.edges if e.is_boundary and all(v.co.z <= 124.0 for v in e.verts) and all(v in face_lower_verts or v.co.z <= 118.0 for v in e.verts)]
    print(f"Jaw boundary edges in facial lower rim: {len(jaw_boundary_edges)}")

    print("\n" + "=" * 60)
    print("INSPECTING DEFECT 03: HAIR CLUMP BASES")
    print("=" * 60)
    # Check the 14 hair clumps
    clump_bases = []
    for island_idx in range(4, 18): # islands 4-17
        # Find base verts for each clump (lowest Z verts in that clump)
        # Clumps have 9 verts: 4 base, 4 mid, 1 tip
        pass

    # Free bmesh
    bm.free()

if __name__ == "__main__":
    inspect_defects()

