import bpy
import bmesh
import math
import os
from mathutils import Euler, Vector

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"
BLEND_OUT = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_R1R_Calibration.blend"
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

def create_upright_quad_mesh(name, width, height, center_pos, normal_axis='Y_POS', u_flip=False, v_flip=False):
    """
    Creates an explicit vertical 2D mesh quad with exact width and height.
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
    cx, cy, cz = center_pos
    
    if normal_axis == 'Y_POS':
        # Facing +Y (Front View)
        # Vertices in XZ plane
        p0 = Vector((cx - w2, cy, cz - h2))
        p1 = Vector((cx + w2, cy, cz - h2))
        p2 = Vector((cx + w2, cy, cz + h2))
        p3 = Vector((cx - w2, cy, cz + h2))
        # Normal +Y requires winding [v0, v3, v2, v1]
        v_order = [bm.verts.new(p0), bm.verts.new(p3), bm.verts.new(p2), bm.verts.new(p1)]
        face = bm.faces.new(v_order)
        # UV mapping
        uv_layer = bm.loops.layers.uv.new()
        face.loops[0][uv_layer].uv = (0.0 if not u_flip else 1.0, 0.0 if not v_flip else 1.0)
        face.loops[1][uv_layer].uv = (0.0 if not u_flip else 1.0, 1.0 if not v_flip else 0.0)
        face.loops[2][uv_layer].uv = (1.0 if not u_flip else 0.0, 1.0 if not v_flip else 0.0)
        face.loops[3][uv_layer].uv = (1.0 if not u_flip else 0.0, 0.0 if not v_flip else 1.0)
        
    elif normal_axis == 'Y_NEG':
        # Facing -Y (Rear View)
        p0 = Vector((cx + w2, cy, cz - h2))
        p1 = Vector((cx - w2, cy, cz - h2))
        p2 = Vector((cx - w2, cy, cz + h2))
        p3 = Vector((cx + w2, cy, cz + h2))
        v_order = [bm.verts.new(p0), bm.verts.new(p3), bm.verts.new(p2), bm.verts.new(p1)]
        face = bm.faces.new(v_order)
        uv_layer = bm.loops.layers.uv.new()
        face.loops[0][uv_layer].uv = (0.0 if not u_flip else 1.0, 0.0 if not v_flip else 1.0)
        face.loops[1][uv_layer].uv = (0.0 if not u_flip else 1.0, 1.0 if not v_flip else 0.0)
        face.loops[2][uv_layer].uv = (1.0 if not u_flip else 0.0, 1.0 if not v_flip else 0.0)
        face.loops[3][uv_layer].uv = (1.0 if not u_flip else 0.0, 0.0 if not v_flip else 1.0)
        
    elif normal_axis == 'X_NEG':
        # Facing -X (Left Side Profile View)
        # Vertices in YZ plane
        # Naruto faces +Y (forward), back of head is -Y
        p0 = Vector((cx, cy + w2, cz - h2)) # front bottom
        p1 = Vector((cx, cy - w2, cz - h2)) # back bottom
        p2 = Vector((cx, cy - w2, cz + h2)) # back top
        p3 = Vector((cx, cy + w2, cz + h2)) # front top
        # Normal -X requires winding [p0, p1, p2, p3]
        v_order = [bm.verts.new(p0), bm.verts.new(p1), bm.verts.new(p2), bm.verts.new(p3)]
        face = bm.faces.new(v_order)
        uv_layer = bm.loops.layers.uv.new()
        # In Ref_02_Side_Profile_ModelSheet.jpg, face is on the right of the image (U=1.0)
        # and back of head is on the left (U=0.0).
        # p0 is front (+Y), so it gets U=1.0!
        # p1 is back (-Y), so it gets U=0.0!
        face.loops[0][uv_layer].uv = (1.0 if not u_flip else 0.0, 0.0 if not v_flip else 1.0)
        face.loops[1][uv_layer].uv = (0.0 if not u_flip else 1.0, 0.0 if not v_flip else 1.0)
        face.loops[2][uv_layer].uv = (0.0 if not u_flip else 1.0, 1.0 if not v_flip else 0.0)
        face.loops[3][uv_layer].uv = (1.0 if not u_flip else 0.0, 1.0 if not v_flip else 0.0)
        
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    
    obj = bpy.data.objects.new(name, mesh)
    return obj

def build_r1r_calibration_scene():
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
    # 1. REFERENCE PLANES
    # -------------------------------------------------------------------------
    # Calibration target:
    # Naruto canonical head center Z = 122.0 cm (Eye line)
    # Head vertical span: Chin Z = 112.4 cm, Skull Z = 133.5 cm, Hair Z = 139.3 cm
    # Plane height: 42.0 cm (from Z = 101.0 to 143.0 cm), perfectly framing head & collar
    
    # A. FRONT REFERENCE PLANE (Ref_01_Front_Neutral_ModelSheet.jpg, 846 x 846 px, Aspect 1.0)
    img_front = os.path.join(REF_DIR, "Ref_01_Front_Neutral_ModelSheet.jpg")
    mat_front = create_unlit_image_material("M_R1R_Ref_Front", img_front)
    plane_front = create_upright_quad_mesh("R1R_Plane_Front_Neutral", 42.0, 42.0, (0.0, -22.0, 122.0), normal_axis='Y_POS')
    plane_front.data.materials.append(mat_front)
    col_ref.objects.link(plane_front)
    
    # B. SIDE PROFILE REFERENCE PLANE (Ref_02_Side_Profile_ModelSheet.jpg, 1024 x 1024 px, Aspect 1.0)
    img_side = os.path.join(REF_DIR, "Ref_02_Side_Profile_ModelSheet.jpg")
    mat_side = create_unlit_image_material("M_R1R_Ref_Side", img_side)
    plane_side = create_upright_quad_mesh("R1R_Plane_Side_Profile", 42.0, 42.0, (22.0, 0.0, 122.0), normal_axis='X_NEG')
    plane_side.data.materials.append(mat_side)
    col_ref.objects.link(plane_side)
    
    # C. REAR REFERENCE PLANE (Ref_03_Rear_Head_ModelSheet.jpg, 736 x 698 px, Aspect 1.0544)
    # Height = 42.0 cm, Width = 42.0 * (736/698) = 44.2865 cm
    img_rear = os.path.join(REF_DIR, "Ref_03_Rear_Head_ModelSheet.jpg")
    mat_rear = create_unlit_image_material("M_R1R_Ref_Rear", img_rear)
    plane_rear = create_upright_quad_mesh("R1R_Plane_Rear_Head", 44.2865, 42.0, (0.0, 22.0, 122.0), normal_axis='Y_NEG')
    plane_rear.data.materials.append(mat_rear)
    col_ref.objects.link(plane_rear)
    
    # D. THREE-QUARTER REFERENCE PLANE (Ref_07_Storm_Connections_3D_Production.jpg, 756 x 754 px, Aspect 1.0)
    img_three_q = os.path.join(REF_DIR, "Ref_07_Storm_Connections_3D_Production.jpg")
    mat_three_q = create_unlit_image_material("M_R1R_Ref_ThreeQuarter", img_three_q)
    # Placed perpendicular to 3/4 camera at (-65.0, 75.0, 122.0)
    # Vector from origin to camera: (-65.0, 75.0, 0.0). Angle from +Y axis: atan2(-65, 75) = -40.91 deg
    plane_three_q = create_upright_quad_mesh("R1R_Plane_ThreeQuarter", 42.0, 42.0, (0.0, 0.0, 0.0), normal_axis='Y_POS')
    plane_three_q.data.materials.append(mat_three_q)
    plane_three_q.location = (16.0, -18.5, 122.0)
    plane_three_q.rotation_euler = (0.0, 0.0, math.radians(-40.91))
    col_ref.objects.link(plane_three_q)
    
    # E. FULL-BODY REFERENCE PLANE (Ref_Pierrot_02_Hair_Headband_FullBody_Turnaround.jpg, 750 x 842 px, Aspect 0.8907)
    # Height = 145.30 cm (stature apex), Width = 145.30 * (750/842) = 129.42 cm
    img_full = os.path.join(REF_DIR, "Ref_Pierrot_02_Hair_Headband_FullBody_Turnaround.jpg")
    mat_full = create_unlit_image_material("M_R1R_Ref_FullBody", img_full)
    plane_full = create_upright_quad_mesh("R1R_Plane_FullBody_Turnaround", 129.42, 145.30, (0.0, -45.0, 72.65), normal_axis='Y_POS')
    plane_full.data.materials.append(mat_full)
    col_ref.objects.link(plane_full)
    
    # -------------------------------------------------------------------------
    # 2. ANATOMICAL DATUM GRID & FROZEN NECK CONTRACT
    # -------------------------------------------------------------------------
    datum_levels = [
        ("Datum_Ground", 0.00, 30.0),
        ("Datum_Inseam_Crotch", 68.00, 25.0),
        ("Datum_Waist_Belt", 82.00, 25.0),
        ("Datum_Neck_Contract_Z104", 104.00, 5.2),
        ("Datum_Chin_Pad_Z112_4", 112.40, 10.0),
        ("Datum_Mouth_Stomion_Z114_6", 114.60, 11.0),
        ("Datum_Pronasale_Nose_Z118_8", 118.80, 12.0),
        ("Datum_Eye_Level_Z122_0", 122.00, 12.0),
        ("Datum_Brow_Glabella_Z125_0", 125.00, 12.0),
        ("Datum_Hairline_Z128_2", 128.20, 12.0),
        ("Datum_Skull_Apex_Z133_5", 133.50, 10.0),
        ("Datum_Hair_Apex_Z139_3", 139.30, 14.0),
        ("Datum_Stature_Top_Z145_3", 145.30, 20.0),
    ]
    
    bm_datum = bmesh.new()
    for name, z, rad in datum_levels:
        verts = []
        segs = 32
        for i in range(segs):
            ang = i * (2.0 * math.pi / segs)
            v = bm_datum.verts.new(Vector((rad * math.cos(ang), rad * math.sin(ang) - 0.5, z)))
            verts.append(v)
        for i in range(segs):
            bm_datum.edges.new((verts[i], verts[(i + 1) % segs]))
            
    mesh_datum = bpy.data.meshes.new("Mesh_R1R_Datum_Lines")
    bm_datum.to_mesh(mesh_datum)
    bm_datum.free()
    obj_datum = bpy.data.objects.new("R1R_Anatomical_Datum_Grid", mesh_datum)
    col_datum.objects.link(obj_datum)
    
    # Frozen Neck Interface Ring (Exactly 16 vertices @ Z=104, R=5.2, center 0,-0.5)
    bm_neck = bmesh.new()
    neck_verts = []
    for i in range(16):
        ang = i * (2.0 * math.pi / 16)
        v = bm_neck.verts.new(Vector((5.2 * math.cos(ang), -0.5 + 5.2 * math.sin(ang), 104.000000)))
        neck_verts.append(v)
    for i in range(16):
        bm_neck.edges.new((neck_verts[i], neck_verts[(i + 1) % 16]))
    mesh_neck = bpy.data.meshes.new("Mesh_R1R_Neck_Contract_Ring")
    bm_neck.to_mesh(mesh_neck)
    bm_neck.free()
    obj_neck = bpy.data.objects.new("R1R_Frozen_Neck_Contract_Ring", mesh_neck)
    col_datum.objects.link(obj_neck)
    
    # -------------------------------------------------------------------------
    # 3. CALIBRATED CAMERAS
    # -------------------------------------------------------------------------
    target = bpy.data.objects.new("R1R_Cam_Target", None)
    target.location = (0.0, -0.5, 122.0)
    col_cams.objects.link(target)
    
    cam_configs = [
        # (name, type, location, rotation_deg, ortho_scale, lens)
        ("Cam_Front_Ortho", 'ORTHO', (0.0, 65.0, 122.0), (90.0, 0.0, 180.0), 42.0, 85),
        ("Cam_Side_Ortho", 'ORTHO', (-65.0, 0.0, 122.0), (90.0, 0.0, -90.0), 42.0, 85),
        ("Cam_Rear_Ortho", 'ORTHO', (0.0, -65.0, 122.0), (90.0, 0.0, 0.0), 42.0, 85),
        ("Cam_ThreeQuarter_Persp", 'PERSP', (-65.0, 75.0, 122.0), None, 42.0, 85),
        ("Cam_FullBody_Front", 'ORTHO', (0.0, 200.0, 72.65), (90.0, 0.0, 180.0), 160.0, 85),
        ("Cam_Studio_Overview", 'PERSP', (-100.0, 110.0, 150.0), None, 42.0, 45),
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
        c_obj.location = loc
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
    
    # -------------------------------------------------------------------------
    # 4. LINK HISTORICAL A2R3 GHOST (STRICTLY COMPARISON ONLY)
    # -------------------------------------------------------------------------
    if os.path.exists(A2R3_BLEND):
        with bpy.data.libraries.load(A2R3_BLEND, link=False) as (data_from, data_to):
            data_to.objects = [name for name in data_from.objects if "SK_Naruto_Genin" in name]
            
        for obj in data_to.objects:
            if obj:
                obj.name = f"R1R_Ghost_{obj.name}"
                col_ghost.objects.link(obj)
                obj.display_type = 'WIRE'
                obj.show_wire = True
                obj.show_all_edges = True
                print(f"Linked Comparison Ghost: {obj.name}")
                
    # Save the remediation blend file
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_OUT)
    print(f"\nSuccessfully Saved Remediation Calibration Scene to: {BLEND_OUT}")

if __name__ == "__main__":
    build_r1r_calibration_scene()

