import unreal

paths = [
    "/Game/Materials/Master/M_AnimeCel_Textured_Master",
    "/Game/Characters/Naruto/Materials/MI_Naruto_Skin"
]
for p in paths:
    m = unreal.load_asset(p)
    if m:
        print(f"FOUND: {p} ({m.get_class().get_name()})")
        if isinstance(m, unreal.MaterialInstanceConstant):
            tps = m.texture_parameter_values
            print(f"  Texture params: {[tp.parameter_info.name for tp in tps]}")
            vps = m.vector_parameter_values
            print(f"  Vector params: {[vp.parameter_info.name for vp in vps]}")
    else:
        print(f"NOT FOUND: {p}")
