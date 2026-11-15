import os
import shutil

ref_first_dir = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"
os.makedirs(ref_first_dir, exist_ok=True)

user_up = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd\.user_uploaded"
old_ref = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\Naruto_Genin_Head_Revision"

copy_map = [
    (os.path.join(user_up, "media_1793867845214_2e353a12.jpg"), os.path.join(ref_first_dir, "Ref_Pierrot_01_Color_Palette_Turnaround_Master.jpg")),
    (os.path.join(user_up, "media_1793867861744_0703c390.jpg"), os.path.join(ref_first_dir, "Ref_Pierrot_02_Hair_Headband_FullBody_Turnaround.jpg")),
    (os.path.join(old_ref, "Ref_Naruto_Genin_Front_Neutral.jpg"), os.path.join(ref_first_dir, "Ref_01_Front_Neutral_ModelSheet.jpg")),
    (os.path.join(old_ref, "Ref_Naruto_Genin_True_Profile.jpg"), os.path.join(ref_first_dir, "Ref_02_Side_Profile_ModelSheet.jpg")),
    (os.path.join(old_ref, "Ref_Naruto_Genin_True_Rear.jpg"), os.path.join(ref_first_dir, "Ref_03_Rear_Head_ModelSheet.jpg")),
    (os.path.join(old_ref, "Ref_Naruto_Genin_Front_Smirk.jpg"), os.path.join(ref_first_dir, "Ref_04_Front_Smirk_ModelSheet.jpg")),
    (os.path.join(old_ref, "Ref_Naruto_Canon_Settei_Turnaround.jpg"), os.path.join(ref_first_dir, "Ref_05_Kishimoto_Canon_Turnaround.jpg")),
    (os.path.join(old_ref, "References", "Ref_Profile_LineArt.jpg"), os.path.join(ref_first_dir, "Ref_06_Pierrot_Profile_LineArt.jpg")),
    (os.path.join(old_ref, "References", "Ref_Naruto_Storm_3D_Production.jpg"), os.path.join(ref_first_dir, "Ref_07_Storm_Connections_3D_Production.jpg")),
    (os.path.join(old_ref, "References", "Ref_Headband_Closeup.jpg"), os.path.join(ref_first_dir, "Ref_08_Headband_Accessory_Detail.jpg")),
]

print("Copying references to dedicated Reference-First repository...")
for src, dst in copy_map:
    if os.path.exists(src):
        shutil.copyfile(src, dst)
        print(f"Copied: {os.path.basename(dst)} ({os.path.getsize(dst):,} bytes)")
    else:
        print(f"SOURCE NOT FOUND: {src}")

print("\nAll files in reference directory:")
for f in sorted(os.listdir(ref_first_dir)):
    full = os.path.join(ref_first_dir, f)
    print(f"  {f}: {os.path.getsize(full):,} bytes")

