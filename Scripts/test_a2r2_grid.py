import bpy
import bmesh
import math
from mathutils import Vector, Euler

def create_a2r2_grid():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    # -------------------------------------------------------------------------
    # 18 Rows (0 to 17) x 9 Columns (0 to 8) for X >= 0
    # Col 0: Sagittal Anterior Midline (X = 0)
    # Col 1: Paramedian (Inner brow, nasal lateral wall, philtrum column)
    # Col 2: Mid-Eye (Pupil plane, infraorbital, mouth corner, mental crease)
    # Col 3: Outer-Eye / Malar Cheek Peak (Kishimoto 3/4 cheek curve, mid-jaw)
    # Col 4: Temple / Zygoma / Mandible Angle (gonion)
    # Col 5: Post-auricular / Mastoid
    # Col 6: Lateral Cranium (Parietal eminence, lateral neck)
    # Col 7: Postero-lateral Cranium (Lateral occiput, post-neck)
    # Col 8: Sagittal Posterior Midline (Occiput, inion, nape, X = 0)
    # -------------------------------------------------------------------------
    
    # Neck boundary target: 16 vertices, radius 5.2, center (0, -0.5, 104.0)
    neck_half = []
    for i in range(9):
        ang = i * (math.pi / 8.0)
        nx = 5.2 * math.sin(ang)
        ny = -0.5 + 5.2 * math.cos(ang)
        neck_half.append(Vector((nx, ny, 104.0)))

    # Define the 18 rows with anatomically sculpted positions for Col 0..8
    # Format: [Col 0, Col 1, Col 2, Col 3, Col 4, Col 5, Col 6, Col 7, Col 8]
    grid = []
    
    # Row 0: Cranial Apex Cap (Z = 133.50, slightly posterior to ear axis Y = -1.2)
    grid.append([
        Vector((0.0,  -0.6, 133.50)),
        Vector((0.6,  -0.7, 133.48)),
        Vector((1.1,  -0.9, 133.46)),
        Vector((1.3,  -1.2, 133.45)),
        Vector((1.2,  -1.6, 133.45)),
        Vector((0.9,  -1.9, 133.46)),
        Vector((0.6,  -2.1, 133.47)),
        Vector((0.3,  -2.2, 133.48)),
        Vector((0.0,  -2.3, 133.49)),
    ])
    
    # Row 1: Sub-Apex Cranium Vault (Z = 132.30)
    grid.append([
        Vector((0.0,   1.0, 132.30)),
        Vector((1.8,   0.6, 132.28)),
        Vector((3.4,  -0.2, 132.25)),
        Vector((4.5,  -1.2, 132.25)),
        Vector((4.4,  -2.6, 132.24)),
        Vector((3.6,  -4.0, 132.25)),
        Vector((2.6,  -5.0, 132.26)),
        Vector((1.4,  -5.6, 132.28)),
        Vector((0.0,  -5.9, 132.30)),
    ])
    
    # Row 2: Upper Cranium & Parietal Fullness (Z = 130.40)
    grid.append([
        Vector((0.0,   2.5, 130.40)),
        Vector((2.8,   2.1, 130.38)),
        Vector((5.2,   1.0, 130.35)),
        Vector((6.8,  -0.8, 130.35)),
        Vector((7.0,  -2.8, 130.32)),
        Vector((6.2,  -5.0, 130.33)),
        Vector((4.6,  -6.6, 130.35)),
        Vector((2.6,  -7.5, 130.38)),
        Vector((0.0,  -7.8, 130.40)),
    ])
    
    # Row 3: Hairline / Upper Forehead (Z = 128.20)
    # Broad forehead, wide temples
    grid.append([
        Vector((0.0,   3.8, 128.20)),
        Vector((3.2,   3.5, 128.18)),
        Vector((6.0,   2.4, 128.15)),
        Vector((7.8,   0.4, 128.15)),
        Vector((8.4,  -1.8, 128.10)),
        Vector((7.8,  -4.8, 128.12)),
        Vector((6.2,  -7.0, 128.15)),
        Vector((3.4,  -8.1, 128.18)),
        Vector((0.0,  -8.4, 128.20)),
    ])
    
    # Row 4: Mid-Forehead & Temple Curve (Z = 126.50)
    # Forehead incline: slopes back ~13 degrees
    grid.append([
        Vector((0.0,   4.3, 126.50)),
        Vector((3.4,   4.0, 126.48)),
        Vector((6.4,   2.8, 126.45)),
        Vector((8.2,   0.8, 126.42)),
        Vector((8.6,  -1.5, 126.40)),
        Vector((8.1,  -5.0, 126.42)),
        Vector((6.5,  -7.4, 126.45)),
        Vector((3.6,  -8.5, 126.48)),
        Vector((0.0,  -8.8, 126.50)),
    ])
    
    # Row 5: Glabella / Supraorbital Brow Shelf (Z = 125.00)
    # Brow shelf projects forward slightly, temple indents slightly
    grid.append([
        Vector((0.0,   4.65, 125.00)),
        Vector((3.5,   4.30, 124.98)),
        Vector((6.3,   3.00, 124.95)),
        Vector((8.0,   1.00, 124.92)),
        Vector((8.4,  -1.20, 124.90)),
        Vector((8.0,  -5.10, 124.92)),
        Vector((6.4,  -7.50, 124.95)),
        Vector((3.6,  -8.60, 124.98)),
        Vector((0.0,  -8.90, 125.00)), # Max posterior occiput depth (-8.9 cm)
    ])
    
    # Row 6: Nasion Depression & Upper Orbital Rim (Z = 123.60)
    # Nasion indents at midline (Y = 4.05), orbital socket forms concave shelf
    grid.append([
        Vector((0.0,   4.05, 123.60)), # Nasion depression
        Vector((2.4,   3.60, 123.60)), # Inner upper orbit (recessed)
        Vector((4.8,   3.30, 123.60)), # Mid upper orbit (recessed)
        Vector((6.8,   3.20, 123.60)), # Outer upper orbit / Zygoma transition
        Vector((8.2,  -0.50, 123.60)), # Temple / upper ear insertion
        Vector((8.0,  -4.80, 123.60)), # Post-auricular
        Vector((6.3,  -7.30, 123.60)), # Lateral occiput
        Vector((3.5,  -8.40, 123.60)),
        Vector((0.0,  -8.75, 123.60)),
    ])
    
    # Row 7: Eye Center / Recessed Orbital Bed (Z = 122.00)
    # Pupil plane: orbital bed is recessed (Y = 2.8 - 3.2), nose bridge emerges (Y = 4.8)
    grid.append([
        Vector((0.0,   4.85, 122.00)), # Rhinion (upper nasal bridge)
        Vector((2.0,   3.10, 122.00)), # Medial eye bed (recessed!)
        Vector((4.6,   2.90, 122.00)), # Center eye bed (recessed!)
        Vector((6.8,   3.30, 122.00)), # Lateral canthus / orbital rim
        Vector((8.3,  -0.20, 122.00)), # Zygomatic arch
        Vector((7.9,  -4.40, 122.00)), # Mastoid area
        Vector((6.1,  -7.00, 122.00)), # Lower occiput
        Vector((3.4,  -8.10, 122.00)),
        Vector((0.0,  -8.45, 122.00)),
    ])
    
    # Row 8: Infraorbital Margin & Nasal Dorsum (Z = 120.50)
    # Straight nasal bridge slope, lower eye rim
    grid.append([
        Vector((0.0,   5.75, 120.50)), # Nasal dorsum
        Vector((1.8,   3.80, 120.50)), # Maxilla / inner cheek
        Vector((4.5,   3.90, 120.50)), # Infraorbital cheek shelf
        Vector((7.2,   4.20, 120.50)), # Cheek bone emergence
        Vector((8.4,   0.00, 120.50)), # Zygomatic arch peak
        Vector((7.7,  -3.80, 120.50)), # Ear attachment mid
        Vector((5.8,  -6.40, 120.50)), # Lower cranial base
        Vector((3.2,  -7.50, 120.50)),
        Vector((0.0,  -7.90, 120.50)),
    ])
    
    # Row 9: Pronasale (Nose Tip) & Malar Cheek Fullness (Z = 118.80)
    # The signature Kishimoto anime cheek curve and perky nose tip!
    grid.append([
        Vector((0.0,   6.90, 118.80)), # Pronasale (perky acute nose tip)
        Vector((1.5,   5.10, 118.80)), # Alar base / nostril curve
        Vector((4.2,   4.70, 118.80)), # Mid-cheek fullness
        Vector((7.4,   4.85, 118.80)), # JUVENILE MALAR CHEEK PEAK (3/4 silhouette step!)
        Vector((8.1,   0.20, 118.80)), # Anterior to ear / jaw root
        Vector((7.2,  -3.00, 118.80)), # Below earlobe
        Vector((5.4,  -5.70, 118.80)), # Upper nuchal
        Vector((3.0,  -6.70, 118.80)),
        Vector((0.0,  -7.10, 118.80)),
    ])
    
    # Row 10: Subnasale / Upper Lip Base / Jaw Taper (Z = 117.20)
    # Columella cuts back cleanly, cheeks sweep toward mandible
    grid.append([
        Vector((0.0,   5.20, 117.20)), # Subnasale (clean cutback under nose)
        Vector((1.4,   4.80, 117.20)), # Lateral subnasale
        Vector((3.8,   4.70, 117.20)), # Lower cheek
        Vector((6.8,   4.30, 117.20)), # Cheek-to-jaw sweep
        Vector((7.6,  -0.50, 117.20)), # Gonion (Mandibular angle!)
        Vector((6.6,  -2.60, 117.20)), # Retro-mandibular groove
        Vector((5.0,  -5.00, 117.20)), # Upper nape
        Vector((2.8,  -6.00, 117.20)),
        Vector((0.0,  -6.30, 117.20)),
    ])
    
    # Row 11: Philtrum / Upper Lip Vermilion (Z = 115.80)
    # Expressive mouth width (corners at X = 3.2), upper lip contour
    grid.append([
        Vector((0.0,   5.35, 115.80)), # Labrale superius (upper lip peak)
        Vector((1.0,   5.25, 115.80)), # Cupid's bow crest
        Vector((3.2,   4.60, 115.80)), # Mouth corner (cheilion)
        Vector((5.8,   3.80, 115.80)), # Lower buccal cheek
        Vector((7.0,  -0.30, 115.80)), # Mandible ramus lower
        Vector((6.0,  -2.30, 115.80)), # Upper neck lateral
        Vector((4.6,  -4.40, 115.80)), # Nape lateral
        Vector((2.5,  -5.30, 115.80)),
        Vector((0.0,  -5.70, 115.80)),
    ])
    
    # Row 12: Stomion / Lower Lip Vermilion (Z = 114.60)
    # Mouth parting line indents, lower lip projects slightly
    grid.append([
        Vector((0.0,   5.15, 114.60)), # Lower lip peak
        Vector((1.0,   5.05, 114.60)), # Lower lip lateral
        Vector((2.8,   4.50, 114.60)), # Mouth commissure under
        Vector((5.0,   3.30, 114.60)), # Mid-jaw taper
        Vector((6.4,  -0.20, 114.60)), # Mandibular body
        Vector((5.6,  -2.00, 114.60)), # Upper lateral neck
        Vector((4.3,  -4.00, 114.60)), # Upper neck post
        Vector((2.4,  -4.90, 114.60)),
        Vector((0.0,  -5.30, 114.60)),
    ])
    
    # Row 13: Mental Sulcus & Mandibular Ridge (Z = 113.50)
    # Crease below lower lip indents, jawline defines clean planar edge
    grid.append([
        Vector((0.0,   4.55, 113.50)), # Mental sulcus depression
        Vector((1.2,   4.50, 113.50)), # Mental sulcus lateral
        Vector((2.6,   4.25, 113.50)), # Medial jaw ridge
        Vector((4.4,   2.80, 113.50)), # Mid-jaw ridge
        Vector((5.8,   0.00, 113.50)), # Posterior jaw ridge
        Vector((5.2,  -1.70, 113.50)), # Upper neck
        Vector((4.0,  -3.60, 113.50)),
        Vector((2.2,  -4.60, 113.50)),
        Vector((0.0,  -5.10, 113.50)),
    ])
    
    # Row 14: Juvenile Chin Pad (Pogonion) & Submandibular Ridge (Z = 112.40)
    # Rounded juvenile chin pad projecting forward (Y = 5.85, width X = +-2.2)
    grid.append([
        Vector((0.0,   5.85, 112.40)), # Pogonion (chin pad center)
        Vector((1.4,   5.60, 112.40)), # Chin pad body
        Vector((2.2,   4.90, 112.40)), # Chin pad lateral corner (width +-2.2)
        Vector((3.8,   2.40, 112.40)), # Submandibular ridge
        Vector((5.4,   0.10, 112.40)), # Jaw angle underside
        Vector((4.9,  -1.50, 112.40)), # Lateral neck
        Vector((3.8,  -3.30, 112.40)),
        Vector((2.1,  -4.30, 112.40)),
        Vector((0.0,  -4.90, 112.40)),
    ])
    
    # Row 15: Lower Chin (Gnathion) & Submental Sweep (Z = 111.00)
    # Under chin: cleanly sweeps backward toward the throat notch
    grid.append([
        Vector((0.0,   4.60, 111.00)), # Gnathion (chin under curve)
        Vector((1.3,   4.30, 111.00)), # Lower chin under
        Vector((2.2,   3.80, 111.00)), # Chin corner under
        Vector((3.6,   2.10, 111.00)), # Submandibular plane
        Vector((5.0,   0.20, 111.00)), # Throat-to-neck transition
        Vector((4.6,  -1.30, 111.00)), # Lateral neck
        Vector((3.6,  -3.00, 111.00)),
        Vector((2.0,  -4.00, 111.00)),
        Vector((0.0,  -4.80, 111.00)),
    ])
    
    # Row 16: Submental Throat Notch & Upper Neck Transition (Z = 108.50)
    # 115 degree submental angle: Y = 2.6 cleanly detaches jaw from throat!
    grid.append([
        Vector((0.0,   2.60, 108.50)), # Submental notch / hyoid angle!
        Vector((1.4,   2.70, 108.50)), # Anterior throat
        Vector((2.6,   2.40, 108.50)), # Anterolateral throat
        Vector((3.8,   1.50, 108.50)), # Lateral throat
        Vector((4.8,  -0.10, 108.50)), # Mid-lateral neck
        Vector((4.5,  -1.50, 108.50)), # Postero-lateral neck
        Vector((3.5,  -3.00, 108.50)), # Posterior neck
        Vector((1.9,  -4.20, 108.50)),
        Vector((0.0,  -5.00, 108.50)),
    ])
    
    # Row 17: Frozen 16-Vertex Neck Boundary Interface (Z = 104.000000)
    # Matches engineering contract to 6 decimal places!
    grid.append(neck_half)
    
    print(f"Total Rows: {len(grid)}, Columns per row: {len(grid[0])}")
    
    # Check key dimensions:
    apex = grid[0][0]
    chin = grid[14][0]
    nose = grid[9][0]
    malar = grid[9][3]
    occiput = grid[5][8]
    submental = grid[16][0]
    
    print(f"Apex Z: {apex.z:.2f}, Y: {apex.y:.2f}")
    print(f"Chin Z: {chin.z:.2f}, Y: {chin.y:.2f}")
    print(f"Cranium Bone Height (Apex - Chin): {apex.z - chin.z:.2f} cm (Target: 21.10 cm)")
    print(f"Nose Tip Z: {nose.z:.2f}, Y: {nose.y:.2f} (Target Y: +6.8 to +7.0)")
    print(f"Malar Cheek Peak X: {malar.x:.2f}, Y: {malar.y:.2f}, Z: {malar.z:.2f}")
    print(f"Max Occiput Depth Y: {occiput.y:.2f} (Target Y: -8.90 cm)")
    print(f"Submental Notch Y: {submental.y:.2f}, Z: {submental.z:.2f}")
    
    # Trigonometric Angles:
    # 1. Forehead angle: from Glabella Row 5 (0, 4.65, 125.0) to Hairline Row 3 (0, 3.8, 128.2)
    dz_fh = grid[3][0].z - grid[5][0].z # 3.2 cm
    dy_fh = grid[5][0].y - grid[3][0].y # 0.85 cm
    fh_angle = math.degrees(math.atan2(dy_fh, dz_fh))
    print(f"Forehead Incline Angle relative to vertical: {fh_angle:.2f} deg (Target: ~13 deg)")
    
    # 2. Nose bridge angle: from Nasion Row 6 (0, 4.05, 123.6) to Pronasale Row 9 (0, 6.90, 118.8)
    dz_nose = grid[6][0].z - grid[9][0].z # 4.8 cm
    dy_nose = grid[9][0].y - grid[6][0].y # 2.85 cm
    nose_angle_vert = math.degrees(math.atan2(dy_nose, dz_nose))
    nose_angle_horiz = math.degrees(math.atan2(dz_nose, dy_nose))
    print(f"Nose Bridge Angle relative to vertical: {nose_angle_vert:.2f} deg, relative to horizontal: {nose_angle_horiz:.2f} deg")
    
    # 3. Submental angle: from Pogonion Row 14 (0, 5.85, 112.4) to Submental Row 16 (0, 2.60, 108.5) to Neck Row 17 (0, 4.70, 104.0)
    v_chin_sub = Vector((0.0, grid[16][0].y - grid[14][0].y, grid[16][0].z - grid[14][0].z))
    v_sub_neck = Vector((0.0, grid[17][0].y - grid[16][0].y, grid[17][0].z - grid[16][0].z))
    sub_angle = 180.0 - math.degrees(v_chin_sub.angle(v_sub_neck))
    print(f"Submental Interior Angle: {sub_angle:.2f} deg (Target: ~115 deg)")

if __name__ == "__main__":
    create_a2r2_grid()

