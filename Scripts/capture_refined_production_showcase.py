"""
NARUTO: ECHOES OF SHINOBI
Native High-Resolution 1080p Screenshot Capture of Refined Production Assets
=============================================================================
Spawns SceneCapture2D Actors to reliably render and export:
1. gate2_naruto_refined_face_closeup.png
2. gate2_naruto_refined_fullbody.png
3. gate3_konoha_refined_golden_street.png
"""

import unreal
import os
import shutil

OUT_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Screenshots\Refined_Production_Showcase"
os.makedirs(OUT_DIR, exist_ok=True)

BRAIN_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

def capture_actor(world, location, rotation, filename):
    print(f"Capturing {filename} at {location}...")
    cam_actor = EAS.spawn_actor_from_class(unreal.SceneCapture2D, location)
    cam_actor.set_actor_rotation(rotation, False)
    
    scc = cam_actor.get_component_by_class(unreal.SceneCaptureComponent2D)
    if scc:
        rt = unreal.RenderingLibrary.create_render_target2d(world, 1920, 1080, unreal.TextureRenderTargetFormat.RTF_RGBA8)
        scc.set_editor_property("texture_target", rt)
        scc.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_HDR)
        scc.capture_scene()
        
        unreal.RenderingLibrary.export_render_target(world, rt, OUT_DIR, filename)
        print(f"Exported {filename} to {OUT_DIR}")
        
        # Copy to brain dir
        src_file = os.path.join(OUT_DIR, filename)
        if os.path.exists(src_file):
            dst_file = os.path.join(BRAIN_DIR, filename)
            shutil.copy2(src_file, dst_file)
            print(f"Copied to brain: {dst_file}")
            
    EAS.destroy_actor(cam_actor)

def execute():
    # 1. Capture Refined Naruto in L_VisualAssetSmokeTest
    world_smoke = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/VisualSmoke/L_VisualAssetSmokeTest")
    if world_smoke:
        print("Loaded L_VisualAssetSmokeTest for character captures...")
        naruto = None
        for a in EAS.get_all_level_actors():
            if a.get_actor_label() == "SK_Naruto_Genin_ProvingActor":
                naruto = a
                break
        
        if naruto:
            naruto.set_actor_rotation(unreal.Rotator(0.0, -90.0, 0.0), False)
            naruto.modify()
            
            # Close-up face capture
            capture_actor(world_smoke, unreal.Vector(0.0, -430.0, 134.0), unreal.Rotator(0.0, 90.0, 0.0), "gate2_naruto_refined_face_closeup.png")
            
            # Full-body 3/4 turnaround
            capture_actor(world_smoke, unreal.Vector(120.0, -560.0, 95.0), unreal.Rotator(-5.0, 105.0, 0.0), "gate2_naruto_refined_fullbody.png")

    # 2. Capture Refined Golden Street in L_Konoha_GoldenStreet
    world_street = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/GoldenTest/L_Konoha_GoldenStreet")
    if world_street:
        print("Loaded L_Konoha_GoldenStreet for environment captures...")
        # Third-person street camera looking towards Hokage Rock
        capture_actor(world_street, unreal.Vector(0.0, -200.0, 135.0), unreal.Rotator(4.0, 90.0, 0.0), "gate3_konoha_refined_golden_street.png")

if __name__ == "__main__":
    execute()
    print("All captures finished.")
