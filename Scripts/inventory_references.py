import bpy
import os

user_up = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd\.user_uploaded"
ref_dir = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\Naruto_Genin_Head_Revision"

images_to_check = [
    ("User_Upload_01_Color_Turnaround", os.path.join(user_up, "media_1793867845214_2e353a12.jpg")),
    ("User_Upload_02_FullBody_Turnaround", os.path.join(user_up, "media_1793867861744_0703c390.jpg")),
    ("Ref_Canon_Settei_Turnaround", os.path.join(ref_dir, "Ref_Naruto_Canon_Settei_Turnaround.jpg")),
    ("Ref_Front_Neutral", os.path.join(ref_dir, "Ref_Naruto_Genin_Front_Neutral.jpg")),
    ("Ref_True_Profile", os.path.join(ref_dir, "Ref_Naruto_Genin_True_Profile.jpg")),
    ("Ref_True_Rear", os.path.join(ref_dir, "Ref_Naruto_Genin_True_Rear.jpg")),
    ("Ref_Front_Smirk", os.path.join(ref_dir, "Ref_Naruto_Genin_Front_Smirk.jpg")),
    ("Ref_3D_Profile", os.path.join(ref_dir, "Ref_Naruto_Genin_Canon_3D_Profile.jpg")),
    ("Ref_Profile_LineArt", os.path.join(ref_dir, "References", "Ref_Profile_LineArt.jpg")),
    ("Ref_Storm_3D", os.path.join(ref_dir, "References", "Ref_Naruto_Storm_3D_Production.jpg")),
]

print("=== CANONICAL REFERENCE IMAGE INVENTORY ===")
for name, path in images_to_check:
    if os.path.exists(path):
        size_bytes = os.path.getsize(path)
        img = bpy.data.images.load(path, check_existing=True)
        print(f"[{name}]")
        print(f"  Path: {path}")
        print(f"  Dimensions: {img.size[0]} x {img.size[1]} px | File Size: {size_bytes:,} bytes")
    else:
        print(f"[{name}] MISSING: {path}")

