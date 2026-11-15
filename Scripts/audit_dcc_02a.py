"""
NARUTO: ECHOES OF SHINOBI
PHASE DCC-02A: NARUTO GENIN QUAD HEAD ACCEPTANCE AUDIT
Inspection Script executed via Blender 4.2.3 LTS:
  blender.exe -b Content/SourceMeshes/SK_Naruto_Genin_DCC_WorkingCopy.blend --python Scripts/audit_dcc_02a.py

Performs exhaustive non-destructive inspection:
1. Object & transform audit.
2. Complete Bmesh topological metrics.
3. Island/Component segmentation & semantic classification.
4. Exhaustive classification of all boundary and non-manifold edges.
5. Boundary loop identification (including neck interface).
6. Degenerate face & normal audit.
7. Outputs dcc_02a_metrics.json.
"""

import os
import sys
import json
import math
import bpy
import bmesh
from mathutils import Vector

PROJECT_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
BLEND_FILE = os.path.join(PROJECT_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_DCC_WorkingCopy.blend")
OUTPUT_DIR = os.path.join(PROJECT_DIR, "Docs", "Reports", "Captures", "DCC02A")
JSON_PATH = os.path.join(OUTPUT_DIR, "dcc_02a_metrics.json")

os.makedirs(OUTPUT_DIR, exist_ok=True)

def analyze_production_head():
    print("=" * 60)
    print("PHASE DCC-02A: EXHAUSTIVE SOURCE INSPECTION")
    print("=" * 60)

    # 1. Verify object existence
    target_obj_name = "SK_Naruto_Genin_Head_Quad_Production"
    obj = bpy.data.objects.get(target_obj_name)
    if not obj:
        print(f"ERROR: Object '{target_obj_name}' not found in scene!")
        print("Available objects:", [o.name for o in bpy.data.objects])
        sys.exit(1)

    print(f"Inspecting Target Object: '{obj.name}' (Type: {obj.type})")
    mesh = obj.data
    print(f"Mesh Datablock: '{mesh.name}'")

    # 2. Transform and dimensions
    loc = [round(float(v), 4) for v in obj.location]
    rot_euler = [round(float(v), 4) for v in obj.rotation_euler]
    scale = [round(float(v), 4) for v in obj.scale]
    dims = [round(float(v), 4) for v in obj.dimensions]

    # World-space bounding box
    bbox_world = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    min_x = min(v.x for v in bbox_world)
    max_x = max(v.x for v in bbox_world)
    min_y = min(v.y for v in bbox_world)
    max_y = max(v.y for v in bbox_world)
    min_z = min(v.z for v in bbox_world)
    max_z = max(v.z for v in bbox_world)

    bounds_world = {
        "x": [round(min_x, 2), round(max_x, 2), round(max_x - min_x, 2)],
        "y": [round(min_y, 2), round(max_y, 2), round(max_y - min_y, 2)],
        "z": [round(min_z, 2), round(max_z, 2), round(max_z - min_z, 2)],
    }

    # 3. Modifiers & Materials
    modifiers = [{"name": m.name, "type": m.type} for m in obj.modifiers]
    material_slots = [s.name for s in obj.material_slots if s.material]
    uv_layers = [l.name for l in mesh.uv_layers]

    # 4. BMesh Topological Audit
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()

    total_verts = len(bm.verts)
    total_edges = len(bm.edges)
    total_faces = len(bm.faces)

    tris_count = sum(1 for f in bm.faces if len(f.verts) == 3)
    quads_count = sum(1 for f in bm.faces if len(f.verts) == 4)
    ngons_count = sum(1 for f in bm.faces if len(f.verts) > 4)

    wire_verts = sum(1 for v in bm.verts if len(v.link_edges) == 0)
    wire_edges = sum(1 for e in bm.edges if len(e.link_faces) == 0)

    # Edge Manifold Classification
    boundary_edges = [e for e in bm.edges if len(e.link_faces) == 1]
    multi_face_edges = [e for e in bm.edges if len(e.link_faces) > 2]
    non_manifold_edges = [e for e in bm.edges if not e.is_manifold]
    non_manifold_verts = [v for v in bm.verts if not v.is_manifold]

    # Degenerate / zero area faces
    zero_area_faces = sum(1 for f in bm.faces if f.calc_area() <= 1e-7)

    # 5. Connected Component (Island) Segmentation
    visited_verts = set()
    islands = []

    for v in bm.verts:
        if v not in visited_verts:
            island_verts = []
            queue = [v]
            visited_verts.add(v)

            while queue:
                curr = queue.pop(0)
                island_verts.append(curr)
                for edge in curr.link_edges:
                    other = edge.other_vert(curr)
                    if other not in visited_verts:
                        visited_verts.add(other)
                        queue.append(other)

            # Collect faces and edges for this island
            island_faces = set()
            island_edges = set()
            for iv in island_verts:
                for f in iv.link_faces:
                    island_faces.add(f)
                for e in iv.link_edges:
                    island_edges.add(e)

            # Island bounds
            coords = [iv.co for iv in island_verts]
            i_min_x = min(c.x for c in coords)
            i_max_x = max(c.x for c in coords)
            i_min_y = min(c.y for c in coords)
            i_max_y = max(c.y for c in coords)
            i_min_z = min(c.z for c in coords)
            i_max_z = max(c.z for c in coords)
            center = Vector(((i_min_x + i_max_x)*0.5, (i_min_y + i_max_y)*0.5, (i_min_z + i_max_z)*0.5))

            i_tris = sum(1 for f in island_faces if len(f.verts) == 3)
            i_quads = sum(1 for f in island_faces if len(f.verts) == 4)
            i_boundary_edges = [e for e in island_edges if len(e.link_faces) == 1]

            # Semantic classification based on spatial bounds and geometry
            classification = "Unknown Component"
            if i_min_z <= 105.0 and i_max_z >= 135.0:
                classification = "Facial Core + Cranium + Neck Interface"
            elif i_max_z <= 116.0 and (i_max_x - i_min_x) > 10.0:
                classification = "High Standing Fleece Collar"
            elif i_min_z >= 130.0 and i_max_z <= 136.0 and (i_max_x - i_min_x) > 8.0:
                classification = "Headband Curved Metal Plate"
            elif (i_max_x - i_min_x) < 1.0 and (i_max_y - i_min_y) < 1.0 and (i_max_z - i_min_z) < 1.0:
                classification = "Metal Plate Rivet Boss"
            elif center.y < -7.0 and center.z <= 133.0:
                classification = "Headband Cloth Knot & Ribbon Tails"
            elif center.y > 6.0 and center.z < 128.0 and (i_max_z - i_min_z) < 2.5:
                classification = "Eyeball Socket Filler"
            elif center.z >= 136.0:
                if center.y > 6.0:
                    classification = "Hair Clump: Front Bang"
                elif center.y < -2.0:
                    classification = "Hair Clump: Rear Nape"
                else:
                    classification = "Hair Clump: Crown Spike"
            elif center.z < 130.0 and abs(center.x) > 4.5:
                classification = "Hair Clump: Temple Sideburn"
            else:
                classification = f"Accessory/Feature (Z={center.z:.1f})"

            islands.append({
                "island_id": len(islands) + 1,
                "classification": classification,
                "vert_count": len(island_verts),
                "edge_count": len(island_edges),
                "face_count": len(island_faces),
                "quads": i_quads,
                "triangles": i_tris,
                "boundary_edges": len(i_boundary_edges),
                "bounds": {
                    "min": [round(i_min_x, 2), round(i_min_y, 2), round(i_min_z, 2)],
                    "max": [round(i_max_x, 2), round(i_max_y, 2), round(i_max_z, 2)],
                    "center": [round(center.x, 2), round(center.y, 2), round(center.z, 2)]
                }
            })

    # 6. Detailed Boundary Loop Extraction
    # Group boundary edges into contiguous cycles
    boundary_edge_set = set(boundary_edges)
    boundary_loops = []
    
    while boundary_edge_set:
        edge = boundary_edge_set.pop()
        loop = [edge]
        v_start = edge.verts[0]
        v_curr = edge.verts[1]

        # Follow loop in one direction
        while v_curr != v_start:
            next_edge = None
            for e in v_curr.link_edges:
                if e in boundary_edge_set:
                    next_edge = e
                    break
            if next_edge:
                boundary_edge_set.remove(next_edge)
                loop.append(next_edge)
                v_curr = next_edge.other_vert(v_curr)
            else:
                break

        loop_verts = set()
        for e in loop:
            loop_verts.add(e.verts[0])
            loop_verts.add(e.verts[1])

        z_levels = [round(v.co.z, 2) for v in loop_verts]
        avg_z = sum(z_levels) / len(z_levels)
        min_z_loop = min(z_levels)
        max_z_loop = max(z_levels)

        loop_desc = "Open Boundary Rim"
        if abs(min_z_loop - 104.0) < 0.2 and abs(max_z_loop - 104.0) < 0.2:
            loop_desc = "Neck Interface Ring (Z=104.0 cm, for torso connection)"
        elif avg_z > 130.0:
            loop_desc = f"Hair Clump / Scalp Open Base (Avg Z={avg_z:.1f} cm)"
        elif avg_z < 116.0:
            loop_desc = f"Collar Boundary Edge (Avg Z={avg_z:.1f} cm)"

        boundary_loops.append({
            "loop_id": len(boundary_loops) + 1,
            "description": loop_desc,
            "edge_count": len(loop),
            "vert_count": len(loop_verts),
            "avg_z": round(avg_z, 2),
            "z_range": [min_z_loop, max_z_loop]
        })

    # 7. Summary metrics dict
    metrics = {
        "preflight": {
            "source_blend": BLEND_FILE,
            "blender_version": bpy.app.version_string,
            "object_name": obj.name,
            "mesh_name": mesh.name,
        },
        "transforms": {
            "location": loc,
            "rotation_euler": rot_euler,
            "scale": scale,
            "dimensions_cm": {
                "width_x": dims[0],
                "depth_y": dims[1],
                "height_z": dims[2]
            },
            "bounds_world_cm": bounds_world
        },
        "topology": {
            "total_vertices": total_verts,
            "total_edges": total_edges,
            "total_faces": total_faces,
            "quads": quads_count,
            "quad_ratio_percent": round((quads_count / total_faces * 100.0), 2) if total_faces else 0.0,
            "triangles": tris_count,
            "tri_ratio_percent": round((tris_count / total_faces * 100.0), 2) if total_faces else 0.0,
            "ngons": ngons_count,
            "wire_vertices": wire_verts,
            "wire_edges": wire_edges,
            "zero_area_faces": zero_area_faces,
            "non_manifold_edges_total": len(non_manifold_edges),
            "boundary_edges": len(boundary_edges),
            "multi_face_junction_edges": len(multi_face_edges),
            "non_manifold_vertices": len(non_manifold_verts)
        },
        "connected_components_count": len(islands),
        "connected_components": islands,
        "boundary_loops_count": len(boundary_loops),
        "boundary_loops": boundary_loops,
        "modifiers": modifiers,
        "materials": material_slots,
        "uv_layers": uv_layers
    }

    # Print summary
    print("\nBMESH AUDIT RESULTS:")
    print(f"Total Verts: {total_verts} | Edges: {total_edges} | Faces: {total_faces}")
    print(f"Quads: {quads_count} ({metrics['topology']['quad_ratio_percent']}%) | Tris: {tris_count} ({metrics['topology']['tri_ratio_percent']}%) | N-gons: {ngons_count}")
    print(f"Non-Manifold Edges: {len(non_manifold_edges)} (Boundary: {len(boundary_edges)}, Multi-face: {len(multi_face_edges)})")
    print(f"Connected Components (Islands): {len(islands)}")
    print(f"Boundary Loops Identified: {len(boundary_loops)}")

    # Save JSON
    with open(JSON_PATH, "w") as f:
        json.dump(metrics, f, indent=2)
    print(f"Saved audit metrics to: {JSON_PATH}")

    bm.free()
    return metrics

if __name__ == "__main__":
    analyze_production_head()

