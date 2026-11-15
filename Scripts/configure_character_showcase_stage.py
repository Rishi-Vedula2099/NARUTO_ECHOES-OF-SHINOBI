import unreal

def configure_showcase_stage():
    out_file = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Scripts\configure_showcase_out.txt"
    with open(out_file, "w") as f:
        f.write("Started configure_showcase_stage...\n")
    logs = ["Started configure_showcase_stage..."]
    try:
        map_path = "/Game/Maps/GoldenTest/L_Naruto_Showcase"
        world = unreal.EditorLoadingAndSavingUtils.load_map(map_path)
        if not world:
            logs.append(f"Failed to load map: {map_path}")
            with open(out_file, "w") as f: f.write("\n".join(logs))
            return

        eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
        
        # 1. Clean up legacy or unwanted actors
        for a in eas.get_all_level_actors():
            if not a: continue
            label = a.get_actor_label()
            if "Hero" in label or "Pedestal" in label or "Test" in label or "Cube" in label or "Checker" in label:
                eas.destroy_actor(a)
                logs.append(f"Cleaned up actor: {label}")

        # 2. Load the current character skeletal mesh
        sk_mesh = unreal.load_asset("/Game/Characters/Naruto/Meshes/SK_Naruto_Genin_Rigged/SkeletalMeshes/SK_Naruto_Genin_Rigged")
        if not sk_mesh:
            logs.append("SK_Naruto_Genin_Rigged could not be loaded!")
            with open(out_file, "w") as f: f.write("\n".join(logs))
            return

        # 3. Spawn upright, physics-locked SkeletalMeshActor at origin
        origin = unreal.Vector(0.0, 0.0, 0.0)
        facing_rot = unreal.Rotator(0.0, -90.0, 0.0) # Face towards -Y (towards CAM_A at -Y)
        
        hero_actor = eas.spawn_actor_from_class(unreal.SkeletalMeshActor, origin, facing_rot)
        if hero_actor:
            hero_actor.set_actor_label("Hero_Naruto_Genin_Showcase")
            skc = hero_actor.get_component_by_class(unreal.SkeletalMeshComponent)
            if skc:
                skc.set_skeletal_mesh_asset(sk_mesh)
                skc.set_simulate_physics(False)
                skc.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
                
                # Assign the 7 canonical anime cel material instances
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
                        logs.append(f"  Slot {i}: {m.get_name()} bound.")
            logs.append("Hero_Naruto_Genin_Showcase successfully spawned and locked upright.")

        # 4. Spawn / Position the 6 Standard Review Cameras
        cameras = [
            ("CAM_A_FrontBeauty", unreal.Vector(0.0, -320.0, 95.0), unreal.Rotator(0.0, 90.0, 0.0), 50.0),
            ("CAM_B_ThreeQuarter", unreal.Vector(180.0, -260.0, 95.0), unreal.Rotator(0.0, 125.0, 0.0), 50.0),
            ("CAM_C_SideProfile", unreal.Vector(280.0, 0.0, 95.0), unreal.Rotator(0.0, 180.0, 0.0), 50.0),
            ("CAM_D_RearFollow", unreal.Vector(0.0, 320.0, 95.0), unreal.Rotator(0.0, -90.0, 0.0), 50.0),
            ("CAM_E_FaceCloseup", unreal.Vector(0.0, -85.0, 130.0), unreal.Rotator(0.0, 90.0, 0.0), 85.0),
            ("CAM_F_HairCloseup", unreal.Vector(0.0, -95.0, 145.0), unreal.Rotator(-8.0, 90.0, 0.0), 85.0),
        ]

        for label, loc, rot, fov_or_focal in cameras:
            cam_actor = None
            for a in eas.get_all_level_actors():
                if a and a.get_actor_label() == label:
                    cam_actor = a
                    break
            if not cam_actor:
                cam_actor = eas.spawn_actor_from_class(unreal.CameraActor, loc, rot)
                if cam_actor:
                    cam_actor.set_actor_label(label)
            else:
                cam_actor.set_actor_location(loc, False, False)
                cam_actor.set_actor_rotation(rot, False)
            
            if cam_actor:
                cam_comp = cam_actor.get_component_by_class(unreal.CameraComponent)
                if cam_comp:
                    if fov_or_focal >= 80.0:
                        cam_comp.set_field_of_view(24.0)
                    else:
                        cam_comp.set_field_of_view(40.0)
                logs.append(f"Configured review camera: {label}")

        # 5. Position PlayerStart at CAM_B (Front Three-Quarter view)
        for a in eas.get_all_level_actors():
            if a and isinstance(a, unreal.PlayerStart):
                a.set_actor_location(unreal.Vector(180.0, -260.0, 95.0), False, False)
                a.set_actor_rotation(unreal.Rotator(0.0, 125.0, 0.0), False)
                logs.append("PlayerStart synchronized with CAM_B Three-Quarter framing.")

        unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
        logs.append("Saved L_Naruto_Showcase stage successfully.")
    except Exception as e:
        logs.append(f"EXCEPTION: {str(e)}")
    finally:
        with open(out_file, "w") as f:
            f.write("\n".join(logs) + "\n")

configure_showcase_stage()

