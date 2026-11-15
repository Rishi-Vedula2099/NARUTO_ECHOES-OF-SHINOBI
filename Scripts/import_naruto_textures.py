import unreal

output = []
output.append("=== IMPORTING PRODUCTION TEXTURES INTO UNREAL ENGINE 5.8 ===")

at = unreal.AssetToolsHelpers.get_asset_tools()

tex_files = [
    ("T_Naruto_Face_D", "C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Content/Characters/Naruto/Textures/T_Naruto_Face_D.tga"),
    ("T_Naruto_Headband_D", "C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Content/Characters/Naruto/Textures/T_Naruto_Headband_D.tga"),
    ("T_Naruto_Emblem_D", "C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Content/Characters/Naruto/Textures/T_Naruto_Emblem_D.tga"),
]

tasks = []
for name, fpath in tex_files:
    task = unreal.AssetImportTask()
    task.filename = fpath
    task.destination_path = "/Game/Characters/Naruto/Textures"
    task.destination_name = name
    task.replace_existing = True
    task.automated = True
    task.save = True
    tasks.append(task)

at.import_asset_tasks(tasks)

for name, fpath in tex_files:
    asset_path = f"/Game/Characters/Naruto/Textures/{name}"
    tex_obj = unreal.load_asset(asset_path)
    if tex_obj:
        output.append(f"SUCCESS: Loaded {asset_path} -> Class={tex_obj.get_class().get_name()} Size=({tex_obj.blueprint_get_size_x()}x{tex_obj.blueprint_get_size_y()})")
    else:
        output.append(f"FAILURE: Could not load {asset_path}")

with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Scripts/import_textures_out.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(output))
unreal.log("Texture import script completed.")
