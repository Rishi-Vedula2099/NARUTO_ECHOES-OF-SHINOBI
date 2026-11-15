import unreal

mat_paths = [
    "/Game/Characters/Naruto/Materials/MI_Naruto_Skin",
    "/Game/Characters/Naruto/Materials/MI_Naruto_Navy",
    "/Game/Characters/Naruto/Materials/MI_Naruto_Hair",
    "/Game/Characters/Naruto/Materials/MI_Naruto_Collar",
    "/Game/Characters/Naruto/Materials/MI_Naruto_Tracksuit",
    "/Game/Characters/Naruto/Materials/MI_Naruto_Emblem",
    "/Game/Characters/Naruto/Materials/MI_Naruto_Metal",
]

out_lines = []
for p in mat_paths:
    m = unreal.load_asset(p)
    if not m:
        out_lines.append(f"{p}: FAILED TO LOAD")
        continue
    out_lines.append(f"=== {m.get_name()} ({m.get_class().get_name()}) ===")
    if isinstance(m, unreal.MaterialInstance):
        for vp in m.vector_parameter_values:
            v = vp.parameter_value
            out_lines.append(f"  Vector {vp.parameter_info.name} = ({v.r:.3f}, {v.g:.3f}, {v.b:.3f})")
        for sp in m.scalar_parameter_values:
            out_lines.append(f"  Scalar {sp.parameter_info.name} = {sp.parameter_value:.3f}")
        for tp in m.texture_parameter_values:
            tex_name = tp.parameter_value.get_name() if tp.parameter_value else 'None'
            out_lines.append(f"  Texture {tp.parameter_info.name} = {tex_name}")

with open(r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Scripts\all_naruto_materials_inspect.txt", "w") as f:
    f.write("\n".join(out_lines) + "\n")
print("Done inspecting Naruto materials.")

