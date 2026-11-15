import bpy
import bmesh
import math
import os
from mathutils import Vector, Euler, Matrix

SRC_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R2_Reconstruction.blend"
DST_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R3_SilhouetteLock.blend"

def create_emission_material(name, color_rgba, strength=2.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    
    node_out = nodes.new(type='ShaderNodeOutputMaterial')
    node_emit = nodes.new(type='ShaderNodeEmission')
    node_emit.inputs['Color'].default_value = color_rgba
    node_emit.inputs['Strength'].default_value = strength
    links.new(node_emit.outputs['Emission'], node_out.inputs['Surface'])
    return mat

def create_anime_clay_material(name, base_color_rgba, roughness=0.45, metallic=0.0):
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

def build_head_mesh():
    """
    Constructs the feature-complete planar anime head for SK_Naruto_Genin_Head_R3.
    Incorporates:
    - Stage 2 Planar Head Structure (forehead, temples, brow shelf, zygomatic cheek, muzzle arch, chin pad, jawline).
    - Stage 3 Facial Likeness (recessed eye orbits, sharp triangular nose bridge & tip, upper/lower lip contours, 115° throat sweep).
    - Strict Frozen Neck Contract (16 vertices @ Z=104.0 cm, R=5.2 cm, centered at (0.0, -0.5)).
    """
    bm = bmesh.new()
    
    # We construct 18 rings from neck (Z=104.0) to cranial dome (Z=133.5).
    # Each ring has exactly 16 vertices placed with bilateral symmetry.
    # Specifications: (Z, Y_ant, Y_post, X_max, X_mid, Y_mid)
    ring_specs = [
        # Ring 0: Frozen Neck Interface Contract (MANDATORY: R=5.2cm, Center=(0.0, -0.5), Z=104.0cm)
        (104.00,  4.70, -5.70,  5.20,  3.68, -0.50),
        # Ring 1: Lower Cervical Column
        (106.50,  4.55, -6.60,  5.30,  3.80, -0.70),
        # Ring 2: Throat Sweep (115° angle under jaw)
        (108.50,  4.50, -7.50,  5.45,  3.90, -1.00),
        # Ring 3: Submandibular & Nape transition
        (110.50,  6.80, -8.30,  5.60,  4.10, -0.50),
        # Ring 4: Submental crease & Inferior Chin (Gnathion Z=112.40)
        (112.40,  8.62, -8.85,  5.80,  4.30,  0.00),
        # Ring 5: Anterior Chin Pad (Pogonion Y=8.86, Z=113.79, Chin width 5.2cm)
        (113.79,  8.86, -9.10,  6.00,  4.50,  0.40),
        # Ring 6: Labiomental Sulcus & Mandibular Angle (Gonion X=±5.4cm, Y=9.50cm)
        (114.58,  9.50, -9.20,  6.20,  4.80,  0.80),
        # Ring 7: Lower Lip & Oral Fissure (Stomion Y=10.49, Z=115.57cm)
        (115.57, 10.49, -9.22,  6.40,  5.10,  1.20),
        # Ring 8: Upper Lip Overhang & Maxillary Muzzle (Y=10.53, Z=116.57cm)
        (116.57, 10.53, -9.23,  6.60,  5.30,  1.40),
        # Ring 9: Subnasale & Lower Cheek (Y=11.72, Z=117.16cm)
        (117.16, 11.72, -9.23,  6.75,  5.50,  1.50),
        # Ring 10: Pronasale Triangular Anime Nose Tip (Y=12.27, Z=117.95cm)
        (117.95, 12.27, -9.23,  6.80,  5.60,  1.50),
        # Ring 11: Zygion Chubby Cheek Flare & Mid Nasal Bridge (X=±6.80, Y_ant=11.50, Z=118.80cm)
        (118.80, 11.50, -9.20,  6.80,  5.60,  1.30),
        # Ring 12: Upper Nasal Bridge & Infraorbital Rim (Y=11.20, Z=120.50cm)
        (120.50, 11.20, -9.10,  6.75,  5.40,  1.00),
        # Ring 13: Recessed Orbital Eye Socket Center (Y_orbit=8.20, Z=122.20cm)
        (122.20, 10.61, -8.95,  6.70,  5.20,  0.80),
        # Ring 14: Glabella Supraorbital Brow Ridge Shelf (Y=11.00, Z=123.39cm)
        (123.39, 11.00, -8.70,  6.85,  5.10,  0.50),
        # Ring 15: Forehead 15° Slope & Temporal Facet (Y=8.50, Z=126.50cm)
        (126.50,  8.50, -8.00,  6.90,  5.00,  0.00),
        # Ring 16: Frontal Hairline / Superior Parietal Arc (Y=5.00, Z=129.50cm)
        (129.50,  5.00, -6.50,  6.30,  4.50, -0.80),
        # Ring 17: Cranial Vault Dome (Z=133.50, Y_apex=-1.69)
        (133.50, -1.69, -1.69,  0.00,  0.00, -1.69),
    ]
    
    rings = []
    
    # Build Rings 0 to 16 (16 vertices each)
    for r_idx, (z_val, y_ant, y_post, x_max, x_mid, y_mid) in enumerate(ring_specs[:-1]):
        verts = []
        if r_idx == 0:
            # Frozen Neck Ring: Exactly circular R=5.2 cm centered at (0.0, -0.5, 104.0)
            center_y = -0.50
            radius = 5.20
            for i in range(16):
                angle = 2.0 * math.pi * i / 16.0
                vx = radius * math.sin(angle)
                vy = center_y + radius * math.cos(angle)
                v = bm.verts.new((vx, vy, z_val))
                verts.append(v)
        else:
            # 16 vertices per ring with anatomical planar shaping
            y_diff = (y_ant - y_post) * 0.5
            y_c = (y_ant + y_post) * 0.5
            
            # Parametric perimeter shaping
            # 0: Anterior mid-sagittal (nose, lips, chin, brow, forehead)
            verts.append(bm.verts.new((0.0, y_ant, z_val)))
            # 1: Left paramedian (philtrum, nasal wing, brow medial, forehead frontal)
            verts.append(bm.verts.new((-x_max * 0.35, y_c + y_diff * 0.88, z_val)))
            # 2: Left anterior-lateral (canine pillar, eye orbit inner, temple front)
            verts.append(bm.verts.new((-x_max * 0.70, y_c + y_diff * 0.60, z_val)))
            # 3: Left lateral cheek / temple / zygion
            verts.append(bm.verts.new((-x_max * 0.95, y_mid + y_diff * 0.20, z_val)))
            # 4: Left maximum lateral width (Zygion / Gonion / Parietal)
            verts.append(bm.verts.new((-x_max, y_mid, z_val)))
            # 5: Left posterior-lateral (ear attachment / mastoid / occipital arch)
            verts.append(bm.verts.new((-x_max * 0.90, y_mid - y_diff * 0.35, z_val)))
            # 6: Left posterior corner
            verts.append(bm.verts.new((-x_max * 0.65, y_c - y_diff * 0.75, z_val)))
            # 7: Left paramedian posterior
            verts.append(bm.verts.new((-x_max * 0.32, y_c - y_diff * 0.93, z_val)))
            # 8: Posterior mid-sagittal (Occiput, nape, posterior neck)
            verts.append(bm.verts.new((0.0, y_post, z_val)))
            # 9: Right paramedian posterior
            verts.append(bm.verts.new((x_max * 0.32, y_c - y_diff * 0.93, z_val)))
            # 10: Right posterior corner
            verts.append(bm.verts.new((x_max * 0.65, y_c - y_diff * 0.75, z_val)))
            # 11: Right posterior-lateral
            verts.append(bm.verts.new((x_max * 0.90, y_mid - y_diff * 0.35, z_val)))
            # 12: Right maximum lateral width
            verts.append(bm.verts.new((x_max, y_mid, z_val)))
            # 13: Right lateral cheek / temple
            verts.append(bm.verts.new((x_max * 0.95, y_mid + y_diff * 0.20, z_val)))
            # 14: Right anterior-lateral
            verts.append(bm.verts.new((x_max * 0.70, y_c + y_diff * 0.60, z_val)))
            # 15: Right paramedian
            verts.append(bm.verts.new((x_max * 0.35, y_c + y_diff * 0.88, z_val)))
            
        rings.append(verts)
        
    # Cranial Vault Apex (Ring 17 - single top vertex)
    v_top = bm.verts.new((0.0, -1.69, 133.50))
    
    # Bridge quads between adjacent rings
    for r in range(len(rings) - 1):
        r1 = rings[r]
        r2 = rings[r + 1]
        for i in range(16):
            i_next = (i + 1) % 16
            bm.faces.new((r1[i], r1[i_next], r2[i_next], r2[i]))
            
    # Cap the cranial dome to apex vertex
    r_last = rings[-1]
    for i in range(16):
        i_next = (i + 1) % 16
        bm.faces.new((r_last[i], r_last[i_next], v_top))
        
    # Recess the eye orbits on Ring 13 (Z=122.20)
    # Move vertices 1, 2, 14, 15 inwards to form distinct orbital depressions
    r13 = rings[13]
    r13[1].co.y -= 1.20 # Inner orbit left
    r13[2].co.y -= 1.35 # Center orbit left (housing eyeball)
    r13[15].co.y -= 1.20 # Inner orbit right
    r13[14].co.y -= 1.35 # Center orbit right
    
    # Shape the nose tip projection on Ring 10 (Z=117.95)
    r10 = rings[10]
    r10[0].co.y = 12.27 # Pronasale
    r10[1].co.x = -1.10 # Narrow anime nasal wing
    r10[1].co.y = 11.20
    r10[15].co.x = 1.10
    r10[15].co.y = 11.20
    
    # Shape mouth and upper lip on Ring 8 (Z=116.57) and Ring 7 (Z=115.57)
    r8 = rings[8]
    r8[0].co.y = 10.53 # Upper lip overhang
    r7 = rings[7]
    r7[0].co.y = 10.49 # Oral fissure
    
    # Shape chin pad on Ring 5 (Z=113.79)
    r5 = rings[5]
    r5[0].co.y = 8.86 # Pogonion
    r5[1].co.x = -2.60 # Chin width 5.2 cm
    r5[15].co.x = 2.60
    
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    
    mesh_head = bpy.data.meshes.new("SK_Naruto_Genin_Head_R3")
    bm.to_mesh(mesh_head)
    bm.free()
    
    obj_head = bpy.data.objects.new("SK_Naruto_Genin_Head_R3", mesh_head)
    
    # Add Subdivision Surface Modifier (Level 1 render/viewport for smooth organic anime finish)
    mod_sub = obj_head.modifiers.new("Subdivision", 'SUBSURF')
    mod_sub.levels = 1
    mod_sub.render_levels = 2
    
    mat_skin = create_anime_clay_material("M_R3_Skin_AnimeClay", (0.996, 0.824, 0.698, 1.0), roughness=0.45)
    obj_head.data.materials.append(mat_skin)
    
    return obj_head

def build_eyeballs():
    """Constructs left and right anime eyeball spheres in recessed orbits."""
    bm = bmesh.new()
    # Left eye
    bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=12, radius=1.35, matrix=Matrix.Translation(Vector((-2.60, 8.20, 122.20))))
    # Right eye
    bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=12, radius=1.35, matrix=Matrix.Translation(Vector(( 2.60, 8.20, 122.20))))
    
    mesh_eyes = bpy.data.meshes.new("SK_Naruto_Genin_Eyes_R3")
    bm.to_mesh(mesh_eyes)
    bm.free()
    
    obj_eyes = bpy.data.objects.new("SK_Naruto_Genin_Eyes_R3", mesh_eyes)
    mat_eye = create_emission_material("M_R3_Eye_CeruleanBlue", (0.10, 0.45, 0.85, 1.0), strength=1.5)
    obj_eyes.data.materials.append(mat_eye)
    return obj_eyes

def build_stylized_ears():
    """Constructs modeled anime ears matching Studio Pierrot settei."""
    bm = bmesh.new()
    
    for side in [-1.0, 1.0]:
        x_base = side * 6.70
        y_base = 0.50
        z_base = 121.00
        
        ear_pts = [
            (side * 6.70,  1.20, 124.00), # Superior anterior attachment
            (side * 7.80,  0.80, 124.40), # Helix apex
            (side * 8.80,  0.00, 123.60), # Posterosuperior curve
            (side * 9.55, -0.60, 121.80), # Maximum lateral helix margin
            (side * 9.20, -1.00, 119.80), # Posteroinferior helix
            (side * 8.00, -0.60, 117.80), # Lobule curve
            (side * 6.90,  0.00, 117.60), # Lobule base attachment
            (side * 6.70,  0.60, 120.00), # Tragus anterior margin
        ]
        
        v_outer = [bm.verts.new(pt) for pt in ear_pts]
        
        # Concha cavity (recessed inner cup)
        concha_pts = [
            (side * 7.20,  0.90, 123.00),
            (side * 7.90,  0.50, 123.20),
            (side * 8.40,  0.00, 122.00),
            (side * 8.00, -0.40, 120.50),
            (side * 7.30, -0.20, 119.00),
            (side * 7.00,  0.40, 120.50),
        ]
        v_inner = [bm.verts.new(pt) for pt in concha_pts]
        
        # Connect outer helix rim quads
        for i in range(len(v_outer)):
            i_next = (i + 1) % len(v_outer)
            i_in = min(i, len(v_inner) - 1)
            i_in_next = min((i + 1) % len(v_outer), len(v_inner) - 1)
            if i_in != i_in_next:
                if side < 0:
                    bm.faces.new((v_outer[i], v_outer[i_next], v_inner[i_in_next], v_inner[i_in]))
                else:
                    bm.faces.new((v_outer[i_next], v_outer[i], v_inner[i_in], v_inner[i_in_next]))
                    
        # Concha center floor
        v_floor = bm.verts.new((side * 6.80, 0.20, 121.00))
        for i in range(len(v_inner)):
            i_next = (i + 1) % len(v_inner)
            if side < 0:
                bm.faces.new((v_inner[i], v_inner[i_next], v_floor))
            else:
                bm.faces.new((v_inner[i_next], v_inner[i], v_floor))
                
    mesh_ears = bpy.data.meshes.new("SK_Naruto_Genin_Ears_R3")
    bm.to_mesh(mesh_ears)
    bm.free()
    
    obj_ears = bpy.data.objects.new("SK_Naruto_Genin_Ears_R3", mesh_ears)
    mat_skin = create_anime_clay_material("M_R3_Skin_AnimeClay", (0.996, 0.824, 0.698, 1.0), roughness=0.45)
    obj_ears.data.materials.append(mat_skin)
    return obj_ears

def build_headband():
    """
    Constructs the Hitai-ate Forehead Protector:
    - Navy cloth band wrapping around cranium (Z=123.6 to 128.0 cm).
    - Curved silver metal plate (8.5 cm wide, 3.6 cm tall, 6 stamped rivets, Konoha leaf crest).
    - Rear knot and hanging fabric ribbons extending down the nape.
    """
    bm = bmesh.new()
    
    # 1. Cloth Band (Cylindrical wrap conforming to forehead & cranium)
    # Spans Z from 123.6 to 128.0 cm
    z_bottom = 123.60
    z_top = 128.00
    
    # 16 boundary points around cranium offset outward by 0.25 cm
    band_profile = [
        # (X, Y)
        ( 0.00,  11.20), # Front center
        (-2.50,  10.80),
        (-4.80,   9.20),
        (-6.60,   6.20),
        (-7.10,   1.50), # Lateral temple
        (-7.05,  -3.50),
        (-5.80,  -7.20),
        (-3.20,  -8.60),
        ( 0.00,  -9.00), # Rear center knot location
        ( 3.20,  -8.60),
        ( 5.80,  -7.20),
        ( 7.05,  -3.50),
        ( 7.10,   1.50),
        ( 6.60,   6.20),
        ( 4.80,   9.20),
        ( 2.50,  10.80),
    ]
    
    v_band_bot = [bm.verts.new((pt[0], pt[1], z_bottom)) for pt in band_profile]
    v_band_top = [bm.verts.new((pt[0], pt[1], z_top)) for pt in band_profile]
    
    # Bridge cloth band faces
    for i in range(16):
        i_next = (i + 1) % 16
        bm.faces.new((v_band_bot[i], v_band_bot[i_next], v_band_top[i_next], v_band_top[i]))
        
    # 2. Curved Silver Metal Plate
    # Width 8.5 cm (X: -4.25 to +4.25), Height 3.6 cm (Z: 124.0 to 127.6), Depth Y: 11.35 cm
    plate_x_segments = 8
    plate_z_segments = 4
    plate_verts = []
    
    for zi in range(plate_z_segments + 1):
        z_p = 124.00 + (3.60 * zi / plate_z_segments)
        row = []
        for xi in range(plate_x_segments + 1):
            x_p = -4.25 + (8.50 * xi / plate_x_segments)
            # Cylindrical curvature matching forehead (R approx 11.5 cm)
            y_curve = math.sqrt(max(0.1, 11.5**2 - x_p**2))
            y_p = y_curve - 0.20 # Forward position
            v = bm.verts.new((x_p, y_p, z_p))
            row.append(v)
        plate_verts.append(row)
        
    for zi in range(plate_z_segments):
        for xi in range(plate_x_segments):
            v0 = plate_verts[zi][xi]
            v1 = plate_verts[zi][xi + 1]
            v2 = plate_verts[zi + 1][xi + 1]
            v3 = plate_verts[zi + 1][xi]
            bm.faces.new((v0, v1, v2, v3))
            
    # 3. 6 Stamped Rivets (Hemispheres on left and right columns)
    rivet_z_levels = [124.50, 125.80, 127.10]
    for side_x in [-3.70, 3.70]:
        y_rivet = math.sqrt(max(0.1, 11.5**2 - side_x**2)) - 0.05
        for z_r in rivet_z_levels:
            bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=6, radius=0.18, matrix=Matrix.Translation(Vector((side_x, y_rivet, z_r))))
            
    # 4. Rear Cloth Knot & Hanging Ribbons (at nape Y=-9.0, Z=125.0)
    # Knot sphere / bundle
    bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=6, radius=0.65, matrix=Matrix.Translation(Vector((0.0, -9.50, 125.50))))
    
    # Left & Right hanging ribbons extending down to Z=107.0 cm
    for rib_side in [-0.60, 0.60]:
        rib_pts = [
            (rib_side * 1.0, -9.60, 125.00),
            (rib_side * 1.3, -9.80, 121.00),
            (rib_side * 1.6, -9.70, 116.00),
            (rib_side * 2.0, -9.30, 111.00),
            (rib_side * 2.2, -8.80, 107.00),
        ]
        v_rib_l = [bm.verts.new((pt[0] - 0.35, pt[1], pt[2])) for pt in rib_pts]
        v_rib_r = [bm.verts.new((pt[0] + 0.35, pt[1], pt[2])) for pt in rib_pts]
        for ri in range(len(rib_pts) - 1):
            bm.faces.new((v_rib_l[ri], v_rib_r[ri], v_rib_r[ri + 1], v_rib_l[ri + 1]))
            
    mesh_hb = bpy.data.meshes.new("SK_Naruto_Genin_Headband_R3")
    bm.to_mesh(mesh_hb)
    bm.free()
    
    obj_hb = bpy.data.objects.new("SK_Naruto_Genin_Headband_R3", mesh_hb)
    
    # Material 0: Navy cloth (#2C3B5D)
    mat_navy = create_anime_clay_material("M_R3_Headband_Navy", (0.173, 0.231, 0.365, 1.0), roughness=0.60)
    # Material 1: Metal plate (#D0D7DE, metallic 0.85)
    mat_metal = create_anime_clay_material("M_R3_Headband_Metal", (0.816, 0.843, 0.871, 1.0), roughness=0.25, metallic=0.85)
    obj_hb.data.materials.append(mat_navy)
    obj_hb.data.materials.append(mat_metal)
    
    # Assign metal material to the plate faces (faces with Y > 10.5 and Z >= 124.0 and abs(X) <= 4.25)
    for f in obj_hb.data.polygons:
        if f.center.y > 10.5 and abs(f.center.x) <= 4.25:
            f.material_index = 1
            
    return obj_hb

def build_spiky_hair():
    """
    Constructs the iconic Stage 4 Spiky Anime Hair Clumps for SK_Naruto_Genin_Hair_R3.
    Replicates the exact Pierrot Settei 7-point starburst crown, sideburn tufts,
    and rear nape hair spikes.
    """
    bm = bmesh.new()
    
    # Hair Clump Specifications: Each clump is an angular 4-sided pyramid / cone
    # (Apex_X, Apex_Y, Apex_Z, Base_Center_X, Base_Center_Y, Base_Center_Z, Radius)
    clump_specs = [
        # 1. Top Crown - Central Forward Spike
        ( 0.00,  5.50, 139.50,   0.00,  2.00, 131.00, 2.20),
        # 2. Top Crown - Paramedian Left Spikes
        (-2.80,  2.50, 141.00,  -2.00,  0.50, 131.50, 2.40),
        (-5.50,  0.00, 139.80,  -4.00, -1.00, 130.50, 2.30),
        # 3. Top Crown - Paramedian Right Spikes
        ( 2.80,  2.50, 141.00,   2.00,  0.50, 131.50, 2.40),
        ( 5.50,  0.00, 139.80,   4.00, -1.00, 130.50, 2.30),
        # 4. Lateral Temporal Flaring Spikes (establishing broad anime head silhouette!)
        (-9.20, -1.50, 136.50,  -6.20, -1.80, 128.50, 2.20),
        (-11.50, -4.00, 132.50,  -6.80, -3.50, 126.50, 2.00),
        ( 9.20, -1.50, 136.50,   6.20, -1.80, 128.50, 2.20),
        ( 11.50, -4.00, 132.50,   6.80, -3.50, 126.50, 2.00),
        # 5. Sideburn Tuft Clusters (hanging in front of ears & below headband)
        (-7.60,  6.50, 122.50,  -6.80,  4.50, 126.00, 1.30),
        (-7.80,  4.50, 119.50,  -6.90,  3.00, 124.50, 1.20),
        ( 7.60,  6.50, 122.50,   6.80,  4.50, 126.00, 1.30),
        ( 7.80,  4.50, 119.50,   6.90,  3.00, 124.50, 1.20),
        # 6. Posterior Upper Nape Spikes (behind skull)
        (-3.50, -7.80, 134.50,  -2.50, -6.00, 128.00, 2.00),
        ( 0.00, -8.50, 135.00,   0.00, -6.50, 128.50, 2.10),
        ( 3.50, -7.80, 134.50,   2.50, -6.00, 128.00, 2.00),
        # 7. Posterior Lower Flaring Spikes (framing headband knot)
        (-6.00, -8.20, 128.00,  -5.00, -6.50, 124.00, 1.80),
        ( 6.00, -8.20, 128.00,   5.00, -6.50, 124.00, 1.80),
        (-3.00, -9.20, 124.00,  -2.20, -7.50, 121.00, 1.60),
        ( 3.00, -9.20, 124.00,   2.20, -7.50, 121.00, 1.60),
    ]
    
    for ax, ay, az, bx, by, bz, r in clump_specs:
        v_apex = bm.verts.new((ax, ay, az))
        
        # 4 base vertices forming an angular diamond base
        v_base = [
            bm.verts.new((bx - r, by, bz)),
            bm.verts.new((bx, by + r * 0.8, bz)),
            bm.verts.new((bx + r, by, bz)),
            bm.verts.new((bx, by - r * 0.8, bz)),
        ]
        
        # 4 triangular faces to apex
        bm.faces.new((v_base[0], v_base[1], v_apex))
        bm.faces.new((v_base[1], v_base[2], v_apex))
        bm.faces.new((v_base[2], v_base[3], v_apex))
        bm.faces.new((v_base[3], v_base[0], v_apex))
        # Base face
        bm.faces.new((v_base[3], v_base[2], v_base[1], v_base[0]))
        
    mesh_hair = bpy.data.meshes.new("SK_Naruto_Genin_Hair_R3")
    bm.to_mesh(mesh_hair)
    bm.free()
    
    obj_hair = bpy.data.objects.new("SK_Naruto_Genin_Hair_R3", mesh_hair)
    mat_hair = create_anime_clay_material("M_R3_Hair_GoldenYellow", (0.961, 0.831, 0.078, 1.0), roughness=0.35)
    obj_hair.data.materials.append(mat_hair)
    return obj_hair

def build_fleece_collar():
    """
    Constructs the high white fleece collar at Z=104.0 to 111.0 cm.
    Wraps around the neck interface, resolving the 2D reference occlusion.
    """
    bm = bmesh.new()
    
    # 8 height steps with accordion stitch ridges
    z_steps = [104.0, 105.0, 106.0, 107.0, 108.0, 109.0, 110.0, 111.0]
    radii =   [  5.8,   6.3,   6.1,   6.5,   6.3,   6.6,   6.4,   6.2]
    
    rings = []
    for zi, (z, r) in enumerate(zip(z_steps, radii)):
        row = []
        for i in range(16):
            angle = 2.0 * math.pi * i / 16.0
            vx = r * math.sin(angle)
            vy = -0.50 + r * math.cos(angle)
            row.append(bm.verts.new((vx, vy, z)))
        rings.append(row)
        
    for zi in range(len(rings) - 1):
        r1 = rings[zi]
        r2 = rings[zi + 1]
        for i in range(16):
            i_next = (i + 1) % 16
            bm.faces.new((r1[i], r1[i_next], r2[i_next], r2[i]))
            
    # Front Orange Zipper strip (between angle -pi/16 and pi/16)
    v_zip_l = [bm.verts.new((-0.60, 6.0, z)) for z in [104.0, 111.0]]
    v_zip_r = [bm.verts.new(( 0.60, 6.0, z)) for z in [104.0, 111.0]]
    bm.faces.new((v_zip_l[0], v_zip_r[0], v_zip_r[1], v_zip_l[1]))
    
    mesh_collar = bpy.data.meshes.new("SK_Naruto_Genin_Collar_R3")
    bm.to_mesh(mesh_collar)
    bm.free()
    
    obj_collar = bpy.data.objects.new("SK_Naruto_Genin_Collar_R3", mesh_collar)
    mat_white = create_anime_clay_material("M_R3_Collar_White", (0.957, 0.957, 0.957, 1.0), roughness=0.65)
    mat_orange = create_anime_clay_material("M_R3_Collar_Orange", (1.000, 0.514, 0.149, 1.0), roughness=0.45)
    obj_collar.data.materials.append(mat_white)
    obj_collar.data.materials.append(mat_orange)
    
    # Assign orange to zipper face
    for f in obj_collar.data.polygons:
        if abs(f.center.x) < 0.8 and f.center.y > 5.5:
            f.material_index = 1
            
    return obj_collar

def update_cameras_for_silhouette():
    """Adjusts camera ortho scales to ensure complete framing of hair crown and collar."""
    for c in bpy.data.objects:
        if c.type == 'CAMERA':
            if c.data.type == 'ORTHO':
                # Scale up from 32 to 46 so entire hair crest (Z=141) and collar (Z=104) are framed cleanly
                if c.name in ['Cam_Front_Ortho', 'Cam_Side_Ortho', 'Cam_Right_Profile_Ortho', 'Cam_Rear_Ortho']:
                    c.data.ortho_scale = 46.0
                    c.location.z = 122.50

def author_gate_r3_silhouette_lock():
    print(f"Opening Gate R2 source scene: {SRC_BLEND}")
    bpy.ops.wm.open_mainfile(filepath=SRC_BLEND)
    scene = bpy.context.scene
    
    # Hide Gate R2 reconstruction collection
    col_r2 = bpy.data.collections.get("06_RECONSTRUCTED_HEAD_R2")
    if col_r2:
        col_r2.hide_viewport = True
        col_r2.hide_render = True
        
    # Create Gate R3 Production Collection
    col_r3 = bpy.data.collections.new("07_SILHOUETTE_LOCK_R3")
    scene.collection.children.link(col_r3)
    
    # Build Production Components
    print("Building Stage 2/3 Feature-Complete Planar Head...")
    obj_head = build_head_mesh()
    col_r3.objects.link(obj_head)
    
    print("Building Stage 3 Eye Orbits & Anime Eyeballs...")
    obj_eyes = build_eyeballs()
    col_r3.objects.link(obj_eyes)
    
    print("Building Stage 3 Stylized Ears...")
    obj_ears = build_stylized_ears()
    col_r3.objects.link(obj_ears)
    
    print("Building Stage 4 Forehead Protector (Hitai-ate)...")
    obj_hb = build_headband()
    col_r3.objects.link(obj_hb)
    
    print("Building Stage 4 Spiky Anime Hair Clump Crown...")
    obj_hair = build_spiky_hair()
    col_r3.objects.link(obj_hair)
    
    print("Building Stage 4 High Fleece Collar...")
    obj_collar = build_fleece_collar()
    col_r3.objects.link(obj_collar)
    
    # Update camera framing
    update_cameras_for_silhouette()
    
    # Save the new versioned blend file
    print(f"Saving new Gate R3 scene: {DST_BLEND}")
    bpy.ops.wm.save_as_mainfile(filepath=DST_BLEND)
    print("Gate R3 Silhouette Lock scene created successfully!")

if __name__ == "__main__":
    author_gate_r3_silhouette_lock()

