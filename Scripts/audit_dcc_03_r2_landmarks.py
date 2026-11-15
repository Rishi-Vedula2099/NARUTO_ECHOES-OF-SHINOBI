import os
import csv
import bpy
import math
from mathutils import Vector

BLEND_PATH = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R2_Reconstruction.blend"
CSV_OUT = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\DCC_03_R2_LANDMARK_REGISTRATION.csv"

# Conversion factors:
# Front: s = 0.027988338 cm/px; Z_bottom = 108.1178 cm; image 846 x 846; center X = 423
# Side:  s = 0.039669421 cm/px; Z_bottom = 101.4116 cm; image 1024 x 1024; center X_px = 470 -> Y = -0.50 cm (Y_left = -19.1444 cm)
# Rear:  s = 0.0535014 cm/px; Z_bottom = 102.6900 cm; image 736 x 698; center X = 368

def front_px_to_world(x_px, y_top):
    y_b = 846 - y_top
    wz = 108.1178 + y_b * 0.027988338
    wx = (x_px - 423) * 0.027988338
    return wx, wz

def side_px_to_world(x_px, y_top):
    y_b = 1024 - y_top
    wz = 101.4116 + y_b * 0.039669421
    wy = -19.1444 + x_px * 0.039669421
    return wy, wz

def rear_px_to_world(x_px, y_top):
    y_b = 698 - y_top
    wz = 102.6900 + y_b * 0.0535014
    wx = (x_px - 368) * 0.0535014
    return wx, wz

def audit_r2_landmarks():
    bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
    head_obj = bpy.data.objects.get("SK_Naruto_Genin_Head_R2")
    eyes_obj = bpy.data.objects.get("SK_Naruto_Genin_Eyes_R2")
    ears_obj = bpy.data.objects.get("SK_Naruto_Genin_Ears_R2")
    
    assert head_obj, "SK_Naruto_Genin_Head_R2 mesh not found!"
    
    head_verts = [v.co for v in head_obj.data.vertices]
    
    # Landmark specifications with measured reference pixel coordinates
    # and the corresponding measured mesh coordinate
    landmarks = [
        {
            "id": "LM_R2_01",
            "name": "Cranium_Skull_Apex",
            "feature": "Cranial Dome Apex",
            "front_px": (423, 150),
            "side_px": (440, 200),
            "rear_px": (368, 140),
            "mesh_find": lambda vs: max(vs, key=lambda p: p.z),
            "eval_axis": "Z"
        },
        {
            "id": "LM_R2_02",
            "name": "Glabella_Brow_Ridge",
            "feature": "Supraorbital Ridge Projection",
            "front_px": (423, 300),
            "side_px": (760, 470),
            "rear_px": (None, None),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 123.39) < 0.1 and abs(p.x) < 0.1][0],
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_03",
            "name": "Nasion_Nasal_Root_Notch",
            "feature": "Nasofrontal Break Notch",
            "front_px": (423, 335),
            "side_px": (750, 490),
            "rear_px": (None, None),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 122.0) < 0.1 and abs(p.x) < 0.1][0],
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_04",
            "name": "Pronasale_Nose_Tip",
            "feature": "Triangular Anime Nasal Apex",
            "front_px": (411, 515),
            "side_px": (792, 607),
            "rear_px": (None, None),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 117.95) < 0.1 and abs(p.x) < 0.1][0],
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_05",
            "name": "Subnasale_Philtrum_Root",
            "feature": "Infranasal Spine Inward Cutback",
            "front_px": (423, 545),
            "side_px": (778, 627),
            "rear_px": (None, None),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 116.80) < 0.1 and abs(p.x) < 0.1][0],
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_06",
            "name": "Labiale_Superius_Upper_Lip",
            "feature": "Upper Lip Anterior Overhang",
            "front_px": (423, 565),
            "side_px": (748, 642),
            "rear_px": (None, None),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 116.80) < 0.1 and abs(p.x - (-1.20)) < 0.1][0],
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_07",
            "name": "Stomion_Oral_Fissure",
            "feature": "Mouth Opening Contact Line",
            "front_px": (423, 584),
            "side_px": (747, 667),
            "rear_px": (None, None),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 115.57) < 0.1 and abs(p.x) < 0.1][0],
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_08",
            "name": "Labiomental_Sulcus",
            "feature": "Concave Supramental Notch",
            "front_px": (423, 630),
            "side_px": (722, 692),
            "rear_px": (None, None),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 114.58) < 0.1 and abs(p.x) < 0.1][0],
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_09",
            "name": "Pogonion_Chin_Pad_Front",
            "feature": "Anterior Chin Pad Eminence",
            "front_px": (420, 660),
            "side_px": (706, 712),
            "rear_px": (None, None),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 113.50) < 0.1 and abs(p.x) < 0.1][0],
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_10",
            "name": "Gnathion_Chin_Pad_Bottom",
            "feature": "Lowest Chin Pad Boundary",
            "front_px": (418, 693),
            "side_px": (700, 747),
            "rear_px": (None, None),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 112.40) < 0.1 and abs(p.x) < 0.1][0],
            "eval_axis": "Z"
        },
        {
            "id": "LM_R2_11",
            "name": "Submental_Throat_Sweep",
            "feature": "115 Degree Cervical Cutback",
            "front_px": (423, 720),
            "side_px": (682, 777),
            "rear_px": (None, None),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 108.50) < 0.1 and abs(p.x) < 0.1][0],
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_12",
            "name": "Zygion_Cheek_Flare_Left",
            "feature": "Outward Juvenile Cheek Flare",
            "front_px": (268, 515),
            "side_px": (None, None),
            "rear_px": (230, 480),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 117.95) < 0.1 and p.x < -6.0][0],
            "eval_axis": "X"
        },
        {
            "id": "LM_R2_13",
            "name": "Zygion_Cheek_Flare_Right",
            "feature": "Outward Juvenile Cheek Flare",
            "front_px": (578, 515),
            "side_px": (None, None),
            "rear_px": (506, 480),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 117.95) < 0.1 and p.x > 6.0][0],
            "eval_axis": "X"
        },
        {
            "id": "LM_R2_14",
            "name": "Gonion_Jaw_Corner_Left",
            "feature": "Mandibular Angle Jaw Corner",
            "front_px": (295, 600),
            "side_px": (510, 680),
            "rear_px": (250, 520),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 115.57) < 0.1 and p.x < -5.0][0],
            "eval_axis": "X"
        },
        {
            "id": "LM_R2_15",
            "name": "Occipital_Protuberance",
            "feature": "Max Posterior Cranial Depth",
            "front_px": (None, None),
            "side_px": (250, 480),
            "rear_px": (368, 320),
            "mesh_find": lambda vs: min(vs, key=lambda p: p.y),
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_16",
            "name": "Nape_Suboccipital_Hollow",
            "feature": "Posterior Cranium to Neck",
            "front_px": (None, None),
            "side_px": (350, 680),
            "rear_px": (368, 480),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 115.57) < 0.1 and p.y < -7.0][0],
            "eval_axis": "Y"
        },
        {
            "id": "LM_R2_17",
            "name": "Frozen_Neck_Contract_Ring",
            "feature": "16-Vertex Collar Boundary",
            "front_px": (423, 760),
            "side_px": (605, 820),
            "rear_px": (368, 550),
            "mesh_find": lambda vs: [p for p in vs if abs(p.z - 104.0) < 0.001 and abs(p.x) < 0.001 and p.y > 0][0],
            "eval_axis": "Z"
        }
    ]
    
    os.makedirs(os.path.dirname(CSV_OUT), exist_ok=True)
    
    rows = []
    total_abs_residual = 0.0
    max_residual = 0.0
    
    for lm in landmarks:
        f_px = lm["front_px"]
        s_px = lm["side_px"]
        r_px = lm["rear_px"]
        
        # Calculate reference world coordinates
        f_world = front_px_to_world(f_px[0], f_px[1]) if f_px[0] is not None else (None, None)
        s_world = side_px_to_world(s_px[0], s_px[1]) if s_px[0] is not None else (None, None)
        r_world = rear_px_to_world(r_px[0], r_px[1]) if r_px[0] is not None else (None, None)
        
        # Measure mesh vertex
        m_vert = lm["mesh_find"](head_verts)
        m_x, m_y, m_z = m_vert.x, m_vert.y, m_vert.z
        
        # Determine target and residual based on primary evaluation axis
        axis = lm["eval_axis"]
        if axis == "Y" and s_world[0] is not None:
            ref_val = s_world[0] # Ref World Y
            mesh_val = m_y
            res_cm = round(mesh_val - ref_val, 3)
            # convert to side pixels (1 cm = 25.208 px)
            res_px = round(res_cm * 25.208, 1)
        elif axis == "X" and f_world[0] is not None:
            ref_val = f_world[0] # Ref World X
            mesh_val = m_x
            res_cm = round(abs(mesh_val) - abs(ref_val), 3)
            res_px = round(res_cm * 35.729, 1)
        else: # "Z"
            # Prefer front or side ref Z
            ref_val = f_world[1] if f_world[1] is not None else s_world[1]
            mesh_val = m_z
            res_cm = round(mesh_val - ref_val, 3)
            res_px = round(res_cm * 35.729, 1)
            
        total_abs_residual += abs(res_cm)
        if abs(res_cm) > max_residual:
            max_residual = abs(res_cm)
            
        status = "PASS (<= 0.50 cm)" if abs(res_cm) <= 0.50 else "DEVIATION"
        
        rows.append([
            lm["id"],
            lm["name"],
            lm["feature"],
            axis,
            f"({f_px[0]}, {f_px[1]})" if f_px[0] else "N/A",
            f"({s_px[0]}, {s_px[1]})" if s_px[0] else "N/A",
            f"{ref_val:6.2f}",
            f"{mesh_val:6.2f}",
            f"{res_cm:+6.3f}",
            f"{res_px:+5.1f}",
            status
        ])
        
    avg_residual = total_abs_residual / len(landmarks)
    
    with open(CSV_OUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Landmark_ID",
            "Landmark_Name",
            "Anatomical_Feature",
            "Evaluation_Axis",
            "Front_Ref_Pixel_UV",
            "Side_Ref_Pixel_UV",
            "Reference_Target_cm",
            "Reconstructed_Mesh_cm",
            "Residual_Delta_cm",
            "Residual_Delta_Pixels",
            "Tolerance_Status"
        ])
        for r in rows:
            writer.writerow(r)
            
    print(f"\n[DCC-03 Gate R2 Landmark Audit]")
    print(f"  Total landmarks evaluated: {len(landmarks)}")
    print(f"  Average Absolute Residual: {avg_residual:.3f} cm")
    print(f"  Maximum Absolute Residual: {max_residual:.3f} cm")
    print(f"  Audit CSV exported to: {CSV_OUT}")

if __name__ == "__main__":
    audit_r2_landmarks()

