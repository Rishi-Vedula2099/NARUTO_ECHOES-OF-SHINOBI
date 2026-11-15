import unreal

with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Scripts/check_skin_shader_out.txt", "w") as f:
    mi_skin = unreal.load_asset("/Game/Characters/Naruto/Materials/MI_Naruto_Skin")
    f.write(f"MI_Naruto_Skin:\n")
    for vp in mi_skin.vector_parameter_values:
        v = vp.parameter_value
        f.write(f"  Vector: {vp.parameter_info.name} = ({v.r:.3f}, {v.g:.3f}, {v.b:.3f}, {v.a:.3f})\n")
    for sp in mi_skin.scalar_parameter_values:
        f.write(f"  Scalar: {sp.parameter_info.name} = {sp.parameter_value}\n")
    for tp in mi_skin.texture_parameter_values:
        f.write(f"  Texture: {tp.parameter_info.name} = {tp.parameter_value.get_name() if tp.parameter_value else 'None'}\n")
