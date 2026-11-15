import unreal

def main():
    lines = []
    lines.append("================================================================================")
    lines.append("TESTING ASSET LOADING IN UNREAL EDITOR 5.8")
    lines.append("================================================================================")
    
    assets_to_test = [
        "/Game/Characters/Bosses/Zabuza/Meshes/SK_Zabuza_Executioner",
        "/Game/Characters/Enemies/RogueNinja/Meshes/SK_RogueNinja_Melee",
        "/Game/Characters/Enemies/RogueNinja/Meshes/SK_RogueNinja_Ranged",
        "/Game/Characters/Naruto/Meshes/SK_Naruto_Genin_Rigged/SkeletalMeshes/SK_Naruto_Genin_Rigged",
        "/Game/VFX/Niagara/Jutsu/NS_Suiryuudan_WaterVortex",
        "/Game/VFX/Niagara/Jutsu/NS_KageBunshin_SmokeBurst",
        "/Game/Environment/Konoha/Props/Meshes/SM_Prop_TrainingLog_Post"
    ]
    
    for path in assets_to_test:
        obj = unreal.load_asset(path)
        if obj:
            msg = f"  [SUCCESS] {path} -> {obj.get_class().get_name()} ({obj.get_name()})"
        else:
            msg = f"  [FAILED]  {path} -> NOT FOUND"
        lines.append(msg)
        unreal.log(msg)
            
    lines.append("================================================================================")
    
    with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Saved/Logs/asset_test_result.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
