import bpy
import json
import os
import hashlib
import math

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_GateA_A2_Working.blend"
A1_BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_GateA_Working.blend"

bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)

obj = bpy.data.objects.get("SK_Naruto_Genin_Head_A2")
mesh = obj.data

verts = mesh.vertices
edges = mesh.edges
polys = mesh.polygons

quads = sum(1 for p in polys if len(p.vertices) == 4)
tris = sum(1 for p in polys if len(p.vertices) == 3)
ngons = sum(1 for p in polys if len(p.vertices) > 4)

xs = [v.co.x for v in verts]
ys = [v.co.y for v in verts]
zs = [v.co.z for v in verts]

neck_verts = [v for v in verts if abs(v.co.z - 104.0) < 0.001]
neck_count = len(neck_verts)
neck_radii = [math.sqrt(v.co.x**2 + (v.co.y - (-0.50))**2) for v in neck_verts]
mean_r = sum(neck_radii)/len(neck_radii) if neck_radii else 0.0
max_r_dev = max(abs(r - 5.20) for r in neck_radii) if neck_radii else 999.0
max_z_dev = max(abs(v.co.z - 104.0) for v in neck_verts) if neck_verts else 999.0

# Ears object metrics
obj_ears = bpy.data.objects.get("SK_Naruto_Genin_Ears")
ears_verts = len(obj_ears.data.vertices) if obj_ears else 0
ears_polys = len(obj_ears.data.polygons) if obj_ears else 0

metrics = {
    "checkpoint": "DCC-02G_GateA_Checkpoint_A2",
    "scope": "Designed Primary Anime Form (Cranium, Facial Wedge, Cheeks, Jaw, Orbital Recesses, Detached Ears)",
    "working_file": "SK_Naruto_Genin_DCC_02G_GateA_A2_Working.blend",
    "mesh_name": obj.name,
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
        "vertex_count": ears_verts,
        "polygon_count": ears_polys,
        "independent_silhouetting": True
    },
    "bounding_box": {
        "x_bounds": [round(min(xs), 2), round(max(xs), 2)],
        "y_bounds": [round(min(ys), 2), round(max(ys), 2)],
        "z_bounds": [round(min(zs), 2), round(max(zs), 2)],
        "dimensions": [round(max(xs) - min(xs), 2), round(max(ys) - min(ys), 2), round(max(zs) - min(zs), 2)],
        "head_height_chin_to_apex": round(max(zs) - 112.20, 2)
    },
    "neck_interface": {
        "vertex_count": neck_count,
        "target_z": 104.0,
        "mean_z": round(sum(v.co.z for v in neck_verts)/len(neck_verts), 6),
        "max_z_deviation": round(max_z_dev, 6),
        "target_radius": 5.20,
        "mean_radius": round(mean_r, 6),
        "max_radius_deviation": round(max_r_dev, 6),
        "center": [0.0, -0.50],
        "verified": (neck_count == 16 and max_r_dev < 0.0001 and max_z_dev < 0.0001)
    }
}

metrics_path = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\DCC_02G_GATE_A_VERIFICATION_METRICS.json"
with open(metrics_path, "w") as f:
    json.dump(metrics, f, indent=2)
print("Updated metrics JSON:", metrics_path)

# Hashes
with open(BLEND_PATH, "rb") as f:
    a2_sha = hashlib.sha256(f.read()).hexdigest().upper()
with open(A1_BLEND_PATH, "rb") as f:
    a1_sha = hashlib.sha256(f.read()).hexdigest().upper()

hashes_path = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\DCC_02G_GATE_A_ASSET_HASHES.csv"
with open(hashes_path, "w") as f:
    f.write("Checkpoint,Filename,Size_Bytes,SHA256,Status\n")
    f.write(f"Checkpoint_A1,SK_Naruto_Genin_DCC_02G_GateA_Working.blend,{os.path.getsize(A1_BLEND_PATH)},{a1_sha},ARCHIVED_BASELINE_REVISE\n")
    f.write(f"Checkpoint_A2,SK_Naruto_Genin_DCC_02G_GateA_A2_Working.blend,{os.path.getsize(BLEND_PATH)},{a2_sha},ACTIVE_REVIEW_REQUIRED\n")
print("Updated hashes CSV:", hashes_path)

print(json.dumps(metrics, indent=2))

