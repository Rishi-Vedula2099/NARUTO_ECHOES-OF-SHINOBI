import bpy
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

for fn in os.listdir(REF_DIR):
    if fn.endswith('.jpg'):
        p = os.path.join(REF_DIR, fn)
        img = bpy.data.images.load(p)
        print(f"{fn:50} | {img.size[0]:4} x {img.size[1]:4}")

