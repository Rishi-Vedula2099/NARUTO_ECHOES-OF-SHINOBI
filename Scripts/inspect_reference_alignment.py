import bpy
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def inspect_references():
    files = [
        "Ref_01_Front_Neutral_ModelSheet.jpg",
        "Ref_02_Side_Profile_ModelSheet.jpg",
        "Ref_03_Rear_Head_ModelSheet.jpg",
        "Ref_Pierrot_02_Hair_Headband_FullBody_Turnaround.jpg"
    ]
    for f in files:
        path = os.path.join(REF_DIR, f)
        if os.path.exists(path):
            img = bpy.data.images.load(path)
            print(f"File: {f} | Resolution: {img.size[0]} x {img.size[1]}")
        else:
            print(f"File: {f} NOT FOUND!")

if __name__ == "__main__":
    inspect_references()

