"""
PHASE DCC-02D: NARUTO GENIN HEAD PRODUCTION 3D REMODELING
Authoring script for Blender 4.2.3 LTS
Executes full production mesh authoring based on HEAD_CONCEPT_REVIEW_REVISION_01.
"""

import bpy
import bmesh
import math
import os
import json
import hashlib
from mathutils import Vector, Matrix, Euler

# File paths
BASE_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
BLEND_OUT = os.path.join(BASE_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_DCC_02D_ProductionHead.blend")
GLB_OUT = os.path.join(BASE_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_DCC_02D_ProductionHead.glb")
CAPTURES_DIR = os.path.join(BASE_DIR, "Docs", "Reports", "Captures", "DCC02D")
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)

def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 1.0

def create_cel_material(name, base_color_srgb, roughness=0.5, metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    
    bsdf = nodes.new('ShaderNodeBsdfPrincipled')
    bsdf.inputs['Base Color'].default_value = (
        pow(base_color_srgb[0], 2.2),
        pow(base_color_srgb[1], 2.2),
        pow(base_color_srgb[2], 2.2),
        1.0
    )
    bsdf.inputs['Roughness'].default_value = roughness
    bsdf.inputs['Metallic'].default_value = metallic
    
    out = nodes.new('ShaderNodeOutputMaterial')
    links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    return mat

def build_production_head():
    reset_scene()
    
    # -------------------------------------------------------------
    # 1. MATERIALS SETUP (Approved canonical anime swatches)
    # -------------------------------------------------------------
    mat_skin = create_cel_material("M_Naruto_Skin", (0.976, 0.835, 0.729), roughness=0.65) # Juvenile peach #F9D5BA
    mat_hair = create_cel_material("M_Naruto_Hair", (1.000, 0.824, 0.078), roughness=0.40) # Anime golden blonde #FFD214
    mat_metal = create_cel_material("M_Naruto_HeadbandMetal", (0.553, 0.600, 0.682), roughness=0.25, metallic=0.85) # Steel #8D99AE
    mat_cloth = create_cel_material("M_Naruto_HeadbandCloth", (0.106, 0.149, 0.231), roughness=0.60) # Shinobi navy #1B263B
    mat_collar = create_cel_material("M_Naruto_Collar", (0.957, 0.945, 0.871), roughness=0.85) # Shearling cream #F4F1DE
    mat_eyes = create_cel_material("M_Naruto_Eyes", (0.118, 0.376, 0.569), roughness=0.10) # Azure chakra blue #1E6091
    mat_mouth = create_cel_material("M_Naruto_Mouth", (0.600, 0.100, 0.150), roughness=0.50) # Dark red oral cavity
    mat_teeth = create_cel_material("M_Naruto_Teeth", (0.950, 0.950, 0.950), roughness=0.30) # Upper dental arch
    
    # -------------------------------------------------------------
    # 2. ANATOMICAL FACIAL CORE & CRANIUM SHELL
    # -------------------------------------------------------------
    mesh_head = bpy.data.meshes.new("SK_Naruto_Genin_Head_Mesh")
    obj_head = bpy.data.objects.new("SK_Naruto_Genin_Head_Production", mesh_head)
    bpy.context.scene.collection.objects.link(obj_head)
    bpy.context.view_layer.objects.active = obj_head
    
    bm = bmesh.new()
    
    # 2A. LOWER NECK INTERFACE (Z = 104.0 cm, exactly 16 vertices, Radius 5.2 cm, Center X=0, Y=-0.5)
    neck_verts = []
    r_neck = 5.2
    c_neck = Vector((0.0, -0.5, 104.0))
    for i in range(16):
        ang = 2.0 * math.pi * i / 16.0
        vx = c_neck.x + r_neck * math.sin(ang)
        vy = c_neck.y - r_neck * math.cos(ang)
        vz = 104.0
        v = bm.verts.new((vx, vy, vz))
        neck_verts.append(v)
    
    # 2B. MID NECK LOOP (Z = 107.5 cm, 16 vertices, Radius 5.4 cm)
    neck_mid_verts = []
    for i in range(16):
        ang = 2.0 * math.pi * i / 16.0
        vx = c_neck.x + 5.4 * math.sin(ang)
        vy = c_neck.y - 5.4 * math.cos(ang)
        vz = 107.5
        v = bm.verts.new((vx, vy, vz))
        neck_mid_verts.append(v)
    for i in range(16):
        i_next = (i + 1) % 16
        bm.faces.new([neck_verts[i], neck_verts[i_next], neck_mid_verts[i_next], neck_mid_verts[i]])
        
    # 2C. UPPER NECK / JAW BASE LOOP (Z = 110.5 cm, 16 vertices)
    neck_upper_verts = []
    for i in range(16):
        ang = 2.0 * math.pi * i / 16.0
        r_x = 5.8
        r_y = 5.6
        vx = c_neck.x + r_x * math.sin(ang)
        vy = c_neck.y - r_y * math.cos(ang) + 0.5
        vz = 110.5
        v = bm.verts.new((vx, vy, vz))
        neck_upper_verts.append(v)
    for i in range(16):
        i_next = (i + 1) % 16
        bm.faces.new([neck_mid_verts[i], neck_mid_verts[i_next], neck_upper_verts[i_next], neck_upper_verts[i]])

    # 2D. CHIN, MANDIBLE & SUBMENTAL ZONE
    chin_center = bm.verts.new((0.0, 5.2, 111.9))
    chin_l1 = bm.verts.new((-1.4, 5.0, 112.2))
    chin_r1 = bm.verts.new((1.4, 5.0, 112.2))
    chin_l2 = bm.verts.new((-3.2, 4.2, 113.2))
    chin_r2 = bm.verts.new((3.2, 4.2, 113.2))
    jaw_l1 = bm.verts.new((-5.2, 2.5, 114.8))
    jaw_r1 = bm.verts.new((5.2, 2.5, 114.8))
    jaw_angle_l = bm.verts.new((-6.2, 0.2, 116.8))
    jaw_angle_r = bm.verts.new((6.2, 0.2, 116.8))
    
    # Submental bridge faces (seamless connection without holes)
    bm.faces.new([chin_center, chin_l1, neck_upper_verts[7], neck_upper_verts[8]])
    bm.faces.new([chin_center, neck_upper_verts[8], neck_upper_verts[9], chin_r1])
    bm.faces.new([chin_l1, chin_l2, neck_upper_verts[6], neck_upper_verts[7]])
    bm.faces.new([chin_r1, neck_upper_verts[9], neck_upper_verts[10], chin_r2])
    bm.faces.new([chin_l2, jaw_l1, neck_upper_verts[5], neck_upper_verts[6]])
    bm.faces.new([chin_r2, neck_upper_verts[10], neck_upper_verts[11], jaw_r1])
    bm.faces.new([jaw_l1, jaw_angle_l, neck_upper_verts[4], neck_upper_verts[5]])
    bm.faces.new([jaw_r1, neck_upper_verts[11], neck_upper_verts[12], jaw_angle_r])

    # 2E. LOWER LIP, MOUTH CAVITY & PERIORAL LOOPS
    mouth_c_low = bm.verts.new((0.0, 5.1, 114.3))
    mouth_l_low = bm.verts.new((-1.0, 4.9, 114.5))
    mouth_r_low = bm.verts.new((1.0, 4.9, 114.5))
    mouth_corner_l = bm.verts.new((-1.9, 4.5, 115.0))
    mouth_corner_r = bm.verts.new((1.9, 4.5, 115.0))
    mouth_c_up = bm.verts.new((0.0, 5.25, 115.3))
    mouth_l_up = bm.verts.new((-1.0, 5.05, 115.2))
    mouth_r_up = bm.verts.new((1.0, 5.05, 115.2))
    
    mouth_depth = bm.verts.new((0.0, 2.5, 115.0))
    mouth_depth_l = bm.verts.new((-1.2, 2.7, 115.0))
    mouth_depth_r = bm.verts.new((1.2, 2.7, 115.0))
    teeth_up_c = bm.verts.new((0.0, 4.6, 115.2))
    teeth_up_l = bm.verts.new((-1.1, 4.3, 115.1))
    teeth_up_r = bm.verts.new((1.1, 4.3, 115.1))
    
    # Mouth cavity faces
    bm.faces.new([mouth_c_up, mouth_r_up, teeth_up_r, teeth_up_c])
    bm.faces.new([mouth_c_up, teeth_up_c, teeth_up_l, mouth_l_up])
    bm.faces.new([teeth_up_c, teeth_up_r, mouth_depth_r, mouth_depth])
    bm.faces.new([teeth_up_c, mouth_depth, mouth_depth_l, teeth_up_l])
    bm.faces.new([mouth_c_low, mouth_depth, mouth_depth_l, mouth_l_low])
    bm.faces.new([mouth_c_low, mouth_r_low, mouth_depth_r, mouth_depth])
    bm.faces.new([mouth_corner_l, mouth_l_up, teeth_up_l, mouth_depth_l])
    bm.faces.new([mouth_corner_l, mouth_depth_l, mouth_l_low]) # clean triangle
    bm.faces.new([mouth_corner_r, teeth_up_r, mouth_r_up, mouth_depth_r])
    bm.faces.new([mouth_corner_r, mouth_depth_r, mouth_r_low]) # clean triangle
    
    # Connect chin to lower lip
    bm.faces.new([chin_center, chin_l1, mouth_l_low, mouth_c_low])
    bm.faces.new([chin_center, mouth_c_low, mouth_r_low, chin_r1])
    bm.faces.new([chin_l1, chin_l2, mouth_corner_l, mouth_l_low])
    bm.faces.new([chin_r1, mouth_r_low, mouth_corner_r, chin_r2])

    # 2F. NOSE & PHILTRUM (Smooth anime slope, 1.8 cm projection, soft nostrils)
    philtrum_c = bm.verts.new((0.0, 5.4, 116.5))
    philtrum_l = bm.verts.new((-0.8, 5.2, 116.3))
    philtrum_r = bm.verts.new((0.8, 5.2, 116.3))
    
    nose_tip = bm.verts.new((0.0, 6.2, 119.8))
    nose_under = bm.verts.new((0.0, 5.7, 118.2))
    nostril_l = bm.verts.new((-0.7, 5.5, 118.6))
    nostril_r = bm.verts.new((0.7, 5.5, 118.6))
    nose_bridge_mid = bm.verts.new((0.0, 5.8, 122.0))
    nose_root = bm.verts.new((0.0, 5.1, 125.0))
    
    bm.faces.new([mouth_c_up, mouth_l_up, philtrum_l, philtrum_c])
    bm.faces.new([mouth_c_up, philtrum_c, philtrum_r, mouth_r_up])
    bm.faces.new([philtrum_c, philtrum_l, nostril_l, nose_under])
    bm.faces.new([philtrum_c, nose_under, nostril_r, philtrum_r])
    bm.faces.new([nose_under, nostril_l, nose_tip])
    bm.faces.new([nose_under, nose_tip, nostril_r])
    bm.faces.new([nose_tip, nostril_l, nose_bridge_mid])
    bm.faces.new([nose_tip, nose_bridge_mid, nostril_r])

    # 2G. JUVENILE CHEEKS & MALAR FAT PADS (Anime S-Curve)
    cheek_mid_l = bm.verts.new((-3.2, 5.4, 117.8))
    cheek_mid_r = bm.verts.new((3.2, 5.4, 117.8))
    cheek_malar_l = bm.verts.new((-4.8, 4.8, 120.5))
    cheek_malar_r = bm.verts.new((4.8, 4.8, 120.5))
    cheek_outer_l = bm.verts.new((-6.4, 3.2, 119.5))
    cheek_outer_r = bm.verts.new((6.4, 3.2, 119.5))
    
    bm.faces.new([chin_l2, jaw_l1, cheek_outer_l, cheek_mid_l])
    bm.faces.new([chin_r2, cheek_mid_r, cheek_outer_r, jaw_r1])
    bm.faces.new([chin_l2, cheek_mid_l, philtrum_l, mouth_corner_l])
    bm.faces.new([chin_r2, mouth_corner_r, philtrum_r, cheek_mid_r])
    bm.faces.new([philtrum_l, nostril_l, cheek_malar_l, cheek_mid_l])
    bm.faces.new([philtrum_r, cheek_mid_r, cheek_malar_r, nostril_r])
    bm.faces.new([cheek_mid_l, cheek_outer_l, cheek_malar_l])
    bm.faces.new([cheek_mid_r, cheek_malar_r, cheek_outer_r])
    bm.faces.new([jaw_l1, jaw_angle_l, cheek_outer_l])
    bm.faces.new([jaw_r1, cheek_outer_r, jaw_angle_r])

    # 2H. CONTINUOUS ORBITAL QUAD RINGS (ALMOND EYES)
    eye_inner_l = bm.verts.new((-1.2, 5.1, 124.0))
    eye_low1_l = bm.verts.new((-2.1, 5.2, 122.8))
    eye_low2_l = bm.verts.new((-3.3, 5.1, 122.8))
    eye_outer_l = bm.verts.new((-4.8, 4.6, 124.0))
    eye_up2_l = bm.verts.new((-3.5, 5.1, 125.6))
    eye_up1_l = bm.verts.new((-2.0, 5.2, 125.5))
    
    eye_inner_r = bm.verts.new((1.2, 5.1, 124.0))
    eye_low1_r = bm.verts.new((2.1, 5.2, 122.8))
    eye_low2_r = bm.verts.new((3.3, 5.1, 122.8))
    eye_outer_r = bm.verts.new((4.8, 4.6, 124.0))
    eye_up2_r = bm.verts.new((3.5, 5.1, 125.6))
    eye_up1_r = bm.verts.new((2.0, 5.2, 125.5))
    
    eye_ball_l = bm.verts.new((-3.1, 4.4, 124.0))
    eye_ball_r = bm.verts.new((3.1, 4.4, 124.0))
    
    bm.faces.new([eye_inner_l, eye_low1_l, eye_low2_l, eye_ball_l])
    bm.faces.new([eye_low2_l, eye_outer_l, eye_up2_l, eye_ball_l])
    bm.faces.new([eye_up2_l, eye_up1_l, eye_inner_l, eye_ball_l])
    
    bm.faces.new([eye_inner_r, eye_ball_r, eye_low2_r, eye_low1_r])
    bm.faces.new([eye_low2_r, eye_ball_r, eye_up2_r, eye_outer_r])
    bm.faces.new([eye_up2_r, eye_ball_r, eye_inner_r, eye_up1_r])

    bm.faces.new([nostril_l, nose_bridge_mid, eye_inner_l, cheek_malar_l])
    bm.faces.new([nostril_r, cheek_malar_r, eye_inner_r, nose_bridge_mid])
    bm.faces.new([nose_bridge_mid, nose_root, eye_inner_l])
    bm.faces.new([nose_bridge_mid, eye_inner_r, nose_root])
    
    bm.faces.new([cheek_malar_l, eye_inner_l, eye_low1_l, eye_low2_l])
    bm.faces.new([cheek_malar_r, eye_low2_r, eye_low1_r, eye_inner_r])
    bm.faces.new([cheek_malar_l, eye_low2_l, eye_outer_l, cheek_outer_l])
    bm.faces.new([cheek_malar_r, cheek_outer_r, eye_outer_r, eye_low2_r])

    # 2I. BROW RIDGE, FOREHEAD & TEMPLE
    glabella = bm.verts.new((0.0, 5.2, 127.5))
    brow_in_l = bm.verts.new((-1.6, 5.4, 127.6))
    brow_in_r = bm.verts.new((1.6, 5.4, 127.6))
    brow_mid_l = bm.verts.new((-3.4, 5.3, 127.8))
    brow_mid_r = bm.verts.new((3.4, 5.3, 127.8))
    brow_out_l = bm.verts.new((-5.2, 4.8, 127.0))
    brow_out_r = bm.verts.new((5.2, 4.8, 127.0))
    temple_l = bm.verts.new((-6.8, 3.6, 127.0))
    temple_r = bm.verts.new((6.8, 3.6, 127.0))
    
    forehead_c = bm.verts.new((0.0, 5.2, 131.0))
    forehead_l1 = bm.verts.new((-2.4, 5.2, 131.0))
    forehead_r1 = bm.verts.new((2.4, 5.2, 131.0))
    forehead_l2 = bm.verts.new((-5.0, 4.6, 131.0))
    forehead_r2 = bm.verts.new((5.0, 4.6, 131.0))
    forehead_temple_l = bm.verts.new((-7.0, 3.2, 131.0))
    forehead_temple_r = bm.verts.new((7.0, 3.2, 131.0))

    bm.faces.new([nose_root, glabella, brow_in_l, eye_inner_l])
    bm.faces.new([nose_root, eye_inner_r, brow_in_r, glabella])
    bm.faces.new([eye_inner_l, brow_in_l, brow_mid_l, eye_up1_l])
    bm.faces.new([eye_inner_r, eye_up1_r, brow_mid_r, brow_in_r])
    bm.faces.new([eye_up1_l, brow_mid_l, brow_out_l, eye_up2_l])
    bm.faces.new([eye_up1_r, eye_up2_r, brow_out_r, brow_mid_r])
    bm.faces.new([eye_up2_l, brow_out_l, temple_l, eye_outer_l])
    bm.faces.new([eye_up2_r, eye_outer_r, temple_r, brow_out_r])
    bm.faces.new([eye_outer_l, temple_l, cheek_outer_l])
    bm.faces.new([eye_outer_r, cheek_outer_r, temple_r])

    bm.faces.new([glabella, forehead_c, forehead_l1, brow_in_l])
    bm.faces.new([glabella, brow_in_r, forehead_r1, forehead_c])
    bm.faces.new([brow_in_l, forehead_l1, forehead_l2, brow_mid_l])
    bm.faces.new([brow_in_r, brow_mid_r, forehead_r2, forehead_r1])
    bm.faces.new([brow_mid_l, forehead_l2, forehead_temple_l, brow_out_l])
    bm.faces.new([brow_mid_r, brow_out_r, forehead_temple_r, forehead_r2])
    bm.faces.new([brow_out_l, forehead_temple_l, temple_l])
    bm.faces.new([brow_out_r, temple_r, forehead_temple_r])

    # 2J. CRANIAL DOME VERTEX & OCCIPUT (Anatomical skull top at Z = 138.8 cm)
    cranium_top = bm.verts.new((0.0, 0.5, 138.8))
    
    cran_ant = bm.verts.new((0.0, 4.4, 136.5))
    cran_ant_l = bm.verts.new((-3.5, 4.2, 136.5))
    cran_ant_r = bm.verts.new((3.5, 4.2, 136.5))
    cran_lat_l = bm.verts.new((-6.8, 1.0, 136.0))
    cran_lat_r = bm.verts.new((6.8, 1.0, 136.0))
    cran_post_l = bm.verts.new((-4.5, -4.5, 135.5))
    cran_post_r = bm.verts.new((4.5, -4.5, 135.5))
    cran_post = bm.verts.new((0.0, -6.2, 135.5))
    
    bm.faces.new([forehead_c, cran_ant, cran_ant_l, forehead_l1])
    bm.faces.new([forehead_c, forehead_r1, cran_ant_r, cran_ant])
    bm.faces.new([forehead_l1, cran_ant_l, cran_lat_l, forehead_l2])
    bm.faces.new([forehead_r1, forehead_r2, cran_lat_r, cran_ant_r])
    bm.faces.new([forehead_l2, cran_lat_l, forehead_temple_l])
    bm.faces.new([forehead_r2, forehead_temple_r, cran_lat_r])

    bm.faces.new([cranium_top, cran_ant, cran_ant_l])
    bm.faces.new([cranium_top, cran_ant_r, cran_ant])
    bm.faces.new([cranium_top, cran_ant_l, cran_lat_l])
    bm.faces.new([cranium_top, cran_lat_r, cran_ant_r])
    bm.faces.new([cranium_top, cran_lat_l, cran_post_l])
    bm.faces.new([cranium_top, cran_post_r, cran_lat_r])
    bm.faces.new([cranium_top, cran_post_l, cran_post])
    bm.faces.new([cranium_top, cran_post, cran_post_r])

    # 2K. POSTERIOR OCCIPUT & NUCHAL LINE TO NECK
    nuchal_c = bm.verts.new((0.0, -6.6, 126.0))
    nuchal_l = bm.verts.new((-4.8, -5.2, 126.0))
    nuchal_r = bm.verts.new((4.8, -5.2, 126.0))
    mastoid_l = bm.verts.new((-6.8, -1.5, 124.0))
    mastoid_r = bm.verts.new((6.8, -1.5, 124.0))
    
    bm.faces.new([cran_post, cran_post_l, nuchal_l, nuchal_c])
    bm.faces.new([cran_post, nuchal_c, nuchal_r, cran_post_r])
    bm.faces.new([cran_post_l, cran_lat_l, mastoid_l, nuchal_l])
    bm.faces.new([cran_post_r, nuchal_r, mastoid_r, cran_lat_r])
    bm.faces.new([cran_lat_l, forehead_temple_l, temple_l, mastoid_l])
    bm.faces.new([cran_lat_r, mastoid_r, temple_r, forehead_temple_r])
    bm.faces.new([temple_l, cheek_outer_l, jaw_angle_l, mastoid_l])
    bm.faces.new([temple_r, mastoid_r, jaw_angle_r, cheek_outer_r])
    
    # Connect nuchal and mastoids to upper neck posterior rim
    bm.faces.new([nuchal_c, nuchal_l, neck_upper_verts[15], neck_upper_verts[0]])
    bm.faces.new([nuchal_c, neck_upper_verts[0], neck_upper_verts[1], nuchal_r])
    bm.faces.new([nuchal_l, mastoid_l, neck_upper_verts[14], neck_upper_verts[15]])
    bm.faces.new([nuchal_r, neck_upper_verts[1], neck_upper_verts[2], mastoid_r])
    bm.faces.new([mastoid_l, jaw_angle_l, neck_upper_verts[4], neck_upper_verts[14]])
    bm.faces.new([mastoid_r, neck_upper_verts[2], neck_upper_verts[12], jaw_angle_r])

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh_head)
    bm.free()
    
    obj_head.data.materials.append(mat_skin)
    
    # -------------------------------------------------------------
    # 3. FACIAL MORPH TARGETS (COORDINATE-BASED SHAPE KEYS)
    # -------------------------------------------------------------
    sk_basis = obj_head.shape_key_add(name="Basis", from_mix=False)
    
    # EyeBlink_L
    sk_blink_l = obj_head.shape_key_add(name="EyeBlink_L", from_mix=False)
    for v in sk_blink_l.data:
        if v.co.x < -1.5 and v.co.x > -4.5 and 124.5 < v.co.z < 126.5 and v.co.y > 4.5:
            v.co.z -= 1.8
            v.co.y += 0.2
            
    # EyeBlink_R
    sk_blink_r = obj_head.shape_key_add(name="EyeBlink_R", from_mix=False)
    for v in sk_blink_r.data:
        if v.co.x > 1.5 and v.co.x < 4.5 and 124.5 < v.co.z < 126.5 and v.co.y > 4.5:
            v.co.z -= 1.8
            v.co.y += 0.2
            
    # Mouth_Smile_Grin
    sk_smile = obj_head.shape_key_add(name="Mouth_Smile_Grin", from_mix=False)
    for v in sk_smile.data:
        if 114.0 < v.co.z < 116.0 and abs(v.co.x) > 1.2 and v.co.y > 3.5:
            v.co.x *= 1.15
            v.co.z += 0.6
            v.co.y -= 0.3
            
    # Mouth_Shout_Exertion
    sk_shout = obj_head.shape_key_add(name="Mouth_Shout_Exertion", from_mix=False)
    for v in sk_shout.data:
        if v.co.z < 115.0 and v.co.y > 3.0:
            v.co.z -= 2.2
            v.co.y += 0.4
            
    # Mouth_Pain_Clench
    sk_pain = obj_head.shape_key_add(name="Mouth_Pain_Clench", from_mix=False)
    for v in sk_pain.data:
        if 113.5 < v.co.z < 116.5 and v.co.y > 3.5:
            v.co.x *= 1.2
            v.co.z += 0.2
            
    # Eye_Squint_Determined
    sk_squint = obj_head.shape_key_add(name="Eye_Squint_Determined", from_mix=False)
    for v in sk_squint.data:
        if 123.0 < v.co.z < 128.0 and abs(v.co.x) > 1.0 and v.co.y > 4.5:
            v.co.z -= 0.6
            
    # Brow_Down_Angry
    sk_brow = obj_head.shape_key_add(name="Brow_Down_Angry", from_mix=False)
    for v in sk_brow.data:
        if 126.0 < v.co.z < 129.0 and abs(v.co.x) < 4.0 and v.co.y > 4.8:
            v.co.z -= 0.9
            v.co.y += 0.3

    # -------------------------------------------------------------
    # 4. HITAI-ATE (FOREHEAD PROTECTOR) ASSEMBLY
    # -------------------------------------------------------------
    # 4A. Navy Cloth Wrap (Continuous cylinder at Z = 130.0 to 134.5 cm)
    mesh_cloth = bpy.data.meshes.new("SK_HitaiAte_Cloth_Mesh")
    obj_cloth = bpy.data.objects.new("SK_HitaiAte_Cloth", mesh_cloth)
    bpy.context.scene.collection.objects.link(obj_cloth)
    
    bm_cloth = bmesh.new()
    r_cloth = 8.1
    c_cloth = Vector((0.0, -0.2, 132.0))
    cloth_low = []
    cloth_high = []
    for i in range(24):
        ang = 2.0 * math.pi * i / 24.0
        z_dip = -1.8 * max(0.0, -math.cos(ang))
        vx = c_cloth.x + r_cloth * math.sin(ang)
        vy = c_cloth.y - r_cloth * math.cos(ang)
        v_low = bm_cloth.verts.new((vx, vy, 130.0 + z_dip))
        v_high = bm_cloth.verts.new((vx, vy, 134.5 + z_dip))
        cloth_low.append(v_low)
        cloth_high.append(v_high)
        
    for i in range(24):
        i_next = (i + 1) % 24
        bm_cloth.faces.new([cloth_low[i], cloth_low[i_next], cloth_high[i_next], cloth_high[i]])
        
    bmesh.ops.recalc_face_normals(bm_cloth, faces=bm_cloth.faces)
    bm_cloth.to_mesh(mesh_cloth)
    bm_cloth.free()
    obj_cloth.data.materials.append(mat_cloth)
    
    # 4B. Curved Metal Plate (12.0 cm wide x 4.2 cm high, 0.35 cm thickness, R = 8.2 cm)
    mesh_plate = bpy.data.meshes.new("SK_HitaiAte_Plate_Mesh")
    obj_plate = bpy.data.objects.new("SK_HitaiAte_Plate", mesh_plate)
    bpy.context.scene.collection.objects.link(obj_plate)
    
    bm_plate = bmesh.new()
    w_plate = 12.0
    h_plate = 4.2
    t_plate = 0.35
    r_plate = 8.25
    z_plate_c = 132.25
    
    plate_verts_front = []
    plate_verts_back = []
    for r in range(4):
        row_z = z_plate_c - (h_plate / 2.0) + (h_plate * r / 3.0)
        row_f = []
        row_b = []
        for c in range(9):
            u = -0.5 + (c / 8.0)
            x = u * w_plate
            theta = math.asin(min(0.9, max(-0.9, x / r_plate)))
            y_base = -0.2 + r_plate * math.cos(theta)
            
            vf = bm_plate.verts.new((x, y_base + t_plate, row_z))
            vb = bm_plate.verts.new((x, y_base, row_z))
            row_f.append(vf)
            row_b.append(vb)
        plate_verts_front.append(row_f)
        plate_verts_back.append(row_b)
        
    for r in range(3):
        for c in range(8):
            bm_plate.faces.new([plate_verts_front[r][c], plate_verts_front[r][c+1], plate_verts_front[r+1][c+1], plate_verts_front[r+1][c]])
            bm_plate.faces.new([plate_verts_back[r][c+1], plate_verts_back[r][c], plate_verts_back[r+1][c], plate_verts_back[r+1][c+1]])
            
    for c in range(8):
        bm_plate.faces.new([plate_verts_back[0][c], plate_verts_back[0][c+1], plate_verts_front[0][c+1], plate_verts_front[0][c]])
        bm_plate.faces.new([plate_verts_front[3][c], plate_verts_front[3][c+1], plate_verts_back[3][c+1], plate_verts_back[3][c]])
    for r in range(3):
        bm_plate.faces.new([plate_verts_back[r][0], plate_verts_front[r][0], plate_verts_front[r+1][0], plate_verts_back[r+1][0]])
        bm_plate.faces.new([plate_verts_front[r][8], plate_verts_back[r][8], plate_verts_back[r+1][8], plate_verts_front[r+1][8]])
        
    bmesh.ops.recalc_face_normals(bm_plate, faces=bm_plate.faces)
    bm_plate.to_mesh(mesh_plate)
    bm_plate.free()
    obj_plate.data.materials.append(mat_metal)
    
    # 4C. 6 DOME RIVETS (3 per side, diameter 0.6 cm, dome height 0.15 cm)
    mesh_rivets = bpy.data.meshes.new("SK_HitaiAte_Rivets_Mesh")
    obj_rivets = bpy.data.objects.new("SK_HitaiAte_Rivets", mesh_rivets)
    bpy.context.scene.collection.objects.link(obj_rivets)
    
    bm_rivets = bmesh.new()
    rivet_locs = [
        (-4.8, 131.0), (-4.8, 132.25), (-4.8, 133.5),
        (4.8, 131.0),  (4.8, 132.25),  (4.8, 133.5)
    ]
    for rx, rz in rivet_locs:
        theta = math.asin(rx / r_plate)
        ry = -0.2 + r_plate * math.cos(theta) + t_plate
        r_apex = bm_rivets.verts.new((rx, ry + 0.15, rz))
        r_base = []
        for i in range(6):
            ang = 2.0 * math.pi * i / 6.0
            bx = rx + 0.3 * math.cos(ang)
            bz = rz + 0.3 * math.sin(ang)
            v = bm_rivets.verts.new((bx, ry, bz))
            r_base.append(v)
        for i in range(6):
            i_next = (i + 1) % 6
            bm_rivets.faces.new([r_base[i], r_base[i_next], r_apex])
            
    bmesh.ops.recalc_face_normals(bm_rivets, faces=bm_rivets.faces)
    bm_rivets.to_mesh(mesh_rivets)
    bm_rivets.free()
    obj_rivets.data.materials.append(mat_metal)
    
    # 4D. REAR KNOT & TWIN RIBBON TAILS
    mesh_ribbons = bpy.data.meshes.new("SK_HitaiAte_Ribbons_Mesh")
    obj_ribbons = bpy.data.objects.new("SK_HitaiAte_Ribbons", mesh_ribbons)
    bpy.context.scene.collection.objects.link(obj_ribbons)
    
    bm_ribbons = bmesh.new()
    # Built-in knot volume
    knot_c = Vector((0.0, -8.3, 126.5))
    dx, dy, dz = 1.0, 0.6, 0.8
    k_verts = [
        bm_ribbons.verts.new((knot_c.x - dx, knot_c.y - dy, knot_c.z - dz)),
        bm_ribbons.verts.new((knot_c.x + dx, knot_c.y - dy, knot_c.z - dz)),
        bm_ribbons.verts.new((knot_c.x + dx, knot_c.y + dy, knot_c.z - dz)),
        bm_ribbons.verts.new((knot_c.x - dx, knot_c.y + dy, knot_c.z - dz)),
        bm_ribbons.verts.new((knot_c.x - dx, knot_c.y - dy, knot_c.z + dz)),
        bm_ribbons.verts.new((knot_c.x + dx, knot_c.y - dy, knot_c.z + dz)),
        bm_ribbons.verts.new((knot_c.x + dx, knot_c.y + dy, knot_c.z + dz)),
        bm_ribbons.verts.new((knot_c.x - dx, knot_c.y + dy, knot_c.z + dz)),
    ]
    bm_ribbons.faces.new([k_verts[0], k_verts[1], k_verts[2], k_verts[3]])
    bm_ribbons.faces.new([k_verts[4], k_verts[7], k_verts[6], k_verts[5]])
    bm_ribbons.faces.new([k_verts[0], k_verts[4], k_verts[5], k_verts[1]])
    bm_ribbons.faces.new([k_verts[1], k_verts[5], k_verts[6], k_verts[2]])
    bm_ribbons.faces.new([k_verts[2], k_verts[6], k_verts[7], k_verts[3]])
    bm_ribbons.faces.new([k_verts[3], k_verts[7], k_verts[4], k_verts[0]])
    
    # Twin ribbon strips (length 14.0 cm)
    w_rib = 2.2
    for side in [-1, 1]:
        tail_verts = []
        for seg in range(6):
            u = seg / 5.0
            rz = 126.0 - (14.0 * u)
            rx = side * (0.8 + 1.2 * u)
            ry = -8.5 - 0.4 * math.sin(u * math.pi) + (0.8 * u)
            v1 = bm_ribbons.verts.new((rx - (w_rib / 2.0), ry, rz))
            v2 = bm_ribbons.verts.new((rx + (w_rib / 2.0), ry, rz))
            tail_verts.append((v1, v2))
        for seg in range(5):
            bm_ribbons.faces.new([tail_verts[seg][0], tail_verts[seg][1], tail_verts[seg+1][1], tail_verts[seg+1][0]])
            
    bmesh.ops.recalc_face_normals(bm_ribbons, faces=bm_ribbons.faces)
    bm_ribbons.to_mesh(mesh_ribbons)
    bm_ribbons.free()
    obj_ribbons.data.materials.append(mat_cloth)
    
    # -------------------------------------------------------------
    # 5. 3-TIER HIERARCHICAL HAIR ARCHITECTURE
    # -------------------------------------------------------------
    mesh_hair = bpy.data.meshes.new("SK_Naruto_Hair_Mesh")
    obj_hair = bpy.data.objects.new("SK_Naruto_Hair_Production", mesh_hair)
    bpy.context.scene.collection.objects.link(obj_hair)
    
    bm_hair = bmesh.new()
    
    # Tier 1: Continuous Cranial Scalp Shell (Caps skull above Z = 133 cm)
    scalp_verts = []
    r_scalp = 8.3
    c_scalp = Vector((0.0, -0.2, 134.0))
    for r in range(4):
        u = r / 3.0
        phi = (math.pi / 2.0) * (1.0 - u)
        ring_z = 134.0 + 5.2 * math.sin(phi)
        ring_r = r_scalp * math.cos(phi)
        row = []
        for c in range(16):
            theta = 2.0 * math.pi * c / 16.0
            vx = c_scalp.x + ring_r * math.sin(theta)
            vy = c_scalp.y - ring_r * math.cos(theta)
            v = bm_hair.verts.new((vx, vy, ring_z))
            row.append(v)
        scalp_verts.append(row)
        
    for r in range(3):
        for c in range(16):
            c_next = (c + 1) % 16
            bm_hair.faces.new([scalp_verts[r][c], scalp_verts[r][c_next], scalp_verts[r+1][c_next], scalp_verts[r+1][c]])
            
    scalp_apex = bm_hair.verts.new((c_scalp.x, c_scalp.y, 139.5))
    for c in range(16):
        c_next = (c + 1) % 16
        bm_hair.faces.new([scalp_verts[3][c], scalp_verts[3][c_next], scalp_apex])

    # Tier 2: 7 Major Clump Clusters (Planar beveled facets)
    # Crown apex reaches Z = 145.2 cm (+6.4 cm apex offset above 138.8 cm cranium)
    clusters = [
        ("Crown_Apex", Vector((0.0, -0.8, 145.2)), Vector((0.0, -0.5, 137.0)), 4.8),
        ("Crown_Wing_R", Vector((4.8, -0.5, 143.5)), Vector((3.2, -0.2, 136.5)), 4.2),
        ("Crown_Wing_L", Vector((-4.8, -0.5, 143.5)), Vector((-3.2, -0.2, 136.5)), 4.2),
        ("Temple_Sideburn_R", Vector((6.8, 1.8, 122.5)), Vector((5.8, 1.2, 132.0)), 3.2),
        ("Temple_Sideburn_L", Vector((-6.8, 1.8, 122.5)), Vector((-5.8, 1.2, 132.0)), 3.2),
        ("Nape_Lock_R", Vector((3.8, -6.5, 131.5)), Vector((2.8, -5.2, 134.5)), 3.6),
        ("Nape_Lock_L", Vector((-3.8, -6.5, 131.5)), Vector((-2.8, -5.2, 134.5)), 3.6),
    ]
    
    crease_layer = bm_hair.edges.layers.float.get("crease_edge") or bm_hair.edges.layers.float.new("crease_edge")
    
    for name, apex, base, w in clusters:
        v_apex = bm_hair.verts.new(apex)
        b_verts = []
        for i in range(5):
            ang = 2.0 * math.pi * i / 5.0
            bx = base.x + (w / 2.0) * math.cos(ang)
            by = base.y + (w / 2.0) * math.sin(ang)
            bz = base.z
            v = bm_hair.verts.new((bx, by, bz))
            b_verts.append(v)
        for i in range(5):
            i_next = (i + 1) % 5
            f = bm_hair.faces.new([b_verts[i], b_verts[i_next], v_apex])
            for e in f.edges:
                if v_apex in e.verts:
                    e[crease_layer] = 0.80

    # Tier 3: 5 Front Bang Locks (Overlapping hitai-ate top)
    bangs = [
        ("Bang_Center", Vector((0.0, 8.4, 128.5)), Vector((0.0, 7.2, 134.5)), 2.8),
        ("Bang_Mid_R", Vector((1.8, 8.1, 129.5)), Vector((1.5, 6.8, 134.5)), 2.4),
        ("Bang_Mid_L", Vector((-1.8, 8.1, 129.5)), Vector((-1.5, 6.8, 134.5)), 2.4),
        ("Bang_Outer_R", Vector((4.2, 6.8, 126.5)), Vector((3.8, 5.5, 133.5)), 2.6),
        ("Bang_Outer_L", Vector((-4.2, 6.8, 126.5)), Vector((-3.8, 5.5, 133.5)), 2.6),
    ]
    
    for name, apex, base, w in bangs:
        v_apex = bm_hair.verts.new(apex)
        b_verts = []
        for i in range(4):
            ang = 2.0 * math.pi * i / 4.0
            bx = base.x + (w / 2.0) * math.cos(ang)
            by = base.y + (w / 2.0) * math.sin(ang)
            bz = base.z
            v = bm_hair.verts.new((bx, by, bz))
            b_verts.append(v)
        for i in range(4):
            i_next = (i + 1) % 4
            f = bm_hair.faces.new([b_verts[i], b_verts[i_next], v_apex])
            for e in f.edges:
                if v_apex in e.verts:
                    e[crease_layer] = 0.80
                    
    bmesh.ops.recalc_face_normals(bm_hair, faces=bm_hair.faces)
    bm_hair.to_mesh(mesh_hair)
    bm_hair.free()
    obj_hair.data.materials.append(mat_hair)

    # -------------------------------------------------------------
    # 6. PLUSH DOUBLE-WALLED FLEECE COLLAR (Rolled lip, snug fit)
    # -------------------------------------------------------------
    mesh_collar = bpy.data.meshes.new("SK_Naruto_Collar_Mesh")
    obj_collar = bpy.data.objects.new("SK_Naruto_Collar_Production", mesh_collar)
    bpy.context.scene.collection.objects.link(obj_collar)
    
    bm_collar = bmesh.new()
    r_in = 5.8
    r_out = 7.2
    c_col = Vector((0.0, -0.5, 104.0))
    
    col_rings = []
    num_steps = 18
    for step in range(num_steps):
        t = step / (num_steps - 1)
        ang = 0.25 + (2.0 * math.pi - 0.50) * t
        
        profile_pts = [
            (r_in, 104.0),
            (r_in, 109.5),
            ((r_in + r_out) / 2.0, 112.0),
            (r_out, 109.5),
            (r_out, 104.0)
        ]
        
        row = []
        for r_cur, z_cur in profile_pts:
            vx = c_col.x + r_cur * math.sin(ang)
            vy = c_col.y - r_cur * math.cos(ang)
            v = bm_collar.verts.new((vx, vy, z_cur))
            row.append(v)
        col_rings.append(row)
        
    for step in range(num_steps - 1):
        for p in range(4):
            bm_collar.faces.new([
                col_rings[step][p],
                col_rings[step+1][p],
                col_rings[step+1][p+1],
                col_rings[step][p+1]
            ])
            
    # Front opening side caps (clean quads)
    bm_collar.faces.new([col_rings[0][0], col_rings[0][1], col_rings[0][3], col_rings[0][4]])
    bm_collar.faces.new([col_rings[0][1], col_rings[0][2], col_rings[0][3]])
    bm_collar.faces.new([col_rings[-1][4], col_rings[-1][3], col_rings[-1][1], col_rings[-1][0]])
    bm_collar.faces.new([col_rings[-1][3], col_rings[-1][2], col_rings[-1][1]])
        
    # Zipper pull slider mesh
    z_pull = bm_collar.verts.new((0.0, 4.8, 107.5))
    z_tab1 = bm_collar.verts.new((-0.3, 5.0, 106.0))
    z_tab2 = bm_collar.verts.new((0.3, 5.0, 106.0))
    bm_collar.faces.new([z_pull, z_tab1, z_tab2])
    
    bmesh.ops.recalc_face_normals(bm_collar, faces=bm_collar.faces)
    bm_collar.to_mesh(mesh_collar)
    bm_collar.free()
    obj_collar.data.materials.append(mat_collar)
    
    # -------------------------------------------------------------
    # 7. METRIC & PROPORTION VALIDATION
    # -------------------------------------------------------------
    metrics = {}
    
    neck_verts_eval = [v for v in obj_head.data.vertices if abs(v.co.z - 104.0) < 0.001]
    metrics['neck_interface_verts'] = len(neck_verts_eval)
    metrics['neck_interface_z'] = 104.0
    metrics['neck_interface_planarity_dev'] = max([abs(v.co.z - 104.0) for v in neck_verts_eval])
    metrics['neck_interface_radius'] = math.sqrt((neck_verts_eval[0].co.x - c_neck.x)**2 + (neck_verts_eval[0].co.y - c_neck.y)**2)
    
    # Anatomical height (chin gnathion to cranium vertex)
    gnathion_candidates = [v for v in obj_head.data.vertices if abs(v.co.x) < 0.01 and v.co.y > 5.0 and v.co.z > 111.0]
    chin_z = gnathion_candidates[0].co.z if gnathion_candidates else 111.9
    cranium_z = max([v.co.z for v in obj_head.data.vertices])
    metrics['chin_gnathion_z'] = round(chin_z, 2)
    metrics['cranium_vertex_z'] = round(cranium_z, 2)
    metrics['anatomical_skull_height'] = round(cranium_z - chin_z, 2)
    metrics['anatomical_ratio'] = round(145.3 / (cranium_z - chin_z), 3)
    
    hair_apex_z = max([v.co.z for v in obj_hair.data.vertices])
    metrics['hair_apex_z'] = round(hair_apex_z, 2)
    metrics['hair_apex_offset'] = round(hair_apex_z - cranium_z, 2)
    metrics['total_silhouette_height'] = round(hair_apex_z - chin_z, 2)
    
    # Base polygon stats
    metrics['objects_count'] = len(bpy.context.scene.objects)
    metrics['total_base_verts'] = sum([len(o.data.vertices) for o in bpy.context.scene.objects if o.type == 'MESH'])
    metrics['total_base_polys'] = sum([len(o.data.polygons) for o in bpy.context.scene.objects if o.type == 'MESH'])
    
    # Subdivision check (L0, L1, L2 on head)
    sub_mod = obj_head.modifiers.new("Subsurf", 'SUBSURF')
    sub_mod.levels = 1
    dg = bpy.context.evaluated_depsgraph_get()
    obj_eval_l1 = obj_head.evaluated_get(dg)
    metrics['head_l1_verts'] = len(obj_eval_l1.data.vertices)
    metrics['head_l1_polys'] = len(obj_eval_l1.data.polygons)
    
    sub_mod.levels = 2
    dg.update()
    obj_eval_l2 = obj_head.evaluated_get(dg)
    metrics['head_l2_verts'] = len(obj_eval_l2.data.vertices)
    metrics['head_l2_polys'] = len(obj_eval_l2.data.polygons)
    obj_head.modifiers.remove(sub_mod)
    
    # Save .blend
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_OUT)
    print(f"Saved: {BLEND_OUT}")
    
    # Export .glb
    bpy.ops.export_scene.gltf(
        filepath=GLB_OUT,
        export_format='GLB',
        use_selection=False,
        export_apply=False
    )
    print(f"Exported: {GLB_OUT}")
    
    # GLB round-trip verification
    reset_scene()
    bpy.ops.import_scene.gltf(filepath=GLB_OUT)
    glb_objs = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    metrics['glb_mesh_count'] = len(glb_objs)
    metrics['glb_total_verts'] = sum([len(o.data.vertices) for o in glb_objs])
    metrics['glb_total_tris'] = sum([len(o.data.polygons) for o in glb_objs])
    
    # Re-open working file for rendering captures
    bpy.ops.wm.open_mainfile(filepath=BLEND_OUT)
    
    return metrics

def render_diagnostic_views():
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.color_type = 'MATERIAL'
    scene.display.shading.light = 'STUDIO'
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    
    cam_data = bpy.data.cameras.new('DiagnosticCam')
    cam_obj = bpy.data.objects.new('DiagnosticCam', cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj
    
    views = [
        ("DCC02D_Head_Front.png", Vector((0.0, 65.0, 126.0)), Euler((math.radians(90), 0, math.radians(180))), 45.0),
        ("DCC02D_Head_ThreeQuarter.png", Vector((-48.0, 48.0, 130.0)), Euler((math.radians(85), 0, math.radians(225))), 45.0),
        ("DCC02D_Head_Profile.png", Vector((-65.0, 0.0, 126.0)), Euler((math.radians(90), 0, math.radians(270))), 45.0),
        ("DCC02D_Head_Rear.png", Vector((0.0, -65.0, 126.0)), Euler((math.radians(90), 0, 0)), 45.0),
        ("DCC02D_Head_Closeup.png", Vector((0.0, 36.0, 123.5)), Euler((math.radians(90), 0, math.radians(180))), 55.0),
        ("DCC02D_Head_Gameplay_Distance.png", Vector((0.0, 200.0, 126.0)), Euler((math.radians(90), 0, math.radians(180))), 30.0),
    ]
    
    for filename, loc, rot, fov in views:
        cam_obj.location = loc
        cam_obj.rotation_euler = rot
        cam_data.angle = math.radians(fov)
        out_path = os.path.join(CAPTURES_DIR, filename)
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        print(f"Rendered: {out_path}")
        
    # Wireframe View
    scene.display.shading.color_type = 'SINGLE'
    scene.display.shading.show_xray_wireframe = True
    scene.display.shading.wireframe_color_type = 'OBJECT'
    cam_obj.location = Vector((-48.0, 48.0, 130.0))
    cam_obj.rotation_euler = Euler((math.radians(85), 0, math.radians(225)))
    cam_data.angle = math.radians(45.0)
    out_wire = os.path.join(CAPTURES_DIR, "DCC02D_Head_Wireframe.png")
    scene.render.filepath = out_wire
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {out_wire}")
    scene.display.shading.show_xray_wireframe = False
    scene.display.shading.color_type = 'MATERIAL'
    
    # Subdivision Diagnostic Render (Subsurf Level 2)
    obj_head = bpy.data.objects.get("SK_Naruto_Genin_Head_Production")
    if obj_head:
        sub_mod = obj_head.modifiers.new("Subsurf", 'SUBSURF')
        sub_mod.levels = 2
        cam_obj.location = Vector((-48.0, 48.0, 130.0))
        cam_obj.rotation_euler = Euler((math.radians(85), 0, math.radians(225)))
        cam_data.angle = math.radians(45.0)
        out_sub = os.path.join(CAPTURES_DIR, "DCC02D_Subdivision_L2.png")
        scene.render.filepath = out_sub
        bpy.ops.render.render(write_still=True)
        print(f"Rendered: {out_sub}")
        obj_head.modifiers.remove(sub_mod)
        
    # Facial Deformation Renders
    if obj_head and obj_head.data.shape_keys:
        cam_obj.location = Vector((0.0, 36.0, 122.0))
        cam_obj.rotation_euler = Euler((math.radians(90), 0, math.radians(180)))
        cam_data.angle = math.radians(55.0)
        
        # Test 1: Blink
        obj_head.data.shape_keys.key_blocks["EyeBlink_L"].value = 1.0
        obj_head.data.shape_keys.key_blocks["EyeBlink_R"].value = 1.0
        out_blink = os.path.join(CAPTURES_DIR, "DCC02D_Deform_Blink.png")
        scene.render.filepath = out_blink
        bpy.ops.render.render(write_still=True)
        print(f"Rendered: {out_blink}")
        obj_head.data.shape_keys.key_blocks["EyeBlink_L"].value = 0.0
        obj_head.data.shape_keys.key_blocks["EyeBlink_R"].value = 0.0
        
        # Test 2: Grin
        obj_head.data.shape_keys.key_blocks["Mouth_Smile_Grin"].value = 1.0
        out_grin = os.path.join(CAPTURES_DIR, "DCC02D_Deform_Grin.png")
        scene.render.filepath = out_grin
        bpy.ops.render.render(write_still=True)
        print(f"Rendered: {out_grin}")
        obj_head.data.shape_keys.key_blocks["Mouth_Smile_Grin"].value = 0.0
        
        # Test 3: Shout
        obj_head.data.shape_keys.key_blocks["Mouth_Shout_Exertion"].value = 1.0
        out_shout = os.path.join(CAPTURES_DIR, "DCC02D_Deform_Shout.png")
        scene.render.filepath = out_shout
        bpy.ops.render.render(write_still=True)
        print(f"Rendered: {out_shout}")
        obj_head.data.shape_keys.key_blocks["Mouth_Shout_Exertion"].value = 0.0
        
    # Lower Neck Interface Diagnostic
    cam_obj.location = Vector((0.0, 10.0, 95.0))
    cam_obj.rotation_euler = Euler((math.radians(45), 0, math.radians(180)))
    cam_data.angle = math.radians(50.0)
    out_neck = os.path.join(CAPTURES_DIR, "DCC02D_Neck_Interface_Diagnostic.png")
    scene.render.filepath = out_neck
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {out_neck}")

if __name__ == "__main__":
    metrics = build_production_head()
    render_diagnostic_views()
    
    summary_path = os.path.join(CAPTURES_DIR, "dcc_02d_production_summary.json")
    with open(summary_path, 'w') as f:
        json.dump(metrics, f, indent=2)
    print(f"Metrics saved: {summary_path}")
    
    # Mirror captures and models to brain artifact directory
    for item in os.listdir(CAPTURES_DIR):
        src = os.path.join(CAPTURES_DIR, item)
        dst = os.path.join(ARTIFACT_DIR, item)
        if os.path.isfile(src):
            with open(src, 'rb') as f_in, open(dst, 'wb') as f_out:
                f_out.write(f_in.read())
            print(f"Mirrored capture to Artifacts: {item}")
            
    for model_path in [BLEND_OUT, GLB_OUT]:
        if os.path.exists(model_path):
            dst = os.path.join(ARTIFACT_DIR, os.path.basename(model_path))
            with open(model_path, 'rb') as f_in, open(dst, 'wb') as f_out:
                f_out.write(f_in.read())
            print(f"Mirrored model to Artifacts: {os.path.basename(model_path)}")
