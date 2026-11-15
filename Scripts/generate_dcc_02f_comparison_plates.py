"""
Generate comparison and review plates for Phase DCC-02F using PIL
"""

import os
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
CAPTURES_DIR = os.path.join(BASE_DIR, "Docs", "Reports", "Captures", "DCC02F")
REFS_DIR = os.path.join(BASE_DIR, "Docs", "ArtRevision", "Naruto_Genin_Head_Revision", "References")
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

def create_profile_comparison():
    ref_color = Image.open(os.path.join(REFS_DIR, "Ref_Profile_Color_Anime.jpg")).convert("RGB")
    ref_line = Image.open(os.path.join(REFS_DIR, "Ref_Profile_LineArt.jpg")).convert("RGB")
    dcc_shaded = Image.open(os.path.join(CAPTURES_DIR, "DCC02F_Head_Profile.png")).convert("RGB")
    dcc_clay = Image.open(os.path.join(CAPTURES_DIR, "DCC02F_Clay_Profile.png")).convert("RGB")
    
    # Target height 720
    th = 720
    
    # Crop central area of dcc renders to focus on head
    # 1920x1080 -> crop center [480, 100, 1440, 980]
    box_dcc = (500, 80, 1420, 1000)
    dcc_s_crop = dcc_shaded.crop(box_dcc).resize((int(th * (box_dcc[2]-box_dcc[0])/(box_dcc[3]-box_dcc[1])), th), Image.Resampling.LANCZOS)
    dcc_c_crop = dcc_clay.crop(box_dcc).resize((int(th * (box_dcc[2]-box_dcc[0])/(box_dcc[3]-box_dcc[1])), th), Image.Resampling.LANCZOS)
    
    ref_color_res = ref_color.resize((int(th * ref_color.width / ref_color.height), th), Image.Resampling.LANCZOS)
    ref_line_res = ref_line.resize((int(th * ref_line.width / ref_line.height), th), Image.Resampling.LANCZOS)
    
    total_w = ref_color_res.width + dcc_s_crop.width + dcc_c_crop.width + ref_line_res.width + 30
    comp = Image.new("RGB", (total_w, th + 80), (18, 20, 24))
    draw = ImageDraw.Draw(comp)
    
    x_off = 0
    panels = [
        (ref_color_res, "1. CANONICAL COLOR PROFILE (Anime)"),
        (dcc_s_crop, "2. DCC-02F SHADED MODEL (3D Profile)"),
        (dcc_c_crop, "3. DCC-02F NEUTRAL CLAY (Sculpt)"),
        (ref_line_res, "4. CANONICAL LINE ART (Pierrot Ortho)")
    ]
    
    for img, title in panels:
        comp.paste(img, (x_off, 60))
        draw.text((x_off + 15, 20), title, fill=(240, 240, 240))
        x_off += img.width + 10
        
    out_path = os.path.join(CAPTURES_DIR, "DCC02F_Comparison_Profile_Overlay.png")
    comp.save(out_path)
    comp.save(os.path.join(ARTIFACT_DIR, "DCC02F_Comparison_Profile_Overlay.png"))
    print(f"Saved: {out_path}")

def create_likeness_comparison():
    ref_smirk = Image.open(os.path.join(REFS_DIR, "Ref_Canonical_CloseUp_Smirk.jpg")).convert("RGB")
    dcc_close = Image.open(os.path.join(CAPTURES_DIR, "DCC02F_Head_Closeup.png")).convert("RGB")
    dcc_3q = Image.open(os.path.join(CAPTURES_DIR, "DCC02F_Head_ThreeQuarter.png")).convert("RGB")
    dcc_clay_3q = Image.open(os.path.join(CAPTURES_DIR, "DCC02F_Clay_ThreeQuarter.png")).convert("RGB")
    
    th = 720
    box_center = (460, 60, 1460, 1020)
    dcc_close_crop = dcc_close.crop(box_center).resize((int(th * (box_center[2]-box_center[0])/(box_center[3]-box_center[1])), th), Image.Resampling.LANCZOS)
    dcc_3q_crop = dcc_3q.crop(box_center).resize((int(th * (box_center[2]-box_center[0])/(box_center[3]-box_center[1])), th), Image.Resampling.LANCZOS)
    dcc_clay_crop = dcc_clay_3q.crop(box_center).resize((int(th * (box_center[2]-box_center[0])/(box_center[3]-box_center[1])), th), Image.Resampling.LANCZOS)
    
    ref_res = ref_smirk.resize((int(th * ref_smirk.width / ref_smirk.height), th), Image.Resampling.LANCZOS)
    
    total_w = ref_res.width + dcc_close_crop.width + dcc_3q_crop.width + dcc_clay_crop.width + 30
    comp = Image.new("RGB", (total_w, th + 80), (18, 20, 24))
    draw = ImageDraw.Draw(comp)
    
    panels = [
        (ref_res, "1. CANONICAL BENCHMARK (Ref_Canonical_CloseUp_Smirk)"),
        (dcc_close_crop, "2. DCC-02F CLOSE-UP FACIAL FRAMING"),
        (dcc_3q_crop, "3. DCC-02F THREE-QUARTER SHADED"),
        (dcc_clay_crop, "4. DCC-02F THREE-QUARTER NEUTRAL CLAY")
    ]
    
    x_off = 0
    for img, title in panels:
        comp.paste(img, (x_off, 60))
        draw.text((x_off + 15, 20), title, fill=(240, 240, 240))
        x_off += img.width + 10
        
    out_path = os.path.join(CAPTURES_DIR, "DCC02F_Comparison_Likeness_Overlay.png")
    comp.save(out_path)
    comp.save(os.path.join(ARTIFACT_DIR, "DCC02F_Comparison_Likeness_Overlay.png"))
    print(f"Saved: {out_path}")

if __name__ == "__main__":
    create_profile_comparison()
    create_likeness_comparison()

