"""
NARUTO: ECHOES OF SHINOBI
Import Refined Teuchi NPC, Ramen Tabletop Props, Sasuke Genin, & Kakashi Jonin
=============================================================================
"""

import unreal
import os

out_log = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Scripts\import_roster_props_result.txt"
lines = []

EAL = unreal.EditorAssetLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()
MEL = unreal.MaterialEditingLibrary

lines.append("=== IMPORTING TEUCHI, RAMEN PROPS, SASUKE, AND KAKASHI ===")

SRC_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\SourceMeshes"

# 1. Master Material
master_mat = EAL.load_asset("/Game/Materials/Master/M_AnimeCel_Master")

def create_or_load_mi(name, folder, base_color, rough=0.75, spec=0.1):
    pkg = f"{folder}/{name}"
    mi = EAL.load_asset(pkg)
    if not mi:
        EAL.make_directory(folder)
        factory = unreal.MaterialInstanceConstantFactoryNew()
        mi = AT.create_asset(name, folder, unreal.MaterialInstanceConstant, factory)
    if mi and master_mat:
        MEL.set_material_instance_parent(mi, master_mat)
        MEL.set_material_instance_vector_parameter_value(mi, "BaseColor", unreal.LinearColor(*base_color))
        MEL.set_material_instance_scalar_parameter_value(mi, "Roughness", rough)
        MEL.set_material_instance_scalar_parameter_value(mi, "Specular", spec)
        MEL.update_material_instance(mi)
        EAL.save_asset(pkg)
    return mi

# Create specific material instances
mi_white = create_or_load_mi("MI_Cloth_White", "/Game/Materials/Common", (0.95, 0.95, 0.95, 1.0))
mi_blue_tunic = create_or_load_mi("MI_Sasuke_BlueTunic", "/Game/Characters/Sasuke/Materials", (0.05, 0.18, 0.55, 1.0))
mi_green_vest = create_or_load_mi("MI_Kakashi_GreenVest", "/Game/Characters/Kakashi/Materials", (0.15, 0.32, 0.16, 1.0))
mi_silver_hair = create_or_load_mi("MI_Kakashi_SilverHair", "/Game/Characters/Kakashi/Materials", (0.85, 0.88, 0.92, 1.0), rough=0.5)
mi_broth = create_or_load_mi("MI_Prop_Ramen_Broth", "/Game/Environment/Konoha/Props/Materials", (0.85, 0.55, 0.18, 1.0), rough=0.2, spec=0.8)
mi_ceramic = create_or_load_mi("MI_Prop_Ramen_Ceramic", "/Game/Environment/Konoha/Props/Materials", (0.92, 0.92, 0.90, 1.0), rough=0.3, spec=0.6)
mi_wood = EAL.load_asset("/Game/Environment/Konoha/Buildings/Materials/MI_Bld_Ichiraku_Wood")
mi_skin = EAL.load_asset("/Game/Characters/Naruto/Materials/MI_Naruto_Skin")
mi_navy = EAL.load_asset("/Game/Characters/Naruto/Materials/MI_Naruto_Navy")
mi_metal = EAL.load_asset("/Game/Characters/Naruto/Materials/MI_Naruto_Metal")
mi_emblem = EAL.load_asset("/Game/Characters/Naruto/Materials/MI_Naruto_Emblem")

# 2. Import StaticMeshes
new_meshes = [
    ("SK_Shopkeeper_Teuchi.obj", "/Game/Characters/NPCs/Meshes", "SK_Shopkeeper_Teuchi"),
    ("SM_Prop_RamenBowl.obj",    "/Game/Environment/Konoha/Props/Meshes", "SM_Prop_RamenBowl"),
    ("SK_Sasuke_Genin.obj",       "/Game/Characters/Sasuke/Meshes", "SK_Sasuke_Genin"),
    ("SK_Kakashi_Jonin.obj",      "/Game/Characters/Kakashi/Meshes", "SK_Kakashi_Jonin"),
]

for obj_file, dest_path, dest_name in new_meshes:
    full_path = os.path.join(SRC_DIR, obj_file)
    if os.path.exists(full_path):
        EAL.make_directory(dest_path)
        task = unreal.AssetImportTask()
        task.filename = full_path
        task.destination_path = dest_path
        task.destination_name = dest_name
        task.replace_existing = True
        task.automated = True
        task.save = True
        AT.import_asset_tasks([task])
        lines.append(f"Imported {dest_path}/{dest_name}")

# 3. Assign materials to imported meshes
# Teuchi
teuchi_mesh = EAL.load_asset("/Game/Characters/NPCs/Meshes/SK_Shopkeeper_Teuchi")
if teuchi_mesh and isinstance(teuchi_mesh, unreal.StaticMesh):
    slots = teuchi_mesh.get_editor_property("static_materials")
    for i, s in enumerate(slots):
        s_name = str(s.get_editor_property("material_slot_name"))
        if "Skin" in s_name:
            teuchi_mesh.set_material(i, mi_skin)
        elif "White" in s_name:
            teuchi_mesh.set_material(i, mi_white)
        elif "Navy" in s_name:
            teuchi_mesh.set_material(i, mi_navy)
        elif "Wood" in s_name:
            teuchi_mesh.set_material(i, mi_wood)
    EAL.save_asset("/Game/Characters/NPCs/Meshes/SK_Shopkeeper_Teuchi")
    lines.append("Assigned materials to SK_Shopkeeper_Teuchi")

# Ramen Bowl
bowl_mesh = EAL.load_asset("/Game/Environment/Konoha/Props/Meshes/SM_Prop_RamenBowl")
if bowl_mesh and isinstance(bowl_mesh, unreal.StaticMesh):
    slots = bowl_mesh.get_editor_property("static_materials")
    for i, s in enumerate(slots):
        s_name = str(s.get_editor_property("material_slot_name"))
        if "Ceramic" in s_name:
            bowl_mesh.set_material(i, mi_ceramic)
        elif "Broth" in s_name:
            bowl_mesh.set_material(i, mi_broth)
        elif "Noodles" in s_name:
            bowl_mesh.set_material(i, mi_broth)
        elif "Toppings" in s_name:
            bowl_mesh.set_material(i, mi_emblem)
        elif "Chopsticks" in s_name:
            bowl_mesh.set_material(i, mi_wood)
    EAL.save_asset("/Game/Environment/Konoha/Props/Meshes/SM_Prop_RamenBowl")
    lines.append("Assigned materials to SM_Prop_RamenBowl")

# Sasuke Genin
sasuke_mesh = EAL.load_asset("/Game/Characters/Sasuke/Meshes/SK_Sasuke_Genin")
if sasuke_mesh and isinstance(sasuke_mesh, unreal.StaticMesh):
    slots = sasuke_mesh.get_editor_property("static_materials")
    for i, s in enumerate(slots):
        s_name = str(s.get_editor_property("material_slot_name"))
        if "Skin" in s_name:
            sasuke_mesh.set_material(i, mi_skin)
        elif "Navy" in s_name:
            sasuke_mesh.set_material(i, mi_navy)
        elif "BlueTunic" in s_name:
            sasuke_mesh.set_material(i, mi_blue_tunic)
        elif "White" in s_name:
            sasuke_mesh.set_material(i, mi_white)
        elif "Emblem" in s_name:
            sasuke_mesh.set_material(i, mi_emblem)
        elif "Metal" in s_name:
            sasuke_mesh.set_material(i, mi_metal)
    EAL.save_asset("/Game/Characters/Sasuke/Meshes/SK_Sasuke_Genin")
    lines.append("Assigned materials to SK_Sasuke_Genin")

# Kakashi Jonin
kakashi_mesh = EAL.load_asset("/Game/Characters/Kakashi/Meshes/SK_Kakashi_Jonin")
if kakashi_mesh and isinstance(kakashi_mesh, unreal.StaticMesh):
    slots = kakashi_mesh.get_editor_property("static_materials")
    for i, s in enumerate(slots):
        s_name = str(s.get_editor_property("material_slot_name"))
        if "Skin" in s_name:
            kakashi_mesh.set_material(i, mi_skin)
        elif "Navy" in s_name:
            kakashi_mesh.set_material(i, mi_navy)
        elif "Silver" in s_name:
            kakashi_mesh.set_material(i, mi_silver_hair)
        elif "Green" in s_name:
            kakashi_mesh.set_material(i, mi_green_vest)
        elif "White" in s_name:
            kakashi_mesh.set_material(i, mi_white)
        elif "Emblem" in s_name:
            kakashi_mesh.set_material(i, mi_emblem)
        elif "Metal" in s_name:
            kakashi_mesh.set_material(i, mi_metal)
    EAL.save_asset("/Game/Characters/Kakashi/Meshes/SK_Kakashi_Jonin")
    lines.append("Assigned materials to SK_Kakashi_Jonin")

# 4. Update L_Konoha_GoldenStreet Level
world = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/GoldenTest/L_Konoha_GoldenStreet")
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

# Update Teuchi behind Ichiraku counter (Ichiraku is at X=-540, Y=320)
# Teuchi should stand behind counter at X=-540, Y=380, Z=10, facing -Y towards avenue (Yaw=-90)
for a in eas.get_all_level_actors():
    if not a:
        continue
    label_lower = a.get_actor_label().lower()
    if "teuchi" in label_lower:
        smc = a.get_component_by_class(unreal.StaticMeshComponent)
        if smc and teuchi_mesh:
            smc.set_static_mesh(teuchi_mesh)
            a.set_actor_location(unreal.Vector(-540.0, 390.0, 10.0), False, False)
            a.set_actor_rotation(unreal.Rotator(0.0, -90.0, 0.0), False)
            lines.append("Updated Teuchi actor behind Ichiraku counter facing avenue")

# Place 4 steaming ramen bowls on the Ichiraku counter (Z=95cm on counter)
if bowl_mesh:
    for i in range(4):
        bowl_name = f"Prop_RamenBowl_Counter_0{i+1}"
        # Check if already exists
        exists = False
        for a in eas.get_all_level_actors():
            if a and a.get_actor_label() == bowl_name:
                exists = True
                break
        if not exists:
            bx = -630.0 + i * 60.0
            by = 310.0
            bz = 96.0
            b_act = eas.spawn_actor_from_object(bowl_mesh, unreal.Vector(bx, by, bz), unreal.Rotator(0.0, 0.0, 0.0))
            if b_act:
                b_act.set_actor_label(bowl_name)
                b_act.set_actor_scale3d(unreal.Vector(1.0, 1.0, 1.0))
                lines.append(f"Spawned {bowl_name} on counter")

unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
lines.append("Saved L_Konoha_GoldenStreet with Teuchi and Ramen Tabletop Props.")

with open(out_log, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("Import complete.")

