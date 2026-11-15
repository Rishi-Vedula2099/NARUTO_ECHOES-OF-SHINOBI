import unreal

out = []
def log_and_save(msg):
    out.append(msg)
    unreal.log(msg)

def inspect_mesh(path):
    obj = unreal.load_asset(path)
    if not obj:
        log_and_save(f"FAILED to load {path}")
        return
    log_and_save(f"Asset: {path}")
    log_and_save(f"  Class: {obj.get_class().get_name()}")
    if isinstance(obj, unreal.StaticMesh):
        log_and_save(f"  Static Materials count: {len(obj.static_materials)}")
        for idx, sm in enumerate(obj.static_materials):
            mat_name = sm.material_interface.get_name() if sm.material_interface else "None"
            log_and_save(f"    Slot {idx} ({sm.material_slot_name}): {mat_name}")
        bounds = obj.get_bounds()
        log_and_save(f"  Bounds origin: {bounds.origin}, box_extent: {bounds.box_extent}")

inspect_mesh("/Game/Characters/Bosses/Zabuza/Meshes/SK_Zabuza_Executioner")
inspect_mesh("/Game/Characters/Enemies/RogueNinja/Meshes/SK_RogueNinja_Melee")
inspect_mesh("/Game/Characters/Enemies/RogueNinja/Meshes/SK_RogueNinja_Ranged")

with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Saved/Logs/mesh_inspect.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
