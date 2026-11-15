import bpy
import numpy as np
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def inspect_side_crop_details():
    s_path = os.path.join(REF_DIR, "Canon_Ref_02_Left_Profile.png")
    im_s = bpy.data.images.load(s_path)
    px_s = np.array(im_s.pixels[:], dtype=np.float32).reshape((im_s.size[1], im_s.size[0], 4))
    gray_s = np.mean(px_s[:, :, :3], axis=2)
    dark_s = (gray_s < 0.70)
    
    # At ear level (Z approx 120 cm -> Y_px approx 155):
    # Where are the dark lines across X?
    y_ear = 155
    xs = np.where(dark_s[y_ear, :])[0]
    print(f"At Ear level (Y_px={y_ear}): dark pixels at X={xs}")
    
    # At chin/throat level (Z approx 110 cm -> Y_px approx 60):
    y_throat = 60
    xs_t = np.where(dark_s[y_throat, :])[0]
    print(f"At Collar/Throat level (Y_px={y_throat}): dark pixels at X={xs_t}")
    
    # At crown level (Z approx 135 cm -> Y_px approx 300):
    y_crown = 300
    xs_c = np.where(dark_s[y_crown, :])[0]
    print(f"At Upper Hair level (Y_px={y_crown}): dark pixels at X={xs_c}")

if __name__ == "__main__":
    inspect_side_crop_details()

