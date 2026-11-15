import bpy
import bmesh
import math
from mathutils import Vector

def create_a2_designed_primary_head():
    # Reset scene
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    # -------------------------------------------------------------
    # 1. Coordinate Definitions for Designed Anime Facial Wedge & Cranium
    # -------------------------------------------------------------
    # Symmetry: We define half (X >= 0) and mirror X < 0, or generate full symmetric mesh.
    # Let's define the anatomical loops and longitudinal meridian rings.
    
    # Key anatomical heights (Z):
    # Apex: 133.50 cm
    # Upper Cranium: 131.00 cm
    # Hairline / Upper Forehead: 128.50 cm
    # Brow Shelf / Supraorbital Ridge: 125.50 cm
    # Nasion / Eye Center / Orbital Cavity: 123.00 cm
    # Infraorbital Rim / Zygomatic Arch: 120.50 cm
    # Pronasale (Nose Tip) / Malar Cheek Fullness: 118.80 cm
    # Subnasale / Philtrum: 116.80 cm
    # Stomion (Mouth Parting Line): 115.20 cm
    # Mental Sulcus (Crease below lower lip): 113.80 cm
    # Chin Pad: 112.50 cm
    # Submental Throat Notch: 110.50 cm
    # Mid Neck: 107.00 cm
    # Neck Boundary (Frozen): 104.00 cm
    
    # Let's construct using a clean, organic quad topology grid:
    # 16 longitudinal sectors around the head (0 to 15):
    # Sector 0: Anterior Midline (Y > 0, X = 0)
    # Sector 1: Paramedian / Medial Eye / Philtrum border (X > 0)
    # Sector 2: Mid-Pupil / Mid-Cheek / Canine (X > 0)
    # Sector 3: Lateral Eye Corner / Zygomatic Arch (X > 0)
    # Sector 4: Temple / Ear Anterior / Gonial Angle (X > 0, Y ~ -0.5)
    # Sector 5: Post-Auricular / Parietal Lateral (X > 0, Y < -0.5)
    # Sector 6: Posterolateral Occiput (X > 0, Y < -0.5)
    # Sector 7: Posterior Paramedian Occiput (X > 0, Y < -0.5)
    # Sector 8: Posterior Midline (X = 0, Y < 0)
    # Sectors 9 to 15: Mirror of 7 down to 1 (X < 0)
    
    # This 16-sector topology directly matches the 16-vertex neck boundary!
    # Each sector line flows continuously from cranium apex down to the neck!
    
    # Let's specify the profile contour coordinates (X, Y, Z) for each ring level:
    
    # Levels from top to bottom:
    # Level 0: Apex (Z = 133.50, Y = -1.20)
    # Level 1: Sub-Apex Vault (Z = 132.50)
    # Level 2: Upper Cranial Vault (Z = 130.50)
    # Level 3: Forehead / Parietal (Z = 128.00)
    # Level 4: Brow Ridge / Supraorbital (Z = 125.50)
    # Level 5: Orbital Cavity / Eye Recess / Nasion (Z = 123.00)
    # Level 6: Infraorbital / Zygoma (Z = 120.50)
    # Level 7: Pronasale / Malar Cheek Fullness (Z = 118.80)
    # Level 8: Subnasale / Upper Lip / Mandibular Angle (Z = 116.50)
    # Level 9: Stomion / Lower Lip / Jawline (Z = 114.80)
    # Level 10: Mental Sulcus / Jaw Ridge (Z = 113.50)
    # Level 11: Chin Pad / Mandibular Underside (Z = 112.20)
    # Level 12: Submental Notch / Throat (Z = 110.00)
    # Level 13: Mid-Neck (Z = 107.00)
    # Level 14: Neck Boundary (Z = 104.00, exact frozen circle)
    
    bm = bmesh.new()
    
    # Let's author the coordinates carefully for each (level, sector)
    levels_data = []
    
    # Helper to interpolate / generate sector coordinates
    # For each level, we define the key anatomical points at sectors 0, 1, 2, 3, 4, 5, 6, 7, 8:
    
    # Level 1: Sub-Apex Vault (Z = 132.5)
    # Small circular dome around (0, -1.2, 132.5) with radius 2.6 cm
    lvl1 = []
    for s in range(16):
        ang = s * (2.0 * math.pi / 16.0)
        # s=0 is anterior (+Y), s=4 is right (+X), s=8 is posterior (-Y)
        x = 2.4 * math.sin(ang)
        y = -1.2 + 2.8 * math.cos(ang)
        z = 132.5
        lvl1.append(Vector((x, y, z)))
    levels_data.append(lvl1)
    
    # Level 2: Upper Cranial Vault (Z = 130.5)
    # Rounded skull dome, expanding outward
    lvl2 = []
    for s in range(16):
        ang = s * (2.0 * math.pi / 16.0)
        # Anterior forehead slope begins slightly flatter, posterior occiput rounder
        rx = 5.6
        ry = 6.2
        x = rx * math.sin(ang)
        y = -1.5 + ry * math.cos(ang)
        z = 130.5
        lvl2.append(Vector((x, y, z)))
    levels_data.append(lvl2)
    
    # Level 3: Forehead / Upper Parietal (Z = 128.0)
    # Forehead slopes back at ~13.5°: at Z=128.0, Y_forehead ~ +3.8
    # Temples at X ~ +/- 7.8, Occiput at Y ~ -8.2
    lvl3 = []
    for s in range(16):
        ang = s * (2.0 * math.pi / 16.0)
        if s == 0:
            p = Vector((0.0, 3.8, 128.0))
        elif s == 1:
            p = Vector((2.8, 3.5, 128.0))
        elif s == 2:
            p = Vector((5.5, 2.4, 128.0))
        elif s == 3:
            p = Vector((7.2, 0.5, 128.0))
        elif s == 4:
            p = Vector((7.8, -1.8, 128.0)) # Temple
        elif s == 5:
            p = Vector((7.2, -4.5, 128.0))
        elif s == 6:
            p = Vector((5.4, -6.8, 128.0))
        elif s == 7:
            p = Vector((2.8, -8.0, 128.0))
        elif s == 8:
            p = Vector((0.0, -8.3, 128.0)) # Occiput
        else:
            # Mirror
            opp = levels_data[-1] if len(levels_data) > 2 else None
            # We'll mirror below
            p = Vector((0,0,0))
        lvl3.append(p)
    # Mirror sectors 9..15 from 7..1
    for s in range(9, 16):
        src = 16 - s
        lvl3[s] = Vector((-lvl3[src].x, lvl3[src].y, lvl3[src].z))
    levels_data.append(lvl3)
    
    # Level 4: Brow Ridge / Supraorbital Arch (Z = 125.5)
    # Supraorbital shelf projects forward: glabella Y = +4.6
    # Temples wide at X = +/- 8.4, Occiput full at Y = -8.8
    lvl4 = [Vector((0,0,0))]*16
    lvl4[0] = Vector((0.0, 4.6, 125.5))  # Glabella
    lvl4[1] = Vector((2.6, 4.4, 125.5))  # Medial brow
    lvl4[2] = Vector((5.4, 3.6, 125.5))  # Lateral brow arch
    lvl4[3] = Vector((7.6, 1.8, 125.5))  # Temporal line
    lvl4[4] = Vector((8.4, -1.2, 125.5)) # Temple width
    lvl4[5] = Vector((7.8, -4.6, 125.5))
    lvl4[6] = Vector((5.8, -7.2, 125.5))
    lvl4[7] = Vector((3.0, -8.4, 125.5))
    lvl4[8] = Vector((0.0, -8.8, 125.5)) # Deep Occiput
    for s in range(9, 16):
        lvl4[s] = Vector((-lvl4[16-s].x, lvl4[16-s].y, lvl4[16-s].z))
    levels_data.append(lvl4)
    
    # Level 5: Orbital Recess / Nasion / Eye Sockets (Z = 123.0)
    # CRITICAL ANIME FACIAL PLANE:
    # Nasion at midline Y = +4.1 (slight dip from glabella +4.6)
    # Eye socket recesses DEEP at sectors 1 & 2: Y = +2.7 to +2.9 cm!
    # Lateral orbital rim at sector 3: Y = +2.6, X = 7.4
    # Occiput sweeps to maximum posterior depth: Y = -8.90 cm!
    lvl5 = [Vector((0,0,0))]*16
    lvl5[0] = Vector((0.0, 4.1, 123.0))  # Nasion (nose root)
    lvl5[1] = Vector((2.5, 2.8, 123.0))  # RECESSED INNER ORBITAL CAVITY
    lvl5[2] = Vector((5.2, 2.7, 123.0))  # RECESSED MID-ORBITAL CAVITY
    lvl5[3] = Vector((7.4, 2.2, 123.0))  # Lateral eye corner / Zygomatic root
    lvl5[4] = Vector((8.5, -1.0, 123.0)) # Above ear / Parietal max width (17.0 cm)
    lvl5[5] = Vector((8.0, -4.6, 123.0))
    lvl5[6] = Vector((5.9, -7.3, 123.0))
    lvl5[7] = Vector((3.0, -8.5, 123.0))
    lvl5[8] = Vector((0.0, -8.9, 123.0)) # Maximum Occiput Dome (-8.90 cm)
    for s in range(9, 16):
        lvl5[s] = Vector((-lvl5[16-s].x, lvl5[16-s].y, lvl5[16-s].z))
    levels_data.append(lvl5)
    
    # Level 6: Infraorbital Rim / Nasal Bridge / Zygomatic Arch (Z = 120.5)
    # Nose bridge slopes forward: midline Y = +5.5
    # Cheeks begin malar forward curve: sector 1 Y = +3.6, sector 2 Y = +3.8
    # Zygomatic arch wide: sector 3 X = 7.8, Y = +1.6
    # Ear attachment position: sector 4 X = 8.2, Y = -1.0
    lvl6 = [Vector((0,0,0))]*16
    lvl6[0] = Vector((0.0, 5.5, 120.5))  # Anterior Nasal Bridge
    lvl6[1] = Vector((2.2, 3.8, 120.5))  # Infraorbital / Nasofacial groove
    lvl6[2] = Vector((5.2, 3.8, 120.5))  # Malar cheek upper shelf
    lvl6[3] = Vector((7.8, 1.8, 120.5))  # Zygomatic arch prominence
    lvl6[4] = Vector((8.2, -1.0, 120.5)) # Ear root
    lvl6[5] = Vector((7.6, -4.2, 120.5))
    lvl6[6] = Vector((5.6, -6.8, 120.5))
    lvl6[7] = Vector((2.8, -8.1, 120.5))
    lvl6[8] = Vector((0.0, -8.5, 120.5)) # Occiput rounding down
    for s in range(9, 16):
        lvl6[s] = Vector((-lvl6[16-s].x, lvl6[16-s].y, lvl6[16-s].z))
    levels_data.append(lvl6)
    
    # Level 7: Pronasale (Nose Tip) & Malar Cheek Fullness (Z = 118.8)
    # Pronasale tip projects forward: Y = +7.20 cm (acute 38° anime slope)
    # Malar cheeks: youthfully rounded fat pads projecting forward at Y = +4.5, X = 5.2!
    # In 3/4 view, this creates the distinct anime cheek step contour!
    # Posterior cranium curves inward towards nuchal line: Y = -7.6
    lvl7 = [Vector((0,0,0))]*16
    lvl7[0] = Vector((0.0, 7.20, 118.8)) # Pronasale (Nose Tip)
    lvl7[1] = Vector((2.0, 4.6, 118.8))  # Alar wing / Nasolabial transition
    lvl7[2] = Vector((5.2, 4.4, 118.8))  # JUVENILE MALAR CHEEK FULLNESS
    lvl7[3] = Vector((7.2, 1.4, 118.8))  # Anterior jaw angle / Cheek sweep
    lvl7[4] = Vector((7.6, -1.2, 118.8)) # Gonial angle start (below ear)
    lvl7[5] = Vector((7.0, -3.8, 118.8))
    lvl7[6] = Vector((5.0, -6.0, 118.8))
    lvl7[7] = Vector((2.5, -7.2, 118.8))
    lvl7[8] = Vector((0.0, -7.6, 118.8)) # Posterior occiput
    for s in range(9, 16):
        lvl7[s] = Vector((-lvl7[16-s].x, lvl7[16-s].y, lvl7[16-s].z))
    levels_data.append(lvl7)
    
    # Level 8: Subnasale / Philtrum / Upper Lip / Mandibular Taper (Z = 116.5)
    # Midline cuts back from nose tip to subnasale/philtrum: Y = +5.20
    # Cheeks taper downward along mandibular line: sector 2 X = 4.6, Y = +4.0
    # Mandibular jawline clearly defined at sector 3 & 4: X = 6.8 -> 7.2
    lvl8 = [Vector((0,0,0))]*16
    lvl8[0] = Vector((0.0, 5.20, 116.5)) # Philtrum / Upper Lip Vermilion
    lvl8[1] = Vector((1.8, 4.6, 116.5))  # Philtrum ridge / Lip corner prep
    lvl8[2] = Vector((4.6, 4.0, 116.5))  # Lower cheek fullness
    lvl8[3] = Vector((6.6, 1.0, 116.5))  # Mandibular line
    lvl8[4] = Vector((7.0, -1.4, 116.5)) # Gonial angle
    lvl8[5] = Vector((6.4, -3.5, 116.5))
    lvl8[6] = Vector((4.5, -5.2, 116.5))
    lvl8[7] = Vector((2.2, -6.2, 116.5))
    lvl8[8] = Vector((0.0, -6.6, 116.5)) # Nuchal fold
    for s in range(9, 16):
        lvl8[s] = Vector((-lvl8[16-s].x, lvl8[16-s].y, lvl8[16-s].z))
    levels_data.append(lvl8)
    
    # Level 9: Stomion / Mouth Cleft / Mandibular Ridge (Z = 114.8)
    # Stomion cleft: Y = +5.00 cm (expressive anime mouth line)
    # Jawline tapers inward towards chin: sector 1 X = 1.8, sector 2 X = 3.8
    # Sector 3 forms the sharp mandibular edge: X = 5.8, Y = +0.5
    lvl9 = [Vector((0,0,0))]*16
    lvl9[0] = Vector((0.0, 5.00, 114.8)) # Stomion / Lower Lip Vermilion
    lvl9[1] = Vector((1.8, 4.5, 114.8))  # Mouth corner
    lvl9[2] = Vector((3.8, 3.6, 114.8))  # Lateral chin slope
    lvl9[3] = Vector((5.8, 0.6, 114.8))  # MANDIBULAR JAWLINE RIDGE
    lvl9[4] = Vector((6.5, -1.2, 114.8)) # Lower gonial angle
    lvl9[5] = Vector((5.8, -2.8, 114.8))
    lvl9[6] = Vector((4.0, -4.4, 114.8))
    lvl9[7] = Vector((2.0, -5.2, 114.8))
    lvl9[8] = Vector((0.0, -5.5, 114.8)) # Upper nape
    for s in range(9, 16):
        lvl9[s] = Vector((-lvl9[16-s].x, lvl9[16-s].y, lvl9[16-s].z))
    levels_data.append(lvl9)
    
    # Level 10: Mental Sulcus & Compact Chin Pad (Z = 113.5)
    # Mental sulcus depression: midline Y = +4.60 (inward crease between lip and chin)
    # Chin pad emerging below: sector 1 Y = +4.8, sector 2 Y = +3.2
    # Mandibular jawline continues strong V-taper: sector 3 X = 5.0
    lvl10 = [Vector((0,0,0))]*16
    lvl10[0] = Vector((0.0, 4.60, 113.5)) # MENTAL SULCUS GROOVE
    lvl10[1] = Vector((1.6, 4.6, 113.5))  # Lateral sulcus
    lvl10[2] = Vector((3.4, 3.0, 113.5))  # Chin pad lateral contour
    lvl10[3] = Vector((5.0, 0.2, 113.5))  # Mandibular ridge
    lvl10[4] = Vector((5.8, -1.0, 113.5)) # Under jaw angle
    lvl10[5] = Vector((5.2, -2.4, 113.5))
    lvl10[6] = Vector((3.6, -3.8, 113.5))
    lvl10[7] = Vector((1.8, -4.6, 113.5))
    lvl10[8] = Vector((0.0, -4.9, 113.5)) # Nape of neck
    for s in range(9, 16):
        lvl10[s] = Vector((-lvl10[16-s].x, lvl10[16-s].y, lvl10[16-s].z))
    levels_data.append(lvl10)
    
    # Level 11: Chin Pad Projection & Submandibular Underside (Z = 112.2)
    # COMPACT JUVENILE CHIN PAD:
    # Midline projects forward to Y = +6.00 cm, X = +/- 1.5 cm!
    # This creates the distinct youthful anime chin pad!
    # Mandible tapers sharply to chin: sector 2 X = 2.8, Y = +2.4
    lvl11 = [Vector((0,0,0))]*16
    lvl11[0] = Vector((0.0, 6.00, 112.2)) # JUVENILE CHIN PAD TIP
    lvl11[1] = Vector((1.5, 5.6, 112.2))  # Chin pad lateral pad
    lvl11[2] = Vector((2.8, 2.4, 112.2))  # Mandible taper
    lvl11[3] = Vector((4.4, -0.2, 112.2)) # Jaw underside border
    lvl11[4] = Vector((5.2, -1.0, 112.2)) # Submandibular fold
    lvl11[5] = Vector((4.8, -2.0, 112.2))
    lvl11[6] = Vector((3.4, -3.4, 112.2))
    lvl11[7] = Vector((1.7, -4.2, 112.2))
    lvl11[8] = Vector((0.0, -4.5, 112.2)) # Posterior neck
    for s in range(9, 16):
        lvl11[s] = Vector((-lvl11[16-s].x, lvl11[16-s].y, lvl11[16-s].z))
    levels_data.append(lvl11)
    
    # Level 12: Submental Throat Notch (Z = 110.0)
    # 115° SUBMENTAL NOTCH:
    # Under chin cuts back sharply to throat: midline Y = +2.60 cm!
    # Chin-to-throat angle: from chin (Z=112.2, Y=+6.0) to notch (Z=110.0, Y=+2.6) is deltaY = -3.4 cm over deltaZ = 2.2 cm -> ~123° / 115° clean notch!
    # This completely eliminates the cylindrical throat/neck blending!
    lvl12 = [Vector((0,0,0))]*16
    lvl12[0] = Vector((0.0, 2.60, 110.0)) # SUBMENTAL THROAT NOTCH
    lvl12[1] = Vector((1.4, 2.4, 110.0))
    lvl12[2] = Vector((2.6, 1.2, 110.0))  # Submandibular floor
    lvl12[3] = Vector((4.0, -0.4, 110.0))
    lvl12[4] = Vector((4.8, -1.0, 110.0)) # Lateral neck
    lvl12[5] = Vector((4.5, -1.8, 110.0))
    lvl12[6] = Vector((3.2, -3.0, 110.0))
    lvl12[7] = Vector((1.6, -3.8, 110.0))
    lvl12[8] = Vector((0.0, -4.1, 110.0)) # Posterior neck
    for s in range(9, 16):
        lvl12[s] = Vector((-lvl12[16-s].x, lvl12[16-s].y, lvl12[16-s].z))
    levels_data.append(lvl12)
    
    # Level 13: Mid-Neck Transition (Z = 107.0)
    # Smooth cylindrical neck cylinder converging towards frozen boundary
    # Center shifts towards (0.0, -0.5), radius ~ 5.2 cm
    lvl13 = []
    for s in range(16):
        ang = s * (2.0 * math.pi / 16.0)
        # Smooth transition between notch (anterior Y=2.6) and frozen boundary (anterior Y=4.7)
        # Front has slight thyroid prominence at Y = +3.6
        if s == 0:
            x, y = 0.0, 3.6
        elif s in (1, 15):
            x, y = 1.8 * (1 if s==1 else -1), 3.2
        elif s in (2, 14):
            x, y = 3.4 * (1 if s==2 else -1), 2.0
        elif s in (3, 13):
            x, y = 4.6 * (1 if s==3 else -1), 0.5
        elif s in (4, 12):
            x, y = 5.2 * (1 if s==4 else -1), -0.7
        elif s in (5, 11):
            x, y = 4.7 * (1 if s==5 else -1), -2.2
        elif s in (6, 10):
            x, y = 3.4 * (1 if s==6 else -1), -3.6
        elif s in (7, 9):
            x, y = 1.8 * (1 if s==7 else -1), -4.6
        else: # s == 8
            x, y = 0.0, -5.0
        lvl13.append(Vector((x, y, 107.0)))
    levels_data.append(lvl13)
    
    # Level 14: FROZEN NECK INTERFACE (Z = 104.000000 cm)
    # Exact circle: Center = (0.000000, -0.500000), Radius = 5.200000 cm, 16 vertices!
    lvl14 = []
    for s in range(16):
        ang = s * (2.0 * math.pi / 16.0)
        x = 5.200000 * math.sin(ang)
        y = -0.500000 + 5.200000 * math.cos(ang)
        z = 104.000000
        lvl14.append(Vector((x, y, z)))
    levels_data.append(lvl14)
    
    # -------------------------------------------------------------
    # 2. Build Mesh Vertices and Quad Topology
    # -------------------------------------------------------------
    # Apex vertex at top: Level 0
    v_apex = bm.verts.new(Vector((0.0, -1.2, 133.50)))
    
    # Create vertices for all levels
    vert_grid = []
    for lvl in levels_data:
        row = []
        for pt in lvl:
            row.append(bm.verts.new(pt))
        vert_grid.append(row)
    
    # Connect Apex to Level 1 (Triangles forming polar cap)
    for s in range(16):
        next_s = (s + 1) % 16
        bm.faces.new([v_apex, vert_grid[0][s], vert_grid[0][next_s]])
    
    # Connect all adjacent levels with clean QUADS
    for l in range(len(vert_grid) - 1):
        r1 = vert_grid[l]
        r2 = vert_grid[l+1]
        for s in range(16):
            next_s = (s + 1) % 16
            # Quad: (r1[s], r2[s], r2[next_s], r1[next_s])
            bm.faces.new([r1[s], r2[s], r2[next_s], r1[next_s]])
            
    # Ensure all face normals are oriented outward
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    
    # Create the Head Mesh Object
    mesh_head = bpy.data.meshes.new("SK_Naruto_Genin_Head_A2")
    bm.to_mesh(mesh_head)
    bm.free()
    
    obj_head = bpy.data.objects.new("SK_Naruto_Genin_Head_A2", mesh_head)
    bpy.context.scene.collection.objects.link(obj_head)
    
    # Apply Smooth Shading
    for poly in mesh_head.polygons:
        poly.use_smooth = True
        
    print(f"Created Head Object: {len(mesh_head.vertices)} verts, {len(mesh_head.polygons)} polys")
    
    # -------------------------------------------------------------
    # 3. Build Detached Stylized Anime Ears (Independent Object)
    # -------------------------------------------------------------
    # The ears attach at Z = 118.0 to 123.5, X = +/- 8.2, Y = -1.0.
    # By making them a separate linked object 'SK_Naruto_Genin_Ears',
    # we can show the cranium silhouette COMPLETELY UNOBSTRUCTED as requested by the Art Director!
    
    bm_ear = bmesh.new()
    
    # Create Left Ear (X > 0)
    # Ear contour points (Helix rim, lobule, concha recess)
    ear_pts = [
        Vector((8.1, -1.0, 123.5)), # Superior root
        Vector((8.6, -1.4, 123.8)), # Superior helix
        Vector((9.1, -1.8, 123.2)), # Posterosuperior curve
        Vector((9.3, -2.0, 121.8)), # Posterior helix
        Vector((9.0, -1.8, 120.2)), # Posteroinferior helix
        Vector((8.5, -1.4, 118.5)), # Lobule (Ear lobe)
        Vector((8.0, -1.0, 118.0)), # Inferior root
        Vector((8.3, -1.3, 120.8)), # Concha bowl inner depth
        Vector((8.2, -1.1, 122.2)), # Antihelix fold
    ]
    v_ear = [bm_ear.verts.new(p) for p in ear_pts]
    
    # Faces for Left Ear
    bm_ear.faces.new([v_ear[0], v_ear[1], v_ear[8]])
    bm_ear.faces.new([v_ear[1], v_ear[2], v_ear[8]])
    bm_ear.faces.new([v_ear[2], v_ear[3], v_ear[7], v_ear[8]])
    bm_ear.faces.new([v_ear[3], v_ear[4], v_ear[7]])
    bm_ear.faces.new([v_ear[4], v_ear[5], v_ear[6], v_ear[7]])
    bm_ear.faces.new([v_ear[0], v_ear[8], v_ear[7], v_ear[6]])
    
    # Create Right Ear (Mirrored X < 0)
    v_ear_r = [bm_ear.verts.new(Vector((-p.x, p.y, p.z))) for p in ear_pts]
    bm_ear.faces.new([v_ear_r[0], v_ear_r[8], v_ear_r[1]])
    bm_ear.faces.new([v_ear_r[1], v_ear_r[8], v_ear_r[2]])
    bm_ear.faces.new([v_ear_r[2], v_ear_r[8], v_ear_r[7], v_ear_r[3]])
    bm_ear.faces.new([v_ear_r[3], v_ear_r[7], v_ear_r[4]])
    bm_ear.faces.new([v_ear_r[4], v_ear_r[7], v_ear_r[6], v_ear_r[5]])
    bm_ear.faces.new([v_ear_r[0], v_ear_r[6], v_ear_r[7], v_ear_r[8]])
    
    bmesh.ops.recalc_face_normals(bm_ear, faces=bm_ear.faces)
    
    mesh_ears = bpy.data.meshes.new("SK_Naruto_Genin_Ears")
    bm_ear.to_mesh(mesh_ears)
    bm_ear.free()
    
    obj_ears = bpy.data.objects.new("SK_Naruto_Genin_Ears", mesh_ears)
    bpy.context.scene.collection.objects.link(obj_ears)
    
    for poly in mesh_ears.polygons:
        poly.use_smooth = True
        
    # Parent ears to head
    obj_ears.parent = obj_head
    
    print(f"Created Ears Object: {len(mesh_ears.vertices)} verts, {len(mesh_ears.polygons)} polys")
    
    # -------------------------------------------------------------
    # 4. Save to Checkpoint A2 Working Blend File
    # -------------------------------------------------------------
    out_blend = "Content/SourceMeshes/SK_Naruto_Genin_DCC_02G_GateA_A2_Working.blend"
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    print(f"Saved Checkpoint A2 Working Blend: {out_blend}")
    
    return obj_head, obj_ears

if __name__ == "__main__":
    create_a2_designed_primary_head()
