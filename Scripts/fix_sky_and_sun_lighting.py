import unreal

def fix_sky_and_sun():
    map_path = "/Game/Maps/GoldenTest/L_Konoha_GoldenStreet"
    world = unreal.EditorLoadingAndSavingUtils.load_map(map_path)
    if not world:
        print(f"Failed to load map {map_path}")
        return

    actors = unreal.EditorLevelLibrary.get_all_level_actors()
    
    sun = None
    skylight = None
    sky_atmosphere = None
    sky_dome = None
    
    for a in actors:
        name = a.get_name()
        if "Sun" in name or "DirectionalLight" in name:
            sun = a
        elif "SkyLight" in name:
            skylight = a
        elif "Atmosphere" in name:
            sky_atmosphere = a
        elif "Sky" in name or "Dome" in name:
            sky_dome = a

    print(f"Existing actors: Sun={sun}, SkyLight={skylight}, Atmosphere={sky_atmosphere}, Dome={sky_dome}")
    
    # Ensure Directional Sun is at warm morning/afternoon angle (pitch=-38, yaw=55, roll=0)
    if sun:
        sun.set_actor_rotation(unreal.Rotator(pitch=-38.0, yaw=55.0, roll=0.0), False)
        comp = sun.get_component_by_class(unreal.DirectionalLightComponent)
        if comp:
            comp.set_intensity(65000.0)
            comp.set_light_color(unreal.LinearColor(1.0, 0.96, 0.88, 1.0))
            comp.set_editor_property("cast_shadows", True)
            print("Sun tuned: pitch=-38, yaw=55, intensity=65000")
            
    # Ensure SkyLight fill is bright azure anime fill
    if skylight:
        comp = skylight.get_component_by_class(unreal.SkyLightComponent)
        if comp:
            comp.set_intensity(2.5)
            comp.set_light_color(unreal.LinearColor(0.65, 0.82, 1.0, 1.0))
            comp.set_editor_property("real_time_capture", True)
            print("SkyLight tuned: intensity=2.5, azure tint")

    # If SkyAtmosphere is missing, spawn it
    if not sky_atmosphere:
        sky_atmo_class = unreal.load_class(None, "/Script/Engine.SkyAtmosphere")
        if sky_atmo_class:
            sky_atmosphere = unreal.EditorLevelLibrary.spawn_actor_from_class(sky_atmo_class, unreal.Vector(0,0,0))
            sky_atmosphere.set_actor_label("SkyAtmosphere_KonohaAzure")
            print("Spawned SkyAtmosphere_KonohaAzure")

    # Check for a SkyDome / SkySphere mesh
    if not sky_dome:
        sky_mesh = unreal.load_object(None, "/Engine/EngineSky/SM_SkySphere.SM_SkySphere")
        if sky_mesh:
            dome_actor = unreal.EditorLevelLibrary.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0,0,-500))
            dome_actor.set_actor_label("SkyDome_KonohaAzure")
            sm_comp = dome_actor.get_component_by_class(unreal.StaticMeshComponent)
            if sm_comp:
                sm_comp.set_static_mesh(sky_mesh)
                dome_actor.set_actor_scale3d(unreal.Vector(800.0, 800.0, 800.0))
                sky_mat = unreal.load_object(None, "/Engine/EngineSky/M_Sky_Panning_Clouds2.M_Sky_Panning_Clouds2")
                if sky_mat:
                    sm_comp.set_material(0, sky_mat)
            print("Spawned SkyDome_KonohaAzure with SM_SkySphere")

    # Fix Naruto character materials if they are too dark
    mis = [
        "/Game/Characters/Naruto/Materials/MI_Naruto_Tracksuit",
        "/Game/Characters/Naruto/Materials/MI_Naruto_Navy",
        "/Game/Characters/Naruto/Materials/MI_Naruto_Hair",
        "/Game/Characters/Naruto/Materials/MI_Naruto_Skin",
        "/Game/Characters/Naruto/Materials/MI_Naruto_Collar",
        "/Game/Characters/Naruto/Materials/MI_Naruto_Metal",
        "/Game/Characters/Naruto/Materials/MI_Naruto_Sandals",
    ]
    for mi_path in mis:
        mi = unreal.load_object(None, mi_path)
        if mi:
            # Set ShadowFloor to at least 0.25 to prevent pitch-black crushed shadows
            unreal.MaterialEditingLibrary.set_material_instance_scalar_parameter_value(mi, "ShadowFloor", 0.25)
            # Ensure BaseColor parameter is bright
            if "Tracksuit" in mi_path:
                unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(
                    mi, "BaseColor", unreal.LinearColor(1.0, 0.45, 0.04, 1.0)
                )
                unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(
                    mi, "ShadowColor", unreal.LinearColor(0.85, 0.28, 0.05, 1.0)
                )
            elif "Navy" in mi_path or "Sandals" in mi_path:
                unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(
                    mi, "BaseColor", unreal.LinearColor(0.08, 0.12, 0.28, 1.0)
                )
                unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(
                    mi, "ShadowColor", unreal.LinearColor(0.04, 0.06, 0.18, 1.0)
                )
            elif "Hair" in mi_path:
                unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(
                    mi, "BaseColor", unreal.LinearColor(1.0, 0.88, 0.15, 1.0)
                )
                unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(
                    mi, "ShadowColor", unreal.LinearColor(0.85, 0.65, 0.10, 1.0)
                )
            elif "Skin" in mi_path:
                unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(
                    mi, "BaseColor", unreal.LinearColor(1.0, 0.82, 0.70, 1.0)
                )
                unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(
                    mi, "ShadowColor", unreal.LinearColor(0.88, 0.68, 0.55, 1.0)
                )
            unreal.EditorAssetLibrary.save_loaded_asset(mi)
            print(f"Calibrated {mi_path}")

    unreal.EditorLoadingAndSavingUtils.save_map(world, map_path)
    print("Level saved successfully with Sky, Atmosphere, and tuned Naruto materials.")

if __name__ == "__main__" or __name__ == "__unreal_module__":
    fix_sky_and_sun()
