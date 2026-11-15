import bpy
import numpy as np
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def analyze_settei():
    path = os.path.join(REF_DIR, "Canon_01_Pierrot_Head_Settei_Turnaround.jpg")
    img = bpy.data.images.load(path)
    w, h = img.size[0], img.size[1]
    
    # Extract pixels (w, h, 4)
    pixels = np.array(img.pixels[:], dtype=np.float32).reshape((h, w, 4))
    # Grayscale
    gray = np.mean(pixels[:, :, :3], axis=2)
    # Binary lines (drawing lines are dark < 0.8)
    lines = (gray < 0.85)
    
    # Save 3 crops from the top row (from Y=360 to 745 in Blender coords, i.e. top 385 pixels)
    # The top row has 4 figures:
    # 1. 3/4 front view: X approx 0 to 280
    # 2. Front neutral: X approx 280 to 520
    # 3. Left profile: X approx 520 to 760
    # 4. Rear view: X approx 760 to 1014
    
    y_min, y_max = 350, 745
    crop_h = y_max - y_min
    
    crops = [
        ("Canon_Ref_01_Front_Neutral.png", 280, 530),
        ("Canon_Ref_02_Left_Profile.png", 520, 765),
        ("Canon_Ref_03_Rear_Turnaround.png", 745, 990),
    ]
    
    for fname, x_min, x_max in crops:
        crop_w = x_max - x_min
        sub_px = pixels[y_min:y_max, x_min:x_max, :].copy()
        
        # Create new image in Blender
        new_img = bpy.data.images.new(fname, width=crop_w, height=crop_h, alpha=True)
        new_img.pixels = sub_px.flatten().tolist()
        out_path = os.path.join(REF_DIR, fname)
        new_img.filepath_raw = out_path
        new_img.file_format = 'PNG'
        new_img.save()
        print(f"Saved: {fname} ({crop_w} x {crop_h}) to {out_path}")

if __name__ == "__main__":
    analyze_settei()

