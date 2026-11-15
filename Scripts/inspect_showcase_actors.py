import unreal

world = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/GoldenTest/L_Naruto_Showcase")
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Scripts/showcase_actors_out.txt", "w") as f:
    for a in eas.get_all_level_actors():
        if not a: continue
        label = a.get_actor_label()
        loc = a.get_actor_location()
        f.write(f"[{label}] {a.get_class().get_name()} Loc=({loc.x:.1f}, {loc.y:.1f}, {loc.z:.1f})\n")
