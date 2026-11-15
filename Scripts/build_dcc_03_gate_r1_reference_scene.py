import bpy
import bmesh
import math
import os
import shutil
from mathutils import Euler, Vector

# -----------------------------------------------------------------------------
# PATHS
# -----------------------------------------------------------------------------
REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"
BLEND_OUT = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_03_RefFirst_Setup.blend"
A2R3_BLEND = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes\SK_Naruto_Genin_DCC_02G_A2R3_Working.blend"
CAPTURES_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR1"
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def create_unlit_material(name, image_path, alpha_mode='OPAQUE'):
    mat = bpy.data.materials.new(name=name)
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
        print(f"WARNING: Image not found for {name}: {image_path}")
        
    links.new(node_tex.outputs['Color'], node_emit.inputs['Color'])
    links.new(node_emit.outputs['Emission'], node_out.inputs['Surface'])
    
    return mat

def build_reference_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 0.01  # 1 unit = 1 cm
    
    # -------------------------------------------------------------------------
    # 1. COLLECTIONS SETUP
    # -------------------------------------------------------------------------
    col_ref_planes = bpy.data.collections.new("01_CALIBRATED_REFERENCE_PLANES")
    col_datum = bpy.data.collections.new("02_ANATOMICAL_DATUM_GRID")
    col_cameras = bpy.data.collections.new("03_CALIBRATED_CAMERAS")
    col_comparison = bpy.data.collections.new("04_HISTORICAL_A2R3_GHOST")
    
    scene.collection.children.link(col_ref_planes)
    scene.collection.children.link(col_datum)
    scene.collection.children.link(col_cameras)
    scene.collection.children.link(col_comparison)
    
    # -------------------------------------------------------------------------
    # 2. CALIBRATED REFERENCE IMAGE PLANES
    # -------------------------------------------------------------------------
    # Naruto canonical head dimensions:
    # Hair Top: Z = 139.30 cm
    # Skull Apex: Z = 133.50 cm
    # Eye line: Z = 122.00 cm
    # Chin pad: Z = 112.40 cm
    # Neck boundary: Z = 104.00 cm
    # Total Head+Hair Envelope: 26.90 cm (Z = 112.40 to 139.30)
    
    # A. Front Reference Plane
    # Ref_01_Front_Neutral_ModelSheet.jpg (846 x 846 px)
    # The head fills roughly 65% of image height
    img_front_path = os.path.join(REF_DIR, "Ref_01_Front_Neutral_ModelSheet.jpg")
    mat_front = create_unlit_material("M_Ref_Front", img_front_path)
    
    # Create plane: width=40.0 cm, height=40.0 cm
    # Placed at Y = -22.0 cm (behind model facing +Y)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, -22.0, 122.0))
    plane_front = bpy.context.active_object
    plane_front.name = "Ref_Plane_Front_Neutral"
    plane_front.scale = (42.0, 1.0, 42.0)
    plane_front.rotation_euler = (math.radians(90), 0, 0)
    plane_front.data.materials.append(mat_front)
    col_ref_planes.objects.link(plane_front)
    scene.collection.objects.unlink(plane_front)
    
    # B. Side Profile Reference Plane
    # Ref_02_Side_Profile_ModelSheet.jpg (1024 x 1024 px)
    img_side_path = os.path.join(REF_DIR, "Ref_02_Side_Profile_ModelSheet.jpg")
    mat_side = create_unlit_material("M_Ref_Side", img_side_path)
    
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(-22.0, 0.0, 122.0))
    plane_side = bpy.context.active_object
    plane_side.name = "Ref_Plane_Side_Profile"
    plane_side.scale = (42.0, 1.0, 42.0)
    plane_side.rotation_euler = (math.radians(90), 0, math.radians(-90))
    plane_side.data.materials.append(mat_side)
    col_ref_planes.objects.link(plane_side)
    scene.collection.objects.unlink(plane_side)
    
    # C. Rear Reference Plane
    # Ref_03_Rear_Head_ModelSheet.jpg (736 x 698 px)
    img_rear_path = os.path.join(REF_DIR, "Ref_03_Rear_Head_ModelSheet.jpg")
    mat_rear = create_unlit_material("M_Ref_Rear", img_rear_path)
    
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 22.0, 122.0))
    plane_rear = bpy.context.active_object
    plane_rear.name = "Ref_Plane_Rear_Head"
    plane_rear.scale = (42.0, 1.0, 42.0 * (698.0 / 736.0))
    plane_rear.rotation_euler = (math.radians(90), 0, math.radians(180))
    plane_rear.data.materials.append(mat_rear)
    col_ref_planes.objects.link(plane_rear)
    scene.collection.objects.unlink(plane_rear)
    
    # D. Full-Body Turnaround Reference Plane
    # Ref_Pierrot_02_Hair_Headband_FullBody_Turnaround.jpg (750 x 842 px)
    img_full_path = os.path.join(REF_DIR, "Ref_Pierrot_02_Hair_Headband_FullBody_Turnaround.jpg")
    mat_full = create_unlit_material("M_Ref_FullBody", img_full_path)
    
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, -45.0, 72.65))
    plane_full = bpy.context.active_object
    plane_full.name = "Ref_Plane_FullBody_Turnaround"
    plane_full.scale = (130.0, 1.0, 145.30)
    plane_full.rotation_euler = (math.radians(90), 0, 0)
    plane_full.data.materials.append(mat_full)
    col_ref_planes.objects.link(plane_full)
    scene.collection.objects.unlink(plane_full)
    
    # -------------------------------------------------------------------------
    # 3. ANATOMICAL DATUM GRID & FROZEN NECK CONTRACT
    # -------------------------------------------------------------------------
    # Create horizontal elevation rings at key anatomical landmarks
    datum_levels = [
        ("Datum_Ground", 0.00, (0.4, 0.4, 0.4), 30.0),
        ("Datum_Neck_Contract_Z104", 104.00, (0.1, 0.9, 0.3), 5.2),  # Contract ring
        ("Datum_Chin_Pad_Z112_4", 112.40, (0.9, 0.7, 0.1), 10.0),
        ("Datum_Mouth_Stomion_Z114_6", 114.60, (0.2, 0.7, 0.9), 11.0),
        ("Datum_Pronasale_Nose_Z118_8", 118.80, (0.9, 0.4, 0.2), 12.0),
        ("Datum_Eye_Level_Z122_0", 122.00, (0.2, 0.8, 0.9), 12.0),
        ("Datum_Brow_Glabella_Z125_0", 125.00, (0.2, 0.7, 0.9), 12.0),
        ("Datum_Hairline_Z128_2", 128.20, (0.9, 0.6, 0.1), 12.0),
        ("Datum_Skull_Apex_Z133_5", 133.50, (0.9, 0.8, 0.1), 10.0),
        ("Datum_Hair_Apex_Z139_3", 139.30, (0.9, 0.8, 0.2), 14.0),
        ("Datum_Stature_Top_Z145_3", 145.30, (0.5, 0.5, 0.9), 20.0),
    ]
    
    bm_datum = bmesh.new()
    for name, z, color, rad in datum_levels:
        # Create a circle ring
        verts = []
        segs = 32
        for i in range(segs):
            ang = i * (2.0 * math.pi / segs)
            v = bm_datum.verts.new(Vector((rad * math.cos(ang), rad * math.sin(ang) - 0.5, z)))
            verts.append(v)
        for i in range(segs):
            bm_datum.edges.new((verts[i], verts[(i + 1) % segs]))
            
    mesh_datum = bpy.data.meshes.new("Mesh_Anatomical_Datum_Lines")
    bm_datum.to_mesh(mesh_datum)
    bm_datum.free()
    
    obj_datum = bpy.data.objects.new("Anatomical_Datum_Grid", mesh_datum)
    col_datum.objects.link(obj_datum)
    
    # Contract circle specifically for neck (16 vertices, R=5.2cm, center 0,-0.5,104)
    bm_neck = bmesh.new()
    neck_verts = []
    for i in range(16):
        ang = i * (2.0 * math.pi / 16)
        v = bm_neck.verts.new(Vector((5.2 * math.cos(ang), -0.5 + 5.2 * math.sin(ang), 104.000000)))
        neck_verts.append(v)
    for i in range(16):
        bm_neck.edges.new((neck_verts[i], neck_verts[(i + 1) % 16]))
    mesh_neck = bpy.data.meshes.new("Mesh_Frozen_Neck_Contract_Ring")
    bm_neck.to_mesh(mesh_neck)
    bm_neck.free()
    obj_neck = bpy.data.objects.new("Frozen_Neck_Contract_Ring", mesh_neck)
    col_datum.objects.link(obj_neck)
    
    # -------------------------------------------------------------------------
    # 4. CALIBRATED REVIEW CAMERAS
    # -------------------------------------------------------------------------
    target = bpy.data.objects.new("Cam_Target_HeadCenter", None)
    target.location = (0.0, -0.5, 122.0)
    col_cameras.objects.link(target)
    
    cam_configs = [
        # (name, type, location, rotation_deg, ortho_scale, lens)
        ("Cam_Front_Ortho", 'ORTHO', (0.0, 65.0, 122.0), (90.0, 0.0, 180.0), 38.0, 85),
        ("Cam_Side_Ortho", 'ORTHO', (-65.0, 0.0, 122.0), (90.0, 0.0, -90.0), 38.0, 85),
        ("Cam_Rear_Ortho", 'ORTHO', (0.0, -65.0, 122.0), (90.0, 0.0, 0.0), 38.0, 85),
        ("Cam_ThreeQuarter_Persp", 'PERSP', (-65.0, 75.0, 122.0), None, 38.0, 85),
        ("Cam_FullBody_Front", 'ORTHO', (0.0, 200.0, 72.65), (90.0, 0.0, 180.0), 160.0, 85),
        ("Cam_Studio_Overview", 'PERSP', (-110.0, 130.0, 155.0), None, 38.0, 50),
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
            
        col_cameras.objects.link(c_obj)
        created_cams[name] = c_obj
        
    scene.camera = created_cams["Cam_Front_Ortho"]
    
    # -------------------------------------------------------------------------
    # 5. IMPORT HISTORICAL A2R3 AS COMPARISON GHOST
    # -------------------------------------------------------------------------
    if os.path.exists(A2R3_BLEND):
        with bpy.data.libraries.load(A2R3_BLEND, link=False) as (data_from, data_to):
            data_to.objects = [name for name in data_from.objects if "SK_Naruto_Genin" in name]
            
        for obj in data_to.objects:
            if obj:
                obj.name = f"Ref_Ghost_{obj.name}"
                col_comparison.objects.link(obj)
                obj.display_type = 'WIRE'
                obj.show_wire = True
                obj.show_all_edges = True
                print(f"Imported A2R3 Comparison Ghost: {obj.name}")
    else:
        print(f"A2R3 blend not found: {A2R3_BLEND}")
        
    # Save the calibrated scene
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_OUT)
    print(f"\nSaved Calibrated Reference Scene to: {BLEND_OUT}")

if __name__ == "__main__":
    build_reference_scene()

