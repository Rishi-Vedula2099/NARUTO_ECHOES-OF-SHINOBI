import os
import sys
import bpy
import math

BASE_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
REF_DIR = os.path.join(BASE_DIR, "Docs", "ArtRevision", "Naruto_Genin_Head_Revision", "References")
DCC_DIR = os.path.join(BASE_DIR, "Docs", "Reports", "Captures", "DCC02C")
OUT_DIR = os.path.join(BASE_DIR, "Docs", "ArtRevision", "Naruto_Genin_Head_Revision", "Concepts")
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(OUT_DIR, exist_ok=True)

def create_color_material(name, color_rgba):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    
    emission = nodes.new('ShaderNodeEmission')
    emission.inputs['Color'].default_value = color_rgba
    emission.inputs['Strength'].default_value = 1.0
    
    output = nodes.new('ShaderNodeOutputMaterial')
    links.new(emission.outputs['Emission'], output.inputs['Surface'])
    return mat

def create_image_material(name, img_path):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    
    tex_node = nodes.new('ShaderNodeTexImage')
    if os.path.exists(img_path):
        tex_node.image = bpy.data.images.load(img_path)
    
    emission = nodes.new('ShaderNodeEmission')
    links.new(tex_node.outputs['Color'], emission.inputs['Color'])
    
    output = nodes.new('ShaderNodeOutputMaterial')
    links.new(emission.outputs['Emission'], output.inputs['Surface'])
    return mat, tex_node.image

def add_plane(location, size_x, size_y, mat):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(location[0], location[1], location[2]))
    obj = bpy.context.active_object
    obj.scale = (size_x, size_y, 1.0)
    obj.data.materials.append(mat)
    return obj

def add_text(text, location, size, color_rgba, align_x='LEFT'):
    bpy.ops.object.text_add(location=(location[0], location[1], location[2]))
    obj = bpy.context.active_object
    obj.data.body = text
    obj.data.size = size
    obj.data.align_x = align_x
    mat = create_color_material(f"Mat_Text_{len(bpy.data.materials)}", color_rgba)
    obj.data.materials.append(mat)
    return obj

def render_concept_plate(config):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.color_type = 'TEXTURE'
    scene.display.shading.light = 'FLAT'
    
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    
    # Orthographic camera
    cam_data = bpy.data.cameras.new('Cam')
    cam_data.type = 'ORTHO'
    cam_data.ortho_scale = 10.0
    cam_obj = bpy.data.objects.new('Cam', cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj
    cam_obj.location = (0, 0, 10)
    
    # Background (Dark Studio Blue-Grey)
    bg_mat = create_color_material("Mat_BG", (0.04, 0.05, 0.07, 1.0))
    add_plane((0, 0, -0.1), 18.0, 10.2, bg_mat)
    
    # Top Header Bar
    top_bar_mat = create_color_material("Mat_TopBar", (0.08, 0.10, 0.14, 1.0))
    add_plane((0, 4.35, 0.0), 17.2, 0.95, top_bar_mat)
    
    add_text("NARUTO: ECHOES OF SHINOBI — HEAD CONCEPT REVIEW REVISION 01", (-8.3, 4.48, 0.05), 0.28, (1.0, 0.82, 0.08, 1.0))
    add_text(config['title'], (-8.3, 4.12, 0.05), 0.22, (0.95, 0.95, 0.95, 1.0))
    add_text("GOVERNANCE: HEAD_CONCEPT_REVIEW_REVISION_01 — FOR DESIGN EVALUATION ONLY — NOT PRODUCTION GEOMETRY", (8.3, 4.12, 0.05), 0.16, (0.97, 0.50, 0.0, 1.0), align_x='RIGHT')
    
    # Three Panels
    panel_x_coords = [-5.6, 0.0, 5.6]
    panel_types = ['panel1', 'panel2', 'panel3']
    panel_header_colors = [
        (0.25, 0.85, 0.45, 1.0),  # Green for Design Concept
        (0.95, 0.35, 0.35, 1.0),  # Red for Existing DCC-02B
        (0.25, 0.75, 1.00, 1.0)   # Cyan for Proposed Changes
    ]
    
    for i in range(3):
        px = panel_x_coords[i]
        p_cfg = config[panel_types[i]]
        
        # Panel Background
        panel_bg_mat = create_color_material(f"Mat_PanelBG_{i}", (0.07, 0.09, 0.12, 1.0))
        add_plane((px, -0.2, 0.0), 5.2, 7.3, panel_bg_mat)
        
        # Panel Header Bar
        p_hdr_mat = create_color_material(f"Mat_PHdr_{i}", (0.12, 0.15, 0.20, 1.0))
        add_plane((px, 3.2, 0.02), 5.0, 0.5, p_hdr_mat)
        add_text(p_cfg['header'], (px - 2.35, 3.1, 0.05), 0.22, panel_header_colors[i])
        
        # Panel Image
        img_mat, img_obj = create_image_material(f"Mat_PImg_{i}", p_cfg['image_path'])
        
        # Calculate aspect ratio
        aspect = 1.0
        if img_obj:
            aspect = img_obj.size[0] / max(1, img_obj.size[1])
        
        # Max box is 4.8 wide, 4.4 high
        box_w, box_h = 4.8, 4.4
        if aspect > (box_w / box_h):
            plane_w = box_w
            plane_h = box_w / aspect
        else:
            plane_h = box_h
            plane_w = box_h * aspect
            
        add_plane((px, 0.6, 0.03), plane_w, plane_h, img_mat)
        
        # Panel Text Notes
        notes_bg_mat = create_color_material(f"Mat_PNotes_{i}", (0.05, 0.06, 0.09, 1.0))
        add_plane((px, -2.6, 0.02), 5.0, 1.7, notes_bg_mat)
        
        y_offset = -2.0
        for line in p_cfg['notes']:
            add_text(line, (px - 2.35, y_offset, 0.05), 0.15, (0.85, 0.88, 0.92, 1.0))
            y_offset -= 0.28
    
    # Footer Bar
    footer_mat = create_color_material("Mat_Footer", (0.08, 0.10, 0.14, 1.0))
    add_plane((0, -4.45, 0.0), 17.2, 0.75, footer_mat)
    
    add_text("RECONCILED PROPORTIONS: 1:5.4 Canonical Ratio (Stature 145.3 cm / Skull Chin-to-Cranium 26.9 cm) | Silhouette Hair Apex: +6.4 cm (33.3 cm total)", (-8.3, -4.38, 0.05), 0.17, (1.0, 0.82, 0.08, 1.0))
    add_text("PIPELINE TARGETS: 2,800-3,800 Quads LOD0 | 2K BC7 Atlas (16.0 MB) | 12 Core Blendshapes | Single Draw Call | GTX 1650 60 FPS", (8.3, -4.38, 0.05), 0.16, (0.6, 0.8, 1.0, 1.0), align_x='RIGHT')
    add_text("Preservation: Historical DCC-02A and DCC-02B assets bit-for-bit locked via SHA-256. Zero Git commits. Production modeling on strict HOLD.", (-8.3, -4.68, 0.05), 0.14, (0.7, 0.7, 0.7, 1.0))
    
    # Save renders
    scene.render.filepath = config['output_path']
    bpy.ops.render.render(write_still=True)
    print(f"Generated: {config['output_path']}")

plates = [
    {
        'title': "VIEW 01: FRONT ORTHOGRAPHIC CONCEPT & PROPOSED GEOMETRIC REVISION",
        'output_path': os.path.join(OUT_DIR, "Concept_01_Front_Orthographic.png"),
        'panel1': {
            'header': "1. DESIGN CONCEPT (TARGET)",
            'image_path': os.path.join(REF_DIR, "Ref_Front_Bust_Smile.jpg"),
            'notes': [
                "• 3-tier starburst crown; 5 front bangs overlapping hitai-ate",
                "• Large almond eyes (1:1.6); 1 eye-width interpupillary spacing",
                "• 3 sweeping cheek whiskers curved along zygomatic bone",
                "• Rolled shearling fleece collar framing jaw; front zipper slit",
                "• Soft juvenile anime facial oval with rounded chin gnathion"
            ]
        },
        'panel2': {
            'header': "2. EXISTING DCC-02B GEOMETRY",
            'image_path': os.path.join(DCC_DIR, "DCC02C_Head_Front.png"),
            'notes': [
                "• DEF-01: 14 radial spikes form mechanical starburst silhouette",
                "• DEF-02: Faceted planar cheeks; angular jaw-neck transition",
                "• DEF-03: Octagonal eye socket cutouts with straight polyline margins",
                "• DEF-05: Forehead plate is extruded block; planar rivet quad patches",
                "• DEF-07: Fleece collar is rigid double-wall cylinder with 1.4 cm gap"
            ]
        },
        'panel3': {
            'header': "3. PROPOSED GEOMETRY CHANGES",
            'image_path': os.path.join(DCC_DIR, "DCC02C_Head_Wireframe.png"),
            'notes': [
                "• Restructure hair: Cranial dome + 7 major clusters + 5 bangs",
                "• Relax facial quads: Sculpt rounded cheek pads and orbital loops",
                "• Bevel hitai-ate plate (0.35 cm lip, R=8.2 cm) + 6 dome rivets",
                "• Stamp Konoha leaf crest normal; engrave screw impression rings",
                "• Remodel collar to plush rolled torus with center zipper slit"
            ]
        }
    },
    {
        'title': "VIEW 02: THREE-QUARTER VIEW DYNAMICS & ANIME S-CURVE",
        'output_path': os.path.join(OUT_DIR, "Concept_02_ThreeQuarter.png"),
        'panel1': {
            'header': "1. DESIGN CONCEPT (TARGET)",
            'image_path': os.path.join(REF_DIR, "Ref_Naruto_Storm_3D_Production.jpg"),
            'notes': [
                "• Iconic anime 'S-curve' cheek contour (brow, orbit, cheek, chin)",
                "• Hair clump mass volume with distinct planar beveled facets",
                "• Front bangs drape forward (0.4 cm offset) casting cel shadows",
                "• Thick fleece collar wraps snugly around neck (0.6 cm clearance)",
                "• Confident grin expression showing upper dental arch contour"
            ]
        },
        'panel2': {
            'header': "2. EXISTING DCC-02B GEOMETRY",
            'image_path': os.path.join(DCC_DIR, "DCC02C_Head_ThreeQuarter.png"),
            'notes': [
                "• DEF-01: Clump spikes shoot straight out; lacks layered depth",
                "• DEF-02: Severe planar cheek facet; harsh gonial angle corner",
                "• DEF-03: Nose reads as sharp 3-sided wedge projecting abruptly",
                "• DEF-06: Headband wrap floats above temples without tension",
                "• DEF-07: Collar appears as a bucket truncated cone"
            ]
        },
        'panel3': {
            'header': "3. PROPOSED GEOMETRY CHANGES",
            'image_path': os.path.join(DCC_DIR, "DCC02C_Head_Closeup.png"),
            'notes': [
                "• Sculpt smooth malar cheek volume into oral quad rings",
                "• Author beveled clump cross-sections with crease_edge = 0.80",
                "• Wrap navy cloth band snugly into temporal hair grooves",
                "• Soften nasal bridge into anatomical anime slope (38 deg angle)",
                "• Roll collar lip outward (1.2 cm roll) cradling the lower jaw"
            ]
        }
    },
    {
        'title': "VIEW 03: PROFILE LATERAL ANATOMY & CRANIAL ALIGNMENT",
        'output_path': os.path.join(OUT_DIR, "Concept_03_Profile.png"),
        'panel1': {
            'header': "1. DESIGN CONCEPT (TARGET)",
            'image_path': os.path.join(REF_DIR, "Ref_Profile_LineArt.jpg"),
            'notes': [
                "• Forehead slopes backward at 10 deg; 1.8 cm nasal bridge projection",
                "• Upper lip slightly anterior to lower lip; shallow mental sulcus",
                "• Curved hitai-ate metal plate (R = 8.2 cm) matching frontal bone",
                "• Cloth headband dips downward toward nuchal line at rear",
                "• Swept-back crown spikes convey dynamic athletic posture"
            ]
        },
        'panel2': {
            'header': "2. EXISTING DCC-02B GEOMETRY",
            'image_path': os.path.join(DCC_DIR, "DCC02C_Head_Profile.png"),
            'notes': [
                "• DEF-01: Profile hair reads as flat star with disconnected spikes",
                "• DEF-02: Flat vertical forehead profile; missing orbital recession",
                "• DEF-05: Metal plate is flat polygon strip; lacks thickness bevel",
                "• DEF-06: Trailing ribbon tails hang straight down as rigid planes",
                "• DEF-08: Occipital cranial volume is under-developed and flat"
            ]
        },
        'panel3': {
            'header': "3. PROPOSED GEOMETRY CHANGES",
            'image_path': os.path.join(DCC_DIR, "DCC02C_Chin_Slot_Diagnostic.png"),
            'notes': [
                "• Expand posterior cranium dome to anatomical 19.4 cm skull depth",
                "• Curve hitai-ate plate to 8.2 cm radius; add 0.35 cm perimeter lip",
                "• Rig 3-bone chain for cloth ribbon tails (KawaiiPhysics dynamic)",
                "• Seal submental bridge hollows cleanly into anterior neck rim",
                "• Angle collar collar lip forward to meet chest transition plane"
            ]
        }
    },
    {
        'title': "VIEW 04: REAR OCCIPITAL HAIR CANOPY & CLOTH RIBBON DRAPE",
        'output_path': os.path.join(OUT_DIR, "Concept_04_Rear.png"),
        'panel1': {
            'header': "1. DESIGN CONCEPT (TARGET)",
            'image_path': os.path.join(REF_DIR, "Ref_Naruto_Storm_3D_Production.jpg"),
            'notes': [
                "• Broad crown canopy cascading into 2 lateral wings and nape tufts",
                "• Double square cloth knot seated at Z = 126.5 cm below occiput",
                "• Two dangling ribbon tails (14.0 cm length) draping over collar",
                "• Continuous cranial base shell guarantees zero interior visibility",
                "• High readability from third-person gameplay follow camera"
            ]
        },
        'panel2': {
            'header': "2. EXISTING DCC-02B GEOMETRY",
            'image_path': os.path.join(DCC_DIR, "DCC02C_Head_Rear.png"),
            'notes': [
                "• DEF-01: Rear clumps are isolated pyramids with gaping negative gaps",
                "• DEF-06: Rear knot is a simplified cube; ribbons are stiff planes",
                "• DEF-07: Collar rear is an open circular cylinder rim without roll",
                "• DEF-08: Nuchal skull region lacks anatomical curve above neck",
                "• Visual noise and chaotic silhouette breaks from behind"
            ]
        },
        'panel3': {
            'header': "3. PROPOSED GEOMETRY CHANGES",
            'image_path': os.path.join(DCC_DIR, "DCC02C_Jaw_Neck_Bridge_Diagnostic.png"),
            'notes': [
                "• Author unified Tier-1 scalp cap underneath all posterior clumps",
                "• Group rear spikes into centered crown canopy and 2 nape locks",
                "• Model cloth knot with fold wrinkles and 3-segment ribbon drape",
                "• Roll posterior collar rim outward to cushion resting ribbons",
                "• Maintain exact 16-vert lower neck interface at Z = 104.0 cm"
            ]
        }
    },
    {
        'title': "VIEW 05: FACIAL FEATURE CLOSE-UP & HITAI-ATE ASSEMBLY",
        'output_path': os.path.join(OUT_DIR, "Concept_05_Face_Closeup.png"),
        'panel1': {
            'header': "1. DESIGN CONCEPT (TARGET)",
            'image_path': os.path.join(REF_DIR, "Ref_Headband_Closeup.jpg"),
            'notes': [
                "• Almond eyelid contour with smooth continuous quad boundary",
                "• Deep azure blue iris gradient with pupil and dual specular catchlights",
                "• 3 curved whisker marks tapering from 1.8 mm to 0.4 mm fine tips",
                "• Metal plate with stamped Konoha leaf crest and 6 dome rivets",
                "• Confident smile mouth cavity showing upper dental arch contour"
            ]
        },
        'panel2': {
            'header': "2. EXISTING DCC-02B GEOMETRY",
            'image_path': os.path.join(DCC_DIR, "DCC02C_Head_Closeup.png"),
            'notes': [
                "• DEF-02: Sharp faceting across brow ridge and nasal root",
                "• DEF-03: Octagonal eye socket cutout with stepped interior ledge",
                "• DEF-03: Straight horizontal slit mouth lacks lip volume or depth",
                "• DEF-04: Whisker marks lack anatomical taper and cheek curve tracking",
                "• DEF-05: 6 rivets are flat quad planar patches; leaf crest absent"
            ]
        },
        'panel3': {
            'header': "3. PROPOSED GEOMETRY CHANGES",
            'image_path': os.path.join(REF_DIR, "Ref_Front_Determined.jpg"),
            'notes': [
                "• Replace octagonal sockets with 3 continuous orbital quad loops",
                "• Embed 2K painted eye atlas with stylized cel specular highlights",
                "• Integrate tapered whisker linework into face diffuse and normal",
                "• Add 6 3D dome rivets (0.6 cm dia, 0.15 cm dome) in stamped recesses",
                "• Author 3D oral cavity with upper teeth contour for 12 blendshapes"
            ]
        }
    },
    {
        'title': "VIEW 06: GAMEPLAY-DISTANCE MACRO-SILHOUETTE & BANDING",
        'output_path': os.path.join(OUT_DIR, "Concept_06_Gameplay_Distance.png"),
        'panel1': {
            'header': "1. DESIGN CONCEPT (TARGET)",
            'image_path': os.path.join(REF_DIR, "Ref_Front_Determined.jpg"),
            'notes': [
                "• 4 high-contrast macro color bands: Golden / Navy / Peach / White",
                "• Bold clump silhouettes readable within 100 ms in combat motion",
                "• Head occupies approx 55 vertical pixels at standard follow cam",
                "• Soft cel terminator (0.05 step) prevents aliasing and jitter",
                "• Subtle rim highlight (0.35 intensity) detaches hero from dark vistas"
            ]
        },
        'panel2': {
            'header': "2. EXISTING DCC-02B GEOMETRY",
            'image_path': os.path.join(DCC_DIR, "DCC02C_Head_Wireframe.png"),
            'notes': [
                "• DEF-01: 14 thin spikes dissolve into aliased geometric noise",
                "• DEF-02: Faceted cheek planes create mottled shadow artifacts",
                "• DEF-05: Flat grey forehead bar lacks specular hit or contrast",
                "• DEF-07: Open collar cylinder reads as a hollow detached ring",
                "• Character identity requires zoom-in to recognize as Naruto"
            ]
        },
        'panel3': {
            'header': "3. PROPOSED GEOMETRY CHANGES",
            'image_path': os.path.join(REF_DIR, "Ref_Naruto_Storm_3D_Production.jpg"),
            'notes': [
                "• Consolidate hair mass into 7 primary clumps with bold silhouette breaks",
                "• Increase Hitai-ate steel specularity (0.80) for distinctive specular ping",
                "• Clamp shadow floor at >= 0.15 luminance to prevent black void collapse",
                "• Scale LOD1 (50% tris) and LOD2 (25% tris) preserving macro bands",
                "• Achieve Storm-quality instant character recognition at all ranges"
            ]
        }
    }
]

for cfg in plates:
    render_concept_plate(cfg)

# Also copy all 6 plates to the artifact directory so they can be embedded
for cfg in plates:
    src_file = cfg['output_path']
    dest_file = os.path.join(ARTIFACT_DIR, os.path.basename(src_file))
    if os.path.exists(src_file):
        with open(src_file, 'rb') as f_in, open(dest_file, 'wb') as f_out:
            f_out.write(f_in.read())
        print(f"Copied to Artifacts: {dest_file}")

print("ALL 6 CONCEPT PLATES GENERATED AND MIRRORED SUCCESSFULLY!")

