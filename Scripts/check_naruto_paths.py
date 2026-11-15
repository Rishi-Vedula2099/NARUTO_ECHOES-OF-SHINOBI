import unreal

paths = [
    "/Game/Characters/Naruto/Meshes/SK_Naruto_Genin",
    "/Game/Characters/Naruto/Meshes/SK_Naruto_Genin_Rigged/SkeletalMeshes/SK_Naruto_Genin_Rigged",
    "/Game/Characters/Naruto/Meshes/SK_Naruto_Genin_Rigged/SkeletalMeshes/SK_Naruto_Genin",
]
for p in paths:
    obj = unreal.load_asset(p)
    if obj:
        print(f"FOUND: {p} -> Class={obj.get_class().get_name()} Name={obj.get_name()}")
        if isinstance(obj, unreal.SkeletalMesh):
            mats = obj.materials
            print(f"  Materials ({len(mats)}): {[m.material_slot_name for m in mats]}")
    else:
        print(f"NOT FOUND: {p}")
