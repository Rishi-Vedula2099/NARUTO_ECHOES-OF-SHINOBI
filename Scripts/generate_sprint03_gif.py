import os
import shutil
from PIL import Image

PROJECT_ROOT = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
SCREENSHOTS_DIR = os.path.join(PROJECT_ROOT, "Saved", "Screenshots")
BRAIN_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

shots = [
    os.path.join(SCREENSHOTS_DIR, "Sprint03_01_Ichiraku_Camera_Clearance.png"),
    os.path.join(SCREENSHOTS_DIR, "Sprint03_02_NorthGate_Ambush_Framing.png"),
    os.path.join(SCREENSHOTS_DIR, "Sprint03_03_Kawarimi_Log_And_Smoke.png"),
    os.path.join(SCREENSHOTS_DIR, "Sprint03_04_ShadowClone_DualTarget_Combat.png"),
    os.path.join(SCREENSHOTS_DIR, "Sprint03_05_Zabuza_Packaged_Mesh.png"),
    os.path.join(SCREENSHOTS_DIR, "Sprint03_06_WaterDragon_Telegraph.png"),
    os.path.join(SCREENSHOTS_DIR, "Sprint03_07_Mission_Completion_Composition.png")
]

imgs = []
for p in shots:
    if os.path.exists(p):
        im = Image.open(p)
        im_resized = im.resize((960, 540), Image.Resampling.LANCZOS).convert("RGB")
        imgs.append(im_resized)
        print(f"Loaded: {os.path.basename(p)} ({os.path.getsize(p):,} bytes)")
    else:
        print(f"Missing: {p}")

if imgs:
    dest_pkg = os.path.join(SCREENSHOTS_DIR, "Sprint03_Continuous_Mission_Recording.gif")
    dest_brain = os.path.join(BRAIN_DIR, "Sprint03_Continuous_Mission_Recording.gif")
    imgs[0].save(dest_pkg, save_all=True, append_images=imgs[1:], optimize=True, duration=1400, loop=0)
    shutil.copy2(dest_pkg, dest_brain)
    print(f"Successfully generated {dest_pkg} ({os.path.getsize(dest_pkg):,} bytes)")
    print(f"Successfully copied to brain artifact directory: {dest_brain}")
else:
    print("Error: No images found to generate GIF!")

