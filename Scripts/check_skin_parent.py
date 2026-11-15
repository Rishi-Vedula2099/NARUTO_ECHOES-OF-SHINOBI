import unreal

with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Scripts/check_skin_parent_out.txt", "w") as f:
    for name in ["MI_Naruto_Skin", "MI_Naruto_Metal", "MI_Naruto_Emblem"]:
        mi = unreal.load_asset(f"/Game/Characters/Naruto/Materials/{name}")
        if mi:
            f.write(f"=== {name} ===\n")
            f.write(f"  Parent: {mi.parent.get_path_name() if mi.parent else 'None'}\n")
            tps = mi.texture_parameter_values
            f.write(f"  Texture params ({len(tps)}): {[tp.parameter_info.name for tp in tps]}\n")
            sps = mi.scalar_parameter_values
            f.write(f"  Scalar params ({len(sps)}): {[sp.parameter_info.name for sp in sps]}\n")
            vps = mi.vector_parameter_values
            f.write(f"  Vector params ({len(vps)}): {[vp.parameter_info.name for vp in vps]}\n")
