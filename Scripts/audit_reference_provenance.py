import os
import hashlib
import bpy

ref_dir = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\ReferenceFirst_Reconstruction\References"

def get_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()

print("=" * 80)
print("AUDIT OF CANONICAL REFERENCES IN REPOSITORY")
print("=" * 80)

files = sorted(os.listdir(ref_dir))
for f in files:
    full_path = os.path.join(ref_dir, f)
    if os.path.isfile(full_path) and f.lower().endswith(('.jpg', '.png', '.jpeg')):
        sha = get_sha256(full_path)
        size_bytes = os.path.getsize(full_path)
        img = bpy.data.images.load(full_path, check_existing=True)
        w, h = img.size[0], img.size[1]
        aspect = w / h if h != 0 else 0
        print(f"\nFilename: {f}")
        print(f"  Path: {full_path}")
        print(f"  SHA256: {sha}")
        print(f"  Size: {size_bytes:,} bytes")
        print(f"  Dimensions: {w} x {h} px (Aspect Ratio: {aspect:.4f})")

