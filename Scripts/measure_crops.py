import bpy
import numpy as np
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def measure_crops():
    front_path = os.path.join(REF_DIR, "Canon_Ref_01_Front_Neutral.png")
    side_path = os.path.join(REF_DIR, "Canon_Ref_02_Left_Profile.png")
    
    im_f = bpy.data.images.load(front_path)
    im_s = bpy.data.images.load(side_path)
    
    px_f = np.array(im_f.pixels[:], dtype=np.float32).reshape((im_f.size[1], im_f.size[0], 4))
    px_s = np.array(im_s.pixels[:], dtype=np.float32).reshape((im_s.size[1], im_s.size[0], 4))
    
    # In Blender image coordinates: Y=0 is bottom, Y=395 is top
    # Let's find horizontal line density across Y
    lines_f = (np.mean(px_f[:, :, :3], axis=2) < 0.75)
    lines_s = (np.mean(px_s[:, :, :3], axis=2) < 0.75)
    
    print("Front horizontal line counts:")
    y_counts_f = np.sum(lines_f, axis=1)
    y_counts_s = np.sum(lines_s, axis=1)
    
    # Find top of hair (first non-zero from top)
    top_hair_y = np.where(y_counts_f > 3)[0][-1]
    # Find bottom of collar (first non-zero from bottom)
    bot_collar_y = np.where(y_counts_f > 5)[0][0]
    
    print(f"Front Head: Bottom of collar at Y_px={bot_collar_y}, Top of hair at Y_px={top_hair_y}, Total drawn height={top_hair_y - bot_collar_y} px")
    
    top_hair_s = np.where(y_counts_s > 3)[0][-1]
    bot_collar_s = np.where(y_counts_s > 5)[0][0]
    print(f"Side Head: Bottom of collar at Y_px={bot_collar_s}, Top of hair at Y_px={top_hair_s}, Total drawn height={top_hair_s - bot_collar_s} px")

if __name__ == "__main__":
    measure_crops()

