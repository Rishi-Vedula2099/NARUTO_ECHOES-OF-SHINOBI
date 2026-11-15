import unreal

def restore_calibrated_lighting():
    map_path = "/Game/Maps/GoldenTest/L_Konoha_GoldenStreet"
    world = unreal.EditorLoadingAndSavingUtils.load_map(map_path)
    if not world:
        print(f"Failed to load map {map_path}")
        return

    actors = unreal.EditorLevelLibrary.get_all_level_actors()
    
    sun = None
    skylight = None
    pp_volume = None
    sky_dome = None
    
    for a in actors:
        name = a.get_name()
        if "Sun" in name or "DirectionalLight" in name:
            sun = a
        elif "SkyLight" in name:
            skylight = a
        elif "PostProcess" in name or isinstance(a, unreal.PostProcessVolume):
            pp_volume = a
        elif "Sky" in name or "Dome" in name:
            sky_dome = a

    print(f"Found: Sun={sun}, SkyLight={skylight}, PP={pp_volume}, SkyDome={sky_dome}")
    
    # 1. Authoritative Directional Sun: 12.0 Lux Key Light (5400K, pitch=-35, yaw=50)
    if sun:
        sun.set_actor_rotation(unreal.Rotator(pitch=-35.0, yaw=50.0, roll=0.0), False)
        comp = sun.get_component_by_class(unreal.DirectionalLightComponent)
        if comp:
            comp.set_editor_property("intensity", 12.0)
            comp.set_editor_property("use_temperature", True)
            comp.set_editor_property("temperature", 5400.0)
            comp.set_editor_property("light_color", unreal.Color(255, 240, 215, 255))
            comp.set_editor_property("cast_shadows", True)
            print("Sun restored to 12.0 Lux, 5400K, pitch=-35, yaw=50")
            
    # 2. Authoritative SkyLight: 3.0 Azure Fill
    if skylight:
        comp = skylight.get_component_by_class(unreal.SkyLightComponent)
        if comp:
            comp.set_editor_property("intensity", 3.0)
            comp.set_editor_property("light_color", unreal.Color(185, 220, 255, 255))
            comp.set_editor_property("real_time_capture", True)
            print("SkyLight restored to 3.0 Azure fill")

    # 3. PostProcessVolume: Clamped exposure min/max = 1.0, bloom 0.35
    if pp_volume:
        pp_comp = pp_volume.get_component_by_class(unreal.PostProcessComponent)
        if not pp_comp:
            # PostProcessVolume itself holds settings
            pp_volume.set_editor_property("unbound", True)
            s = pp_volume.get_editor_property("settings")
            s.set_editor_property("override_auto_exposure_method", True)
            s.set_editor_property("auto_exposure_method", unreal.AutoExposureMethod.AEM_HISTOGRAM)
            s.set_editor_property("override_auto_exposure_min_brightness", True)
            s.set_editor_property("auto_exposure_min_brightness", 1.0)
            s.set_editor_property("override_auto_exposure_max_brightness", True)
            s.set_editor_property("auto_exposure_max_brightness", 1.0)
            s.set_editor_property("override_bloom_intensity", True)
            s.set_editor_property("bloom_intensity", 0.35)
            pp_volume.set_editor_property("settings", s)
            print("PostProcessVolume settings clamped to EV 1.0, Bloom 0.35")

    # 4. Save level
    unreal.EditorLoadingAndSavingUtils.save_map(world, map_path)
    print("Level saved successfully with authoritative 12.0 Lux lighting.")

if __name__ == "__main__" or __name__ == "__unreal_module__":
    restore_calibrated_lighting()

