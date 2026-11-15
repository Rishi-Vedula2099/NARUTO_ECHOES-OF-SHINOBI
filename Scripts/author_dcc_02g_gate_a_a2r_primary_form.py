import bpy
import bmesh
import math
from mathutils import Vector

def build_a2r_primary_form():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    # -------------------------------------------------------------
    # 32 Sectors around the head (0 to 31)
    # Bilaterally symmetric: sectors 0..16 defined, 17..31 mirrored
    # Sector 0: Anterior midline (Y > 0)
    # Sector 8: Lateral right (X > 0)
    # Sector 16: Posterior midline (Y < 0)
    # -------------------------------------------------------------
    
    # Levels profile definitions (22 levels from Z=132.8 down to 106.5, plus frozen neck at 104.0)
    # Each level specifies:
    # z: elevation
    # y_ant: anterior midline Y
    # y_post: posterior midline Y
    # rx: lateral half-width at sector 8
    # malar_factor: cheek fullness multiplier
    # orbit_factor: eye socket recess multiplier
    # jaw_factor: mandibular ridge sharpness
    
    levels_spec = [
        # Sub-Apex
        {"z": 132.80, "y_ant": 1.20, "y_post": -3.60, "rx": 3.20, "malar": 0.0, "orbit": 0.0, "chin": 0.0},
        # Upper Cranium
        {"z": 131.60, "y_ant": 2.60, "y_post": -5.80, "rx": 5.80, "malar": 0.0, "orbit": 0.0, "chin": 0.0},
        {"z": 130.00, "y_ant": 3.40, "y_post": -7.20, "rx": 7.20, "malar": 0.0, "orbit": 0.0, "chin": 0.0},
        # Hairline / Forehead
        {"z": 128.20, "y_ant": 3.95, "y_post": -8.15, "rx": 8.10, "malar": 0.0, "orbit": 0.0, "chin": 0.0},
        {"z": 126.80, "y_ant": 4.30, "y_post": -8.60, "rx": 8.45, "malar": 0.0, "orbit": 0.0, "chin": 0.0},
        # Brow Shelf
        {"z": 125.40, "y_ant": 4.60, "y_post": -8.85, "rx": 8.60, "malar": 0.0, "orbit": 0.1, "chin": 0.0},
        # Nasion & Upper Orbit
        {"z": 124.00, "y_ant": 4.25, "y_post": -8.90, "rx": 8.60, "malar": 0.0, "orbit": 0.8, "chin": 0.0},
        # Mid-Orbit / Eye Center
        {"z": 122.60, "y_ant": 4.70, "y_post": -8.85, "rx": 8.55, "malar": 0.2, "orbit": 1.0, "chin": 0.0},
        # Infraorbital / Zygoma
        {"z": 121.20, "y_ant": 5.45, "y_post": -8.60, "rx": 8.40, "malar": 0.6, "orbit": 0.5, "chin": 0.0},
        # Nasal Dorsum / Malar Cheeks
        {"z": 119.80, "y_ant": 6.35, "y_post": -8.10, "rx": 8.00, "malar": 1.0, "orbit": 0.0, "chin": 0.0},
        # Pronasale (Nose Tip)
        {"z": 118.80, "y_ant": 7.00, "y_post": -7.45, "rx": 7.60, "malar": 1.0, "orbit": 0.0, "chin": 0.0},
        # Subnasale / Alar Base
        {"z": 117.60, "y_ant": 5.40, "y_post": -6.75, "rx": 7.10, "malar": 0.8, "orbit": 0.0, "chin": 0.0},
        # Philtrum / Upper Lip
        {"z": 116.40, "y_ant": 5.30, "y_post": -6.10, "rx": 6.50, "malar": 0.5, "orbit": 0.0, "chin": 0.2},
        # Stomion (Mouth Parting Line)
        {"z": 115.30, "y_ant": 5.00, "y_post": -5.55, "rx": 6.00, "malar": 0.3, "orbit": 0.0, "chin": 0.4},
        # Lower Lip Vermilion
        {"z": 114.40, "y_ant": 5.20, "y_post": -5.15, "rx": 5.50, "malar": 0.1, "orbit": 0.0, "chin": 0.6},
        # Mental Sulcus
        {"z": 113.60, "y_ant": 4.75, "y_post": -4.85, "rx": 5.10, "malar": 0.0, "orbit": 0.0, "chin": 0.8},
        # Juvenile Chin Pad
        {"z": 112.50, "y_ant": 5.90, "y_post": -4.60, "rx": 4.60, "malar": 0.0, "orbit": 0.0, "chin": 1.0},
        # Lower Chin Border
        {"z": 111.40, "y_ant": 4.70, "y_post": -4.45, "rx": 4.40, "malar": 0.0, "orbit": 0.0, "chin": 0.6},
        # Submandibular / Throat Notch
        {"z": 110.20, "y_ant": 3.10, "y_post": -4.40, "rx": 4.50, "malar": 0.0, "orbit": 0.0, "chin": 0.0},
        # Upper Neck
        {"z": 108.50, "y_ant": 3.60, "y_post": -4.60, "rx": 4.80, "malar": 0.0, "orbit": 0.0, "chin": 0.0},
        # Mid Neck (Transition Ring before Frozen Interface)
        {"z": 106.50, "y_ant": 4.10, "y_post": -4.95, "rx": 5.05, "malar": 0.0, "orbit": 0.0, "chin": 0.0},
    ]
    
    bm = bmesh.new()
    
    # Apex vertex at Z = 133.50, Y = -1.20
    v_apex = bm.verts.new(Vector((0.0, -1.20, 133.50)))
    
    vert_rings = []
    
    for l_idx, spec in enumerate(levels_spec):
        z = spec["z"]
        y_ant = spec["y_ant"]
        y_post = spec["y_post"]
        rx = spec["rx"]
        malar = spec["malar"]
        orbit = spec["orbit"]
        chin = spec["chin"]
        
        # Center Y for this ring
        cy = (y_ant + y_post) / 2.0
        ry_ant = y_ant - cy
        ry_post = cy - y_post
        
        ring = []
        for s in range(32):
            ang = s * (2.0 * math.pi / 32.0)
            cos_a = math.cos(ang)
            sin_a = math.sin(ang) # > 0 for right (+X), < 0 for left (-X)
            
            # Base ellipse
            x = rx * math.sin(ang)
            if cos_a >= 0:
                y = cy + ry_ant * cos_a
            else:
                y = cy + ry_post * cos_a
                
            # Anatomical Modifications:
            
            # 1. Recessed Orbital Socket Bowl (Sectors 1..5 and 27..31)
            # Center of eye socket is around sector 3 (ang ~ 33.75°)
            if orbit > 0 and cos_a > 0.4:
                # Lateral eye socket factor peaking at sector 3 (|sin_a| ~ 0.55)
                lat_eye = math.exp(-((abs(sin_a) - 0.55)**2) / 0.04)
                y -= 1.45 * orbit * lat_eye
                
            # 2. Juvenile Malar Cheek Fullness (Sectors 2..6 and 26..30)
            if malar > 0 and cos_a > 0.2:
                lat_cheek = math.exp(-((abs(sin_a) - 0.65)**2) / 0.06)
                y += 0.85 * malar * lat_cheek
                # Broaden cheek width slightly
                x += 0.35 * malar * (1.0 if sin_a > 0 else -1.0) * lat_cheek
                
            # 3. Compact Rounded Chin Pad (Sectors 0..3 and 29..31)
            if chin > 0 and cos_a > 0.7:
                # Rounded chin contour across sectors 0, 1, 31
                chin_arch = math.exp(-(abs(sin_a)**2) / 0.08)
                y += 0.60 * chin * chin_arch
                if abs(sin_a) > 0.2:
                    # Mandibular taper boundary
                    x *= (1.0 - 0.15 * chin)
                    
            ring.append(bm.verts.new(Vector((x, y, z))))
            
        vert_rings.append(ring)
        
    # Frozen Neck Ring (Level 22, Z = 104.000000 cm, exactly 16 vertices)
    # Circle: center = (0.0, -0.50), radius = 5.200000 cm
    neck_ring = []
    for s in range(16):
        ang = s * (2.0 * math.pi / 16.0)
        x = 5.200000 * math.sin(ang)
        y = -0.500000 + 5.200000 * math.cos(ang)
        z = 104.000000
        neck_ring.append(bm.verts.new(Vector((x, y, z))))
        
    # -------------------------------------------------------------
    # Connect Topology with Clean Manifold Quads
    # -------------------------------------------------------------
    
    # 1. Apex to Ring 0 (32 triangles)
    r0 = vert_rings[0]
    for s in range(32):
        bm.faces.new([v_apex, r0[s], r0[(s + 1) % 32]])
        
    # 2. Rings 0 through 20 (All 32 sectors -> 20 x 32 = 640 clean Quads)
    for l in range(len(vert_rings) - 1):
        cur_r = vert_rings[l]
        nxt_r = vert_rings[l + 1]
        for s in range(32):
            next_s = (s + 1) % 32
            bm.faces.new([cur_r[s], nxt_r[s], nxt_r[next_s], cur_r[next_s]])
            
    # 3. Transition from Level 20 (Ring 20, 32 verts) to Frozen Neck (16 verts)
    # 16 quads and 16 triangles forming clean 2:1 reduction
    r20 = vert_rings[-1]
    for k in range(16):
        v_a = r20[2 * k]
        v_b = r20[2 * k + 1]
        v_c = r20[(2 * k + 2) % 32]
        
        u_a = neck_ring[k]
        u_b = neck_ring[(k + 1) % 16]
        
        # Triangle: (v_a, v_b, u_a)
        bm.faces.new([v_a, v_b, u_a])
        # Quad: (v_b, v_c, u_b, u_a)
        bm.faces.new([v_b, v_c, u_b, u_a])
        
    # Recalculate face normals outward
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    
    # Create Head Mesh & Object
    mesh_head = bpy.data.meshes.new("SK_Naruto_Genin_Head_A2R")
    bm.to_mesh(mesh_head)
    bm.free()
    
    obj_head = bpy.data.objects.new("SK_Naruto_Genin_Head_A2R", mesh_head)
    bpy.context.scene.collection.objects.link(obj_head)
    
    for poly in mesh_head.polygons:
        poly.use_smooth = True
        
    print(f"Created Head Object: {len(mesh_head.vertices)} verts, {len(mesh_head.polygons)} polys")
    
    # -------------------------------------------------------------
    # Detached Stylized Anime Ears (Linked Child Object)
    # -------------------------------------------------------------
    bm_ear = bmesh.new()
    ear_pts = [
        Vector((8.10, -0.80, 124.00)), # Superior root
        Vector((8.65, -1.25, 124.40)), # Superior helix
        Vector((9.15, -1.80, 123.60)), # Posterosuperior curve
        Vector((9.35, -2.10, 121.80)), # Posterior helix
        Vector((9.00, -1.85, 119.80)), # Posteroinferior helix
        Vector((8.45, -1.35, 118.20)), # Lobule (Ear lobe)
        Vector((7.95, -0.90, 117.60)), # Inferior root
        Vector((8.25, -1.20, 120.80)), # Concha bowl inner depth
        Vector((8.20, -1.00, 122.40)), # Antihelix fold
    ]
    v_ear = [bm_ear.verts.new(p) for p in ear_pts]
    
    # Faces Left Ear (X > 0)
    bm_ear.faces.new([v_ear[0], v_ear[1], v_ear[8]])
    bm_ear.faces.new([v_ear[1], v_ear[2], v_ear[8]])
    bm_ear.faces.new([v_ear[2], v_ear[3], v_ear[7], v_ear[8]])
    bm_ear.faces.new([v_ear[3], v_ear[4], v_ear[7]])
    bm_ear.faces.new([v_ear[4], v_ear[5], v_ear[6], v_ear[7]])
    bm_ear.faces.new([v_ear[0], v_ear[8], v_ear[7], v_ear[6]])
    
    # Mirrored Right Ear (X < 0)
    v_ear_r = [bm_ear.verts.new(Vector((-p.x, p.y, p.z))) for p in ear_pts]
    bm_ear.faces.new([v_ear_r[0], v_ear_r[8], v_ear_r[1]])
    bm_ear.faces.new([v_ear_r[1], v_ear_r[8], v_ear_r[2]])
    bm_ear.faces.new([v_ear_r[2], v_ear_r[8], v_ear_r[7], v_ear_r[3]])
    bm_ear.faces.new([v_ear_r[3], v_ear_r[7], v_ear_r[4]])
    bm_ear.faces.new([v_ear_r[4], v_ear_r[7], v_ear_r[6], v_ear_r[5]])
    bm_ear.faces.new([v_ear_r[0], v_ear_r[6], v_ear_r[7], v_ear_r[8]])
    
    bmesh.ops.recalc_face_normals(bm_ear, faces=bm_ear.faces)
    
    mesh_ears = bpy.data.meshes.new("SK_Naruto_Genin_Ears_A2R")
    bm_ear.to_mesh(mesh_ears)
    bm_ear.free()
    
    obj_ears = bpy.data.objects.new("SK_Naruto_Genin_Ears_A2R", mesh_ears)
    bpy.context.scene.collection.objects.link(obj_ears)
    
    for poly in mesh_ears.polygons:
        poly.use_smooth = True
        
    obj_ears.parent = obj_head
    print(f"Created Ears Object: {len(mesh_ears.vertices)} verts, {len(mesh_ears.polygons)} polys")
    
    # Save to Checkpoint A2R Working Blend
    out_blend = "Content/SourceMeshes/SK_Naruto_Genin_DCC_02G_GateA_A2R_Working.blend"
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    print(f"Saved Checkpoint A2R Working Blend to: {out_blend}")

if __name__ == "__main__":
    build_a2r_primary_form()

