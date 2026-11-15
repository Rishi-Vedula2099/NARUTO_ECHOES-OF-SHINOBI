import bpy
import numpy as np
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def trace_profile_contour():
    s_path = os.path.join(REF_DIR, "Canon_Ref_02_Left_Profile.png")
    im_s = bpy.data.images.load(s_path)
    px_s = np.array(im_s.pixels[:], dtype=np.float32).reshape((im_s.size[1], im_s.size[0], 4))
    
    gray_s = np.mean(px_s[:, :, :3], axis=2)
    dark_s = (gray_s < 0.70)
    
    # Collar base is at Y_px = 0 -> Z = 104.0 cm
    # Ear axis is approximately at X_px = 105 -> Y_world = -0.5 cm
    scale_cm_per_px = 37.0 / 365.0 # ~0.10137 cm/px
    z_base = 104.0
    ear_x_px = 105.0
    
    print("\n--- MEASURED PROFILE CONTOUR POINTS (Z, Y_world) ---")
    key_y_px = [
        ("Collar_Bottom", 0),
        ("Collar_Bulge", 35),
        ("Collar_Top", 70),
        ("Throat_Creep", 75),
        ("Submental_Crease", 82),
        ("Chin_Bottom_Gnathion", 85),
        ("Chin_Front_Pogonion", 95),
        ("Labiomental_Sulcus", 104),
        ("Lower_Lip", 112),
        ("Stomion_Fissure", 115),
        ("Upper_Lip", 120),
        ("Subnasale", 126),
        ("Pronasale_Nose_Tip", 136),
        ("Nasal_Bridge_Mid", 155),
        ("Nasion_Notch", 175),
        ("Brow_Glabella", 195),
        ("Headband_Plate_Bottom", 198),
        ("Headband_Plate_Mid", 215),
        ("Headband_Plate_Top", 233),
        ("Front_Bang_Overhang", 240),
        ("Crown_Hair_Apex", 365),
    ]
    
    for name, yp in key_y_px:
        z_world = z_base + (yp * scale_cm_per_px)
        # Find anterior x_px (looking right)
        row = dark_s[yp, :]
        xs = np.where(row)[0]
        if len(xs) > 0:
            x_ant = np.max(xs)
            y_world = -0.5 + (x_ant - ear_x_px) * scale_cm_per_px
            print(f"{name:25} | Y_px={yp:3} -> Z={z_world:6.2f} cm | X_px={x_ant:3} -> Y_world={y_world:6.2f} cm")

if __name__ == "__main__":
    trace_profile_contour()

