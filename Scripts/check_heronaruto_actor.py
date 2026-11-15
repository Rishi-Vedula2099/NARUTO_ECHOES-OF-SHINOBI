import unreal

world = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/GoldenTest/L_Naruto_Showcase")
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Scripts/check_heronaruto_actor_out.txt", "w") as f:
    for a in eas.get_all_level_actors():
        if a and "HeroNaruto" in a.get_actor_label():
            smc = a.get_component_by_class(unreal.StaticMeshComponent)
            skc = a.get_component_by_class(unreal.SkeletalMeshComponent)
            f.write(f"HeroNaruto actor: Class={a.get_class().get_name()}\n")
            if smc:
                f.write(f"  SM: {smc.static_mesh.get_path_name() if smc.static_mesh else 'None'}\n")
            if skc:
                f.write(f"  SK: {skc.get_skinned_asset().get_path_name() if skc.get_skinned_asset() else 'None'}\n")
