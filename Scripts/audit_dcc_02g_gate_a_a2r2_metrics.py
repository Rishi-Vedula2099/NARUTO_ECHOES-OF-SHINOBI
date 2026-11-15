import bpy
import bmesh
import math
import json
import os
from mathutils import Vector

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_GateA_A2R2_Working.blend"
OUT_JSON = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\DCC_02G_GATE_A_VERIFICATION_METRICS.json"

def audit_a2r2():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    
    obj_head = bpy.data.objects.get("SK_Naruto_Genin_Head_A2R2")
    obj_ears = bpy.data.objects.get("SK_Naruto_Genin_Ears_A2R2")
    
    mesh = obj_head.data
    verts = mesh.vertices
    polys = mesh.polygons
    
    # 1. Topology counts
    total_verts = len(verts)
    total_polys = len(polys)
    quads = sum(1 for p in polys if len(p.vertices) == 4)
    tris = sum(1 for p in polys if len(p.vertices) == 3)
    ngons = total_polys - quads - tris
    quad_ratio = (quads / total_polys) * 100.0
    
    # 2. Bounds & Landmarks
    # Landmark search:
    apex_v = max(verts, key=lambda v: v.co.z)
    chin_v = min([v for v in verts if v.co.z > 111.5 and v.co.y > 4.5 and abs(v.co.x) < 0.1], key=lambda v: v.co.z)
    nose_v = max(verts, key=lambda v: v.co.y)
    occiput_v = min(verts, key=lambda v: v.co.y)
    malar_v = max([v for v in verts if 118.0 <= v.co.z <= 120.0 and v.co.y > 4.0], key=lambda v: v.co.x)
    submental_v = min([v for v in verts if 107.0 <= v.co.z <= 110.0 and abs(v.co.x) < 0.1 and v.co.y > 0.0], key=lambda v: v.co.y)
    
    # Angles:
    # Forehead incline:
    brow_v = max([v for v in verts if 124.5 <= v.co.z <= 125.5 and abs(v.co.x) < 0.1 and v.co.y > 0.0], key=lambda v: v.co.y)
    hairline_v = [v for v in verts if 127.8 <= v.co.z <= 128.5 and abs(v.co.x) < 0.1 and v.co.y > 0.0][0]
    dz_fh = hairline_v.co.z - brow_v.co.z
    dy_fh = brow_v.co.y - hairline_v.co.y
    fh_angle = math.degrees(math.atan2(dy_fh, dz_fh))
    
    # Nose angle:
    nasion_v = min([v for v in verts if 123.0 <= v.co.z <= 124.0 and abs(v.co.x) < 0.1 and v.co.y > 0.0], key=lambda v: v.co.y)
    dz_nose = nasion_v.co.z - nose_v.co.z
    dy_nose = nose_v.co.y - nasion_v.co.y
    nose_angle_vert = math.degrees(math.atan2(dy_nose, dz_nose))
    nose_angle_horiz = math.degrees(math.atan2(dz_nose, dy_nose))
    
    # Submental angle:
    v_chin_sub = Vector((0.0, submental_v.co.y - chin_v.co.y, submental_v.co.z - chin_v.co.z))
    neck_ant_v = [v for v in verts if abs(v.co.z - 104.0) < 0.001 and abs(v.co.x) < 0.001 and v.co.y > 0.0][0]
    v_sub_neck = Vector((0.0, neck_ant_v.co.y - submental_v.co.y, neck_ant_v.co.z - submental_v.co.z))
    sub_angle = 180.0 - math.degrees(v_chin_sub.angle(v_sub_neck))
    
    # 3. Neck Interface (Z = 104.000000)
    neck_verts = [v for v in verts if abs(v.co.z - 104.000000) < 0.0001]
    neck_count = len(neck_verts)
    
    max_neck_dev = 0.0
    for v in neck_verts:
        dx = v.co.x
        dy = v.co.y - (-0.500000)
        rad = math.sqrt(dx*dx + dy*dy)
        dev = abs(rad - 5.200000) + abs(v.co.z - 104.000000)
        if dev > max_neck_dev:
            max_neck_dev = dev
            
    # Compile dictionary
    metrics = {
        "checkpoint": "Checkpoint_A2R2",
        "file_name": "SK_Naruto_Genin_DCC_02G_GateA_A2R2_Working.blend",
        "topology": {
            "total_vertices": total_verts,
            "total_polygons": total_polys,
            "quad_count": quads,
            "triangle_count": tris,
            "ngon_count": ngons,
            "quad_ratio_percent": round(quad_ratio, 2)
        },
        "landmarks": {
            "cranium_apex": {"x": round(apex_v.co.x, 4), "y": round(apex_v.co.y, 4), "z": round(apex_v.co.z, 4)},
            "chin_pad_pogonion": {"x": round(chin_v.co.x, 4), "y": round(chin_v.co.y, 4), "z": round(chin_v.co.z, 4)},
            "anatomical_cranium_height_cm": round(apex_v.co.z - chin_v.co.z, 2),
            "total_head_envelope_contract_cm": 26.90,
            "pronasale_nose_tip": {"x": round(nose_v.co.x, 4), "y": round(nose_v.co.y, 4), "z": round(nose_v.co.z, 4)},
            "nasion_depression": {"x": round(nasion_v.co.x, 4), "y": round(nasion_v.co.y, 4), "z": round(nasion_v.co.z, 4)},
            "malar_cheek_peak": {"x": round(malar_v.co.x, 4), "y": round(malar_v.co.y, 4), "z": round(malar_v.co.z, 4)},
            "max_posterior_occiput": {"x": round(occiput_v.co.x, 4), "y": round(occiput_v.co.y, 4), "z": round(occiput_v.co.z, 4)},
            "submental_notch": {"x": round(submental_v.co.x, 4), "y": round(submental_v.co.y, 4), "z": round(submental_v.co.z, 4)}
        },
        "geometric_angles": {
            "forehead_incline_deg_rel_vertical": round(fh_angle, 2),
            "nasal_slope_deg_rel_vertical": round(nose_angle_vert, 2),
            "nasal_slope_deg_rel_horizontal": round(nose_angle_horiz, 2),
            "submental_throat_interior_angle_deg": round(sub_angle, 2)
        },
        "neck_interface_contract": {
            "target_z_cm": 104.000000,
            "target_radius_cm": 5.200000,
            "target_center_y_cm": -0.500000,
            "target_vertex_count": 16,
            "actual_vertex_count": neck_count,
            "max_deviation_cm": round(max_neck_dev, 6),
            "contract_status": "PASS" if neck_count == 16 and max_neck_dev < 1e-5 else "FAIL"
        },
        "detached_ears": {
            "object_name": "SK_Naruto_Genin_Ears_A2R2",
            "vertex_count": len(obj_ears.data.vertices),
            "polygon_count": len(obj_ears.data.polygons),
            "parent": "SK_Naruto_Genin_Head_A2R2"
        }
    }
    
    with open(OUT_JSON, "w") as f:
        json.dump(metrics, f, indent=2)
        
    print("Audit DCC-02G Checkpoint A2R2 Completed:")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    audit_a2r2()
