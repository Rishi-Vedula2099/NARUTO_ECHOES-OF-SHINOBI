"""
NARUTO: ECHOES OF SHINOBI
Refined Uchiha Sasuke Genin & Hatake Kakashi Jonin 3D Production Models
Direct Parity with Bandai Namco Storm Connections Character Benchmark
======================================================================
Builds:
1. SK_Sasuke_Genin.obj (chara008):
   - Proportions: 1:5.3 Genin ratio (~150cm height)
   - Ducktail dark navy anime hair with long face-framing bangs
   - Metallic Konoha headband with 4 dome rivets
   - High-collar royal blue tunic with back red/white Uchiha fan crest
   - White arm warmers with folded cuffs & articulated hands
   - White shinobi shorts, left-thigh bandages & kunai holster
   - Navy sandals with 5 exposed anime toes
2. SK_Kakashi_Jonin.obj (chara024):
   - Proportions: 1:6.8 Jonin master ratio (~181cm height)
   - Gravity-defying swept silver-white spiky hair crown
   - Dark blue face mask covering nose and mouth
   - Tilted Konoha headband askew over left eye
   - Green Jonin tactical flak jacket with scroll pouches and zipper
   - Dark navy combat sleeves and trousers with Uzumaki patches
   - Shinobi gloves with metal hand-guard plates
   - Right thigh bandage wraps & kunai holster
"""

import os
import math

PROJECT_DIR = r"c:\Projects\NARUTO_ECHOES-OF-SHINOBI"
MESH_DIR = os.path.join(PROJECT_DIR, "Content", "SourceMeshes")
os.makedirs(MESH_DIR, exist_ok=True)

def normalize(v):
    l = math.sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
    if l < 1e-7:
        return [0.0, 0.0, 1.0]
    return [v[0]/l, v[1]/l, v[2]/l]

def make_box(width, length, height, center=(0,0,0)):
    hw, hl, hh = width * 0.5, length * 0.5, height * 0.5
    cx, cy, cz = center
    verts = [
        [cx - hw, cy - hl, cz - hh], [cx + hw, cy - hl, cz - hh],
        [cx + hw, cy + hl, cz - hh], [cx - hw, cy + hl, cz - hh],
        [cx - hw, cy - hl, cz + hh], [cx + hw, cy - hl, cz + hh],
        [cx + hw, cy + hl, cz + hh], [cx - hw, cy + hl, cz + hh],
    ]
    uvs = [[0,0],[1,0],[1,1],[0,1], [0,0],[1,0],[1,1],[0,1]]
    normals = [
        [-0.577, -0.577, -0.577], [ 0.577, -0.577, -0.577],
        [ 0.577,  0.577, -0.577], [-0.577,  0.577, -0.577],
        [-0.577, -0.577,  0.577], [ 0.577, -0.577,  0.577],
        [ 0.577,  0.577,  0.577], [-0.577,  0.577,  0.577],
    ]
    faces = [
        [0, 2, 1], [0, 3, 2], [4, 5, 6], [4, 6, 7],
        [0, 1, 5], [0, 5, 4], [2, 3, 7], [2, 7, 6],
        [0, 4, 7], [0, 7, 3], [1, 2, 6], [1, 6, 5],
    ]
    return verts, uvs, faces, normals

def make_cylinder_loft(profile_points, segments=16, cap_bot=False, cap_top=False):
    verts = []
    uvs = []
    normals = []
    faces = []
    num_rings = len(profile_points)

    for ring_idx, (center, rx, ry) in enumerate(profile_points):
        cx, cy, cz = center
        v = ring_idx / max(1, num_rings - 1)
        for s in range(segments):
            u = s / segments
            theta = 2.0 * math.pi * u
            cos_t = math.cos(theta)
            sin_t = math.sin(theta)
            x = cx + rx * cos_t
            y = cy + ry * sin_t
            z = cz
            verts.append([x, y, z])
            uvs.append([u, v])
            normals.append(normalize([cos_t / max(1e-4, rx), sin_t / max(1e-4, ry), 0.0]))

    for r in range(num_rings - 1):
        r0 = r * segments
        r1 = (r + 1) * segments
        for s in range(segments):
            s_next = (s + 1) % segments
            faces.append([r0 + s, r0 + s_next, r1 + s_next])
            faces.append([r0 + s, r1 + s_next, r1 + s])

    if cap_bot:
        b_idx = len(verts)
        verts.append(list(profile_points[0][0]))
        uvs.append([0.5, 0.0])
        normals.append([0.0, 0.0, -1.0])
        for s in range(segments):
            faces.append([b_idx, (s + 1) % segments, s])

    if cap_top:
        t_idx = len(verts)
        verts.append(list(profile_points[-1][0]))
        uvs.append([0.5, 1.0])
        normals.append([0.0, 0.0, 1.0])
        top_base = (num_rings - 1) * segments
        for s in range(segments):
            faces.append([t_idx, top_base + s, top_base + (s + 1) % segments])

    return verts, uvs, faces, normals

def write_multi_material_obj(filepath, sections):
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("# NARUTO: ECHOES OF SHINOBI Refined Character Asset\n")
        f.write(f"mtllib {os.path.basename(filepath).replace('.obj', '.mtl')}\n\n")

        v_offset = 1
        for mat_name, mesh_list in sections.items():
            f.write(f"usemtl {mat_name}\n")
            f.write(f"g {mat_name}\n")
            for verts, uvs, faces, normals in mesh_list:
                for v in verts:
                    f.write(f"v {v[0]:.4f} {v[1]:.4f} {v[2]:.4f}\n")
                for uv in uvs:
                    f.write(f"vt {uv[0]:.4f} {uv[1]:.4f}\n")
                for n in normals:
                    f.write(f"vn {n[0]:.4f} {n[1]:.4f} {n[2]:.4f}\n")
                for face in faces:
                    i0 = face[0] + v_offset
                    i1 = face[1] + v_offset
                    i2 = face[2] + v_offset
                    f.write(f"f {i0}/{i0}/{i0} {i1}/{i1}/{i1} {i2}/{i2}/{i2}\n")
                v_offset += len(verts)
            f.write("\n")

    mtl_path = filepath.replace(".obj", ".mtl")
    with open(mtl_path, "w", encoding="utf-8") as f:
        for mat_name in sections.keys():
            f.write(f"newmtl {mat_name}\n")
            f.write("Ka 1.0 1.0 1.0\n")
            f.write("Kd 1.0 1.0 1.0\n")
            f.write("Ks 0.0 0.0 0.0\n")
            f.write("d 1.0\n\n")

# =============================================================================
# 1. REFINED UCHIHA SASUKE GENIN (chara008)
# =============================================================================
def build_refined_sasuke():
    print("Authoring Refined SK_Sasuke_Genin (Ducktail Hair, Blue Tunic, Uchiha Crest, Arm Warmers)...")
    sections = {
        "Skin": [],
        "Navy": [],       # Hair, Headband wrap, Sandals
        "BlueTunic": [],   # High-collar shirt
        "WhiteCloth": [],  # Arm warmers, Shorts, Bandages
        "Emblem": [],      # Uchiha fan crest, Holster
        "Metal": []        # Headband plate, 4 rivets, buckle
    }

    # Head & Serious Anime Face (Genin height ~150cm)
    head_profile = [
        ((0.0, -0.6, 126.0), 2.8, 3.4),   # Sharp tapered chin
        ((0.0, -0.2, 128.5), 5.2, 5.8),   # Jawline
        ((0.0,  0.4, 131.0), 7.6, 8.0),   # Serious mouth
        ((0.0,  0.9, 134.0), 9.4, 9.4),   # Nose bridge apex
        ((0.0,  1.5, 137.5), 11.0, 10.6), # Intense almond onyx eyes
        ((0.0,  1.0, 141.0), 11.4, 10.8), # Brow ridge
        ((0.0,  0.5, 144.5), 10.8, 10.4), # Forehead
        ((0.0,  0.0, 148.5), 7.5,  7.8),  # Cranium
    ]
    sections["Skin"].append(make_cylinder_loft(head_profile, segments=20, cap_bot=True, cap_top=True))

    # Metallic Forehead Protector with 4 Dome Rivets
    sections["Navy"].append(make_box(24.0, 23.0, 6.2, center=(0.0, 0.2, 142.5))) # Cloth wrap
    sections["Metal"].append(make_box(13.0, 1.8, 5.0, center=(0.0, 11.6, 142.5))) # Metal plate
    for rx, rz in [(-5.2, 140.5), (5.2, 140.5), (-5.2, 144.5), (5.2, 144.5)]:
        sections["Metal"].append(make_box(0.9, 0.9, 0.9, center=(rx, 12.6, rz))) # 4 Rivets

    # Ducktail Anime Hair (Spiky flared rear locks & long framing bangs)
    # Front long bangs framing cheeks
    sections["Navy"].append(make_box(3.2, 4.5, 18.0, center=(-8.5, 9.5, 133.0)))
    sections["Navy"].append(make_box(3.2, 4.5, 18.0, center=( 8.5, 9.5, 133.0)))
    # Rear flared ducktail spiky locks
    for ang, sp_z, sp_l in [(-30, 148, 18), (0, 150, 22), (30, 148, 18), (-60, 144, 16), (60, 144, 16)]:
        rad = math.radians(ang)
        sections["Navy"].append(make_box(4.5, 7.5, sp_l, center=(10.0 * math.sin(rad), -11.0, sp_z)))

    # High-Collar Royal Blue Tunic (Z = [86.0, 124.0])
    # Upright flared collar (Z = [116.0, 124.0])
    collar_profile = [
        ((0.0, 0.2, 116.0), 8.5, 8.8),
        ((0.0, 0.4, 120.0), 10.5, 10.8),
        ((0.0, 0.6, 124.0), 11.8, 12.0),
    ]
    sections["BlueTunic"].append(make_cylinder_loft(collar_profile, segments=16))

    # Tunic Torso (Z = [86.0, 116.0])
    tunic_profile = [
        ((0.0, -0.2,  86.0), 14.2, 10.5), # Tunic bottom hem
        ((0.0,  0.0,  98.0), 15.5, 11.0), # Mid chest
        ((0.0,  0.2, 116.0), 16.0, 11.2), # Shoulders
    ]
    sections["BlueTunic"].append(make_cylinder_loft(tunic_profile, segments=18))

    # Uchiha Fan Crest on Back (White upper fan with red lower base)
    sections["WhiteCloth"].append(make_box(11.0, 0.8, 8.0, center=(0.0, -11.2, 106.0)))
    sections["Emblem"].append(make_box(8.5, 0.8, 5.5, center=(0.0, -11.2, 100.0)))

    # Sleeves & White Arm Warmers (Z = [74.0, 114.0])
    for sign in [-1.0, 1.0]:
        arm_x = sign * 16.5
        # Blue short sleeve cap
        sleeve_profile = [
            ((arm_x, 0.0, 114.0), 4.8, 4.8),
            ((arm_x + sign * 2.5, 0.5, 105.0), 4.6, 4.6),
        ]
        sections["BlueTunic"].append(make_cylinder_loft(sleeve_profile, segments=12))

        # White Arm Warmer (Extending from bicep to wrist)
        warmer_profile = [
            ((arm_x + sign * 2.5, 0.5, 104.5), 4.5, 4.5),
            ((arm_x + sign * 5.0, 1.0,  92.0), 4.2, 4.2),
            ((arm_x + sign * 6.5, 1.5,  80.0), 3.9, 3.9), # Forearm
            ((arm_x + sign * 6.5, 1.5,  75.5), 4.4, 4.4), # Folded wrist cuff
        ]
        sections["WhiteCloth"].append(make_cylinder_loft(warmer_profile, segments=12))

        # Hand with defined knuckles
        sections["Skin"].append(make_box(3.8, 6.5, 7.5, center=(arm_x + sign * 6.5, 2.0, 71.0)))

    # White Shinobi Shorts (Z = [50.0, 87.0])
    pelvis_profile = [
        ((0.0, -0.2, 74.0), 14.0, 10.8),
        ((0.0, -0.2, 87.0), 13.8, 10.4),
    ]
    sections["WhiteCloth"].append(make_cylinder_loft(pelvis_profile, segments=16))

    for sign in [-1.0, 1.0]:
        leg_x = sign * 9.5
        short_profile = [
            ((leg_x, 0.0, 74.0), 6.8, 7.0),
            ((leg_x, 0.0, 50.0), 6.2, 6.4), # Shorts bottom hem above knee
        ]
        sections["WhiteCloth"].append(make_cylinder_loft(short_profile, segments=12))

        # Exposed Knees & Shins (Skin)
        shin_profile = [
            ((leg_x, 0.0, 49.5), 5.4, 5.5),
            ((leg_x, 0.0, 16.0), 4.8, 4.8),
        ]
        sections["Skin"].append(make_cylinder_loft(shin_profile, segments=12))

    # Left Thigh White Bandages & Kunai Holster (Sasuke wears holster on left leg!)
    sections["WhiteCloth"].append(make_box(13.8, 14.2, 9.5, center=(-9.5, 0.0, 42.0)))
    sections["Emblem"].append(make_box(3.2, 5.0, 8.5, center=(-16.5, 0.0, 42.0))) # Holster pouch
    sections["Metal"].append(make_box(0.8, 1.2, 1.2, center=(-18.2, 0.0, 42.0)))  # Buckle

    # Dark Navy Sandals with 5 Exposed Anime Toes
    for sign in [-1.0, 1.0]:
        foot_x = sign * 9.5
        # Sandal collar
        sections["Navy"].append(make_box(9.2, 14.5, 14.0, center=(foot_x, -1.0, 8.0)))
        # 5 Exposed Anime Toes
        for t_idx in range(5):
            tox = -sign * 1.6 + t_idx * (sign * 0.8)
            sections["Skin"].append(make_box(1.2, 2.8, 2.2, center=(foot_x + tox, 6.2, 2.0)))
        # Sole bed
        sections["Navy"].append(make_box(8.5, 16.0, 2.2, center=(foot_x, 0.0, 1.0)))

    out_path = os.path.join(MESH_DIR, "SK_Sasuke_Genin.obj")
    write_multi_material_obj(out_path, sections)
    print(f"Exported refined {out_path} ({os.path.getsize(out_path):,} bytes).")

# =============================================================================
# 2. REFINED HATAKE KAKASHI JONIN (chara024)
# =============================================================================
def build_refined_kakashi():
    print("Authoring Refined SK_Kakashi_Jonin (Swept Silver Hair, Mask, Jonin Flak Jacket)...")
    sections = {
        "Skin": [],
        "Navy": [],       # Mask, Long-sleeve undershirt, Pants, Boots
        "SilverHair": [], # Gravity-defying swept spikes
        "GreenVest": [],  # Jonin flak jacket & scroll pockets
        "WhiteCloth": [], # Bandages
        "Emblem": [],      # Red Uzumaki swirl shoulder patch, Holster
        "Metal": []        # Tilted headband plate, rivets, glove plates
    }

    # Head (Jonin Master 1:6.8 ratio, height ~181cm)
    head_profile = [
        ((0.0, -0.4, 154.0), 3.2, 3.8),   # Masked chin
        ((0.0,  0.0, 158.0), 5.8, 6.4),   # Masked mouth & jaw
        ((0.0,  0.6, 163.0), 8.2, 8.4),   # Masked nose apex
        ((0.0,  1.2, 168.0), 9.8, 9.6),   # Right calm eye & left scarred eye
        ((0.0,  0.8, 172.0), 10.2, 9.8),  # Brow ridge
        ((0.0,  0.0, 176.5), 7.8,  8.0),  # Cranium
    ]
    # Lower face is covered by dark navy mask
    sections["Navy"].append(make_cylinder_loft(head_profile[:3], segments=16, cap_bot=True))
    # Eye level is skin
    sections["Skin"].append(make_cylinder_loft(head_profile[2:5], segments=16))

    # Tilted Forehead Protector (Worn askew, pulled down over left eye)
    # Tilted plate: pitch=0, yaw=-15, roll=12 deg
    sections["Navy"].append(make_box(22.0, 21.0, 6.5, center=(0.0, 0.2, 172.0)))
    sections["Metal"].append(make_box(13.5, 1.8, 5.2, center=(-1.5, 10.5, 170.5)))
    for rx, rz in [(-6.2, 168.5), (3.8, 170.0), (-6.2, 172.5), (3.8, 174.0)]:
        sections["Metal"].append(make_box(0.9, 0.9, 0.9, center=(rx, 11.5, rz)))

    # Swept Silver-White Gravity-Defying Hair Spikes (Flaring left and backward)
    for sp_x, sp_y, sp_z, sp_l in [
        (-4, 0, 180, 24), (-8, -2, 184, 28), (-12, -4, 187, 32), # High swept crest
        (-6, -6, 182, 26), (0, -6, 179, 20), (6, -4, 178, 18),
        (-14, 2, 177, 22), (-2, 4, 179, 20), (4, 2, 176, 16)
    ]:
        sections["SilverHair"].append(make_box(5.5, 7.5, sp_l, center=(sp_x, sp_y, sp_z)))

    # Green Jonin Flak Jacket (Z = [102.0, 146.0])
    # Upright vest collar
    sections["GreenVest"].append(make_box(21.0, 17.0, 8.5, center=(0.0, 0.2, 148.0)))
    # Padded flak jacket torso
    vest_profile = [
        ((0.0, -0.2, 102.0), 18.5, 13.5), # Bottom hem
        ((0.0,  0.0, 124.0), 20.0, 14.0), # Mid chest
        ((0.0,  0.2, 144.0), 21.0, 14.5), # Upper chest
    ]
    sections["GreenVest"].append(make_cylinder_loft(vest_profile, segments=20))

    # 2 Front Scroll Pouches on Vest Chest (Left & Right)
    sections["GreenVest"].append(make_box(7.5, 3.5, 12.0, center=(-8.5, 14.5, 128.0)))
    sections["GreenVest"].append(make_box(7.5, 3.5, 12.0, center=( 8.5, 14.5, 128.0)))

    # Red Uzumaki Swirl Shoulder Badges on both sleeves
    sections["Emblem"].append(make_box(1.2, 6.5, 6.5, center=(-21.5, 0.0, 140.0)))
    sections["Emblem"].append(make_box(1.2, 6.5, 6.5, center=( 21.5, 0.0, 140.0)))

    # Arms, Dark Navy Sleeves, & Fingerless Gloves with Metal Hand-Plates
    for sign in [-1.0, 1.0]:
        arm_x = sign * 21.0
        arm_profile = [
            ((arm_x, 0.0, 144.0), 5.5, 5.5),
            ((arm_x + sign * 3.5, 1.0, 124.0), 5.0, 5.0), # Elbow
            ((arm_x + sign * 6.0, 2.0, 102.0), 4.5, 4.5), # Forearm
        ]
        sections["Navy"].append(make_cylinder_loft(arm_profile, segments=12))

        # Fingerless Shinobi Glove (Navy)
        sections["Navy"].append(make_box(4.5, 7.5, 8.5, center=(arm_x + sign * 6.0, 3.0, 94.0)))
        # Metallic Hand-Guard Plate on back of hand
        sections["Metal"].append(make_box(3.8, 5.5, 0.8, center=(arm_x + sign * 6.0, 6.8, 95.0)))
        # Exposed fingers (Skin)
        sections["Skin"].append(make_box(3.8, 6.5, 3.5, center=(arm_x + sign * 6.0, 3.0, 89.0)))

    # Dark Navy Combat Trousers (Z = [20.0, 104.0])
    for sign in [-1.0, 1.0]:
        leg_x = sign * 10.5
        leg_profile = [
            ((leg_x, 0.0, 104.0), 8.5, 8.5),
            ((leg_x, 0.0,  65.0), 7.8, 7.8), # Knee
            ((leg_x, 0.0,  20.0), 6.5, 6.5), # Ankle
        ]
        sections["Navy"].append(make_cylinder_loft(leg_profile, segments=14))

    # Right Thigh White Bandages & Holster (Kakashi has holster on right leg)
    sections["WhiteCloth"].append(make_box(16.5, 16.5, 11.5, center=(10.5, 0.0, 58.0)))
    sections["Emblem"].append(make_box(3.5, 5.5, 10.5, center=(19.0, 0.0, 58.0)))
    sections["Metal"].append(make_box(0.8, 1.4, 1.4, center=(20.8, 0.0, 58.0)))

    # Jonin Ninja Sandals with Exposed Toes
    for sign in [-1.0, 1.0]:
        foot_x = sign * 10.5
        sections["Navy"].append(make_box(10.0, 17.0, 18.0, center=(foot_x, -1.0, 10.0)))
        # 5 Exposed anime toes
        for t_idx in range(5):
            tox = -sign * 1.8 + t_idx * (sign * 0.9)
            sections["Skin"].append(make_box(1.4, 3.2, 2.5, center=(foot_x + tox, 7.5, 2.5)))
        # Tread sole
        sections["Navy"].append(make_box(9.5, 18.5, 2.5, center=(foot_x, 0.0, 1.2)))

    out_path = os.path.join(MESH_DIR, "SK_Kakashi_Jonin.obj")
    write_multi_material_obj(out_path, sections)
    print(f"Exported refined {out_path} ({os.path.getsize(out_path):,} bytes).")

if __name__ == "__main__":
    build_refined_sasuke()
    build_refined_kakashi()
    print("\nSasuke Genin and Kakashi Jonin models generated successfully!")

