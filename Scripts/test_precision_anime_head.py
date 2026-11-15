"""
Precision Anatomical Anime Head Profile Test
Constructs smooth, natural juvenile anime head following the Art Director's exact specifications.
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
    
    # Anatomical horizons: (Z, rx, y_ant, y_post)
    horizons = [
        # Z,       rx,    y_ant,  y_post
        (133.5,    0.0,   -1.20,  -1.20), # 0: Skull Apex (single point)
        (132.0,    5.8,    1.80,  -5.00), # 1: Upper parietal vault
        (129.5,    7.4,    4.20,  -7.50), # 2: Upper forehead
        (126.8,    7.8,    5.50,  -8.60), # 3: Brow shelf / supraorbital ridge
        (124.5,    7.6,    4.80,  -8.90), # 4: Eye level / nasion / orbital recess
        (122.0,    7.5,    5.60,  -8.90), # 5: Malar cheek apex / nose bridge
        (119.5,    7.0,    5.80,  -8.70), # 6: Midface / restrained nose tip (projects to 7.2)
        (117.5,    6.4,    5.80,  -8.40), # 7: Subnasale / upper lip base
        (116.0,    5.8,    5.70,  -8.00), # 8: Stomion / smirk line
        (114.5,    5.2,    5.40,  -7.60), # 9: Lower lip / mental sulcus
        (112.8,    4.2,    6.20,  -7.10), # 10: Juvenile chin pad Gnathion
        (110.5,    5.0,    2.80,  -6.60), # 11: Submental notch (clean 115 deg angle)
        (108.0,    5.3,    4.40,  -6.10), # 12: Upper neck
        (106.0,    5.25,   4.60,  -5.85), # 13: Mid neck
        (104.0,    5.20,   4.70,  -5.70), # 14: Frozen Neck Interface (16 verts)
    ]
    
    rings = []
    
    for r_idx, (rz, rx, ya, yp) in enumerate(horizons):
        row = []
        if r_idx == 0:
            v_apex = bm.verts.new(Vector((0.0, ya, rz)))
            rings.append([v_apex])
            continue
            
        if r_idx == 14:
            # Frozen neck interface (16 vertices)
            for i in range(16):
                ang = i * (2.0 * math.pi / 16.0)
                vx = NECK_R * math.sin(ang)
                vy = NECK_CY - NECK_R * math.cos(ang)
                v = bm.verts.new(Vector((vx, vy, rz)))
                row.append(v)
            rings.append(row)
            continue
            
        n_v = 24
        cy = (ya + yp) / 2.0
        ry_f = ya - cy
        ry_b = cy - yp
        
        for i in range(n_v):
            ang = i * (2.0 * math.pi / n_v)
            sin_a = math.sin(ang)
            cos_a = math.cos(ang)
            
            ant_factor = max(0.0, -cos_a) # 1.0 at front (+Y)
            lat_factor = abs(sin_a)       # 1.0 at sides (+/-X)
            
            base_x = rx * sin_a
            if cos_a <= 0:
                base_y = cy - ry_f * cos_a
            else:
                base_y = cy - ry_b * cos_a
                
            vx = base_x
            vy = base_y
            vz = rz
            
            # --- ANATOMICAL DETAIL SHAPING ---
            # 1. Forehead Incline (Rings 1..3)
            if 1 <= r_idx <= 3 and ant_factor > 0.2:
                up_w = (rz - 126.8) / 5.2
                vy -= 0.65 * up_w * ant_factor
                
            # 2. Orbital Recesses (Rings 3..5)
            if 3 <= r_idx <= 5:
                if 0.20 < lat_factor < 0.70 and ant_factor > 0.35:
                    dist_e = abs(lat_factor - 0.45) / 0.25
                    if dist_e < 1.0:
                        orbit_w = (1.0 - dist_e) * ant_factor
                        vy -= 1.05 * (orbit_w ** 1.4)
                        if r_idx == 3: # Brow shelf overhang
                            vy += 0.28 * orbit_w
                            
            # 3. Juvenile Cheek Fullness (Rings 5..7)
            if 5 <= r_idx <= 7:
                if 0.35 < lat_factor < 0.85 and ant_factor > 0.25:
                    ch_w = math.sin((lat_factor - 0.35) / 0.50 * math.pi) * ant_factor
                    vy += 0.45 * ch_w
                    vx += 0.20 * (1.0 if sin_a > 0 else -1.0) * ch_w
                    
            # 4. Restrained Anime Nose Tip (Ring 6, Z=119.5)
            if 5 <= r_idx <= 7 and ant_factor > 0.75:
                c_w = max(0.0, 1.0 - (lat_factor / 0.16))
                if r_idx == 6: # Pronasale (tip)
                    vy += 1.35 * (c_w ** 1.8) # Projects forward cleanly to Y = 7.15
                    vx *= (1.0 - 0.35 * c_w)
                elif r_idx == 5: # Bridge
                    vy += 0.50 * (c_w ** 1.8)
                    vx *= (1.0 - 0.25 * c_w)
                elif r_idx == 7: # Subnasale
                    vy -= 0.15 * (c_w ** 1.5)
                    
            # 5. Smirk Mouth & Lips (Rings 7..9)
            if 7 <= r_idx <= 9 and ant_factor > 0.65:
                if r_idx == 8: # Stomion
                    if lat_factor < 0.35:
                        vy -= 0.26 * (ant_factor ** 2.0)
                        if sin_a < 0: # Left-side smirk raise
                            vz += 0.18 * lat_factor * ant_factor
                elif r_idx == 7: # Upper lip & Cupid's bow
                    if lat_factor < 0.25:
                        vy += 0.22 * (ant_factor ** 2.0)
                        if lat_factor < 0.05:
                            vy -= 0.10
                elif r_idx == 9: # Mental sulcus
                    if lat_factor < 0.30:
                        vy -= 0.20 * (ant_factor ** 2.0)
                        
            # 6. Chin Pad Gnathion (Ring 10, Z=112.8)
            if r_idx == 10 and ant_factor > 0.45:
                vy += 0.55 * (ant_factor ** 2.0)
                vz -= 0.10 * ant_factor
                
            v = bm.verts.new(Vector((vx, vy, vz)))
            row.append(v)
            
        rings.append(row)
        
    # -------------------------------------------------------------
    # 2. TOPOLOGY LOFTING (Smooth Continuous Quads)
    # -------------------------------------------------------------
    # Connect Apex to Ring 1 (24 triangles)
    v_apex = rings[0][0]
    r1 = rings[1]
    for i in range(24):
        bm.faces.new([r1[i], v_apex, r1[(i + 1) % 24]])
        
    # Loft Rings 1 through 13 (All 24 verts -> 100% clean Quads)
    for r in range(1, len(rings) - 2):
        cur_r = rings[r]
        nxt_r = rings[r + 1]
        for i in range(24):
            bm.faces.new([cur_r[i], nxt_r[i], nxt_r[(i + 1) % 24], cur_r[(i + 1) % 24]])
            
    # Bridge Ring 13 (24 verts) to Ring 14 (16 verts - Frozen Neck Interface)
    r13 = rings[13]
    r14 = rings[14]
    for k in range(8):
        v13_0 = r13[3 * k]
        v13_1 = r13[3 * k + 1]
        v13_2 = r13[3 * k + 2]
        v13_3 = r13[(3 * k + 3) % 24]
        
        v14_0 = r14[2 * k]
        v14_1 = r14[2 * k + 1]
        v14_2 = r14[(2 * k + 2) % 16]
        
        bm.faces.new([v13_0, v14_0, v14_1, v13_1])
        bm.faces.new([v13_1, v14_1, v13_2])
        bm.faces.new([v13_2, v14_1, v14_2, v13_3])
        
    # -------------------------------------------------------------
    # 3. 3D STYLIZED ANIME EARS
    # -------------------------------------------------------------
    def attach_ear(side_sign):
        base_pts = [
            (7.50, -0.6, 124.5),
            (7.55, -1.8, 124.8),
            (7.60, -2.5, 121.5),
            (7.55, -2.2, 117.8),
            (7.50, -1.2, 116.6),
            (7.45, -0.5, 120.5),
        ]
        helix_pts = [
            (8.35, -0.8, 125.2),
            (8.90, -2.0, 124.6),
            (8.95, -2.8, 121.0),
            (8.55, -2.5, 117.2),
            (8.10, -1.5, 116.0),
            (7.90, -0.7, 120.5),
        ]
        concha_pt = (7.35, -1.4, 121.2)
        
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

