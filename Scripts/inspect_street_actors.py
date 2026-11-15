import unreal

with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Scripts/inspect_street_actors_out.txt", "w", encoding="utf-8") as f:
    f.write("=== LEVEL ACTORS IN L_Konoha_GoldenStreet ===\n")
    world = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/GoldenTest/L_Konoha_GoldenStreet")
    eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    for a in eas.get_all_level_actors():
        if not a: continue
        label = a.get_actor_label()
        loc = a.get_actor_location()
        smc = a.get_component_by_class(unreal.StaticMeshComponent)
        skc = a.get_component_by_class(unreal.SkeletalMeshComponent)
        m = ""
        if smc and smc.static_mesh:
            m = f"SM={smc.static_mesh.get_path_name()}"
        elif skc and skc.get_skinned_asset():
            m = f"SK={skc.get_skinned_asset().get_path_name()}"
        f.write(f"[{label}] Class={a.get_class().get_name()} Loc=({loc.x:.1f}, {loc.y:.1f}, {loc.z:.1f}) {m}\n")
