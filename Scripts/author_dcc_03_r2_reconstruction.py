import bpy
import bmesh
import math
import os
from mathutils import Vector, Euler

SRC_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R1S_Calibration.blend"
DST_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R2_Reconstruction.blend"

def create_emission_material(name, color_rgba, strength=2.0):
    mat = bpy.data.materials.new(name=name)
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

def create_anime_clay_material(name, base_color_rgba, roughness=0.45):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    
    node_out = nodes.new(type='ShaderNodeOutputMaterial')
    node_bsdf = nodes.new(type='ShaderNodeBsdfPrincipled')
    node_bsdf.inputs['Base Color'].default_value = base_color_rgba
    node_bsdf.inputs['Roughness'].default_value = roughness
    links.new(node_bsdf.outputs['BSDF'], node_out.inputs['Surface'])
    return mat

def build_3d_curve(name, points, color_rgba, bevel_depth=0.04):
    c_data = bpy.data.curves.new(name, 'CURVE')
    c_data.dimensions = '3D'
    c_data.bevel_depth = bevel_depth
    c_data.bevel_resolution = 3
    
    spline = c_data.splines.new('POLY')
    spline.points.add(len(points) - 1)
    for i, pt in enumerate(points):
        spline.points[i].co = (pt[0], pt[1], pt[2], 1.0)
        
    obj = bpy.data.objects.new(name, c_data)
    mat = create_emission_material(f"M_{name}", color_rgba, strength=3.0)
    obj.data.materials.append(mat)
    return obj

def author_gate_r2_reconstruction():
    print(f"Loading base calibrated scene: {SRC_BLEND}")
    bpy.ops.wm.open_mainfile(filepath=SRC_BLEND)
    scene = bpy.context.scene
    
    # Ensure Collections exist
    col_traces = bpy.data.collections.new("05_REFERENCE_TRACING_CURVES")
    col_recon = bpy.data.collections.new("06_RECONSTRUCTED_HEAD_R2")
    scene.collection.children.link(col_traces)
    scene.collection.children.link(col_recon)
    
    # Hide historical A2R3 ghost by default so new reconstruction is uncluttered
    col_ghost = bpy.data.collections.get("04_HISTORICAL_A2R3_GHOST")
    if col_ghost:
        col_ghost.hide_viewport = True
        col_ghost.hide_render = True
        
    # -------------------------------------------------------------------------
    # 1. BUILD INSPECTABLE 3D TRACING CURVES (DIRECT VISUAL CONSTRAINTS)
    # -------------------------------------------------------------------------
    # A. Front Silhouette Curve (tracing cranium, broad temples, chubby cheek flare, jaw, chin)
    # Placed at Y = -17.5 cm (just in front of front reference plane at Y = -18.0 cm)
    y_front_plane = -17.5
    pts_front = [
        # Left side from skull apex down to chin
        ( 0.00, y_front_plane, 133.50),
        (-2.50, y_front_plane, 133.00),
        (-4.50, y_front_plane, 131.50),
        (-6.00, y_front_plane, 129.50),
        (-6.85, y_front_plane, 128.20), # Hairline / broad upper cranium
        (-6.90, y_front_plane, 125.00), # Brow / temple level
        (-6.70, y_front_plane, 122.00), # Eye level
        (-6.80, y_front_plane, 118.80), # Zygion: Outward chubby juvenile cheek flare!
        (-6.50, y_front_plane, 117.20), # Lower cheek
        (-5.40, y_front_plane, 115.50), # Gonion: Distinct jaw angle
        (-4.20, y_front_plane, 113.80), # Mandibular taper
        (-2.60, y_front_plane, 112.50), # Chin pad lateral corner
        ( 0.00, y_front_plane, 112.40), # Chin apex (Gnathion)
        # Right side from chin up to skull apex
        ( 2.60, y_front_plane, 112.50),
        ( 4.20, y_front_plane, 113.80),
        ( 5.40, y_front_plane, 115.50),
        ( 6.50, y_front_plane, 117.20),
        ( 6.80, y_front_plane, 118.80), # Zygion right
        ( 6.70, y_front_plane, 122.00),
        ( 6.90, y_front_plane, 125.00),
        ( 6.85, y_front_plane, 128.20),
        ( 6.00, y_front_plane, 129.50),
        ( 4.50, y_front_plane, 131.50),
        ( 2.50, y_front_plane, 133.00),
        ( 0.00, y_front_plane, 133.50),
    ]
    curve_front = build_3d_curve("R2_Trace_Front_Silhouette", pts_front, (0.0, 0.85, 1.0, 1.0), bevel_depth=0.04)
    col_traces.objects.link(curve_front)
    
    # B. Side Profile Anterior Mid-Sagittal Curve (forehead, brow, nasion, nose, lips, chin, throat)
    # Traced directly on mid-sagittal plane X = 0.0 cm
    pts_profile_ant = [
        (0.00,  4.70, 104.00), # Frozen neck interface anterior
        (0.00,  4.50, 108.50), # Throat sweep: 115 deg clean cutback under jaw
        (0.00,  6.80, 110.50), # Submandibular transition
        (0.00,  8.00, 111.80), # Submental crease under chin pad
        (0.00,  8.62, 112.40), # Gnathion (chin pad bottom)
        (0.00,  8.86, 113.79), # Pogonion (chin pad front)
        (0.00,  9.50, 114.58), # Labiomental sulcus (concave notch above chin)
        (0.00, 10.45, 115.38), # Lower lip
        (0.00, 10.49, 115.57), # Stomion (oral contact fissure)
        (0.00, 10.53, 116.57), # Upper lip (slight anterior overhang)
        (0.00, 11.72, 117.16), # Subnasale (inward junction under nose)
        (0.00, 12.27, 117.95), # Pronasale (triangular anime nose tip)
        (0.00, 11.20, 120.50), # Straight nasal bridge dorsal ridge
        (0.00, 10.61, 122.60), # Nasion (nasofrontal break notch)
        (0.00, 11.00, 123.39), # Glabella (brow ridge projection)
        (0.00,  8.50, 126.50), # Forehead slope (15 deg angle)
        (0.00,  5.00, 129.50), # Frontal hairline / scalp
        (0.00,  2.00, 132.00), # Upper frontal vault
        (0.00, -1.69, 133.50), # Cranial apex
    ]
    curve_prof_ant = build_3d_curve("R2_Trace_Profile_Anterior", pts_profile_ant, (1.0, 0.85, 0.0, 1.0), bevel_depth=0.04)
    col_traces.objects.link(curve_prof_ant)
    
    # C. Side Profile Posterior Mid-Sagittal Curve (cranial apex, occipital dome, nape, neck)
    pts_profile_post = [
        (0.00, -1.69, 133.50), # Cranial apex
        (0.00, -5.50, 131.00), # Superior parietal arc
        (0.00, -8.00, 127.00), # Parietal-to-occipital transition
        (0.00, -9.23, 123.00), # Occipital protuberance (max posterior cranium)
        (0.00, -8.50, 119.00), # Inferior occipital curve
        (0.00, -7.00, 115.00), # Nape / suboccipital curve
        (0.00, -5.80, 109.50), # Posterior neck column
        (0.00, -5.70, 104.00), # Frozen neck interface posterior
    ]
    curve_prof_post = build_3d_curve("R2_Trace_Profile_Posterior", pts_profile_post, (1.0, 0.2, 0.8, 1.0), bevel_depth=0.04)
    col_traces.objects.link(curve_prof_post)
    
    # D. Rear Silhouette Curve (tracing rear cranium width, parietal arch, and neck)
    y_rear_plane = 17.5
    pts_rear = [
        ( 0.00, y_rear_plane, 133.50),
        (-3.50, y_rear_plane, 132.50),
        (-5.50, y_rear_plane, 130.50),
        (-7.50, y_rear_plane, 127.50),
        (-8.80, y_rear_plane, 124.50), # Parietal maximum width (skull width = 17.6 cm)
        (-8.20, y_rear_plane, 120.00),
        (-7.00, y_rear_plane, 116.00),
        (-5.60, y_rear_plane, 112.00),
        (-5.20, y_rear_plane, 104.00), # Neck boundary
        ( 5.20, y_rear_plane, 104.00),
        ( 5.60, y_rear_plane, 112.00),
        ( 7.00, y_rear_plane, 116.00),
        ( 8.20, y_rear_plane, 120.00),
        ( 8.80, y_rear_plane, 124.50),
        ( 7.50, y_rear_plane, 127.50),
        ( 5.50, y_rear_plane, 130.50),
        ( 3.50, y_rear_plane, 132.50),
        ( 0.00, y_rear_plane, 133.50),
    ]
    curve_rear = build_3d_curve("R2_Trace_Rear_Silhouette", pts_rear, (0.2, 1.0, 0.4, 1.0), bevel_depth=0.04)
    col_traces.objects.link(curve_rear)
    
    # E. Facial Feature Traces (Eye Orbits, Brows, Mouth Line directly from Ref_01)
    pts_brow_left = [(-4.6, -17.5, 123.8), (-3.2, -17.5, 124.6), (-1.2, -17.5, 124.1)]
    pts_brow_right = [( 1.2, -17.5, 124.1), ( 3.2, -17.5, 124.6), ( 4.6, -17.5, 123.8)]
    pts_eye_left = [(-4.4, -17.5, 122.2), (-3.2, -17.5, 123.1), (-1.6, -17.5, 122.4), (-3.0, -17.5, 121.2), (-4.4, -17.5, 122.2)]
    pts_eye_right = [( 1.6, -17.5, 122.4), ( 3.2, -17.5, 123.1), ( 4.4, -17.5, 122.2), ( 3.0, -17.5, 121.2), ( 1.6, -17.5, 122.4)]
    pts_mouth = [(-1.8, -17.5, 115.5), (-0.8, -17.5, 115.4), (0.0, -17.5, 115.5), (0.8, -17.5, 115.4), (1.8, -17.5, 115.5)]
    
    col_traces.objects.link(build_3d_curve("R2_Trace_Brow_Left", pts_brow_left, (1.0, 0.6, 0.1, 1.0), 0.03))
    col_traces.objects.link(build_3d_curve("R2_Trace_Brow_Right", pts_brow_right, (1.0, 0.6, 0.1, 1.0), 0.03))
    col_traces.objects.link(build_3d_curve("R2_Trace_Eye_Left", pts_eye_left, (0.1, 0.8, 1.0, 1.0), 0.03))
    col_traces.objects.link(build_3d_curve("R2_Trace_Eye_Right", pts_eye_right, (0.1, 0.8, 1.0, 1.0), 0.03))
    col_traces.objects.link(build_3d_curve("R2_Trace_Mouth", pts_mouth, (1.0, 0.3, 0.3, 1.0), 0.03))
    
    print("Inspectable 3D Tracing Curves created successfully.")
    
    # -------------------------------------------------------------------------
    # 2. RECONSTRUCT 3D BALD HEAD MESH RIGIDLY CONSTRAINED BY TRACES
    # -------------------------------------------------------------------------
    # We construct a quad-dominant bmesh surface spanning 17 horizontal levels.
    # Each level has 16 vertices placed around the perimeter (8 per side with bilateral symmetry),
    # matching the profile anterior/posterior constraints and the front/rear width constraints.
    
    bm = bmesh.new()
    
    # Specifications for the 17 rings:
    # (Z, Y_ant, Y_post, X_max, X_mid, Y_mid_pos)
    # The 16 vertices per ring are generated symmetrically:
    # Index 0: Anterior mid-sagittal (X=0, Y=Y_ant)
    # Index 1-7: Left quadrant vertices blending smoothly to lateral arch and posterior
    # Index 8: Posterior mid-sagittal (X=0, Y=Y_post)
    # Index 9-15: Right quadrant vertices (mirror of 7..1)
    
    ring_specs = [
        # Level 0: Frozen Neck Interface Contract (Z=104.0 cm, R=5.2 cm, center Y=-0.5 cm)
        {"z": 104.00, "is_neck": True},
        
        # Level 1: Upper Neck Column (Z=106.5 cm)
        {"z": 106.50, "y_ant":  4.60, "y_post": -5.75, "x_lat": 5.10, "x_cheek": 3.80, "y_cheek":  0.50},
        
        # Level 2: Submental Throat Sweep (Z=108.5 cm) - 115 deg cutback
        {"z": 108.50, "y_ant":  4.50, "y_post": -5.80, "x_lat": 5.20, "x_cheek": 4.10, "y_cheek":  1.00},
        
        # Level 3: Submandibular Transition (Z=110.5 cm)
        {"z": 110.50, "y_ant":  6.80, "y_post": -6.80, "x_lat": 5.30, "x_cheek": 4.50, "y_cheek":  2.20},
        
        # Level 4: Chin Pad Base / Gnathion (Z=112.40 cm) - Compact anime chin pad!
        {"z": 112.40, "y_ant":  8.62, "y_post": -7.50, "x_lat": 5.40, "x_chin": 2.60, "y_chin": 8.50, "x_jaw": 4.60, "y_jaw": 1.50},
        
        # Level 5: Pogonion / Lower Chin Front (Z=113.50 cm)
        {"z": 113.50, "y_ant":  8.86, "y_post": -8.00, "x_lat": 5.50, "x_chin": 2.70, "y_chin": 8.70, "x_jaw": 4.90, "y_jaw": 2.20},
        
        # Level 6: Labiomental Sulcus Crease (Z=114.58 cm)
        {"z": 114.58, "y_ant":  9.50, "y_post": -8.40, "x_lat": 5.60, "x_chin": 2.50, "y_chin": 9.20, "x_jaw": 5.20, "y_jaw": 2.80},
        
        # Level 7: Stomion / Oral Fissure Contact Line (Z=115.57 cm)
        {"z": 115.57, "y_ant": 10.49, "y_post": -8.80, "x_lat": 5.80, "x_mouth": 1.80, "y_mouth": 10.30, "x_jaw": 5.40, "y_jaw": 3.20},
        
        # Level 8: Upper Lip / Subnasale (Z=116.80 cm) - Upper lip anterior overhang
        {"z": 116.80, "y_ant": 11.72, "y_post": -9.00, "x_lat": 6.40, "x_lip": 1.20, "y_lip": 10.53, "x_cheek": 5.80, "y_cheek": 5.50},
        
        # Level 9: Pronasale / Nose Tip & Chubby Cheek Flare (Z=117.95 cm)
        {"z": 117.95, "y_ant": 12.27, "y_post": -9.20, "x_lat": 6.80, "x_nose": 0.85, "y_nose": 11.30, "x_cheek": 6.80, "y_cheek": 7.50},
        
        # Level 10: Mid-Nasal Bridge & Upper Cheek Mass (Z=120.00 cm)
        {"z": 120.00, "y_ant": 11.50, "y_post": -9.23, "x_lat": 6.75, "x_nose": 0.70, "y_nose": 10.80, "x_cheek": 6.75, "y_cheek": 8.00},
        
        # Level 11: Orbital Eye Recess / Pupil Axis (Z=122.00 cm) - Recessed socket!
        {"z": 122.00, "y_ant": 10.61, "y_post": -9.23, "x_lat": 6.70, "x_orbit": 2.60, "y_orbit": 7.80, "x_cheek": 6.70, "y_cheek": 6.00},
        
        # Level 12: Glabella / Brow Ridge Overhang (Z=123.39 cm) - Supraorbital shelf!
        {"z": 123.39, "y_ant": 11.00, "y_post": -9.00, "x_lat": 6.80, "x_brow": 3.00, "y_brow": 10.80, "x_temple": 6.80, "y_temple": 5.00},
        
        # Level 13: Forehead Slope Arc (Z=126.50 cm) - 15 deg forehead slope
        {"z": 126.50, "y_ant":  8.50, "y_post": -8.20, "x_lat": 6.85, "x_fore": 3.50, "y_fore":  7.80, "x_temple": 6.85, "y_temple": 3.50},
        
        # Level 14: Frontal Hairline / Parietal Breadth (Z=128.20 cm) - Broad upper cranium!
        {"z": 128.20, "y_ant":  6.20, "y_post": -7.50, "x_lat": 6.85, "x_fore": 4.00, "y_fore":  5.50, "x_parietal": 6.85, "y_parietal": 1.00},
        
        # Level 15: Upper Parietal Vault (Z=131.00 cm)
        {"z": 131.00, "y_ant":  3.50, "y_post": -5.50, "x_lat": 5.50, "x_vault": 3.80, "y_vault":  2.50, "x_vault_p": 4.20, "y_vault_p": -2.50},
        
        # Level 16: Cranial Apex Cap (Z=133.50 cm)
        {"z": 133.50, "is_apex": True}
    ]
    
    rings_verts = []
    
    for lvl_idx, spec in enumerate(ring_specs):
        z = spec["z"]
        
        if spec.get("is_neck"):
            # Frozen Neck Interface Contract: exactly 16 vertices @ Z=104, R=5.2, center (0, -0.5)
            # Order: index 0 is anterior (+Y), increasing counter-clockwise looking from top
            v_ring = []
            for i in range(16):
                # i=0 -> theta = pi/2 (anterior +Y)
                # i=4 -> theta = pi (left -X)
                # i=8 -> theta = 3pi/2 (posterior -Y)
                # i=12 -> theta = 0 (right +X)
                theta = (math.pi / 2.0) + (i * 2.0 * math.pi / 16.0)
                vx = 5.200000 * math.cos(theta)
                vy = -0.500000 + 5.200000 * math.sin(theta)
                v_ring.append(bm.verts.new(Vector((vx, vy, 104.000000))))
            rings_verts.append(v_ring)
            
        elif spec.get("is_apex"):
            # Cranial apex: a compact top ring of 16 vertices converging toward apex (0.0, -1.69, 133.50)
            apex_pt = Vector((0.000, -1.690, 133.500))
            v_ring = []
            r_apex = 0.60
            for i in range(16):
                theta = (math.pi / 2.0) + (i * 2.0 * math.pi / 16.0)
                vx = r_apex * math.cos(theta)
                vy = -1.690 + r_apex * math.sin(theta)
                v_ring.append(bm.verts.new(Vector((vx, vy, 133.45))))
            rings_verts.append(v_ring)
            # Add center vertex and cap faces
            v_center = bm.verts.new(apex_pt)
            for i in range(16):
                bm.faces.new([v_center, v_ring[i], v_ring[(i + 1) % 16]])
                
        else:
            y_ant = spec["y_ant"]
            y_post = spec["y_post"]
            x_lat = spec["x_lat"]
            
            # Construct 16 perimeter points matching anatomical features
            # 0: Anterior center
            p0 = Vector((0.0, y_ant, z))
            # 8: Posterior center
            p8 = Vector((0.0, y_post, z))
            
            # Left quadrant points (1..7):
            if lvl_idx == 1: # Upper neck
                p4 = Vector((-x_lat, -0.45, z))
                p2 = Vector((-spec["x_cheek"], spec["y_cheek"], z))
                p1 = p0.lerp(p2, 0.5)
                p3 = p2.lerp(p4, 0.5)
                p6 = Vector((-4.20, -3.80, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            elif lvl_idx == 2: # Throat
                p4 = Vector((-x_lat, -0.50, z))
                p2 = Vector((-spec["x_cheek"], spec["y_cheek"], z))
                p1 = p0.lerp(p2, 0.5)
                p3 = p2.lerp(p4, 0.5)
                p6 = Vector((-4.50, -4.00, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            elif lvl_idx == 3: # Submandibular
                p4 = Vector((-x_lat, -0.80, z))
                p2 = Vector((-spec["x_cheek"], spec["y_cheek"], z))
                p1 = p0.lerp(p2, 0.5)
                p3 = p2.lerp(p4, 0.5)
                p6 = Vector((-4.80, -4.80, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            elif lvl_idx in (4, 5, 6): # Chin and jaw
                p1 = Vector((-spec["x_chin"] * 0.5, y_ant - 0.05, z))
                p2 = Vector((-spec["x_chin"], spec["y_chin"], z))
                p3 = Vector((-spec["x_jaw"], spec["y_jaw"], z))
                p4 = Vector((-x_lat, -0.50, z))
                p6 = Vector((-4.80, -6.00, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            elif lvl_idx == 7: # Mouth / Stomion
                p1 = Vector((-spec["x_mouth"] * 0.5, y_ant - 0.02, z))
                p2 = Vector((-spec["x_mouth"], spec["y_mouth"], z))
                p3 = Vector((-spec["x_jaw"], spec["y_jaw"], z))
                p4 = Vector((-x_lat, -0.50, z))
                p6 = Vector((-5.20, -6.50, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            elif lvl_idx == 8: # Upper lip / Subnasale
                p1 = Vector((-spec["x_lip"], spec["y_lip"], z))
                p2 = Vector((-3.20, 8.80, z))
                p3 = Vector((-spec["x_cheek"], spec["y_cheek"], z))
                p4 = Vector((-x_lat, -0.50, z))
                p6 = Vector((-5.50, -6.80, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            elif lvl_idx == 9: # Nose tip & Chubby Cheek Flare (Zygion)
                p1 = Vector((-spec["x_nose"], spec["y_nose"], z)) # Nostril wing
                p2 = Vector((-3.50, 9.80, z)) # Nasolabial cheek transition
                p3 = Vector((-spec["x_cheek"], spec["y_cheek"], z)) # Max outward cheek flare!
                p4 = Vector((-x_lat, -0.50, z)) # Lateral arch at ear level
                p6 = Vector((-5.80, -7.00, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            elif lvl_idx == 10: # Mid-nose bridge
                p1 = Vector((-spec["x_nose"], spec["y_nose"], z))
                p2 = Vector((-3.60, 9.20, z))
                p3 = Vector((-spec["x_cheek"], spec["y_cheek"], z))
                p4 = Vector((-x_lat, -0.50, z))
                p6 = Vector((-5.80, -7.00, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            elif lvl_idx == 11: # Eye Orbit recess / Pupil level
                p1 = Vector((-1.20, 9.80, z)) # Inner eye canthus
                p2 = Vector((-spec["x_orbit"], spec["y_orbit"], z)) # Recessed eyeball socket cavity!
                p3 = Vector((-spec["x_cheek"], spec["y_cheek"], z)) # Outer orbit rim / zygomatic
                p4 = Vector((-x_lat, -0.50, z)) # Temple
                p6 = Vector((-5.80, -7.00, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            elif lvl_idx == 12: # Brow ridge (Glabella)
                p1 = Vector((-spec["x_brow"] * 0.5, 10.95, z))
                p2 = Vector((-spec["x_brow"], spec["y_brow"], z))
                p3 = Vector((-spec["x_temple"], spec["y_temple"], z))
                p4 = Vector((-x_lat, -0.50, z))
                p6 = Vector((-5.80, -6.80, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            elif lvl_idx in (13, 14): # Forehead and Hairline
                p1 = Vector((-spec["x_fore"] * 0.5, y_ant - 0.2, z))
                p2 = Vector((-spec["x_fore"], spec["y_fore"], z))
                p3 = Vector((-spec["x_temple"] if "x_temple" in spec else -spec["x_parietal"], 
                             spec["y_temple"] if "y_temple" in spec else spec["y_parietal"], z))
                p4 = Vector((-x_lat, -0.50, z))
                p6 = Vector((-5.50, -6.00, z))
                p5 = p4.lerp(p6, 0.5)
                p7 = p6.lerp(p8, 0.5)
            else: # Level 15 Upper vault
                p1 = Vector((-spec["x_vault"] * 0.5, y_ant - 0.3, z))
                p2 = Vector((-spec["x_vault"], spec["y_vault"], z))
                p3 = Vector((-x_lat * 0.85, 0.50, z))
                p4 = Vector((-x_lat, -1.00, z))
                p5 = Vector((-spec["x_vault_p"], spec["y_vault_p"], z))
                p6 = Vector((-3.50, -4.50, z))
                p7 = p6.lerp(p8, 0.5)
                
            # Right quadrant points (9..15) are mirrored across X = 0:
            left_pts = [p1, p2, p3, p4, p5, p6, p7]
            right_pts = [Vector((-p.x, p.y, p.z)) for p in reversed(left_pts)]
            
            ring_coords = [p0] + left_pts + [p8] + right_pts
            v_ring = [bm.verts.new(pt) for pt in ring_coords]
            rings_verts.append(v_ring)
            
    # Bridge rings with quad faces
    for i in range(len(rings_verts) - 2): # Stop before apex cap
        r1 = rings_verts[i]
        r2 = rings_verts[i + 1]
        for j in range(16):
            # Normal facing outward: order [r1[j], r1[(j+1)%16], r2[(j+1)%16], r2[j]]
            bm.faces.new([r1[j], r1[(j + 1) % 16], r2[(j + 1) % 16], r2[j]])
            
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    
    mesh_head = bpy.data.meshes.new("Mesh_SK_Naruto_Genin_Head_R2")
    bm.to_mesh(mesh_head)
    bm.free()
    
    obj_head = bpy.data.objects.new("SK_Naruto_Genin_Head_R2", mesh_head)
    mat_clay = create_anime_clay_material("M_R2_Skin_AnimeClay", (0.86, 0.78, 0.70, 1.0))
    obj_head.data.materials.append(mat_clay)
    col_recon.objects.link(obj_head)
    
    # -------------------------------------------------------------------------
    # 3. BUILD MODELED EYEBALL SPHERES (MATCHING CANONICAL ORBITS)
    # -------------------------------------------------------------------------
    bm_eyes = bmesh.new()
    eye_radius = 1.35
    for sign, x_center in [(-1, -2.60), (1, 2.60)]:
        # UV sphere centered at (x_center, 7.80, 122.00)
        center_eye = Vector((x_center, 7.80, 122.00))
        bmesh.ops.create_uvsphere(bm_eyes, u_segments=16, v_segments=12, radius=eye_radius)
        # Offset newly created verts to eye position
        for v in bm_eyes.verts:
            if v.co.length < eye_radius * 1.5 and v.co.z < 10.0: # newly added
                v.co += center_eye
                
    mesh_eyes = bpy.data.meshes.new("Mesh_SK_Naruto_Genin_Eyes_R2")
    bm_eyes.to_mesh(mesh_eyes)
    bm_eyes.free()
    obj_eyes = bpy.data.objects.new("SK_Naruto_Genin_Eyes_R2", mesh_eyes)
    mat_iris = create_emission_material("M_R2_Eye_CeruleanBlue", (0.05, 0.35, 0.85, 1.0), strength=1.5)
    obj_eyes.data.materials.append(mat_iris)
    col_recon.objects.link(obj_eyes)
    
    # -------------------------------------------------------------------------
    # 4. BUILD MODELED STYLIZED EARS (Z=117.6 to 124.4 cm, R=15 deg)
    # -------------------------------------------------------------------------
    bm_ears = bmesh.new()
    for sign, x_base in [(-1, -7.20), (1, 7.20)]:
        # Ear profile points along lateral skull:
        # Lobule (117.6), Concha (120.0), Tragus (121.4), Helix Top (124.4)
        v0 = bm_ears.verts.new(Vector((x_base, -0.50, 117.60))) # lobule root
        v1 = bm_ears.verts.new(Vector((x_base + sign * 1.40, -0.30, 118.20))) # lobule outer
        v2 = bm_ears.verts.new(Vector((x_base + sign * 2.20, -0.60, 120.50))) # middle helix outer
        v3 = bm_ears.verts.new(Vector((x_base + sign * 2.35, -1.00, 122.50))) # upper helix outer (X = +-9.55 cm)
        v4 = bm_ears.verts.new(Vector((x_base + sign * 1.60, -0.80, 124.40))) # helix apex top
        v5 = bm_ears.verts.new(Vector((x_base, -0.50, 123.80))) # upper attachment
        v6 = bm_ears.verts.new(Vector((x_base + sign * 0.80, -0.50, 121.40))) # concha hollow
        v7 = bm_ears.verts.new(Vector((x_base + sign * 0.90, -0.60, 119.50))) # lower concha
        
        # Faces forming ear shell
        bm_ears.faces.new([v0, v1, v7])
        bm_ears.faces.new([v1, v2, v6, v7])
        bm_ears.faces.new([v2, v3, v4, v6])
        bm_ears.faces.new([v6, v4, v5])
        
    bmesh.ops.recalc_face_normals(bm_ears, faces=bm_ears.faces)
    mesh_ears = bpy.data.meshes.new("Mesh_SK_Naruto_Genin_Ears_R2")
    bm_ears.to_mesh(mesh_ears)
    bm_ears.free()
    obj_ears = bpy.data.objects.new("SK_Naruto_Genin_Ears_R2", mesh_ears)
    obj_ears.data.materials.append(mat_clay)
    col_recon.objects.link(obj_ears)
    
    # -------------------------------------------------------------------------
    # 5. CONFIGURE ALL REQUIRED REVIEW CAMERAS (6 DIAGNOSTIC VIEWS)
    # -------------------------------------------------------------------------
    target = bpy.data.objects.get("R1S_Cam_Target")
    col_cams = bpy.data.collections.get("03_CALIBRATED_CAMERAS")
    
    new_cams = [
        # (name, type, location, rotation_deg, ortho_scale, lens)
        ("Cam_Right_Profile_Ortho", 'ORTHO', (65.0, 0.0, 122.0), (90.0, 0.0, 90.0), 42.0, 85),
        ("Cam_Right_ThreeQuarter_Persp", 'PERSP', (65.0, 75.0, 122.0), None, 42.0, 85),
    ]
    
    for name, c_type, loc, rot, o_scale, lens in new_cams:
        if name not in bpy.data.objects:
            c_data = bpy.data.cameras.new(name)
            c_data.type = c_type
            if c_type == 'ORTHO':
                c_data.ortho_scale = o_scale
            else:
                c_data.lens = lens
            c_data.sensor_fit = 'VERTICAL'
            
            c_obj = bpy.data.objects.new(name, c_data)
            c_obj.location = Vector(loc)
            if rot:
                c_obj.rotation_euler = Euler((math.radians(rot[0]), math.radians(rot[1]), math.radians(rot[2])), 'XYZ')
            else:
                tt = c_obj.constraints.new('TRACK_TO')
                tt.target = target
                tt.track_axis = 'TRACK_NEGATIVE_Z'
                tt.up_axis = 'UP_Y'
            col_cams.objects.link(c_obj)
            print(f"Created Review Camera: {name}")
            
    # Verify Frozen Neck Contract:
    neck_verts = [v for v in obj_head.data.vertices if abs(v.co.z - 104.0) < 0.001]
    print(f"\n[Frozen Neck Interface Verification]")
    print(f"  Count of boundary vertices @ Z=104.000 cm: {len(neck_verts)} (Required: 16)")
    radii = [math.sqrt(v.co.x**2 + (v.co.y + 0.5)**2) for v in neck_verts]
    max_dev = max(abs(r - 5.200000) for r in radii) if radii else 999.0
    print(f"  Max radius deviation from 5.200000 cm: {max_dev:.6f} cm")
    assert len(neck_verts) == 16, "Neck boundary vertex count must be exactly 16!"
    assert max_dev < 0.000001, "Neck boundary radius deviation must be 0.000000 cm!"
    print("  Neck Interface Contract Status: 100% PERFECT PASS.")
    
    # Save target scene
    bpy.ops.wm.save_as_mainfile(filepath=DST_BLEND)
    print(f"\n[DCC-03 Gate R2] Reconstructed scene successfully authored and saved to:\n  {DST_BLEND}")

if __name__ == "__main__":
    author_gate_r2_reconstruction()

