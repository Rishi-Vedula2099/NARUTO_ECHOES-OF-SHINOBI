import unreal

world = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/GoldenTest/L_Naruto_Showcase")
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

sk_naruto = unreal.load_asset("/Game/Characters/Naruto/Meshes/SK_Naruto_Genin_Rigged/SkeletalMeshes/SK_Naruto_Genin_Rigged")
print(f"Loaded SK_Naruto_Genin_Rigged: {sk_naruto != None}")

# 1. Clean up any existing hero actors
for a in eas.get_all_level_actors():
    if not a: continue
    label = a.get_actor_label()
    if "HeroNaruto" in label or "Hero_Naruto" in label or "Test" in label:
        eas.destroy_actor(a)
        print(f"Destroyed actor: {label}")

# 2. Spawn real SkeletalMeshActor via class
spawn_loc = unreal.Vector(0.0, 0.0, 0.0)
spawn_rot = unreal.Rotator(0.0, -90.0, 0.0) # Rotate to face camera along -Y
hero_sk = eas.spawn_actor_from_class(unreal.SkeletalMeshActor, spawn_loc, spawn_rot)

if hero_sk:
    hero_sk.set_actor_label("Hero_Naruto_Genin_Production")
    skc = hero_sk.get_component_by_class(unreal.SkeletalMeshComponent)
    if skc and sk_naruto:
        skc.set_skeletal_mesh_asset(sk_naruto)
        mat_paths = [
            "/Game/Characters/Naruto/Materials/MI_Naruto_Skin",
            "/Game/Characters/Naruto/Materials/MI_Naruto_Navy",
            "/Game/Characters/Naruto/Materials/MI_Naruto_Hair",
            "/Game/Characters/Naruto/Materials/MI_Naruto_Collar",
            "/Game/Characters/Naruto/Materials/MI_Naruto_Tracksuit",
            "/Game/Characters/Naruto/Materials/MI_Naruto_Emblem",
            "/Game/Characters/Naruto/Materials/MI_Naruto_Metal",
        ]
        for i, p in enumerate(mat_paths):
            m = unreal.load_asset(p)
            if m:
                skc.set_material(i, m)
                print(f"  Bound Slot {i}: {m.get_name()}")
        print("Hero_Naruto_Genin_Production configured with 7 slots successfully.")

# 3. Position PlayerStart facing Naruto in front three-quarter view
for a in eas.get_all_level_actors():
    if a and isinstance(a, unreal.PlayerStart):
        # Naruto is at (0, 0, 0). Place camera at (50, -220, 105) looking toward (0, 0, 95)
        a.set_actor_location(unreal.Vector(40.0, -210.0, 105.0), False, False)
        # Yaw pointing towards (0, 0): dx = -40, dy = 210 -> angle = atan2(210, -40) ~ 100 deg
        a.set_actor_rotation(unreal.Rotator(-4.0, 79.0, 0.0), False)
        print("Adjusted PlayerStart to front three-quarter view.")

unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
print("Saved L_Naruto_Showcase successfully.")
