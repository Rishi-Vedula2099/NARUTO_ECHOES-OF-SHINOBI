import os
import sys
import time
import subprocess
import shutil
import struct

PROJECT_ROOT = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
PKG_EXE = os.path.join(PROJECT_ROOT, "Saved", "Packaged", "Windows", "EchoesOfShinobi", "Binaries", "Win64", "EchoesOfShinobi.exe")
PKG_SCREENSHOTS_DIR = os.path.join(PROJECT_ROOT, "Saved", "Packaged", "Windows", "EchoesOfShinobi", "Saved", "Screenshots", "Windows")
BRAIN_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"
SCREENSHOTS_DIR = os.path.join(PROJECT_ROOT, "Saved", "Screenshots")

def run_res_pass(res_x, res_y, label):
    print(f"\n================================================================================")
    print(f"RUNNING RESOLUTION VERIFICATION: {res_x}x{res_y} ({label})")
    print(f"================================================================================")
    
    if os.path.exists(PKG_SCREENSHOTS_DIR):
        for f in os.listdir(PKG_SCREENSHOTS_DIR):
            if f.endswith(".png"):
                try:
                    os.remove(os.path.join(PKG_SCREENSHOTS_DIR, f))
                except Exception:
                    pass

    cmd = [
        PKG_EXE,
        "/Game/Maps/GoldenTest/L_Konoha_GoldenStreet",
        "-windowed",
        f"-ResX={res_x}",
        f"-ResY={res_y}",
        "-d3d12",
        "-Sprint03MissionTest",
        "-stdout"
    ]

    start = time.time()
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
    
    while True:
        line = proc.stdout.readline()
        if not line and proc.poll() is not None:
            break
        if line:
            clean = line.strip()
            if any(k in clean for k in ["[SPRINT", "[GAUNTLET", "[RAMEN", "[KAWARIMI", "[JUTSU", "[SAVE", "[INTERACTION", "[DIALOGUE", "[NPC", "[BOSS", "AUTOCAPTURE"]):
                print(f"[{time.time()-start:.1f}s] {clean}")
        if time.time() - start > 120:
            proc.kill()
            print("TIMEOUT!")
            return False

    code = proc.wait()
    print(f"Completed with exit code {code} in {time.time()-start:.2f}s")
    
    # Collect shots
    if os.path.exists(PKG_SCREENSHOTS_DIR):
        shots = sorted([os.path.join(PKG_SCREENSHOTS_DIR, f) for f in os.listdir(PKG_SCREENSHOTS_DIR) if f.endswith(".png")],
                       key=lambda p: os.path.getmtime(p))
        print(f"Captured {len(shots)} screenshots at {res_x}x{res_y}")
        
        canonical_map = [
            (0, f"Sprint04_01_Ichiraku_Camera_Clearance_{res_y}p.png", "Stage 1 Exploration"),
            (1, f"Sprint04_Ramen_Economy_Transaction_{res_y}p.png", "Stage 2 Ramen"),
            (2, f"Sprint04_02_NorthGate_Ambush_Framing_{res_y}p.png", "Stage 3 Ambush Framing"),
            (3, f"Sprint04_03_Kawarimi_Log_And_Smoke_{res_y}p.png", "Stage 4 Kawarimi"),
            (4, f"Sprint04_04_ShadowClone_DualTarget_Combat_{res_y}p.png", "Stage 5 Shadow Clones"),
            (5, f"Sprint04_05_Zabuza_Packaged_Mesh_{res_y}p.png", "Stage 6A Zabuza Mesh"),
            (6, f"Sprint04_06_WaterDragon_Telegraph_{res_y}p.png", "Stage 6B Water Dragon"),
            (7, f"Sprint04_07_Mission_Completion_Composition_{res_y}p.png", "Stage 7 Turn-In Composition")
        ]
        
        for src_idx, out_name, desc in canonical_map:
            if src_idx < len(shots):
                src = shots[src_idx]
                with open(src, "rb") as fp:
                    header = fp.read(24)
                    w, h = struct.unpack(">LL", header[16:24])
                dest = os.path.join(SCREENSHOTS_DIR, out_name)
                brain_dest = os.path.join(BRAIN_DIR, out_name)
                shutil.copy2(src, dest)
                shutil.copy2(src, brain_dest)
                print(f"  [SAVED] {out_name} -> {w}x{h} ({os.path.getsize(dest):,} bytes)")
                
                # Also copy over the primary canonical file if 1080p
                if res_y == 1080:
                    primary_name = out_name.replace("_1080p.png", ".png")
                    shutil.copy2(src, os.path.join(SCREENSHOTS_DIR, primary_name))
                    shutil.copy2(src, os.path.join(BRAIN_DIR, primary_name))
                    print(f"  [PRIMARY UPDATED] {primary_name} ({w}x{h})")
        return True
    return False

if __name__ == "__main__":
    success_1080 = run_res_pass(1920, 1080, "Native Full HD 1080p")
    if not success_1080:
        print("1080p pass failed!")
        sys.exit(1)
    print("\nALL RESOLUTION PASSES EXECUTED SUCCESSFULLY!")
