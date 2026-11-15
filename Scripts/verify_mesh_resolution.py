import unreal

output_lines = []
output_lines.append("=== P0 HOTFIX: NARUTO SKELETAL MESH RESOLUTION VERIFICATION ===")

char_class = unreal.load_class(None, "/Script/EchoesOfShinobi.EOSCharacterBase")
if not char_class:
    output_lines.append("ERROR: Could not load AEOSCharacterBase class!")
else:
    output_lines.append(f"AEOSCharacterBase class loaded: {char_class.get_name()}")
    cdo = unreal.get_default_object(char_class)
    
    vp = cdo.get_editor_property("visual_profile")
    soft_mesh = vp.get_editor_property("skeletal_mesh_asset")
    output_lines.append(f"VisualProfile.SkeletalMeshAsset object: {soft_mesh}")
    
    mesh_obj = None
    if isinstance(soft_mesh, unreal.SkeletalMesh):
        mesh_obj = soft_mesh
    elif hasattr(soft_mesh, "load_synchronous"):
        mesh_obj = soft_mesh.load_synchronous()
        
    if mesh_obj:
        output_lines.append(f"SUCCESS: Resolved SkeletalMesh: {mesh_obj.get_path_name()}")
        output_lines.append(f"Is USkeletalMesh: {isinstance(mesh_obj, unreal.SkeletalMesh)}")
        mats = mesh_obj.materials
        output_lines.append(f"Material slot count: {len(mats)}")
        for i, m in enumerate(mats):
            slot_name = m.material_slot_name
            mat_int = m.material_interface
            mat_name = mat_int.get_name() if mat_int else "None"
            output_lines.append(f"  Slot {i}: '{slot_name}' -> {mat_name}")
        skel = mesh_obj.skeleton
        output_lines.append(f"Skeleton: {skel.get_path_name() if skel else 'None'}")
    else:
        output_lines.append("FAILURE: Could not resolve SkeletalMesh!")

# 3. Test In-World Actor Spawning & Mesh Component Assignment
output_lines.append("\n=== TESTING IN-WORLD SPAWNED CHARACTER COMPONENT ===")
world = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/GoldenTest/L_Naruto_Showcase")
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

# Spawn a fresh test actor to inspect its runtime component
loc = unreal.Vector(0.0, 0.0, 96.0)
rot = unreal.Rotator(0.0, -90.0, 0.0)
spawned_char = eas.spawn_actor_from_class(char_class, loc, rot)

if spawned_char:
    skc = spawned_char.get_component_by_class(unreal.SkeletalMeshComponent)
    if skc:
        active_mesh = skc.get_skinned_asset()
        if active_mesh:
            output_lines.append(f"Spawned Character Mesh Component SkinnedAsset: {active_mesh.get_path_name()}")
            output_lines.append(f"Matches Intended Asset: {'SK_Naruto_Genin_Rigged' in active_mesh.get_name()}")
            output_lines.append(f"Component Material Count: {skc.get_num_materials()}")
            for si in range(skc.get_num_materials()):
                mat_at_slot = skc.get_material(si)
                output_lines.append(f"  Component Slot {si}: {mat_at_slot.get_name() if mat_at_slot else 'None'}")
        else:
            output_lines.append("FAILURE: Spawned Character SkeletalMeshComponent has NULL SkinnedAsset!")
    else:
        output_lines.append("FAILURE: Spawned Character has no SkeletalMeshComponent!")

with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Scripts/verify_mesh_resolution_out.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(output_lines))
unreal.log("Verification finished successfully.")
