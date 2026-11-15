import re

def check_uasset(path):
    print("=== Checking:", path)
    with open(path, "rb") as f:
        data = f.read()
    for c in [b"SkeletalMesh", b"StaticMesh", b"Material", b"Skeleton"]:
        count = data.count(c)
        print(f"  Occurrences of {c.decode()}: {count}")

check_uasset(r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\Characters\Bosses\Zabuza\Meshes\SK_Zabuza_Executioner.uasset")
check_uasset(r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\Characters\Enemies\RogueNinja\Meshes\SK_RogueNinja_Melee.uasset")
check_uasset(r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\Characters\Enemies\RogueNinja\Meshes\SK_RogueNinja_Ranged.uasset")
check_uasset(r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\Characters\Naruto\Meshes\SK_Naruto_Genin_Rigged\SkeletalMeshes\SK_Naruto_Genin_Rigged.uasset")

