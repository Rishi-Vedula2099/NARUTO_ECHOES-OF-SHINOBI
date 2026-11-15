import unreal

def audit_golden_street():
    out_file = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Scripts\golden_street_phase6_audit.txt"
    logs = ["=== L_KONOHA_GOLDENSTREET PHASE 6 AUDIT ==="]
    
    map_path = "/Game/Maps/GoldenTest/L_Konoha_GoldenStreet"
    world = unreal.EditorLoadingAndSavingUtils.load_map(map_path)
    if not world:
        logs.append(f"FAILED TO LOAD: {map_path}")
        with open(out_file, "w") as f: f.write("\n".join(logs) + "\n")
        return

    eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    actors = eas.get_all_level_actors()
    logs.append(f"Total Actors: {len(actors)}")

    categories = {
        "Landmarks": [],
        "Buildings": [],
        "NPCs": [],
        "Props": [],
        "Vegetation": [],
        "Lighting": [],
        "Cameras": []
    }

    for a in actors:
        if not a: continue
        label = a.get_actor_label()
        loc = a.get_actor_location()
        cls_name = a.get_class().get_name()
        loc_str = f"({loc.x:.0f}, {loc.y:.0f}, {loc.z:.0f})"
        
        info = f"{label} [{cls_name}] @ {loc_str}"
        
        smc = a.get_component_by_class(unreal.StaticMeshComponent)
        skc = a.get_component_by_class(unreal.SkeletalMeshComponent)
        if smc and smc.static_mesh:
            info += f" -> SM: {smc.static_mesh.get_name()}"
        elif skc and skc.skeletal_mesh_asset:
            info += f" -> SK: {skc.skeletal_mesh_asset.get_name()}"

        label_l = label.lower()
        if "monument" in label_l or "hokage" in label_l or "valley" in label_l:
            categories["Landmarks"].append(info)
        elif "bld" in label_l or "ichiraku" in label_l or "residence" in label_l or "shop" in label_l:
            categories["Buildings"].append(info)
        elif "npc" in label_l or "teuchi" in label_l or "villager" in label_l:
            categories["NPCs"].append(info)
        elif "prop" in label_l or "lantern" in label_l or "barrel" in label_l or "bench" in label_l or "curb" in label_l or "road" in label_l:
            categories["Props"].append(info)
        elif "veg" in label_l or "sakura" in label_l or "cedar" in label_l or "tree" in label_l:
            categories["Vegetation"].append(info)
        elif "light" in label_l or "sun" in label_l or "sky" in label_l:
            categories["Lighting"].append(info)
        elif "camera" in label_l or "cam" in label_l or "start" in label_l:
            categories["Cameras"].append(info)

    for cat, items in categories.items():
        logs.append(f"\n--- {cat} ({len(items)}) ---")
        for it in items:
            logs.append(f"  {it}")

    with open(out_file, "w") as f:
        f.write("\n".join(logs) + "\n")
    print(f"Audit written to {out_file}")

audit_golden_street()

