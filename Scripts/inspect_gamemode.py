import unreal

world = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/GoldenTest/L_Konoha_GoldenStreet")
ws = world.get_world_settings()
gm = ws.default_game_mode
print(f"Default Game Mode: {gm}")
if gm:
    print(f"  Pawn Class: {gm.default_pawn_class}")
