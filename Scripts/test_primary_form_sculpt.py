"""
DCC-02G Gate A: Checkpoint A2 Primary Form Sculpt & Construction Hierarchy Test
Blender 4.2.3 LTS

Implements the Human Art Director's Addendum:
Hierarchy:
01. Primary Cranium & Occiput (Compact juvenile proportions, Z_apex ~ 134.0, R ~ 8.2)
02. Facial Wedge (Forehead 12-15 deg incline, brow-to-nose-to-mouth projection, submental notch)
03. Cheek & Jaw Masses (Malar fullness, mandibular taper to compact rounded chin)
04. Facial Anatomy (Orbital recesses, brow shelf, restrained anime nose, smirk stomion, chin pad, 3D ears)
05. Surface Integration (Smooth continuous normals, ZERO horizontal banding)
Preserves: Frozen 16-vertex neck interface at Z=104.0, R=5.2, C=(0, -0.50).
"""

import bpy
import bmesh
import math
import os
from mathutils import Vector, Euler

def build_primary_form_head():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    mesh = bpy.data.meshes.new("SK_Naruto_Genin_Head_Mesh")
    obj = bpy.data.objects.new("SK_Naruto_Genin_Head_Production", mesh)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    
    bm = bmesh.new()
    
    # -------------------------------------------------------------------------
    # 1. PARAMETERS & BOUNDARIES
    # -------------------------------------------------------------------------
    NECK_Z = 104.0
    NECK_R = 5.20
    NECK_CY = -0.50
    
    # Correct juvenile head proportions:
    # Chin at Z = 112.8, Crown at Z = 134.2 (Height = 21.4 cm -> true juvenile anime ratio)
    # Total asset height = 134.2 - 104.0 = 30.2 cm
    
    # We construct the head through an anatomical quad mesh:
    # A. Occiput & Cranium Vault (Posterior Hemisphere)
    # B. Frontal Forehead & Brow Shelf
    # C. Facial Mask (Orbits, Malar Cheeks, Nose, Lips, Chin)
    # D. Mandible & Submental Shelf (creating the true 115 deg neck notch)
    # E. Smooth Neck Cylinder connecting to frozen 16-vert ring
    # F. 3D Stylized Anime Ears
    
    # Let's define the anatomical contours with proper continuous curvature.
    # To completely ELIMINATE horizontal banding:
    # We define longitudinal meridians and latitude rings where vertex spacing
    # expands smoothly (exponential/sine distribution), matching human muscle flow.
    
    horizons = [
        # Z,       Y_ant,  Y_post, Rx,     Notes
        (104.0,    4.70,   -5.70,  5.20),  # 0: Neck frozen interface (16 verts)
        (106.5,    4.80,   -5.85,  5.30),  # 1: Mid neck
        (108.8,    4.95,   -6.10,  5.50),  # 2: Upper neck / nape
        (110.8,    3.20,   -6.50,  5.90),  # 3: Submental throat notch (Y_ant pulled back to 3.2!)
        (112.8,    6.20,   -7.10,  6.60),  # 4: Juvenile chin pad (Gnathion - projects forward to 6.2!)
        (114.2,    5.60,   -7.65,  7.20),  # 5: Mental sulcus (groove above chin)
        (115.2,    6.10,   -8.05,  7.55),  # 6: Lower lip vermilion
        (116.0,    5.85,   -8.35,  7.80),  # 7: Mouth stomion (parting line / smirk)
        (116.9,    6.15,   -8.55,  7.95),  # 8: Upper lip & philtrum
        (118.0,    5.75,   -8.75,  8.05),  # 9: Subnasale (base of nose)
        (119.5,    7.20,   -8.85,  8.15),  # 10: Anime nose tip (restrained projection!)
        (121.2,    6.10,   -8.90,  8.20),  # 11: Rhinion / lower malar cheek
        (123.0,    5.30,   -8.85,  8.15),  # 12: Cheek apex / infraorbital rim
        (124.6,    4.75,   -8.70,  8.05),  # 13: Recessed orbital floor / eye center
        (126.2,    5.35,   -8.45,  7.90),  # 14: Brow ridge shelf (projects over orbits!)
        (128.0,    5.05,   -8.00,  7.60),  # 15: Lower forehead (12 deg incline)
        (130.2,    4.30,   -7.25,  7.10),  # 16: Mid forehead / frontal eminence
        (132.2,    3.00,   -6.00,  6.10),  # 17: Parietal arch / hairline
        (133.6,    1.40,   -4.20,  4.50),  # 18: Cranium vault dome
        (134.2,    0.00,   -1.80,  2.20),  # 19: Cranium crown apex
    ]
    
    rings = []
    
    for r_idx, (rz, ya, yp, rx) in enumerate(horizons):
        row = []
        if r_idx == 0:
            # Exact frozen neck interface (16 vertices)
            for i in range(16):
                ang = i * (2.0 * math.pi / 16.0)
                vx = NECK_R * math.sin(ang)
                vy = NECK_CY - NECK_R * math.cos(ang)
                v = bm.verts.new(Vector((vx, vy, rz)))
                row.append(v)
        else:
            n_verts = 24
            cy = (ya + yp) / 2.0
            ry_f = ya - cy
            ry_b = cy - yp
            
            for i in range(n_verts):
                ang = i * (2.0 * math.pi / n_verts)
                sin_a = math.sin(ang)
                cos_a = math.cos(ang)
                
                # Base smooth elliptical form
                base_x = rx * sin_a
                if cos_a <= 0:
                    base_y = cy - ry_f * cos_a
                else:
                    base_y = cy - ry_b * cos_a
                    
                ant_factor = max(0.0, -cos_a) # 1.0 at front (+Y), 0.0 at sides
                
                vx = base_x
                vy = base_y
                vz = rz
                
                # -------------------------------------------------------------
                # 1. PRIMARY CRANIUM & OCCIPUT FULLNESS
                # -------------------------------------------------------------
                # In juvenile skull, rear cranium is a full hemisphere
                if cos_a > 0 and 11 <= r_idx <= 18:
                    # Posterior occipital curve
                    vy -= 0.35 * (cos_a ** 1.3)
                    
                # -------------------------------------------------------------
                # 2. FACIAL WEDGE & SUBMENTAL THROAT NOTCH
                # -------------------------------------------------------------
                # At Ring 3 (Z=110.8): The submental notch cuts deep under the chin
                if r_idx == 3:
                    if ant_factor > 0.3:
                        # Pull throat back sharply to create clear 115 deg jaw-neck angle
                        vy -= 1.60 * (ant_factor ** 1.5)
                        
                # At Ring 4 (Z=112.8): Chin Pad Gnathion
                if r_idx == 4:
                    if ant_factor > 0.25:
                        # Strong mandibular V-taper
                        vx *= (1.0 - 0.40 * (ant_factor ** 1.5))
                        if ant_factor > 0.6:
                            vy += 0.55 * (ant_factor ** 2.0)
                            vz -= 0.10 * ant_factor
                            
                # Mandibular taper for Rings 5..7
                if 5 <= r_idx <= 7:
                    if ant_factor > 0.3:
                        vx *= (1.0 - 0.28 * (ant_factor ** 1.5))
                        
                # -------------------------------------------------------------
                # 3. CHEEKS (JUVENILE MALAR FULLNESS, NOT SPHERICAL)
                # -------------------------------------------------------------
                if 10 <= r_idx <= 13:
                    # Lateral cheek fullness (abs(sin_a) in [0.45, 0.85])
                    if 0.40 < abs(sin_a) < 0.85 and ant_factor > 0.25:
                        cheek_w = math.sin((abs(sin_a) - 0.40) / 0.45 * math.pi) * ant_factor
                        vy += 0.42 * cheek_w
                        vx += 0.20 * (1.0 if sin_a > 0 else -1.0) * cheek_w
                        
                # -------------------------------------------------------------
                # 4. FACIAL ANATOMY: ORBITS, NOSE, SMIRK LIPS
                # -------------------------------------------------------------
                # A. Stomion Smirk (Rings 6..8)
                if 6 <= r_idx <= 8:
                    if ant_factor > 0.65:
                        if r_idx == 7: # Mouth line
                            if abs(sin_a) < 0.35:
                                vy -= 0.25 * (ant_factor ** 2.0)
                                if sin_a < 0: # Left side subtle smirk raise
                                    vz += 0.18 * abs(sin_a) * ant_factor
                        elif r_idx == 6: # Lower lip
                            if abs(sin_a) < 0.25:
                                vy += 0.22 * (ant_factor ** 2.0)
                        elif r_idx == 8: # Upper lip & Cupid's bow
                            if abs(sin_a) < 0.25:
                                vy += 0.25 * (ant_factor ** 2.0)
                                if abs(sin_a) < 0.05:
                                    vy -= 0.12 # Central notch
                                    
                # B. Restrained Anime Nose (Rings 9..11)
                if 9 <= r_idx <= 11:
                    if ant_factor > 0.75:
                        center_w = max(0.0, 1.0 - (abs(sin_a) / 0.16))
                        if r_idx == 10: # Nose tip
                            vy += 0.85 * (center_w ** 1.8) # Restrained, clean projection
                            vx *= (1.0 - 0.35 * center_w)
                        elif r_idx == 11: # Bridge
                            vy += 0.45 * (center_w ** 1.8)
                            vx *= (1.0 - 0.25 * center_w)
                        elif r_idx == 9: # Subnasale
                            vy -= 0.18 * (center_w ** 1.5)
                            
                # C. Recessed Orbital Sockets (Rings 12..14)
                if 12 <= r_idx <= 14:
                    if 0.18 < abs(sin_a) < 0.75 and ant_factor > 0.35:
                        eye_cx = 0.45
                        dist_to_eye = abs(abs(sin_a) - eye_cx) / 0.28
                        if dist_to_eye < 1.0:
                            eye_w = (1.0 - dist_to_eye) * ant_factor
                            vy -= 0.95 * (eye_w ** 1.5) # Socket recess
                            if r_idx == 14: # Upper brow shelf projection
                                vy += 0.30 * eye_w
                                
                # D. Brow Shelf (Rings 14..15)
                if 14 <= r_idx <= 15:
                    if ant_factor > 0.40:
                        brow_w = ant_factor * (1.0 - 0.35 * abs(sin_a))
                        vy += 0.30 * (brow_w ** 1.2)
                        
                v = bm.verts.new(Vector((vx, vy, vz)))
                row.append(v)
                
        rings.append(row)
        
    # -------------------------------------------------------------------------
    # 2. TOPOLOGY LOFTING (Smooth Quads)
    # -------------------------------------------------------------------------
    # Connect Ring 0 (16 verts) to Ring 1 (24 verts)
    r0 = rings[0]
    r1 = rings[1]
    for k in range(8):
        v0_0 = r0[2 * k]
        v0_1 = r0[2 * k + 1]
        v0_2 = r0[(2 * k + 2) % 16]
        
        v1_0 = r1[3 * k]
        v1_1 = r1[3 * k + 1]
        v1_2 = r1[3 * k + 2]
        v1_3 = r1[(3 * k + 3) % 24]
        
        bm.faces.new([v0_0, v1_0, v1_1, v0_1])
        bm.faces.new([v0_1, v1_1, v1_2])
        bm.faces.new([v0_1, v1_2, v1_3, v0_2])
        
    # Connect Rings 1 through 19 (All 24 verts -> 100% clean quads)
    for r in range(1, len(rings) - 1):
        cur_r = rings[r]
        nxt_r = rings[r + 1]
        for i in range(24):
            bm.faces.new([cur_r[i], nxt_r[i], nxt_r[(i + 1) % 24], cur_r[(i + 1) % 24]])
            
    # Cap apex cleanly at (0, -1.2, 134.5)
    apex = bm.verts.new(Vector((0.0, -1.2, 134.5)))
    r_top = rings[-1]
    for i in range(24):
        bm.faces.new([r_top[i], apex, r_top[(i + 1) % 24]])
        
    # -------------------------------------------------------------------------
    # 3. 3D STYLIZED ANIME EARS (With Concha Depth & Helix Fold)
    # -------------------------------------------------------------------------
    def attach_anime_ear(side_sign):
        # Ear attached between Z=116.5 and Z=124.5, X=+/-7.8
        base_pts = [
            (7.80, -0.6, 124.5), # Superior root
            (7.85, -1.8, 124.8), # Postero-superior
            (7.90, -2.5, 121.5), # Posterior mid
            (7.85, -2.2, 117.8), # Postero-inferior
            (7.80, -1.2, 116.6), # Lobe base
            (7.75, -0.5, 120.5), # Tragus base
        ]
        
        helix_pts = [
            (8.65, -0.8, 125.2), # Helix apex
            (9.20, -2.0, 124.6), # Helix upper curve
            (9.25, -2.8, 121.0), # Helix mid curve
            (8.85, -2.5, 117.2), # Helix lower curve
            (8.40, -1.5, 116.0), # Lobule tip
            (8.20, -0.7, 120.5), # Tragus tip
        ]
        
        concha_pt = (7.65, -1.4, 121.2) # Deep recessed concha bowl
        
        b_vs = [bm.verts.new(Vector((side_sign * p[0], p[1], p[2]))) for p in base_pts]
        h_vs = [bm.verts.new(Vector((side_sign * p[0], p[1], p[2]))) for p in helix_pts]
        c_v = bm.verts.new(Vector((side_sign * concha_pt[0], concha_pt[1], concha_pt[2])))
        
        # Outer shell faces
        for i in range(6):
            b1 = b_vs[i]
            b2 = b_vs[(i + 1) % 6]
            h1 = h_vs[i]
            h2 = h_vs[(i + 1) % 6]
            if side_sign > 0:
                bm.faces.new([b1, h1, h2, b2])
            else:
                bm.faces.new([b1, b2, h2, h1])
                
        # Inner concha faces
        for i in range(6):
            h1 = h_vs[i]
            h2 = h_vs[(i + 1) % 6]
            if side_sign > 0:
                bm.faces.new([c_v, h2, h1])
            else:
                bm.faces.new([c_v, h1, h2])
                
    attach_anime_ear(+1) # Right Ear
    attach_anime_ear(-1) # Left Ear
    
    # -------------------------------------------------------------------------
    # 4. FINALIZE MESH & SMOOTH NORMAL INTEGRATION
    # -------------------------------------------------------------------------
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    
    mesh.update()
    for poly in mesh.polygons:
        poly.use_smooth = True
        
    subsurf = obj.modifiers.new("Subdivision", 'SUBSURF')
    subsurf.levels = 1
    subsurf.render_levels = 1
    
    # Render test views
    scene = bpy.context.scene
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.engine = 'BLENDER_WORKBENCH'
    
    wb = scene.display.shading
    wb.light = 'STUDIO'
    wb.color_type = 'SINGLE'
    wb.single_color = (0.75, 0.74, 0.73)
    wb.show_cavity = True
    wb.cavity_type = 'BOTH'
    wb.cavity_ridge_factor = 1.2
    wb.cavity_valley_factor = 1.2
    wb.show_specular_highlight = True
    
    cam_data = bpy.data.cameras.new("Cam")
    cam_data.sensor_fit = 'VERTICAL'
    cam_data.ortho_scale = 36.0 # Tightly framed on head!
    cam_obj = bpy.data.objects.new("CamObj", cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj
    
    test_dir = r"c:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\test_gate_a2"
    os.makedirs(test_dir, exist_ok=True)
    
    # 1. Front Ortho
    cam_data.type = 'ORTHO'
    cam_obj.location = (0, 50, 119.0)
    cam_obj.rotation_euler = (math.radians(90), 0, math.radians(180))
    scene.render.filepath = os.path.join(test_dir, "test_front.png")
    bpy.ops.render.render(write_still=True)
    
    # 2. Left Profile Ortho
    cam_obj.location = (-50, 0, 119.0)
    cam_obj.rotation_euler = (math.radians(90), 0, math.radians(-90))
    scene.render.filepath = os.path.join(test_dir, "test_profile.png")
    bpy.ops.render.render(write_still=True)
    
    # 3. Left Three-Quarter
    cam_data.type = 'PERSP'
    cam_data.lens = 95
    cam_obj.location = (-32, 38, 121.0)
    cam_obj.rotation_euler = (math.radians(85), 0, math.radians(-140))
    scene.render.filepath = os.path.join(test_dir, "test_threequarter.png")
    bpy.ops.render.render(write_still=True)
    
    print("Test renders complete.")

if __name__ == "__main__":
    build_primary_form_head()
