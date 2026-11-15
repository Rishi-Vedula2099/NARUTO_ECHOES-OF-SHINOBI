import bpy
import numpy as np
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def find_feature_levels():
    f_path = os.path.join(REF_DIR, "Canon_Ref_01_Front_Neutral.png")
    s_path = os.path.join(REF_DIR, "Canon_Ref_02_Left_Profile.png")
    
    im_f = bpy.data.images.load(f_path)
    im_s = bpy.data.images.load(s_path)
    
    px_f = np.array(im_f.pixels[:], dtype=np.float32).reshape((im_f.size[1], im_f.size[0], 4))
    px_s = np.array(im_s.pixels[:], dtype=np.float32).reshape((im_s.size[1], im_s.size[0], 4))
    
    # Collar: Y approx 0 to 75
    # Chin: Y approx 85
    # Mouth: Y approx 108
    # Nose: Y approx 135
    # Eyes: Y approx 165
    # Eyebrows: Y approx 190
    # Headband Metal Plate: Y approx 200 to 240
    # Hair Clumps Top: Y approx 365
    
    print("Profile anterior silhouette (front-most contour per Y):")
    # In side view, finding the right-most dark pixel per Y line gives the anterior profile contour!
    gray_s = np.mean(px_s[:, :, :3], axis=2)
    dark_s = (gray_s < 0.75)
    
    profile_contour = []
    for y in range(0, 370, 5):
        xs = np.where(dark_s[y, :])[0]
        if len(xs) > 0:
            x_ant = np.max(xs) # front-most (character faces right or left?)
            x_post = np.min(xs)
            profile_contour.append((y, x_ant, x_post))
            
    print(f"Sample profile points (Y, X_ant, X_post): {len(profile_contour)} levels")
    # Character in Canon_Ref_02 faces left or right? Let's check where the nose is!
    # In settei, profile usually faces left or right. Let's find max X or min X!
    sample_y = 135 # Nose level
    xs = np.where(dark_s[sample_y, :])[0]
    print(f"At nose level (Y={sample_y}): X_min={np.min(xs)}, X_max={np.max(xs)}, Center={np.mean(xs):.1f}")
    
    # Front character horizontal center
    gray_f = np.mean(px_f[:, :, :3], axis=2)
    dark_f = (gray_f < 0.75)
    xs_f = np.where(dark_f[sample_y, :])[0]
    print(f"Front at nose level (Y={sample_y}): X_min={np.min(xs_f)}, X_max={np.max(xs_f)}, Center={np.mean(xs_f):.1f}")

if __name__ == "__main__":
    find_feature_levels()

