import bpy
import numpy as np
import os

REF_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def inspect_turnaround():
    path = os.path.join(REF_DIR, "Ref_Pierrot_02_Hair_Headband_FullBody_Turnaround.jpg")
    img = bpy.data.images.load(path)
    w, h = img.size[0], img.size[1]
    pixels = np.array(img.pixels[:]).reshape((h, w, 4))
    print(f"Turnaround Image: {w}x{h}")
    # Print average brightness across horizontal bands to locate drawing rows
    row_means = np.mean(pixels[:, :, :3], axis=(1, 2))
    print(f"Overall mean brightness: {np.mean(row_means):.3f}")

if __name__ == "__main__":
    inspect_turnaround()

