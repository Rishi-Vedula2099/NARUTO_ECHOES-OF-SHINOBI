"""
Script to build true Loomis/Anime stylized primary form head
Zero mortarboard cap, zero horizontal banding, clean submental notch, compact juvenile cranium.
"""

import bpy
import bmesh
import math
import os
from mathutils import Vector, Euler

def build_head():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    mesh = bpy.data.meshes.new("SK_Naruto_Genin_Head_Mesh")
    obj = bpy.data.objects.new("SK_Naruto_Genin_Head_Production", mesh)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    
    bm = bmesh.new()
    
    # -------------------------------------------------------------
    # 1. PARAMETERS & ANATOMICAL BENCHMARKS
    # -------------------------------------------------------------
    NECK_Z = 104.0
    NECK_R = 5.20
    NECK_CY = -0.50
    
    # Cranium Ellipsoid Parameters
    CRAN_CZ = 124.5
    CRAN_CY = -1.20
    CRAN_RX = 7.80
    CRAN_RY = 8.40
    CRAN_RZ = 9.00  # Apex at 124.5 + 9.0 = 133.5 cm
    
    # 16 latitude rings from Apex (133.5) to Neck (104.0)
    # Organic Z distribution matching facial landmarks:
    z_levels = [
        133.5, # 0: Skull Apex / Crown
        132.2, # 1: Upper parietal
        130.0, # 2: Upper forehead / frontal eminence
        127.2, # 3: Forehead / brow shelf
        124.8, # 4: Glabella / nasion / orbital cavity
        122.5, # 5: Lower orbit / malar cheek apex
        120.2, # 6: Midface / cheek fullness / rhinion
        118.2, # 7: Restrained anime nose tip / subnasale
        116.5, # 8: Upper lip & philtrum
        115.5, # 9: Stomion / mouth smirk
        114.2, # 10: Lower lip & mental sulcus
        112.8, # 11: Chin pad (Gnathion)
        110.5, # 12: Submental throat notch (115 deg angle)
        108.5, # 13: Upper neck
        106.5, # 14: Mid neck
        104.0, # 15: Frozen Neck Interface (16 verts)
    ]
    
    rings = []
    
    for r_idx, rz in enumerate(z_levels):
        row = []
        if r_idx == 0:
            # Single apex vertex at the very top
            v_apex = bm.verts.new(Vector((0.0, CRAN_CY, rz)))
            rings.append([v_apex])
            continue
            
        if r_idx == 15:
            # Frozen neck interface (16 vertices)
            for i in range(16):
                ang = i * (2.0 * math.pi / 16.0)
                vx = NECK_R * math.sin(ang)
                vy = NECK_CY - NECK_R * math.cos(ang)
                v = bm.verts.new(Vector((vx, vy, rz)))
                row.append(v)
            rings.append(row)
            continue
            
        # Latitude rings 1..14 (24 vertices each)
        n_v = 24
        z_rel = (rz - CRAN_CZ) / CRAN_RZ # -1.0 to +1.0 for cranium
        
        # Cranium sphere radius factor
        if z_rel > 0:
            # Upper dome: pure smooth ellipsoid taper to apex
            rad_factor = math.sqrt(max(0.001, 1.0 - z_rel**2))
            rx = CRAN_RX * rad_factor
            ry_post = CRAN_RY * rad_factor
            ry_ant = (CRAN_RY - 0.5) * rad_factor # Forehead slopes slightly back
        else:
            # Lower head: cranium in posterior, facial wedge in anterior
            rad_factor_post = math.sqrt(max(0.001, 1.0 - z_rel**2))
            ry_post = CRAN_RY * rad_factor_post
            
            # Forehead to chin transition
            z_fac = (rz - 112.8) / (124.5 - 112.8) # 0 at chin, 1 at brow
            z_clamped = max(0.0, min(1.0, z_fac))
            rx = 1.4 + (CRAN_RX - 1.4) * (z_clamped ** 0.75)
            ry_ant = 6.2 # Base anterior facial projection
            
        for i in range(n_v):
            ang = i * (2.0 * math.pi / n_v)
            sin_a = math.sin(ang)
            cos_a = math.cos(ang)
            
            ant_factor = max(0.0, -cos_a) # 1.0 at front (+Y)
            post_factor = max(0.0, cos_a) # 1.0 at back (-Y)
            lat_factor = abs(sin_a)       # 1.0 at sides (+/-X)
            
            # Base smooth coordinates
            if cos_a <= 0:
                # Anterior face
                vx = rx * sin_a
                # Smooth facial projection
                if r_idx <= 3: # Forehead
                    vy = CRAN_CY - ry_ant * cos_a
                elif 4 <= r_idx <= 11: # Facial wedge
                    vy = CRAN_CY + 5.5 * ant_factor
                elif r_idx == 12: # Submental notch
                    vy = CRAN_CY + 1.8 * ant_factor
                else: # Neck
                    vy = NECK_CY + (NECK_R + 0.2) * ant_factor
            else:
                # Posterior cranium & neck
                vx = CRAN_RX * (math.sqrt(max(0.001, 1.0 - z_rel**2)) if z_rel > -1.0 else 0.6) * sin_a
                if rz >= 110.0:
                    vy = CRAN_CY - ry_post * cos_a
                else:
                    vy = NECK_CY - NECK_R * cos_a
                    
            vz = rz
            
            # ---------------------------------------------------------
            # ANATOMICAL SCULPTING (Without creating horizontal bands)
            # ---------------------------------------------------------
            # 1. Forehead Incline (Rings 1..3): 14 deg slope
            if 1 <= r_idx <= 3 and ant_factor > 0.2:
                up_w = (rz - 127.2) / 5.0
                vy -= 1.0 * up_w * ant_factor
                
            # 2. Orbital Recesses (Rings 3..5)
            if 3 <= r_idx <= 5:
                if 0.20 < lat_factor < 0.70 and ant_factor > 0.35:
                    dist_e = abs(lat_factor - 0.45) / 0.25
                    if dist_e < 1.0:
                        orbit_w = (1.0 - dist_e) * ant_factor
                        vy -= 1.10 * (orbit_w ** 1.4)
                        if r_idx == 3: # Brow shelf overhang
                            vy += 0.30 * orbit_w
                            
            # 3. Juvenile Cheek Fullness (Rings 5..7)
            if 5 <= r_idx <= 7:
                if 0.35 < lat_factor < 0.85 and ant_factor > 0.25:
                    ch_w = math.sin((lat_factor - 0.35) / 0.50 * math.pi) * ant_factor
                    vy += 0.50 * ch_w
                    vx += 0.25 * (1.0 if sin_a > 0 else -1.0) * ch_w
                    
            # 4. Restrained Anime Nose (Rings 6..8)
            if 6 <= r_idx <= 8 and ant_factor > 0.75:
                c_w = max(0.0, 1.0 - (lat_factor / 0.16))
                if r_idx == 7: # Tip
                    vy += 1.15 * (c_w ** 1.8)
                    vx *= (1.0 - 0.35 * c_w)
                elif r_idx == 6: # Bridge
                    vy += 0.50 * (c_w ** 1.8)
                    vx *= (1.0 - 0.25 * c_w)
                elif r_idx == 8: # Subnasale
                    vy -= 0.15 * (c_w ** 1.5)
                    
            # 5. Stomion Smirk & Lips (Rings 8..10)
            if 8 <= r_idx <= 10 and ant_factor > 0.65:
                if r_idx == 9: # Smirk mouth line
                    if lat_factor < 0.35:
                        vy -= 0.25 * (ant_factor ** 2.0)
                        if sin_a < 0: # Left-side smirk raise
                            vz += 0.18 * lat_factor * ant_factor
                elif r_idx == 8: # Upper lip & Cupid's bow
                    if lat_factor < 0.25:
                        vy += 0.22 * (ant_factor ** 2.0)
                        if lat_factor < 0.05:
                            vy -= 0.10
                elif r_idx == 10: # Mental sulcus
                    if lat_factor < 0.30:
                        vy -= 0.20 * (ant_factor ** 2.0)
                        
            # 6. Chin Pad Gnathion (Ring 11, Z=112.8)
            if r_idx == 11 and ant_factor > 0.5:
                vy += 0.70 * (ant_factor ** 2.0)
                vz -= 0.12 * ant_factor
                
            # 7. Submental Throat Notch (Ring 12, Z=110.5)
            # Crucial 115 deg angle separating chin from neck!
            if r_idx == 12 and ant_factor > 0.25:
                vy -= 1.80 * (ant_factor ** 1.4)
                
            v = bm.verts.new(Vector((vx, vy, vz)))
            row.append(v)
            
        rings.append(row)
        
    # -------------------------------------------------------------
    # 2. TOPOLOGY LOFTING
    # -------------------------------------------------------------
    # Connect Apex to Ring 1 (24 triangles)
    v_apex = rings[0][0]
    r1 = rings[1]
    for i in range(24):
        bm.faces.new([r1[i], v_apex, r1[(i + 1) % 24]])
        
    # Loft Rings 1 through 14 (All 24 verts -> 100% clean Quads)
    for r in range(1, len(rings) - 2):
        cur_r = rings[r]
        nxt_r = rings[r + 1]
        for i in range(24):
            bm.faces.new([cur_r[i], nxt_r[i], nxt_r[(i + 1) % 24], cur_r[(i + 1) % 24]])
            
    # Bridge Ring 14 (24 verts) to Ring 15 (16 verts - Frozen Neck Interface)
    r14 = rings[14]
    r15 = rings[15]
    for k in range(8):
        v14_0 = r14[3 * k]
        v14_1 = r14[3 * k + 1]
        v14_2 = r14[3 * k + 2]
        v14_3 = r14[(3 * k + 3) % 24]
        
        v15_0 = r15[2 * k]
        v15_1 = r15[2 * k + 1]
        v15_2 = r15[(2 * k + 2) % 16]
        
        bm.faces.new([v14_0, v15_0, v15_1, v14_1])
        bm.faces.new([v14_1, v15_1, v14_2])
        bm.faces.new([v14_2, v15_1, v15_2, v14_3])
        
    # -------------------------------------------------------------
    # 3. 3D STYLIZED ANIME EARS
    # -------------------------------------------------------------
    def attach_ear(side_sign):
        base_pts = [
            (7.60, -0.6, 124.5),
            (7.65, -1.8, 124.8),
            (7.70, -2.5, 121.5),
            (7.65, -2.2, 117.8),
            (7.60, -1.2, 116.6),
            (7.55, -0.5, 120.5),
        ]
        helix_pts = [
            (8.45, -0.8, 125.2),
            (9.00, -2.0, 124.6),
            (9.05, -2.8, 121.0),
            (8.65, -2.5, 117.2),
            (8.20, -1.5, 116.0),
            (8.00, -0.7, 120.5),
        ]
        concha_pt = (7.45, -1.4, 121.2)
        
        b_vs = [bm.verts.new(Vector((side_sign * p[0], p[1], p[2]))) for p in base_pts]
        h_vs = [bm.verts.new(Vector((side_sign * p[0], p[1], p[2]))) for p in helix_pts]
        c_v = bm.verts.new(Vector((side_sign * concha_pt[0], concha_pt[1], concha_pt[2])))
        
        for i in range(6):
            b1 = b_vs[i]
            b2 = b_vs[(i + 1) % 6]
            h1 = h_vs[i]
            h2 = h_vs[(i + 1) % 6]
            if side_sign > 0:
                bm.faces.new([b1, h1, h2, b2])
                bm.faces.new([c_v, h2, h1])
            else:
                bm.faces.new([b1, b2, h2, h1])
                bm.faces.new([c_v, h1, h2])
                
    attach_ear(+1)
    attach_ear(-1)
    
    # Finalize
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
    cam_data.ortho_scale = 36.0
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
    dist = 48.0
    ang = math.radians(40.0)
    cam_obj.location = (-dist * math.sin(ang), dist * math.cos(ang), 120.5)
    cam_obj.rotation_euler = (math.radians(86), 0, math.radians(-140))
    scene.render.filepath = os.path.join(test_dir, "test_threequarter.png")
    bpy.ops.render.render(write_still=True)
    
    print("Test renders complete.")

if __name__ == "__main__":
    build_head()
