import unreal

mat = unreal.load_asset("/Game/Art/Materials/AnimeCel/M_AnimeCel_Master")
if not mat:
    mat = unreal.load_asset("/Game/Characters/Naruto/Materials/MI_Naruto_Skin")

if mat:
    print(f"Loaded: {mat.get_name()} ({mat.get_class().get_name()})")
    if isinstance(mat, unreal.MaterialInstanceConstant):
        tps = mat.texture_parameter_values
        print(f"Texture parameters ({len(tps)}):")
        for tp in tps:
            print(f"  {tp.parameter_info.name} = {tp.parameter_value.get_name() if tp.parameter_value else 'None'}")
        sps = mat.scalar_parameter_values
        print(f"Scalar parameters ({len(sps)}):")
        for sp in sps:
            print(f"  {sp.parameter_info.name} = {sp.parameter_value}")
        vps = mat.vector_parameter_values
        print(f"Vector parameters ({len(vps)}):")
        for vp in vps:
            print(f"  {vp.parameter_info.name} = {vp.parameter_value}")
