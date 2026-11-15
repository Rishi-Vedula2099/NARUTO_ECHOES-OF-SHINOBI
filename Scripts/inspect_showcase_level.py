import unreal
import os

out_path = r"c:\Projects\NARUTO_ECHOES-OF-SHINOBI\Scripts\inspect_showcase_out.txt"
lines = []

world = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/GoldenTest/L_Naruto_Showcase")
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
lines.append("=== ACTORS IN L_Naruto_Showcase ===")
for a in eas.get_all_level_actors():
    if a:
        loc = a.get_actor_location()
        rot = a.get_actor_rotation()
        lines.append(f"  {a.get_name()} [{a.get_class().get_name()}]: loc=({loc.x:.1f}, {loc.y:.1f}, {loc.z:.1f}), rot=({rot.pitch:.1f}, {rot.yaw:.1f}, {rot.roll:.1f})")

ws = world.get_world_settings()
gm = ws.get_editor_property("default_game_mode")
lines.append(f"Default Game Mode: {gm.get_name() if gm else 'None'}")

with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
