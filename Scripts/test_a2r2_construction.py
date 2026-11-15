import bpy
import bmesh
import math
from mathutils import Vector, Matrix

def build_a2r2_head():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    # -------------------------------------------------------------
    # Anime Head Construction for Naruto Genin (Gate A - A2R2)
    # Built as a bilateral quad cage matching canonical Settei
    # -------------------------------------------------------------
    
    # We define a half-head (X >= 0) with clean quad topology,
    # then mirror it across X = 0.
    
    bm = bmesh.new()
    
    # Grid of key anatomical vertices:
    # Column 0: Midline (X = 0)
    # Column 1: Paramedian / Inner eye / Philtrum / Bridge
    # Column 2: Mid-eye / Nasolabial / Mental tubercle
    # Column 3: Outer eye / Malar cheek / Chin corner
    # Column 4: Temple / Zygoma / Jaw corner (gonion)
    # Column 5: Anterior Ear / Mastoid
    # Column 6: Lateral Cranium / Lateral Neck
    # Column 7: Posterior Lateral Cranium / Post-neck
    # Column 8: Posterior Midline (X = 0)
    
    # Rows from Apex (Row 0) down to Neck (Row 14):
    # Row 0: Apex (Z = 133.5)
    # Row 1: Upper Cranium (Z = 132.0)
    # Row 2: Mid Cranium (Z = 130.0)
    # Row 3: Hairline / Upper Forehead (Z = 127.8)
    # Row 4: Brow Ridge / Supraorbital (Z = 125.2)
    # Row 5: Nasion / Upper Eye (Z = 123.6)
    # Row 6: Pupil / Eye Center / Upper Cheek (Z = 121.8)
    # Row 7: Lower Eye / Mid-Cheek / Rhinion (Z = 120.2)
    # Row 8: Pronasale (Nose Tip) / Malar Fullness (Z = 118.8)
    # Row 9: Subnasale / Upper Cheek Taper (Z = 117.2)
    # Row 10: Philtrum / Upper Lip / Mandible Angle (Z = 115.8)
    # Row 11: Stomion / Lower Lip / Jaw Ridge (Z = 114.6)
    # Row 12: Mental Sulcus / Chin Upper (Z = 113.5)
    # Row 13: Chin Pad (Pogonion) / Jaw Under (Z = 112.4)
    # Row 14: Gnathion / Submental Notch (Z = 110.5)
    # Row 15: Upper Throat / Nape (Z = 107.5)
    # Row 16: Frozen Neck Ring (Z = 104.0)
    
    # Let's inspect the frozen neck ring coordinates (16 vertices):
    # Sector indices 0..8 for X >= 0:
    # ang = i * 2*pi / 16
    # X = 5.2 * sin(ang), Y = -0.5 + 5.2 * cos(ang), Z = 104.0
    neck_verts = []
    for i in range(9): # 0 (anterior midline) to 8 (posterior midline)
        ang = i * (math.pi / 8.0)
        nx = 5.2 * math.sin(ang)
        ny = -0.5 + 5.2 * math.cos(ang)
        neck_verts.append((nx, ny, 104.0))
        
    print("Neck frozen 9 half-points (Z=104.0):")
    for idx, pt in enumerate(neck_verts):
        print(f"  Col {idx}: X={pt[0]:.4f}, Y={pt[1]:.4f}")

if __name__ == "__main__":
    build_a2r2_head()

