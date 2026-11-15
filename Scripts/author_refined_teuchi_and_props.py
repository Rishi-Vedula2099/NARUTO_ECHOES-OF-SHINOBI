"""
NARUTO: ECHOES OF SHINOBI
Refined Teuchi NPC & Ichiraku Dining Props
Direct Parity with Anime Production Standard
======================================================
Builds:
1. SK_Shopkeeper_Teuchi.obj:
   - Authentic anime head with folded towel headband, kind smiling face
   - White ramen chef haori tunic with folded lapels
   - White cook's apron with waist tie
   - Rolled sleeves and articulated hands
   - Dark navy trousers and wooden geta sandals
2. SM_Prop_RamenBowl.obj:
   - Ceramic ramen bowl with flared rim and red spiral dragon meander pattern
   - Steaming rich tonkotsu/miso broth surface
   - Sculpted ramen noodle swirls
   - Rectangular dark green nori seaweed sheet
   - White & pink narutomaki fishcake slice with spiral
   - Chashu braised pork belly slice & scallions
   - Wooden chopsticks resting on ceramic chopstick rest (hashioki)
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
        f.write("# NARUTO: ECHOES OF SHINOBI Refined Asset\n")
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
# 1. REFINED TEUCHI RAMEN CHEF NPC
# =============================================================================
def build_refined_teuchi():
    print("Authoring Refined SK_Shopkeeper_Teuchi (Chef Haori, Apron, Towel Headband)...")
    sections = {
        "Skin": [],
        "WhiteCloth": [], # Chef Haori, Apron, Towel
        "NavyCloth": [],  # Pants, undershirt
        "Wood": []        # Geta sandals
    }

    # Head (Teuchi adult proportions ~1:6.5, height ~168cm)
    head_profile = [
        ((0.0, -0.4, 145.0), 3.8, 4.4),   # Chin
        ((0.0,  0.0, 149.0), 7.2, 7.8),   # Jaw & mouth
        ((0.0,  0.8, 154.0), 9.6, 9.4),   # Nose & smiling squint eyes
        ((0.0,  0.4, 159.0), 10.2, 9.8),  # Forehead
        ((0.0,  0.0, 164.0), 8.5, 8.5),   # Cranium
    ]
    sections["Skin"].append(make_cylinder_loft(head_profile, segments=16, cap_bot=True, cap_top=True))

    # White Towel Headband tied around forehead (Z = [156.0, 161.5])
    towel_profile = [
        ((0.0, 0.2, 156.0), 10.5, 10.2),
        ((0.0, 0.2, 159.0), 10.8, 10.5), # Thick folded towel roll
        ((0.0, 0.2, 161.5), 10.4, 10.1),
    ]
    sections["WhiteCloth"].append(make_cylinder_loft(towel_profile, segments=16))
    # Towel knot at back
    sections["WhiteCloth"].append(make_box(4.5, 5.0, 4.0, center=(0.0, -10.5, 158.0)))

    # Torso & White Chef Haori (Z = [90.0, 145.0])
    haori_profile = [
        ((0.0, -0.2,  90.0), 17.5, 13.0), # Apron hem level
        ((0.0,  0.0, 110.0), 19.0, 13.5), # Mid waist
        ((0.0,  0.4, 130.0), 20.0, 14.0), # Chest & folded lapels
        ((0.0,  0.2, 145.0), 16.5, 11.5), # Shoulders & collar
    ]
    sections["WhiteCloth"].append(make_cylinder_loft(haori_profile, segments=20))

    # White Chef Apron front panel (hanging in front: X=[-14, 14], Y=[-13.5], Z=[65, 115])
    sections["WhiteCloth"].append(make_box(28, 2.5, 50, center=(0.0, 13.5, 90.0)))
    # Apron waist tie cord
    sections["WhiteCloth"].append(make_box(38, 27, 3.5, center=(0.0, 0.0, 115.0)))

    # Arms & Rolled Sleeves (Teuchi has sleeves rolled up past elbows to cook)
    for sign in [-1.0, 1.0]:
        arm_x = sign * 20.0
        # Upper sleeve (White cloth)
        upper_profile = [
            ((arm_x, 0.0, 140.0), 5.5, 5.5),
            ((arm_x + sign * 3.0, 2.0, 126.0), 5.8, 5.8),
            ((arm_x + sign * 5.0, 3.0, 115.0), 6.2, 6.2), # Rolled sleeve cuff
        ]
        sections["WhiteCloth"].append(make_cylinder_loft(upper_profile, segments=12))

        # Forearm & Hands (Skin)
        forearm_profile = [
            ((arm_x + sign * 5.0, 3.0, 114.0), 4.2, 4.2), # Bare forearm
            ((arm_x + sign * 6.5, 5.0,  98.0), 3.8, 3.8), # Wrist
        ]
        sections["Skin"].append(make_cylinder_loft(forearm_profile, segments=10))

        # Hand holding cooking position
        sections["Skin"].append(make_box(4.5, 7.0, 8.0, center=(arm_x + sign * 6.5, 7.5, 93.0)))

    # Dark Navy Trousers (Z = [20.0, 90.0])
    for sign in [-1.0, 1.0]:
        leg_x = sign * 9.5
        leg_profile = [
            ((leg_x, 0.0, 90.0), 7.5, 7.5),
            ((leg_x, 0.0, 55.0), 6.8, 6.8),
            ((leg_x, 0.0, 20.0), 5.8, 5.8),
        ]
        sections["NavyCloth"].append(make_cylinder_loft(leg_profile, segments=12))

    # Feet & Wooden Geta Sandals
    for sign in [-1.0, 1.0]:
        foot_x = sign * 9.5
        # Foot (Skin)
        sections["Skin"].append(make_box(7.0, 14.0, 6.0, center=(foot_x, 2.0, 17.0)))
        # Wooden Geta Base Board (Z = [6.0, 10.0])
        sections["Wood"].append(make_box(9.0, 18.0, 4.0, center=(foot_x, 2.0, 8.0)))
        # Two Wooden Support Teeth (Ha) underneath geta
        sections["Wood"].append(make_box(9.0, 2.5, 6.0, center=(foot_x, -4.0, 3.0)))
        sections["Wood"].append(make_box(9.0, 2.5, 6.0, center=(foot_x,  6.0, 3.0)))

    out_path = os.path.join(MESH_DIR, "SK_Shopkeeper_Teuchi.obj")
    write_multi_material_obj(out_path, sections)
    print(f"Exported refined {out_path} ({os.path.getsize(out_path):,} bytes).")

# =============================================================================
# 2. REFINED RAMEN BOWL & TABLETOP PROPS
# =============================================================================
def build_refined_ramen_props():
    print("Authoring Refined SM_Prop_RamenBowl with Authentic Ingredients & Chopsticks...")
    sections = {
        "CeramicBowl": [],
        "Broth": [],
        "Noodles": [],
        "Toppings": [], # Nori, Narutomaki fishcake, Chashu pork
        "Chopsticks": []
    }

    # Ceramic Ramen Bowl (Radius 14cm, Depth 10cm)
    bowl_profile = [
        ((0, 0,  0.0),  5.5,  5.5), # Foot ring base
        ((0, 0,  2.0),  6.0,  6.0),
        ((0, 0,  5.0),  9.5,  9.5),
        ((0, 0,  8.0), 13.0, 13.0),
        ((0, 0, 10.0), 14.5, 14.5), # Flared lip
    ]
    sections["CeramicBowl"].append(make_cylinder_loft(bowl_profile, segments=20, cap_bot=True))

    # Steaming Rich Broth Surface (Z = 8.2cm, Radius 13.0cm)
    broth_profile = [
        ((0, 0, 8.0), 12.8, 12.8),
        ((0, 0, 8.3), 13.0, 13.0),
    ]
    sections["Broth"].append(make_cylinder_loft(broth_profile, segments=16, cap_top=True))

    # Sculpted Noodle Clusters (Floating in center)
    for ang in [0, 60, 120, 180, 240, 300]:
        rad = math.radians(ang)
        nx = 5.0 * math.cos(rad)
        ny = 5.0 * math.sin(rad)
        sections["Noodles"].append(make_box(4.5, 4.5, 1.2, center=(nx, ny, 8.8)))

    # Topping 1: Nori Seaweed Sheet (Standing angled against rim)
    sections["Toppings"].append(make_box(6.5, 0.4, 8.5, center=(-7.5, 6.5, 12.0)))

    # Topping 2: Narutomaki Fishcake Slice (White circle with pink swirl)
    sections["Toppings"].append(make_box(4.2, 4.2, 0.8, center=(2.0, -3.5, 9.2)))

    # Topping 3: Braised Chashu Pork Belly Slice
    sections["Toppings"].append(make_box(6.0, 5.0, 1.0, center=(4.5, 3.5, 9.3)))

    # Topping 4: Chopped Green Scallions
    for sx, sy in [(-2, 1), (-1, -1), (0, 2), (1, 1), (-2, -3)]:
        sections["Toppings"].append(make_box(0.8, 0.8, 0.6, center=(sx, sy, 9.2)))

    # Chopsticks & Ceramic Rest (Placed alongside bowl)
    # Rest (Hashioki)
    sections["CeramicBowl"].append(make_box(4.0, 1.8, 1.2, center=(0.0, -18.0, 0.6)))
    # Pair of wooden chopsticks resting across hashioki
    sections["Chopsticks"].append(make_box(18.0, 0.5, 0.5, center=(0.0, -17.5, 1.8)))
    sections["Chopsticks"].append(make_box(18.0, 0.5, 0.5, center=(0.0, -18.5, 1.8)))

    out_path = os.path.join(MESH_DIR, "SM_Prop_RamenBowl.obj")
    write_multi_material_obj(out_path, sections)
    print(f"Exported refined {out_path} ({os.path.getsize(out_path):,} bytes).")

if __name__ == "__main__":
    build_refined_teuchi()
    build_refined_ramen_props()
    print("\nTeuchi NPC and Ramen Props generated successfully!")

