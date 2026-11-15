import bpy
import numpy as np
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def inspect_ref2():
    path = os.path.join(REF_DIR, "Ref_Pierrot_02_Hair_Headband_FullBody_Turnaround.jpg")
    img = bpy.data.images.load(path)
    w, h = img.size[0], img.size[1]
    print(f"Ref_Pierrot_02 is {w}x{h}")

if __name__ == "__main__":
    inspect_ref2()

