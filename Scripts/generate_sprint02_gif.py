from PIL import Image
import os
import shutil

shots = [
    r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Saved\Screenshots\Sprint02_Stage1_Exploration_Ichiraku.png",
    r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Saved\Screenshots\Sprint02_Stage2_RamenEconomy.png",
    r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Saved\Screenshots\Sprint02_Stage3_MistScoutsAmbush.png",
    r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Saved\Screenshots\Sprint02_Stage4_DodgeKawarimi.png",
    r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Saved\Screenshots\Sprint02_Stage5_ShadowClonesCombat.png",
    r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Saved\Screenshots\Sprint02_Stage6_AdaptiveZabuzaCombat.png",
    r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Saved\Screenshots\Sprint02_Stage7_MissionRewards_Level6.png"
]

imgs = []
for p in shots:
    if os.path.exists(p):
        im = Image.open(p)
        imgs.append(im.resize((960, 540), Image.Resampling.LANCZOS).convert("RGB"))
        print(f"Loaded: {os.path.basename(p)}")

if imgs:
    dest_pkg = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Saved\Screenshots\Sprint02_Continuous_Mission_Recording.gif"
    dest_brain = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd\Sprint02_Continuous_Mission_Recording.gif"
    imgs[0].save(dest_pkg, save_all=True, append_images=imgs[1:], optimize=True, duration=1500, loop=0)
    shutil.copy2(dest_pkg, dest_brain)
    print(f"Successfully generated {dest_pkg} ({os.path.getsize(dest_pkg):,} bytes)")
    print(f"Successfully copied to brain artifact directory")
else:
    print("Error: No images found!")

