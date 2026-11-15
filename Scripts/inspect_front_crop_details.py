import bpy
import numpy as np
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def inspect_front_crop_details():
    f_path = os.path.join(REF_DIR, "Canon_Ref_01_Front_Neutral.png")
    im_f = bpy.data.images.load(f_path)
    px_f = np.array(im_f.pixels[:], dtype=np.float32).reshape((im_f.size[1], im_f.size[0], 4))
    gray_f = np.mean(px_f[:, :, :3], axis=2)
    dark_f = (gray_f < 0.70)
    
    # At Eye level (Z approx 122 cm -> Y_px approx 165):
    y_eye = 165
    xs_e = np.where(dark_f[y_eye, :])[0]
    print(f"At Eye level (Y_px={y_eye}): X_min={np.min(xs_e)}, X_max={np.max(xs_e)}, Center={(np.min(xs_e)+np.max(xs_e))/2:.1f}")
    
    # At Cheek level (Z approx 118 cm -> Y_px approx 135):
    y_chk = 135
    xs_c = np.where(dark_f[y_chk, :])[0]
    print(f"At Cheek level (Y_px={y_chk}): X_min={np.min(xs_c)}, X_max={np.max(xs_c)}, Center={(np.min(xs_c)+np.max(xs_c))/2:.1f}")
    
    # At Chin level (Z approx 113 cm -> Y_px approx 95):
    y_chin = 95
    xs_ch = np.where(dark_f[y_chin, :])[0]
    print(f"At Chin level (Y_px={y_chin}): X_min={np.min(xs_ch)}, X_max={np.max(xs_ch)}, Center={(np.min(xs_ch)+np.max(xs_ch))/2:.1f}")
    
    # Centerline of front face
    center_x = (np.min(xs_e) + np.max(xs_e)) / 2.0
    print(f"Front Centerline X_px = {center_x:.1f}")
    
    # Widths relative to center:
    ear_w_px = (np.max(xs_e) - np.min(xs_e))
    cheek_w_px = (np.max(xs_c) - np.min(xs_c))
    chin_w_px = (np.max(xs_ch) - np.min(xs_ch))
    scale = 37.0 / 365.0
    print(f"Ear-to-Ear Drawn Width: {ear_w_px} px = {ear_w_px * scale:.2f} cm")
    print(f"Cheek Drawn Width: {cheek_w_px} px = {cheek_w_px * scale:.2f} cm")
    print(f"Chin Drawn Width: {chin_w_px} px = {chin_w_px * scale:.2f} cm")

if __name__ == "__main__":
    inspect_front_crop_details()

