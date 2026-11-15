import bpy
import numpy as np
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def crop_heads_from_canon_settei():
    path = os.path.join(REF_DIR, "Canon_01_Pierrot_Head_Settei_Turnaround.jpg")
    img = bpy.data.images.load(path)
    w, h = img.size[0], img.size[1]
    # In Blender, pixels are stored as 1D array of float RGBA from bottom-left to top-right
    # Let's inspect coordinates
    print(f"Canon Settei loaded: {w} x {h}")
    # The top row of heads is located approximately in Y_from_top: 0 to 380 px.
    # In Blender coordinate system (Y=0 at bottom, Y=h at top):
    # Top row is Z: h - 380 to h
    print(f"Top row range in Blender image coords: Y={h-380} to {h}")

if __name__ == "__main__":
    crop_heads_from_canon_settei()

