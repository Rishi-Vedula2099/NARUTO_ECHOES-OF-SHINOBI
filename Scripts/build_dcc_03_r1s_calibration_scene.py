import bpy
import bmesh
import math
import os
from mathutils import Euler, Vector

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"
BLEND_OUT = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R1S_Calibration.blend"
A2R3_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_A2R3_Working.blend"

def create_unlit_image_material(mat_name, image_path):
    mat = bpy.data.materials.new(name=mat_name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    
    node_out = nodes.new(type='ShaderNodeOutputMaterial')
    node_emit = nodes.new(type='ShaderNodeEmission')
    node_tex = nodes.new(type='ShaderNodeTexImage')
    
    if os.path.exists(image_path):
        img = bpy.data.images.load(image_path, check_existing=True)
        node_tex.image = img
    else:
        print(f"ERROR: Image not found: {image_path}")
        
    links.new(node_tex.outputs['Color'], node_emit.inputs['Color'])
    links.new(node_emit.outputs['Emission'], node_out.inputs['Surface'])
    return mat

def create_translucent_ghost_material(mat_name):
    mat = bpy.data.materials.new(name=mat_name)
    mat.use_nodes = True
    mat.blend_method = 'BLEND' if hasattr(mat, 'blend_method') else 'HASHED'
    
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    
    node_out = nodes.new(type='ShaderNodeOutputMaterial')
    node_bsdf = nodes.new(type='ShaderNodeBsdfPrincipled')
    
    # Warm anime clay tone with 50% opacity
    node_bsdf.inputs['Base Color'].default_value = (0.82, 0.78, 0.72, 1.0)
    node_bsdf.inputs['Roughness'].default_value = 0.5
    if 'Alpha' in node_bsdf.inputs:
        node_bsdf.inputs['Alpha'].default_value = 0.55
        
    links.new(node_bsdf.outputs['BSDF'], node_out.inputs['Surface'])
    return mat

def create_datum_line_material(mat_name, color_rgba):
    mat = bpy.data.materials.new(name=mat_name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    
    node_out = nodes.new(type='ShaderNodeOutputMaterial')
    node_emit = nodes.new(type='ShaderNodeEmission')
    node_emit.inputs['Color'].default_value = color_rgba
    node_emit.inputs['Strength'].default_value = 2.0
    links.new(node_emit.outputs['Emission'], node_out.inputs['Surface'])
    return mat

def create_upright_quad_mesh(name, width, height, world_location, normal_axis='Y_POS', u_flip=False, v_flip=False):
    """
    Creates an explicit vertical 2D mesh quad.
    Local vertices are centered at (0, 0, 0) with dimensions width x height.
    Object transform location is explicitly set to world_location.
    normal_axis:
      'Y_POS': normal along +Y (faces Cam_Front_Ortho looking -Y)
      'Y_NEG': normal along -Y (faces Cam_Rear_Ortho looking +Y)
      'X_POS': normal along +X (faces looking -X)
      'X_NEG': normal along -X (faces Cam_Side_Ortho looking +X)
    """
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    
    w2 = width / 2.0
    h2 = height / 2.0
    
    if normal_axis == 'Y_POS':
        # Vertices in XZ plane, centered at local (0, 0, 0)
        p0 = Vector((-w2, 0.0, -h2))
        p1 = Vector(( w2, 0.0, -h2))
        p2 = Vector(( w2, 0.0,  h2))
        p3 = Vector((-w2, 0.0,  h2))
        v_order = [bm.verts.new(p0), bm.verts.new(p3), bm.verts.new(p2), bm.verts.new(p1)]
        face = bm.faces.new(v_order)
        uv_layer = bm.loops.layers.uv.new()
        face.loops[0][uv_layer].uv = (0.0 if not u_flip else 1.0, 0.0 if not v_flip else 1.0)
        face.loops[1][uv_layer].uv = (0.0 if not u_flip else 1.0, 1.0 if not v_flip else 0.0)
        face.loops[2][uv_layer].uv = (1.0 if not u_flip else 0.0, 1.0 if not v_flip else 0.0)
        face.loops[3][uv_layer].uv = (1.0 if not u_flip else 0.0, 0.0 if not v_flip else 1.0)
        
    elif normal_axis == 'Y_NEG':
        p0 = Vector(( w2, 0.0, -h2))
        p1 = Vector((-w2, 0.0, -h2))
        p2 = Vector((-w2, 0.0,  h2))
        p3 = Vector(( w2, 0.0,  h2))
        v_order = [bm.verts.new(p0), bm.verts.new(p3), bm.verts.new(p2), bm.verts.new(p1)]
        face = bm.faces.new(v_order)
        uv_layer = bm.loops.layers.uv.new()
        face.loops[0][uv_layer].uv = (0.0 if not u_flip else 1.0, 0.0 if not v_flip else 1.0)
        face.loops[1][uv_layer].uv = (0.0 if not u_flip else 1.0, 1.0 if not v_flip else 0.0)
        face.loops[2][uv_layer].uv = (1.0 if not u_flip else 0.0, 1.0 if not v_flip else 0.0)
        face.loops[3][uv_layer].uv = (1.0 if not u_flip else 0.0, 0.0 if not v_flip else 1.0)
        
    elif normal_axis == 'X_NEG':
        # Vertices in YZ plane, centered at local (0, 0, 0)
        # Face is at +Y (front), back of head is at -Y (rear)
        p0 = Vector((0.0,  w2, -h2)) # front bottom
        p1 = Vector((0.0, -w2, -h2)) # back bottom
        p2 = Vector((0.0, -w2,  h2)) # back top
        p3 = Vector((0.0,  w2,  h2)) # front top
        v_order = [bm.verts.new(p0), bm.verts.new(p1), bm.verts.new(p2), bm.verts.new(p3)]
        face = bm.faces.new(v_order)
        uv_layer = bm.loops.layers.uv.new()
        # In Ref_02, face is at right of image (U=1.0), back of head at left (U=0.0)
        face.loops[0][uv_layer].uv = (1.0 if not u_flip else 0.0, 0.0 if not v_flip else 1.0)
        face.loops[1][uv_layer].uv = (0.0 if not u_flip else 1.0, 0.0 if not v_flip else 1.0)
        face.loops[2][uv_layer].uv = (0.0 if not u_flip else 1.0, 1.0 if not v_flip else 0.0)
        face.loops[3][uv_layer].uv = (1.0 if not u_flip else 0.0, 1.0 if not v_flip else 0.0)
        
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    
    obj = bpy.data.objects.new(name, mesh)
    obj.location = Vector(world_location)
    return obj

def build_dcc_03_r1s_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 0.01  # 1 unit = 1 cm
    
    # Collections
    col_ref = bpy.data.collections.new("01_CALIBRATED_REFERENCE_PLANES")
    col_datum = bpy.data.collections.new("02_ANATOMICAL_DATUM_GRID")
    col_cams = bpy.data.collections.new("03_CALIBRATED_CAMERAS")
    col_ghost = bpy.data.collections.new("04_HISTORICAL_A2R3_GHOST")
    
    scene.collection.children.link(col_ref)
    scene.collection.children.link(col_datum)
    scene.collection.children.link(col_cams)
    scene.collection.children.link(col_ghost)
    
    # -------------------------------------------------------------------------
    # 1. REFERENCE PLANES (PRECISELY SCALED AND ALIGNED TO ANATOMICAL DATUMS)
    # -------------------------------------------------------------------------
    
    # A. FRONT REFERENCE PLANE (Ref_01_Front_Neutral_ModelSheet.jpg, 846 x 846 px)
    # Calibrated scale: 0.027988338 cm/px
    # Dimensions: 23.6781 cm x 23.6781 cm
    # Eye line (Y_b=496) = Z 122.000 cm; Chin pad (Y_b=153) = Z 112.400 cm
    # World Center: X=0.000, Y=-18.000, Z=119.9569
    img_front = os.path.join(REF_DIR, "Ref_01_Front_Neutral_ModelSheet.jpg")
    mat_front = create_unlit_image_material("M_R1S_Ref_Front", img_front)
    plane_front = create_upright_quad_mesh("R1S_Plane_Front_Neutral", 23.6781, 23.6781, 
                                           (0.000, -18.000, 119.9569), normal_axis='Y_POS')
    plane_front.data.materials.append(mat_front)
    col_ref.objects.link(plane_front)
    
    # B. SIDE PROFILE REFERENCE PLANE (Ref_02_Side_Profile_ModelSheet.jpg, 1024 x 1024 px)
    # Calibrated scale: 0.039669421 cm/px
    # Dimensions: 40.6215 cm x 40.6215 cm
    # Eye line (Y_b=519) = Z 122.000 cm; Chin pad (Y_b=277) = Z 112.400 cm; Neck/Ear axis (X_px=470) = Y -0.500 cm
    # World Center: X=18.000, Y=1.1664, Z=121.7223
    img_side = os.path.join(REF_DIR, "Ref_02_Side_Profile_ModelSheet.jpg")
    mat_side = create_unlit_image_material("M_R1S_Ref_Side", img_side)
    plane_side = create_upright_quad_mesh("R1S_Plane_Side_Profile", 40.6215, 40.6215, 
                                          (18.000, 1.1664, 121.7223), normal_axis='X_NEG')
    plane_side.data.materials.append(mat_side)
    col_ref.objects.link(plane_side)
    
    # C. REAR REFERENCE PLANE (Ref_03_Rear_Head_ModelSheet.jpg, 736 x 698 px)
    # Calibrated scale: 0.0535014 cm/px (matches skull width 17.60 cm & ear width 19.10 cm)
    # Dimensions: 39.3770 cm x 37.3440 cm
    # Headband knot = Z 125.000 cm
    # World Center: X=0.000, Y=18.000, Z=121.3620
    img_rear = os.path.join(REF_DIR, "Ref_03_Rear_Head_ModelSheet.jpg")
    mat_rear = create_unlit_image_material("M_R1S_Ref_Rear", img_rear)
    plane_rear = create_upright_quad_mesh("R1S_Plane_Rear_Head", 39.3770, 37.3440, 
                                          (0.000, 18.000, 121.3620), normal_axis='Y_NEG')
    plane_rear.data.materials.append(mat_rear)
    col_ref.objects.link(plane_rear)
    
    # D. THREE-QUARTER REFERENCE PLANE (Ref_07_Storm_Connections_3D_Production.jpg, 756 x 754 px)
    img_three_q = os.path.join(REF_DIR, "Ref_07_Storm_Connections_3D_Production.jpg")
    mat_three_q = create_unlit_image_material("M_R1S_Ref_ThreeQuarter", img_three_q)
    plane_three_q = create_upright_quad_mesh("R1S_Plane_ThreeQuarter", 42.0, 42.0, 
                                             (16.0, -18.5, 122.0), normal_axis='Y_POS')
    plane_three_q.data.materials.append(mat_three_q)
    plane_three_q.rotation_euler = (0.0, 0.0, math.radians(-40.91))
    col_ref.objects.link(plane_three_q)
    
    # E. FULL-BODY REFERENCE PLANE (Ref_Pierrot_02_Hair_Headband_FullBody_Turnaround.jpg, 750 x 842 px)
    img_full = os.path.join(REF_DIR, "Ref_Pierrot_02_Hair_Headband_FullBody_Turnaround.jpg")
    mat_full = create_unlit_image_material("M_R1S_Ref_FullBody", img_full)
    plane_full = create_upright_quad_mesh("R1S_Plane_FullBody_Turnaround", 129.42, 145.30, 
                                          (0.0, -45.0, 72.65), normal_axis='Y_POS')
    plane_full.data.materials.append(mat_full)
    col_ref.objects.link(plane_full)
    
    # -------------------------------------------------------------------------
    # 2. ANATOMICAL DATUM GRID & HORIZONTAL INDICATOR RODS
    # -------------------------------------------------------------------------
    datum_specs = [
        ("Datum_Ground", 0.00, 30.0, (0.5, 0.5, 0.5, 1.0)),
        ("Datum_Inseam_Crotch", 68.00, 25.0, (0.4, 0.6, 0.8, 1.0)),
        ("Datum_Waist_Belt", 82.00, 25.0, (0.3, 0.7, 0.9, 1.0)),
        ("Datum_Neck_Contract_Z104", 104.00, 5.2, (1.0, 0.8, 0.1, 1.0)), # Gold
        ("Datum_Chin_Pad_Z112_4", 112.40, 9.0, (0.2, 0.9, 0.3, 1.0)),    # Green
        ("Datum_Mouth_Stomion_Z114_6", 114.60, 9.5, (0.9, 0.8, 0.1, 1.0)),# Yellow
        ("Datum_Pronasale_Nose_Z118_8", 118.80, 10.5, (1.0, 0.5, 0.1, 1.0)),# Orange
        ("Datum_Eye_Level_Z122_0", 122.00, 11.0, (0.1, 0.8, 1.0, 1.0)),  # Cyan Primary
        ("Datum_Brow_Glabella_Z125_0", 125.00, 11.0, (0.9, 0.2, 0.8, 1.0)),# Magenta
        ("Datum_Hairline_Z128_2", 128.20, 10.5, (0.2, 0.4, 1.0, 1.0)),  # Blue
        ("Datum_Skull_Apex_Z133_5", 133.50, 9.0, (1.0, 0.2, 0.2, 1.0)),   # Red
        ("Datum_Hair_Apex_Z139_3", 139.30, 14.0, (1.0, 0.9, 0.2, 1.0)),  # Yellow
        ("Datum_Stature_Top_Z145_3", 145.30, 20.0, (1.0, 1.0, 1.0, 1.0)), # White
    ]
    
    bm_datum = bmesh.new()
    for name, z, rad, col in datum_specs:
        verts = []
        segs = 32
        for i in range(segs):
            ang = i * (2.0 * math.pi / segs)
            v = bm_datum.verts.new(Vector((rad * math.cos(ang), -0.5 + rad * math.sin(ang), z)))
            verts.append(v)
        for i in range(segs):
            bm_datum.edges.new((verts[i], verts[(i + 1) % segs]))
            
    mesh_datum = bpy.data.meshes.new("Mesh_R1S_Datum_Rings")
    bm_datum.to_mesh(mesh_datum)
    bm_datum.free()
    obj_datum = bpy.data.objects.new("R1S_Anatomical_Datum_Rings", mesh_datum)
    col_datum.objects.link(obj_datum)
    
    # Add horizontal indicator lines spanning across X (-20 to +20 cm) and Y (-20 to +20 cm)
    # for key head landmarks: Eye (122.0), Brow (125.0), Nose (118.8), Mouth (114.6), Chin (112.4), Skull (133.5)
    key_levels = [
        ("Eye", 122.00, (0.1, 0.8, 1.0, 1.0)),
        ("Brow", 125.00, (0.9, 0.2, 0.8, 1.0)),
        ("Nose", 118.80, (1.0, 0.5, 0.1, 1.0)),
        ("Mouth", 114.60, (0.9, 0.8, 0.1, 1.0)),
        ("Chin", 112.40, (0.2, 0.9, 0.3, 1.0)),
        ("Skull", 133.50, (1.0, 0.2, 0.2, 1.0)),
    ]
    bm_lines = bmesh.new()
    for name, z, col in key_levels:
        # Cross lines in X (Front/Rear view datum) and Y (Side view datum)
        v_x1 = bm_lines.verts.new(Vector((-18.0, -0.5, z)))
        v_x2 = bm_lines.verts.new(Vector(( 18.0, -0.5, z)))
        bm_lines.edges.new((v_x1, v_x2))
        v_y1 = bm_lines.verts.new(Vector((0.0, -18.0, z)))
        v_y2 = bm_lines.verts.new(Vector((0.0,  18.0, z)))
        bm_lines.edges.new((v_y1, v_y2))
        
    mesh_lines = bpy.data.meshes.new("Mesh_R1S_Datum_Crosshairs")
    bm_lines.to_mesh(mesh_lines)
    bm_lines.free()
    obj_lines = bpy.data.objects.new("R1S_Anatomical_Datum_Crosshairs", mesh_lines)
    mat_line = create_datum_line_material("M_R1S_Datum_Crosshairs", (0.2, 0.8, 1.0, 1.0))
    obj_lines.data.materials.append(mat_line)
    col_datum.objects.link(obj_lines)
    
    # Frozen Neck Interface Ring (16 vertices @ Z=104.000000 cm, R=5.200000 cm, center (0, -0.5))
    bm_neck = bmesh.new()
    neck_verts = []
    for i in range(16):
        ang = i * (2.0 * math.pi / 16)
        v = bm_neck.verts.new(Vector((5.2 * math.cos(ang), -0.5 + 5.2 * math.sin(ang), 104.000000)))
        neck_verts.append(v)
    for i in range(16):
        bm_neck.edges.new((neck_verts[i], neck_verts[(i + 1) % 16]))
    mesh_neck = bpy.data.meshes.new("Mesh_R1S_Neck_Contract_Ring")
    bm_neck.to_mesh(mesh_neck)
    bm_neck.free()
    obj_neck = bpy.data.objects.new("R1S_Frozen_Neck_Contract_Ring", mesh_neck)
    mat_neck = create_datum_line_material("M_R1S_Neck_Gold", (1.0, 0.8, 0.1, 1.0))
    obj_neck.data.materials.append(mat_neck)
    col_datum.objects.link(obj_neck)
    
    # -------------------------------------------------------------------------
    # 3. LINK HISTORICAL A2R3 GHOST (TRANSLUCENT CLAY + CRISP WIREFRAME MESH)
    # -------------------------------------------------------------------------
    mat_ghost = create_translucent_ghost_material("M_R1S_Ghost_Translucent")
    mat_wire = create_datum_line_material("M_R1S_Ghost_Wire", (0.12, 0.15, 0.22, 1.0))
    
    if os.path.exists(A2R3_BLEND):
        with bpy.data.libraries.load(A2R3_BLEND, link=False) as (data_from, data_to):
            data_to.objects = [name for name in data_from.objects if "SK_Naruto_Genin" in name]
            
        for obj in data_to.objects:
            if obj:
                base_name = obj.name
                obj.name = f"R1S_Ghost_{base_name}"
                col_ghost.objects.link(obj)
                obj.data.materials.clear()
                obj.data.materials.append(mat_ghost)
                obj.show_wire = True
                obj.show_all_edges = True
                print(f"Loaded A2R3 Ghost Comparison Object: {obj.name}")
                
                # Create dedicated wireframe overlay mesh with Wireframe modifier
                wire_obj = obj.copy()
                wire_obj.data = obj.data.copy()
                wire_obj.name = f"R1S_Ghost_{base_name}_Wireframe"
                col_ghost.objects.link(wire_obj)
                wire_obj.data.materials.clear()
                wire_obj.data.materials.append(mat_wire)
                
                mod_wire = wire_obj.modifiers.new(name="Wireframe", type='WIREFRAME')
                mod_wire.thickness = 0.04  # 0.4 mm crisp stylized wire lines
                mod_wire.use_replace = True
                mod_wire.use_boundary = True
                print(f"Created Crisp Wireframe Overlay: {wire_obj.name}")
                
    # -------------------------------------------------------------------------
    # 4. CALIBRATED CAMERAS
    # -------------------------------------------------------------------------
    target = bpy.data.objects.new("R1S_Cam_Target", None)
    target.location = (0.0, -0.5, 122.0)
    col_cams.objects.link(target)
    
    cam_configs = [
        # (name, type, location, rotation_deg, ortho_scale, lens)
        ("Cam_Front_Ortho", 'ORTHO', (0.0, 65.0, 122.0), (90.0, 0.0, 180.0), 32.0, 85),
        ("Cam_Side_Ortho", 'ORTHO', (-65.0, 0.0, 122.0), (90.0, 0.0, -90.0), 42.0, 85),
        ("Cam_Rear_Ortho", 'ORTHO', (0.0, -65.0, 122.0), (90.0, 0.0, 0.0), 38.0, 85),
        ("Cam_ThreeQuarter_Persp", 'PERSP', (-65.0, 75.0, 122.0), None, 42.0, 85),
        ("Cam_FullBody_Front", 'ORTHO', (0.0, 200.0, 72.65), (90.0, 0.0, 180.0), 160.0, 85),
        ("Cam_Studio_Overview", 'PERSP', (-90.0, 100.0, 145.0), None, 42.0, 50),
    ]
    
    created_cams = {}
    for name, c_type, loc, rot, o_scale, lens in cam_configs:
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
        created_cams[name] = c_obj
        
    scene.camera = created_cams["Cam_Front_Ortho"]
    
    # Save blend file
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_OUT)
    print(f"\n[DCC-03 Gate R1S] Successfully built and saved calibrated scene to:\n  {BLEND_OUT}")

if __name__ == "__main__":
    build_dcc_03_r1s_scene()
