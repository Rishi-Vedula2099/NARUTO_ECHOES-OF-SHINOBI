import unreal

output = []
output.append("=== BINDING PRODUCTION TEXTURES TO MATERIAL INSTANCES ===")

# 1. Load Textures
t_face = unreal.load_asset("/Game/Characters/Naruto/Textures/T_Naruto_Face_D")
t_hb   = unreal.load_asset("/Game/Characters/Naruto/Textures/T_Naruto_Headband_D")
t_emb  = unreal.load_asset("/Game/Characters/Naruto/Textures/T_Naruto_Emblem_D")

# 2. Bind Face Texture to MI_Naruto_Skin
mi_skin = unreal.load_asset("/Game/Characters/Naruto/Materials/MI_Naruto_Skin")
if mi_skin and t_face:
    unreal.MaterialEditingLibrary.set_material_instance_texture_parameter_value(mi_skin, "DiffuseTexture", t_face)
    unreal.MaterialEditingLibrary.set_material_instance_scalar_parameter_value(mi_skin, "EmissiveIntensity", 0.0)
    unreal.MaterialEditingLibrary.set_material_instance_scalar_parameter_value(mi_skin, "RimLightIntensity", 0.20)
    unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(mi_skin, "BaseColor", unreal.LinearColor(1.0, 1.0, 1.0, 1.0))
    output.append("SUCCESS: Bound T_Naruto_Face_D to MI_Naruto_Skin (Emissive=0.0, Rim=0.20)")

# 3. Bind Headband Texture to MI_Naruto_Metal
mi_metal = unreal.load_asset("/Game/Characters/Naruto/Materials/MI_Naruto_Metal")
if mi_metal and t_hb:
    unreal.MaterialEditingLibrary.set_material_instance_texture_parameter_value(mi_metal, "DiffuseTexture", t_hb)
    unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(mi_metal, "BaseColor", unreal.LinearColor(1.0, 1.0, 1.0, 1.0))
    output.append("SUCCESS: Bound T_Naruto_Headband_D to MI_Naruto_Metal")

# 4. Bind Emblem Texture to MI_Naruto_Emblem
mi_emb = unreal.load_asset("/Game/Characters/Naruto/Materials/MI_Naruto_Emblem")
if mi_emb and t_emb:
    unreal.MaterialEditingLibrary.set_material_instance_texture_parameter_value(mi_emb, "DiffuseTexture", t_emb)
    unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(mi_emb, "BaseColor", unreal.LinearColor(1.0, 1.0, 1.0, 1.0))
    output.append("SUCCESS: Bound T_Naruto_Emblem_D to MI_Naruto_Emblem")

unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
output.append("Saved all modified material instances.")

with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Scripts/bind_textures_out.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(output))
unreal.log("Material binding complete.")
