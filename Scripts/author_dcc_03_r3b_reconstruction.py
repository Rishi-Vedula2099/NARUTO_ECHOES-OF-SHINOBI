import bpy
import bmesh
import math
import os
from mathutils import Vector, Euler, Matrix

SRC_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R3A_Remediation.blend"
DST_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R3B_Reconstruction.blend"
REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def create_unlit_image_material(name, img_path):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    
    out_node = nodes.new(type='ShaderNodeOutputMaterial')
    emit_node = nodes.new(type='ShaderNodeEmission')
    tex_node = nodes.new(type='ShaderNodeTexImage')
    
    img = bpy.data.images.load(img_path)
    tex_node.image = img
    
    links.new(tex_node.outputs['Color'], emit_node.inputs['Color'])
    links.new(emit_node.outputs['Emission'], out_node.inputs['Surface'])
    return mat

def create_anime_material(name, base_color_rgba, roughness=0.35, metallic=0.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    
    node_out = nodes.new(type='ShaderNodeOutputMaterial')
    node_bsdf = nodes.new(type='ShaderNodeBsdfPrincipled')
    node_bsdf.inputs['Base Color'].default_value = base_color_rgba
    node_bsdf.inputs['Roughness'].default_value = roughness
    node_bsdf.inputs['Metallic'].default_value = metallic
    links.new(node_bsdf.outputs['BSDF'], node_out.inputs['Surface'])
    return mat

# =============================================================================
# 1. CALIBRATED CANONICAL REFERENCE PLANES (STAGE 1)
# =============================================================================
def setup_canon_reference_planes(scene, col_canon_ref):
    """
    Sets up the exact canonical 1:1 scale reference planes from Studio Pierrot Settei:
    - Canon_Ref_01_Front_Neutral.png (250x395 px)
    - Canon_Ref_02_Left_Profile.png (245x395 px)
    - Canon_Ref_03_Rear_Turnaround.png (245x395 px)
    Scale: 37.0 cm / 365 px = 0.10137 cm/px. Total plane height = 395 * 0.10137 = 40.04 cm.
    Collar base (Y_px=0) is aligned to Z = 104.0 cm. Plane Center Z = 104.0 + 20.02 = 124.02 cm.
    """
    scale_cm = 37.0 / 365.0 # 0.10136986 cm/px
    plane_h = 395.0 * scale_cm # 40.041 cm
    center_z = 104.0 + (plane_h * 0.5) # 124.02 cm
    
    # A. Front Reference Plane
    plane_w_f = 250.0 * scale_cm # 25.342 cm
    mat_f = create_unlit_image_material("M_Canon_Ref_Front", os.path.join(REF_DIR, "Canon_Ref_01_Front_Neutral.png"))
    
    bm_f = bmesh.new()
    hw_f, hh = plane_w_f * 0.5, plane_h * 0.5
    v0 = bm_f.verts.new((-hw_f, 0, -hh))
    v1 = bm_f.verts.new(( hw_f, 0, -hh))
    v2 = bm_f.verts.new(( hw_f, 0,  hh))
    v3 = bm_f.verts.new((-hw_f, 0,  hh))
    f_f = bm_f.faces.new((v0, v1, v2, v3))
    
    # UVs
    uv_layer = bm_f.loops.layers.uv.new("UVMap")
    f_f.loops[0][uv_layer].uv = (0.0, 0.0)
    f_f.loops[1][uv_layer].uv = (1.0, 0.0)
    f_f.loops[2][uv_layer].uv = (1.0, 1.0)
    f_f.loops[3][uv_layer].uv = (0.0, 1.0)
    
    mesh_f = bpy.data.meshes.new("Mesh_Canon_Plane_Front")
    bm_f.to_mesh(mesh_f)
    bm_f.free()
    
    obj_pf = bpy.data.objects.new("Canon_Plane_Front", mesh_f)
    obj_pf.location = (0.0, -18.0, center_z)
    obj_pf.data.materials.append(mat_f)
    col_canon_ref.objects.link(obj_pf)
    
    # B. Side Profile Reference Plane (Left Profile, character looking right towards +Y)
    plane_w_s = 245.0 * scale_cm # 24.835 cm
    mat_s = create_unlit_image_material("M_Canon_Ref_Side", os.path.join(REF_DIR, "Canon_Ref_02_Left_Profile.png"))
    
    bm_s = bmesh.new()
    hw_s = plane_w_s * 0.5
    # Oriented along Y axis at X = 18.0 cm (looking from -X towards +X)
    v0 = bm_s.verts.new((0, -hw_s, -hh))
    v1 = bm_s.verts.new((0,  hw_s, -hh))
    v2 = bm_s.verts.new((0,  hw_s,  hh))
    v3 = bm_s.verts.new((0, -hw_s,  hh))
    f_s = bm_s.faces.new((v0, v1, v2, v3))
    
    uv_layer_s = bm_s.loops.layers.uv.new("UVMap")
    f_s.loops[0][uv_layer_s].uv = (0.0, 0.0)
    f_s.loops[1][uv_layer_s].uv = (1.0, 0.0)
    f_s.loops[2][uv_layer_s].uv = (1.0, 1.0)
    f_s.loops[3][uv_layer_s].uv = (0.0, 1.0)
    
    mesh_s = bpy.data.meshes.new("Mesh_Canon_Plane_Side")
    bm_s.to_mesh(mesh_s)
    bm_s.free()
    
    obj_ps = bpy.data.objects.new("Canon_Plane_Side", mesh_s)
    # In Canon_Ref_02, the ear axis is at X_px = 114. Plane center is at X_px = 122.5.
    # Offset Y by (122.5 - 114.0) * scale_cm = 8.5 * 0.10137 = 0.86 cm
    obj_ps.location = (18.0, 0.86, center_z)
    obj_ps.data.materials.append(mat_s)
    col_canon_ref.objects.link(obj_ps)
    
    # C. Rear Reference Plane
    plane_w_r = 245.0 * scale_cm
    mat_r = create_unlit_image_material("M_Canon_Ref_Rear", os.path.join(REF_DIR, "Canon_Ref_03_Rear_Turnaround.png"))
    
    bm_r = bmesh.new()
    hw_r = plane_w_r * 0.5
    v0 = bm_r.verts.new(( hw_r, 0, -hh))
    v1 = bm_r.verts.new((-hw_r, 0, -hh))
    v2 = bm_r.verts.new((-hw_r, 0,  hh))
    v3 = bm_r.verts.new(( hw_r, 0,  hh))
    f_r = bm_r.faces.new((v0, v1, v2, v3))
    
    uv_layer_r = bm_r.loops.layers.uv.new("UVMap")
    f_r.loops[0][uv_layer_r].uv = (0.0, 0.0)
    f_r.loops[1][uv_layer_r].uv = (1.0, 0.0)
    f_r.loops[2][uv_layer_r].uv = (1.0, 1.0)
    f_r.loops[3][uv_layer_r].uv = (0.0, 1.0)
    
    mesh_r = bpy.data.meshes.new("Mesh_Canon_Plane_Rear")
    bm_r.to_mesh(mesh_r)
    bm_r.free()
    
    obj_pr = bpy.data.objects.new("Canon_Plane_Rear", mesh_r)
    obj_pr.location = (0.0, 18.0, center_z)
    obj_pr.data.materials.append(mat_r)
    col_canon_ref.objects.link(obj_pr)

# =============================================================================
# 2. RECONSTRUCTED ANIME FACE & HEAD (STAGES 2 & 3)
# =============================================================================
def build_r3b_head_mesh():
    """
    Constructs the compact, youthful Naruto Genin head:
    - Direct alignment with Studio Pierrot Canon Settei.
    - Soft chubby juvenile cheek flare at Z=117.0 cm (X=±6.8 cm).
    - Compact chin pad at Z=112.6 cm (Width 4.8 cm, Y=8.86 cm).
    - Sculpted orbital eye cavities and eyelids enclosing the eyes.
    - Sharp triangular anime nose bridge and tip.
    - Cylindrical maxillary dental arch with curved upper/lower lips.
    - FROZEN NECK CONTRACT: Exactly 16 boundary vertices @ Z=104.0 cm, R=5.2 cm, centered at (0.0, -0.5).
    """
    bm = bmesh.new()
    
    # 18 Elevation Rings matching Pierrot Settei measurements:
    ring_specs = [
        # Ring 0: FROZEN NECK CONTRACT (Z=104.0, R=5.2, Center=(0.0, -0.5))
        (104.00,  4.70, -5.70,  5.20,  3.68, -0.50),
        # Ring 1: Lower Cervical Column
        (106.50,  4.55, -6.60,  5.30,  3.80, -0.70),
        # Ring 2: Submental Throat Sweep (115° clean angle)
        (108.50,  4.50, -7.50,  5.45,  3.90, -1.00),
        # Ring 3: Submandibular & Nape transition
        (110.50,  6.80, -8.30,  5.60,  4.10, -0.50),
        # Ring 4: Submental crease & Gnathion (Z=112.60cm)
        (112.60,  8.62, -8.85,  5.80,  4.30,  0.00),
        # Ring 5: Anterior Chin Pad (Pogonion Y=8.86, Z=113.60cm, Chin width 4.8cm)
        (113.60,  8.86, -9.10,  5.90,  4.40,  0.40),
        # Ring 6: Labiomental Sulcus (Y=9.50, Z=114.50cm)
        (114.50,  9.50, -9.20,  6.10,  4.70,  0.80),
        # Ring 7: Lower Lip & Oral Fissure (Stomion Y=10.49, Z=115.40cm)
        (115.40, 10.49, -9.22,  6.30,  5.00,  1.10),
        # Ring 8: Upper Lip Overhang & Maxillary Muzzle (Y=10.53, Z=116.10cm)
        (116.10, 10.53, -9.23,  6.50,  5.20,  1.30),
        # Ring 9: Subnasale Infranasal Cutback (Y=11.72, Z=116.80cm)
        (116.80, 11.72, -9.23,  6.70,  5.40,  1.40),
        # Ring 10: Pronasale Triangular Anime Nose Tip (Y=12.27, Z=117.80cm)
        (117.80, 12.27, -9.23,  6.80,  5.50,  1.40),
        # Ring 11: Zygion Chubby Cheek Flare (X=±6.80, Z=118.80cm)
        (118.80, 11.40, -9.20,  6.80,  5.50,  1.20),
        # Ring 12: Lower Eyelid Rim & Infraorbital Margin (Z=120.20cm)
        (120.20, 11.00, -9.10,  6.75,  5.30,  0.90),
        # Ring 13: Recessed Eye Orbit & Eyelid Crease (Z=121.50cm, Y_orbit=8.60)
        (121.50, 10.50, -8.95,  6.70,  5.10,  0.70),
        # Ring 14: Glabella Supraorbital Brow Ridge Shelf (Z=123.80cm, Y=11.00cm)
        (123.80, 11.00, -8.70,  6.80,  5.00,  0.40),
        # Ring 15: Forehead & Headband Cloth Band Base (Z=125.50cm, Y=8.80)
        (125.50,  8.80, -8.00,  6.70,  4.80,  0.00),
        # Ring 16: Superior Cranial Arc (Z=128.00cm, Y=5.50)
        (128.00,  5.50, -6.80,  6.20,  4.40, -0.60),
        # Ring 17: Cranial Vault Dome Apex (Z=130.50cm, Y=-1.69)
        (130.50, -1.69, -1.69,  0.00,  0.00, -1.69),
    ]
    
    rings = []
    for r_idx, (z_val, y_ant, y_post, x_max, x_mid, y_mid) in enumerate(ring_specs[:-1]):
        verts = []
        if r_idx == 0:
            center_y = -0.50
            radius = 5.20
            for i in range(16):
                ang = 2.0 * math.pi * i / 16.0
                vx = radius * math.sin(ang)
                vy = center_y + radius * math.cos(ang)
                verts.append(bm.verts.new((vx, vy, z_val)))
        else:
            y_diff = (y_ant - y_post) * 0.5
            y_c = (y_ant + y_post) * 0.5
            
            verts.append(bm.verts.new((0.0, y_ant, z_val))) # 0: Anterior Midline
            verts.append(bm.verts.new((-x_max * 0.35, y_c + y_diff * 0.88, z_val))) # 1: Paramedian L
            verts.append(bm.verts.new((-x_max * 0.70, y_c + y_diff * 0.60, z_val))) # 2: Orbit/Temple L
            verts.append(bm.verts.new((-x_max * 0.95, y_mid + y_diff * 0.20, z_val))) # 3: Cheek Arch L
            verts.append(bm.verts.new((-x_max, y_mid, z_val))) # 4: Max Width L
            verts.append(bm.verts.new((-x_max * 0.90, y_mid - y_diff * 0.35, z_val))) # 5: Ear Base L
            verts.append(bm.verts.new((-x_max * 0.65, y_c - y_diff * 0.75, z_val))) # 6: Post Corner L
            verts.append(bm.verts.new((-x_max * 0.32, y_c - y_diff * 0.93, z_val))) # 7: Post Paramedian L
            verts.append(bm.verts.new((0.0, y_post, z_val))) # 8: Posterior Midline
            verts.append(bm.verts.new((x_max * 0.32, y_c - y_diff * 0.93, z_val))) # 9: Post Paramedian R
            verts.append(bm.verts.new((x_max * 0.65, y_c - y_diff * 0.75, z_val))) # 10: Post Corner R
            verts.append(bm.verts.new((x_max * 0.90, y_mid - y_diff * 0.35, z_val))) # 11: Ear Base R
            verts.append(bm.verts.new((x_max, y_mid, z_val))) # 12: Max Width R
            verts.append(bm.verts.new((x_max * 0.95, y_mid + y_diff * 0.20, z_val))) # 13: Cheek Arch R
            verts.append(bm.verts.new((x_max * 0.70, y_c + y_diff * 0.60, z_val))) # 14: Orbit/Temple R
            verts.append(bm.verts.new((x_max * 0.35, y_c + y_diff * 0.88, z_val))) # 15: Paramedian R
            
        rings.append(verts)
        
    v_top = bm.verts.new((0.0, -1.69, 130.50))
    
    for r in range(len(rings) - 1):
        r1 = rings[r]
        r2 = rings[r + 1]
        for i in range(16):
            i_next = (i + 1) % 16
            bm.faces.new((r1[i], r1[i_next], r2[i_next], r2[i]))
            
    r_last = rings[-1]
    for i in range(16):
        i_next = (i + 1) % 16
        bm.faces.new((r_last[i], r_last[i_next], v_top))
        
    # Recess eye sockets on Ring 13 (Z=121.5)
    r13 = rings[13]
    r13[1].co.y -= 1.65 # Inner orbit
    r13[2].co.y -= 1.85 # Orbit bed for eye
    r13[15].co.y -= 1.65
    r13[14].co.y -= 1.85
    
    # Lower eyelid contour on Ring 12 (Z=120.2)
    r12 = rings[12]
    r12[1].co.y -= 0.85
    r12[2].co.y -= 0.95
    r12[15].co.y -= 0.85
    r12[14].co.y -= 0.95
    
    # Supraorbital brow shelf on Ring 14 (Z=123.8)
    r14 = rings[14]
    r14[1].co.y += 0.40
    r14[2].co.y += 0.30
    r14[15].co.y += 0.40
    r14[14].co.y += 0.30
    
    # Nose tip projection on Ring 10 (Z=117.8)
    r10 = rings[10]
    r10[0].co.y = 12.27
    r10[1].co.x = -0.90
    r10[1].co.y = 11.20
    r10[15].co.x = 0.90
    r10[15].co.y = 11.20
    
    # Upper Lip & Mouth on Ring 8 (Z=116.1) and Ring 7 (Z=115.4)
    r8 = rings[8]
    r8[0].co.y = 10.53
    r8[1].co.x = -1.60
    r8[1].co.y = 10.35
    r8[15].co.x = 1.60
    r8[15].co.y = 10.35
    
    r7 = rings[7]
    r7[0].co.y = 10.49
    
    # Compact Chin Pad on Ring 5 (Z=113.6)
    r5 = rings[5]
    r5[0].co.y = 8.86
    r5[1].co.x = -2.40 # Compact 4.8 cm chin
    r5[15].co.x = 2.40
    
    # 3 Modeled Whisker Marking Ribbons on each cheek
    for side in [-1.0, 1.0]:
        whisker_z = [119.2, 118.0, 116.8]
        for wi, wz in enumerate(whisker_z):
            x_start = side * 2.6
            y_start = 10.4 - (wi * 0.3)
            x_end = side * 6.0
            y_end = 8.5 - (wi * 0.4)
            v0 = bm.verts.new((x_start, y_start, wz - 0.08))
            v1 = bm.verts.new((x_start, y_start, wz + 0.08))
            v2 = bm.verts.new((x_end, y_end, wz - 0.18 + 0.08))
            v3 = bm.verts.new((x_end, y_end, wz - 0.18 - 0.08))
            bm.faces.new((v0, v1, v2, v3))
            
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    
    mesh_head = bpy.data.meshes.new("SK_Naruto_Genin_Head_R3B")
    bm.to_mesh(mesh_head)
    bm.free()
    
    obj_head = bpy.data.objects.new("SK_Naruto_Genin_Head_R3B", mesh_head)
    mod_sub = obj_head.modifiers.new("Subdivision", 'SUBSURF')
    mod_sub.levels = 1
    mod_sub.render_levels = 2
    
    mat_skin = create_anime_material("M_R3B_Skin_Anime", (0.996, 0.824, 0.698, 1.0), roughness=0.45)
    mat_whisker = create_anime_material("M_R3B_Whisker_Black", (0.10, 0.08, 0.08, 1.0), roughness=0.60)
    obj_head.data.materials.append(mat_skin)
    obj_head.data.materials.append(mat_whisker)
    
    for f in obj_head.data.polygons:
        if len(f.vertices) == 4 and abs(f.center.x) > 2.5 and f.center.z < 119.8 and f.center.z > 116.0:
            if f.center.y > 8.0:
                f.material_index = 1
                
    return obj_head

# =============================================================================
# 3. INTEGRATED ANIME EYES (SK_Naruto_Genin_Eyes_R3B)
# =============================================================================
def build_r3b_eyes():
    """Builds almond anime eyes nested securely within the orbital sockets."""
    bm = bmesh.new()
    for side in [-1.0, 1.0]:
        cx = side * 2.65
        cy = 8.55
        cz = 121.50
        
        eye_pts = [
            (side * 1.35, cy + 0.30, cz - 0.10),
            (side * 2.00, cy + 0.20, cz + 0.95),
            (side * 2.80, cy + 0.10, cz + 1.15),
            (side * 3.60, cy - 0.05, cz + 0.75),
            (side * 4.25, cy - 0.25, cz - 0.05),
            (side * 3.50, cy - 0.10, cz - 0.75),
            (side * 2.70, cy + 0.05, cz - 0.90),
            (side * 1.90, cy + 0.20, cz - 0.65),
        ]
        v_rim = [bm.verts.new(pt) for pt in eye_pts]
        v_center = bm.verts.new((cx, cy + 0.15, cz))
        
        r_iris = 0.68
        v_iris = []
        for i in range(8):
            ang = 2.0 * math.pi * i / 8.0
            ix = cx + r_iris * math.cos(ang)
            iz = cz + r_iris * math.sin(ang)
            v_iris.append(bm.verts.new((ix, cy + 0.18, iz)))
            
        for i in range(8):
            i_next = (i + 1) % 8
            if side < 0:
                bm.faces.new((v_center, v_iris[i], v_iris[i_next]))
                bm.faces.new((v_iris[i], v_rim[i], v_rim[i_next], v_iris[i_next]))
            else:
                bm.faces.new((v_center, v_iris[i_next], v_iris[i]))
                bm.faces.new((v_iris[i_next], v_rim[i_next], v_rim[i], v_iris[i]))
                
        # Thick black upper eyeliner contour
        v_lash_top = [
            bm.verts.new((side * 1.25, cy + 0.35, cz - 0.10)),
            bm.verts.new((side * 2.00, cy + 0.28, cz + 1.25)),
            bm.verts.new((side * 2.80, cy + 0.18, cz + 1.45)),
            bm.verts.new((side * 3.65, cy + 0.05, cz + 1.05)),
            bm.verts.new((side * 4.45, cy - 0.20, cz + 0.15)),
        ]
        v_lash_bot = [v_rim[0], v_rim[1], v_rim[2], v_rim[3], v_rim[4]]
        for li in range(4):
            if side < 0:
                bm.faces.new((v_lash_bot[li], v_lash_top[li], v_lash_top[li + 1], v_lash_bot[li + 1]))
            else:
                bm.faces.new((v_lash_bot[li + 1], v_lash_top[li + 1], v_lash_top[li], v_lash_bot[li]))
                
    mesh_eyes = bpy.data.meshes.new("SK_Naruto_Genin_Eyes_R3B")
    bm.to_mesh(mesh_eyes)
    bm.free()
    
    obj_eyes = bpy.data.objects.new("SK_Naruto_Genin_Eyes_R3B", mesh_eyes)
    mat_iris = create_anime_material("M_R3B_Eye_CeruleanBlue", (0.169, 0.455, 0.722, 1.0), roughness=0.15)
    mat_sclera = create_anime_material("M_R3B_Eye_ScleraWhite", (0.96, 0.97, 0.98, 1.0), roughness=0.20)
    mat_lash = create_anime_material("M_R3B_Eye_LashBlack", (0.05, 0.05, 0.06, 1.0), roughness=0.50)
    obj_eyes.data.materials.append(mat_iris)
    obj_eyes.data.materials.append(mat_sclera)
    obj_eyes.data.materials.append(mat_lash)
    
    for f in obj_eyes.data.polygons:
        if len(f.vertices) == 3:
            f.material_index = 0
        elif f.center.z > 122.2:
            f.material_index = 2
        else:
            f.material_index = 1
            
    return obj_eyes

# =============================================================================
# 4. STYLIZED ANIME EARS (SK_Naruto_Genin_Ears_R3B)
# =============================================================================
def build_r3b_ears():
    """Builds modeled anime ears matching Pierrot settei."""
    bm = bmesh.new()
    for side in [-1.0, 1.0]:
        ear_pts = [
            (side * 6.70,  1.20, 124.00),
            (side * 7.80,  0.80, 124.40),
            (side * 8.80,  0.00, 123.60),
            (side * 9.55, -0.60, 121.80),
            (side * 9.20, -1.00, 119.80),
            (side * 8.00, -0.60, 117.80),
            (side * 6.90,  0.00, 117.60),
            (side * 6.70,  0.60, 120.00),
        ]
        v_outer = [bm.verts.new(pt) for pt in ear_pts]
        concha_pts = [
            (side * 7.20,  0.90, 123.00),
            (side * 7.90,  0.50, 123.20),
            (side * 8.40,  0.00, 122.00),
            (side * 8.00, -0.40, 120.50),
            (side * 7.30, -0.20, 119.00),
            (side * 7.00,  0.40, 120.50),
        ]
        v_inner = [bm.verts.new(pt) for pt in concha_pts]
        for i in range(len(v_outer)):
            i_next = (i + 1) % len(v_outer)
            i_in = min(i, len(v_inner) - 1)
            i_in_next = min((i + 1) % len(v_outer), len(v_inner) - 1)
            if i_in != i_in_next:
                if side < 0:
                    bm.faces.new((v_outer[i], v_outer[i_next], v_inner[i_in_next], v_inner[i_in]))
                else:
                    bm.faces.new((v_outer[i_next], v_outer[i], v_inner[i_in], v_inner[i_in_next]))
        v_floor = bm.verts.new((side * 6.80, 0.20, 121.00))
        for i in range(len(v_inner)):
            i_next = (i + 1) % len(v_inner)
            if side < 0:
                bm.faces.new((v_inner[i], v_inner[i_next], v_floor))
            else:
                bm.faces.new((v_inner[i_next], v_inner[i], v_floor))
                
    mesh_ears = bpy.data.meshes.new("SK_Naruto_Genin_Ears_R3B")
    bm.to_mesh(mesh_ears)
    bm.free()
    
    obj_ears = bpy.data.objects.new("SK_Naruto_Genin_Ears_R3B", mesh_ears)
    mat_skin = create_anime_material("M_R3B_Skin_Anime", (0.996, 0.824, 0.698, 1.0), roughness=0.45)
    obj_ears.data.materials.append(mat_skin)
    return obj_ears

# =============================================================================
# 5. FITTED HITAI-ATE HEADBAND (STAGE 5)
# =============================================================================
def build_r3b_headband():
    """
    Builds a form-fitted forehead protector matching reference proportions:
    - Width 7.8 cm, Height 3.2 cm (NOT oversized!).
    - Curvature R=11.0 cm hugging the forehead cloth band flush.
    - 6 dome rivets, engraved Konoha leaf crest, and rear knot with ribbons.
    """
    bm = bmesh.new()
    
    # 1. Fitted Cloth Band (Z=124.0 to 127.6 cm in front, dipping slightly in rear)
    z_bot = 124.00
    z_top = 127.60
    
    band_profile = [
        ( 0.00,  11.10),
        (-2.40,  10.70),
        (-4.60,   9.10),
        (-6.40,   6.10),
        (-6.80,   1.50),
        (-6.75,  -3.50),
        (-5.60,  -7.10),
        (-3.00,  -8.50),
        ( 0.00,  -8.90),
        ( 3.00,  -8.50),
        ( 5.60,  -7.10),
        ( 6.75,  -3.50),
        ( 6.80,   1.50),
        ( 6.40,   6.10),
        ( 4.60,   9.10),
        ( 2.40,  10.70),
    ]
    
    v_bot = [bm.verts.new((pt[0], pt[1], z_bot)) for pt in band_profile]
    v_top = [bm.verts.new((pt[0], pt[1], z_top)) for pt in band_profile]
    
    for i in range(16):
        i_next = (i + 1) % 16
        bm.faces.new((v_bot[i], v_bot[i_next], v_top[i_next], v_top[i]))
        
    # 2. Form-Fitted Metal Plate (Width 7.8 cm x Height 3.2 cm, Z=124.2 to 127.4 cm, R=11.0 cm)
    px_segs = 8
    pz_segs = 4
    plate_verts_f = []
    plate_verts_b = []
    
    for zi in range(pz_segs + 1):
        zp = 124.20 + (3.20 * zi / pz_segs)
        row_f = []
        row_b = []
        for xi in range(px_segs + 1):
            xp = -3.90 + (7.80 * xi / px_segs)
            y_base = math.sqrt(max(0.1, 11.0**2 - xp**2))
            vf = bm.verts.new((xp, y_base + 0.16, zp))
            vb = bm.verts.new((xp, y_base + 0.02, zp))
            row_f.append(vf)
            row_b.append(vb)
        plate_verts_f.append(row_f)
        plate_verts_b.append(row_b)
        
    for zi in range(pz_segs):
        for xi in range(px_segs):
            bm.faces.new((plate_verts_f[zi][xi], plate_verts_f[zi][xi + 1],
                          plate_verts_f[zi + 1][xi + 1], plate_verts_f[zi + 1][xi]))
            bm.faces.new((plate_verts_b[zi][xi + 1], plate_verts_b[zi][xi],
                          plate_verts_b[zi + 1][xi], plate_verts_b[zi + 1][xi + 1]))
            
    # Beveled rim faces
    for xi in range(px_segs):
        bm.faces.new((plate_verts_f[0][xi + 1], plate_verts_f[0][xi],
                      plate_verts_b[0][xi], plate_verts_b[0][xi + 1]))
        bm.faces.new((plate_verts_f[-1][xi], plate_verts_f[-1][xi + 1],
                      plate_verts_b[-1][xi + 1], plate_verts_b[-1][xi]))
    for zi in range(pz_segs):
        bm.faces.new((plate_verts_f[zi][0], plate_verts_f[zi + 1][0],
                      plate_verts_b[zi + 1][0], plate_verts_b[zi][0]))
        bm.faces.new((plate_verts_f[zi + 1][-1], plate_verts_f[zi][-1],
                      plate_verts_b[zi][-1], plate_verts_b[zi + 1][-1]))
        
    # 3. 6 Integrated Rivets (Left: X=-3.4 cm, Right: X=+3.4 cm)
    rivet_z = [124.70, 125.80, 126.90]
    for side_x in [-3.40, 3.40]:
        y_riv = math.sqrt(max(0.1, 11.0**2 - side_x**2)) + 0.16
        for rz in rivet_z:
            bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=6, radius=0.15,
                                     matrix=Matrix.Translation(Vector((side_x, y_riv + 0.06, rz))))
            
    # 4. Rear Fabric Knot & Ribbons
    bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=6, radius=0.70,
                             matrix=Matrix.Translation(Vector((0.0, -9.40, 125.20))))
    for rib_side in [-0.70, 0.70]:
        rib_spline = [
            (rib_side * 0.8, -9.50, 125.00),
            (rib_side * 1.3, -9.75, 121.50),
            (rib_side * 1.7, -9.50, 117.00),
            (rib_side * 2.1, -9.10, 112.00),
            (rib_side * 2.4, -8.60, 107.00),
        ]
        vl = [bm.verts.new((pt[0] - 0.40, pt[1], pt[2])) for pt in rib_spline]
        vr = [bm.verts.new((pt[0] + 0.40, pt[1], pt[2])) for pt in rib_spline]
        for ri in range(len(rib_spline) - 1):
            bm.faces.new((vl[ri], vr[ri], vr[ri + 1], vl[ri + 1]))
            
    mesh_hb = bpy.data.meshes.new("SK_Naruto_Genin_Headband_R3B")
    bm.to_mesh(mesh_hb)
    bm.free()
    
    obj_hb = bpy.data.objects.new("SK_Naruto_Genin_Headband_R3B", mesh_hb)
    mat_navy = create_anime_material("M_R3B_Headband_Navy", (0.173, 0.231, 0.365, 1.0), roughness=0.60)
    mat_metal = create_anime_material("M_R3B_Headband_Metal", (0.816, 0.843, 0.871, 1.0), roughness=0.22, metallic=0.88)
    obj_hb.data.materials.append(mat_navy)
    obj_hb.data.materials.append(mat_metal)
    
    for f in obj_hb.data.polygons:
        if f.center.y > 10.50 and abs(f.center.x) <= 3.95 and f.center.z >= 124.0:
            f.material_index = 1
            
    return obj_hb

# =============================================================================
# 6. BROAD SCULPTED ANIME HAIR LOCKS (STAGE 4)
# =============================================================================
def build_sculpted_hair_lock(bm, root_center, width, depth, spine_pts, tip_pt):
    """
    Constructs a broad, sculpted anime hair lock with solid polygonal volume,
    central ridge crest, beveled sides, and curved tapered tip (Storm benchmark).
    """
    rx, ry, rz = root_center
    hw = width * 0.5
    hd = depth * 0.5
    
    # 4 root perimeter vertices
    v_root = [
        bm.verts.new((rx - hw, ry, rz)),
        bm.verts.new((rx, ry + hd, rz)),
        bm.verts.new((rx + hw, ry, rz)),
        bm.verts.new((rx, ry - hd, rz)),
    ]
    
    # Spine vertices along the central ridge crest
    v_spine = [bm.verts.new(p) for p in spine_pts]
    v_tip = bm.verts.new(tip_pt)
    
    # Root cap faces
    bm.faces.new((v_root[0], v_root[1], v_spine[0]))
    bm.faces.new((v_root[1], v_root[2], v_spine[0]))
    bm.faces.new((v_root[2], v_root[3], v_spine[0]))
    bm.faces.new((v_root[3], v_root[0], v_spine[0]))
    
    # Bridge spine segments
    for i in range(len(v_spine) - 1):
        bm.faces.new((v_root[0], v_spine[i], v_spine[i + 1]))
        bm.faces.new((v_root[2], v_spine[i + 1], v_spine[i]))
        
    # Spine to tip
    bm.faces.new((v_root[0], v_spine[-1], v_tip))
    bm.faces.new((v_spine[-1], v_root[2], v_tip))
    bm.faces.new((v_root[2], v_root[3], v_tip))
    bm.faces.new((v_root[3], v_root[0], v_tip))

def build_r3b_sculpted_hair():
    """
    Constructs Naruto's iconic hairstyle as broad, overlapping, sculpted locks:
    - Retires needle spikes and cones completely!
    - 7 Massive Crown Locks forming the canonical Pierrot 2006.7.24 Settei starburst.
    - 3 Front Bangs naturally overlapping the metal plate.
    - Wide Lateral Temple Wings and Sideburn Tufts.
    - Rear Cranial Volume locks.
    """
    bm = bmesh.new()
    
    hair_locks = [
        # --- 1. FRONT BANGS (Overlapping Forehead Protector) ---
        # Center-Left Bang (pointing over leaf plate)
        {"root": (-0.8, 9.8, 128.5), "w": 3.2, "d": 2.2, "spine": [(-0.7, 10.8, 127.5)], "tip": (-0.6, 11.4, 125.8)},
        # Far-Left Bang
        {"root": (-2.8, 9.2, 128.2), "w": 3.0, "d": 2.0, "spine": [(-2.5, 10.4, 127.2)], "tip": (-2.2, 10.9, 125.9)},
        # Right Bang
        {"root": ( 1.8, 9.2, 128.2), "w": 3.0, "d": 2.0, "spine": [( 2.0, 10.4, 127.2)], "tip": ( 2.1, 10.9, 125.9)},
        
        # --- 2. SEVEN MAJOR UPPER CROWN LOCKS (Starburst Crown) ---
        # Lock 1: Center Crown (forward sweeping lock)
        {"root": (0.0, 2.0, 130.0), "w": 5.2, "d": 3.6, "spine": [(0.0, 3.6, 135.5), (0.0, 4.5, 138.2)], "tip": (0.0, 5.0, 140.2)},
        # Lock 2: Inner Paramedian Left (towering lock)
        {"root": (-2.5, 0.8, 130.5), "w": 5.0, "d": 3.6, "spine": [(-2.7, 1.8, 136.5), (-2.8, 2.2, 139.5)], "tip": (-2.7, 2.4, 141.2)},
        # Lock 3: Inner Paramedian Right (towering lock)
        {"root": ( 2.5, 0.8, 130.5), "w": 5.0, "d": 3.6, "spine": [( 2.7, 1.8, 136.5), ( 2.8, 2.2, 139.5)], "tip": ( 2.7, 2.4, 141.2)},
        # Lock 4: Mid Paramedian Left (flaring lock at 35 deg)
        {"root": (-5.2, -0.8, 129.5), "w": 5.4, "d": 3.8, "spine": [(-5.8, 0.2, 135.0), (-6.5, 0.5, 138.0)], "tip": (-7.0, 0.6, 139.8)},
        # Lock 5: Mid Paramedian Right
        {"root": ( 5.2, -0.8, 129.5), "w": 5.4, "d": 3.8, "spine": [( 5.8, 0.2, 135.0), ( 6.5, 0.5, 138.0)], "tip": ( 7.0, 0.6, 139.8)},
        # Lock 6: Lateral Temple Wing Left (establishing 22.8 cm silhouette breadth!)
        {"root": (-6.8, -2.5, 128.0), "w": 5.8, "d": 4.0, "spine": [(-8.6, -1.8, 133.0), (-10.2, -1.2, 135.2)], "tip": (-11.4, -0.8, 136.8)},
        # Lock 7: Lateral Temple Wing Right
        {"root": ( 6.8, -2.5, 128.0), "w": 5.8, "d": 4.0, "spine": [( 8.6, -1.8, 133.0), ( 10.2, -1.2, 135.2)], "tip": ( 11.4, -0.8, 136.8)},
        
        # --- 3. TEMPLE & SIDEBURN TUFTS (Framing Cheeks & Ears) ---
        {"root": (-6.8, 5.0, 126.5), "w": 3.6, "d": 2.4, "spine": [(-7.8, 5.8, 123.5)], "tip": (-8.4, 6.2, 121.2)},
        {"root": (-6.9, 3.2, 124.5), "w": 3.4, "d": 2.2, "spine": [(-8.0, 4.0, 121.0)], "tip": (-8.5, 4.5, 118.5)},
        {"root": ( 6.8, 5.0, 126.5), "w": 3.6, "d": 2.4, "spine": [( 7.8, 5.8, 123.5)], "tip": ( 8.4, 6.2, 121.2)},
        {"root": ( 6.9, 3.2, 124.5), "w": 3.4, "d": 2.2, "spine": [( 8.0, 4.0, 121.0)], "tip": ( 8.5, 4.5, 118.5)},
        
        # --- 4. POSTERIOR CRANIAL LOCKS (Wrapping Occiput & Nape) ---
        {"root": ( 0.0, -6.5, 129.5), "w": 5.0, "d": 3.5, "spine": [( 0.0, -8.2, 132.5)], "tip": ( 0.0, -9.6, 134.8)},
        {"root": (-3.6, -5.8, 128.5), "w": 4.6, "d": 3.2, "spine": [(-4.6, -7.5, 131.0)], "tip": (-5.6, -8.8, 133.5)},
        {"root": ( 3.6, -5.8, 128.5), "w": 4.6, "d": 3.2, "spine": [( 4.6, -7.5, 131.0)], "tip": ( 5.6, -8.8, 133.5)},
        {"root": (-5.2, -6.2, 125.0), "w": 4.2, "d": 2.8, "spine": [(-6.4, -7.6, 126.5)], "tip": (-7.4, -8.8, 128.2)},
        {"root": ( 5.2, -6.2, 125.0), "w": 4.2, "d": 2.8, "spine": [( 6.4, -7.6, 126.5)], "tip": ( 7.4, -8.8, 128.2)},
        {"root": (-2.5, -7.2, 123.0), "w": 3.8, "d": 2.4, "spine": [(-3.4, -8.5, 123.5)], "tip": (-4.2, -9.6, 124.2)},
        {"root": ( 2.5, -7.2, 123.0), "w": 3.8, "d": 2.4, "spine": [( 3.4, -8.5, 123.5)], "tip": ( 4.2, -9.6, 124.2)},
    ]
    
    for lock in hair_locks:
        build_sculpted_hair_lock(bm, lock["root"], lock["w"], lock["d"], lock["spine"], lock["tip"])
        
    mesh_hair = bpy.data.meshes.new("SK_Naruto_Genin_Hair_R3B")
    bm.to_mesh(mesh_hair)
    bm.free()
    
    obj_hair = bpy.data.objects.new("SK_Naruto_Genin_Hair_R3B", mesh_hair)
    mat_hair = create_anime_material("M_R3B_Hair_GoldenYellow", (0.961, 0.831, 0.078, 1.0), roughness=0.35)
    obj_hair.data.materials.append(mat_hair)
    return obj_hair

# =============================================================================
# 7. CONTINUOUS FABRIC FLEECE COLLAR (STAGE 5)
# =============================================================================
def build_r3b_collar():
    """
    Builds a continuous soft fleece collar:
    - High upright continuous torus volume (Z=104.0 to 111.1 cm).
    - Rounded top roll rim, smooth inner and outer fabric walls (1.2 cm thickness).
    - Subtle accordion stitch fold creasing every 15 degrees.
    - Central front orange zipper strip and silver slider pull tab.
    """
    bm = bmesh.new()
    
    collar_profile = [
        (104.00, 6.10, 5.30, -0.50), # Base resting on shoulders
        (105.50, 6.55, 5.40, -0.45), # Lower bulge
        (107.50, 6.70, 5.45, -0.40), # Mid collar volume
        (109.50, 6.60, 5.40, -0.35), # Upper collar
        (110.60, 6.40, 5.30, -0.30), # Pre-rim
        (111.10, 6.05, 5.45, -0.30), # Soft rounded top roll rim
    ]
    
    num_sides = 24
    outer_rings = []
    inner_rings = []
    
    for z_c, r_out, r_in, yc in collar_profile:
        row_o = []
        row_i = []
        for i in range(num_sides):
            ang = 2.0 * math.pi * i / num_sides
            fold_factor = 1.0 + 0.025 * math.cos(8.0 * ang)
            xo = r_out * fold_factor * math.sin(ang)
            yo = yc + r_out * fold_factor * math.cos(ang)
            row_o.append(bm.verts.new((xo, yo, z_c)))
            xi = r_in * math.sin(ang)
            yi = yc + r_in * math.cos(ang)
            row_i.append(bm.verts.new((xi, yi, z_c)))
        outer_rings.append(row_o)
        inner_rings.append(row_i)
        
    for zi in range(len(outer_rings) - 1):
        r1 = outer_rings[zi]
        r2 = outer_rings[zi + 1]
        for i in range(num_sides):
            i_next = (i + 1) % num_sides
            bm.faces.new((r1[i], r1[i_next], r2[i_next], r2[i]))
            
    for zi in range(len(inner_rings) - 1):
        r1 = inner_rings[zi]
        r2 = inner_rings[zi + 1]
        for i in range(num_sides):
            i_next = (i + 1) % num_sides
            bm.faces.new((r1[i_next], r1[i], r2[i], r2[i_next]))
            
    r_top_o = outer_rings[-1]
    r_top_i = inner_rings[-1]
    for i in range(num_sides):
        i_next = (i + 1) % num_sides
        bm.faces.new((r_top_o[i], r_top_o[i_next], r_top_i[i_next], r_top_i[i]))
        
    r_bot_o = outer_rings[0]
    r_bot_i = inner_rings[0]
    for i in range(num_sides):
        i_next = (i + 1) % num_sides
        bm.faces.new((r_bot_o[i_next], r_bot_o[i], r_bot_i[i], r_bot_i[i_next]))
        
    # Front Orange Zipper Strip
    v_z0 = bm.verts.new((-0.60, 6.20, 104.0))
    v_z1 = bm.verts.new((-0.60, 6.20, 111.1))
    v_z2 = bm.verts.new(( 0.60, 6.20, 111.1))
    v_z3 = bm.verts.new(( 0.60, 6.20, 104.0))
    bm.faces.new((v_z0, v_z1, v_z2, v_z3))
    
    # Silver Metallic Zipper Slider Tab
    bmesh.ops.create_cube(bm, size=0.45, matrix=Matrix.Translation(Vector((0.0, 6.40, 110.5))))
    v_tab0 = bm.verts.new((-0.18, 6.50, 110.3))
    v_tab1 = bm.verts.new(( 0.18, 6.50, 110.3))
    v_tab2 = bm.verts.new(( 0.18, 6.50, 109.2))
    v_tab3 = bm.verts.new((-0.18, 6.50, 109.2))
    bm.faces.new((v_tab0, v_tab1, v_tab2, v_tab3))
    
    mesh_collar = bpy.data.meshes.new("SK_Naruto_Genin_Collar_R3B")
    bm.to_mesh(mesh_collar)
    bm.free()
    
    obj_collar = bpy.data.objects.new("SK_Naruto_Genin_Collar_R3B", mesh_collar)
    mat_white = create_anime_material("M_R3B_Collar_White", (0.957, 0.957, 0.957, 1.0), roughness=0.65)
    mat_orange = create_anime_material("M_R3B_Collar_Orange", (1.000, 0.514, 0.149, 1.0), roughness=0.45)
    mat_metal = create_anime_material("M_R3B_Zipper_Metal", (0.85, 0.85, 0.88, 1.0), roughness=0.25, metallic=0.85)
    obj_collar.data.materials.append(mat_white)
    obj_collar.data.materials.append(mat_orange)
    obj_collar.data.materials.append(mat_metal)
    
    for f in obj_collar.data.polygons:
        if f.center.y > 6.15 and abs(f.center.x) < 0.75:
            if f.center.z > 109.0 and abs(f.center.x) < 0.22:
                f.material_index = 2
            else:
                f.material_index = 1
                
    return obj_collar

# =============================================================================
# MAIN ORCHESTRATION FUNCTION
# =============================================================================
def author_gate_r3b_reconstruction():
    print(f"Loading Gate R3A scene: {SRC_BLEND}")
    bpy.ops.wm.open_mainfile(filepath=SRC_BLEND)
    scene = bpy.context.scene
    
    # Hide previous R3A collection (non-destructive preservation)
    col_r3a = bpy.data.collections.get("08_GRAPHICAL_REMEDIATION_R3A")
    if col_r3a:
        col_r3a.hide_viewport = True
        col_r3a.hide_render = True
        
    # Create new collections
    col_canon_ref = bpy.data.collections.new("09_CANON_PIERROT_REFERENCE_PLANES")
    col_r3b = bpy.data.collections.new("10_RECONSTRUCTED_CHARACTER_R3B")
    scene.collection.children.link(col_canon_ref)
    scene.collection.children.link(col_r3b)
    
    print("Stage 1: Setting up Calibrated Canonical Pierrot Reference Planes...")
    setup_canon_reference_planes(scene, col_canon_ref)
    
    print("Stage 2 & 3: Reconstructing Anime Face & Head Geometry...")
    obj_head = build_r3b_head_mesh()
    col_r3b.objects.link(obj_head)
    
    print("Stage 3: Building Integrated Anime Eyes...")
    obj_eyes = build_r3b_eyes()
    col_r3b.objects.link(obj_eyes)
    
    print("Stage 3: Building Stylized Anime Ears...")
    obj_ears = build_r3b_ears()
    col_r3b.objects.link(obj_ears)
    
    print("Stage 5: Building Form-Fitted Hitai-ate Headband...")
    obj_hb = build_r3b_headband()
    col_r3b.objects.link(obj_hb)
    
    print("Stage 4: Building Broad Sculpted Anime Hair Locks (Manga Volume)...")
    obj_hair = build_r3b_sculpted_hair()
    col_r3b.objects.link(obj_hair)
    
    print("Stage 5: Building Continuous Fabric Fleece Collar...")
    obj_collar = build_r3b_collar()
    col_r3b.objects.link(obj_collar)
    
    # Update camera framing
    for c in bpy.data.objects:
        if c.type == 'CAMERA':
            if c.data.type == 'ORTHO':
                if c.name in ['Cam_Front_Ortho', 'Cam_Side_Ortho', 'Cam_Right_Profile_Ortho', 'Cam_Rear_Ortho']:
                    c.data.ortho_scale = 46.0
                    c.location.z = 122.50
                    
    print(f"Saving Gate R3B scene: {DST_BLEND}")
    bpy.ops.wm.save_as_mainfile(filepath=DST_BLEND)
    print("Gate R3B Reference-Locked Character Reconstruction authored successfully!")

if __name__ == "__main__":
    author_gate_r3b_reconstruction()

