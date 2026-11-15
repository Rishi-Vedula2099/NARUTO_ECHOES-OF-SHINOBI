import unreal

with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Scripts/inspect_sky_and_lighting.txt", "w", encoding="utf-8") as f:
    world = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/GoldenTest/L_Konoha_GoldenStreet")
    eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    for a in eas.get_all_level_actors():
        if not a: continue
        label = a.get_actor_label()
        if any(k in label.lower() for k in ["sky", "sun", "light", "fog", "postprocess", "monument", "cam", "playerstart"]):
            f.write(f"Actor: {label} ({a.get_class().get_name()})\n")
            f.write(f"  Location: {a.get_actor_location()}\n")
            f.write(f"  Rotation: {a.get_actor_rotation()}\n")
            f.write(f"  Scale: {a.get_actor_scale3d()}\n")
            if isinstance(a, unreal.DirectionalLight):
                dlc = a.get_component_by_class(unreal.DirectionalLightComponent)
                if dlc:
                    f.write(f"  DirLight: Intensity={dlc.intensity}, LightColor={dlc.light_color}, AtmosphereSunLight={dlc.get_editor_property('is_used_as_atmosphere_sun_light')}\n")
            elif isinstance(a, unreal.SkyLight):
                slc = a.get_component_by_class(unreal.SkyLightComponent)
                if slc:
                    f.write(f"  SkyLight: Intensity={slc.intensity}, LightColor={slc.light_color}\n")
            elif isinstance(a, unreal.ExponentialHeightFog):
                ehfc = a.get_component_by_class(unreal.ExponentialHeightFogComponent)
                if ehfc:
                    f.write(f"  Fog: Density={ehfc.fog_density}, InscatteringColor={ehfc.fog_inscattering_color}\n")
            elif isinstance(a, unreal.SkyAtmosphere):
                sac = a.get_component_by_class(unreal.SkyAtmosphereComponent)
                if sac:
                    f.write(f"  SkyAtmosphere: RayleighScattering={sac.rayleigh_scattering}\n")
