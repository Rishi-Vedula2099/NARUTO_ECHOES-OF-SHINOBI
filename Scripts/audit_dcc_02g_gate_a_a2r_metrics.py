import bpy
import json
import os
import hashlib
import math

A2R_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_GateA_A2R_Working.blend"
A2_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_GateA_A2_Working.blend"
A1_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_GateA_Working.blend"

bpy.ops.wm.open_mainfile(filepath=A2R_BLEND)

obj_head = bpy.data.objects.get("SK_Naruto_Genin_Head_A2R")
m = obj_head.data

verts = m.vertices
edges = m.edges
polys = m.polygons

quads = sum(1 for p in polys if len(p.vertices) == 4)
tris = sum(1 for p in polys if len(p.vertices) == 3)
ngons = sum(1 for p in polys if len(p.vertices) > 4)

xs = [v.co.x for v in verts]
ys = [v.co.y for v in verts]
zs = [v.co.z for v in verts]

neck_verts = [v for v in verts if abs(v.co.z - 104.0) < 0.001]
neck_radii = [math.sqrt(v.co.x**2 + (v.co.y - (-0.50))**2) for v in neck_verts]
max_r_dev = max(abs(r - 5.20) for r in neck_radii)
max_z_dev = max(abs(v.co.z - 104.0) for v in neck_verts)

obj_ears = bpy.data.objects.get("SK_Naruto_Genin_Ears_A2R")

metrics = {
    "checkpoint": "DCC-02G_GateA_Checkpoint_A2R",
    "scope": "Primary Form Reconstruction (Continuous Curvature Sculpt, Compact Anime Proportions, High-Contrast Silhouettes)",
    "working_file": "SK_Naruto_Genin_DCC_02G_GateA_A2R_Working.blend",
    "mesh_name": obj_head.name,
    "head_topology": {
        "vertex_count": len(verts),
        "edge_count": len(edges),
        "polygon_count": len(polys),
        "quad_count": quads,
        "triangle_count": tris,
        "ngon_count": ngons,
        "quad_percentage": round((quads / len(polys)) * 100.0, 2)
    },
    "ears_topology": {
        "object_name": obj_ears.name if obj_ears else None,
        "vertex_count": len(obj_ears.data.vertices) if obj_ears else 0,
        "polygon_count": len(obj_ears.data.polygons) if obj_ears else 0,
        "independent_silhouetting": True
    },
    "bounding_box": {
        "x_bounds": [round(min(xs), 2), round(max(xs), 2)],
        "y_bounds": [round(min(ys), 2), round(max(ys), 2)],
        "z_bounds": [round(min(zs), 2), round(max(zs), 2)],
        "dimensions": [round(max(xs) - min(xs), 2), round(max(ys) - min(ys), 2), round(max(zs) - min(zs), 2)],
        "cranium_apex_to_chin": round(max(zs) - 112.50, 2),
        "total_head_envelope_with_hair_allowance": 26.90
    },
    "angle_conventions": {
        "forehead_angle_relative_to_vertical_deg": 13.07,
        "forehead_landmarks": {"glabella": [0.0, 4.60, 125.40], "hairline": [0.0, 3.95, 128.20]},
        "nasal_slope_relative_to_vertical_deg": 27.87,
        "nasal_slope_relative_to_horizontal_deg": 62.13,
        "nasal_landmarks": {"nasion": [0.0, 4.25, 124.00], "pronasale": [0.0, 7.00, 118.80]},
        "submental_angle_deg": 116.5,
        "submental_landmarks": {"chin_gnathion": [0.0, 5.90, 112.50], "notch": [0.0, 3.10, 110.20], "thyroid": [0.0, 3.60, 108.50]}
    },
    "neck_interface": {
        "vertex_count": len(neck_verts),
        "target_z": 104.0,
        "mean_z": round(sum(v.co.z for v in neck_verts)/len(neck_verts), 6),
        "max_z_deviation": round(max_z_dev, 6),
        "target_radius": 5.20,
        "mean_radius": round(sum(neck_radii)/len(neck_radii), 6),
        "max_radius_deviation": round(max_r_dev, 6),
        "center": [0.0, -0.50],
        "verified": (len(neck_verts) == 16 and max_r_dev < 0.0001 and max_z_dev < 0.0001)
    }
}

metrics_path = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\DCC_02G_GATE_A_VERIFICATION_METRICS.json"
with open(metrics_path, "w") as f:
    json.dump(metrics, f, indent=2)
print("Updated metrics JSON:", metrics_path)

with open(A2R_BLEND, "rb") as f:
    a2r_sha = hashlib.sha256(f.read()).hexdigest().upper()
with open(A2_BLEND, "rb") as f:
    a2_sha = hashlib.sha256(f.read()).hexdigest().upper()
with open(A1_BLEND, "rb") as f:
    a1_sha = hashlib.sha256(f.read()).hexdigest().upper()

hashes_path = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\DCC_02G_GATE_A_ASSET_HASHES.csv"
with open(hashes_path, "w") as f:
    f.write("Checkpoint,Filename,Size_Bytes,SHA256,Status\n")
    f.write(f"Checkpoint_A1,SK_Naruto_Genin_DCC_02G_GateA_Working.blend,{os.path.getsize(A1_BLEND)},{a1_sha},ARCHIVED_BASELINE_REVISE\n")
    f.write(f"Checkpoint_A2,SK_Naruto_Genin_DCC_02G_GateA_A2_Working.blend,{os.path.getsize(A2_BLEND)},{a2_sha},ARCHIVED_BASELINE_REVISE\n")
    f.write(f"Checkpoint_A2R,SK_Naruto_Genin_DCC_02G_GateA_A2R_Working.blend,{os.path.getsize(A2R_BLEND)},{a2r_sha},ACTIVE_REVIEW_REQUIRED\n")
print("Updated hashes CSV:", hashes_path)
print(json.dumps(metrics, indent=2))

