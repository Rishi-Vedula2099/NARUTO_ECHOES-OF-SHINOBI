import os
import math
from PIL import Image, ImageDraw, ImageFilter

CONTENT_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\Characters\Naruto\Textures"
os.makedirs(CONTENT_DIR, exist_ok=True)

# =============================================================================
# 1. T_Naruto_Face_D (2048x2048)
# =============================================================================
print("Authoring T_Naruto_Face_D (2048x2048)...")
img_face = Image.new("RGBA", (2048, 2048), (249, 213, 186, 255)) # #F9D5BA Peach Skin
draw_face = ImageDraw.Draw(img_face)

# Center of face in cylindrical UV space is at U=0.25 -> X=512
cx = 512

# Left Eye (Character's Right Eye in UV space, X < cx)
# Eye Center: X=390, Y=780
# Right Eye:  X=634, Y=780
def draw_anime_eye(draw, center_x, center_y, is_left=True):
    # Sclera (White base)
    sclera_box = [center_x - 75, center_y - 45, center_x + 75, center_y + 45]
    draw.pieslice(sclera_box, 0, 360, fill=(255, 255, 255, 255))
    
    # Iris (Deep Blue gradient)
    iris_r = 38
    # Outer dark blue
    draw.ellipse([center_x - iris_r, center_y - iris_r, center_x + iris_r, center_y + iris_r], fill=(30, 96, 145, 255))
    # Mid azure blue
    draw.ellipse([center_x - iris_r + 6, center_y - iris_r + 6, center_x + iris_r - 6, center_y + iris_r - 6], fill=(78, 168, 222, 255))
    # Inner black pupil
    draw.ellipse([center_x - 14, center_y - 14, center_x + 14, center_y + 14], fill=(10, 15, 30, 255))
    
    # Specular Highlights (Anime sparkles)
    # Primary highlight (upper left)
    draw.ellipse([center_x - 18, center_y - 20, center_x - 4, center_y - 6], fill=(255, 255, 255, 255))
    # Secondary micro highlight (lower right)
    draw.ellipse([center_x + 8, center_y + 8, center_x + 16, center_y + 16], fill=(255, 255, 255, 220))
    
    # Upper Lash Line (Thick black tapered anime contour)
    lash_pts = [
        (center_x - 85, center_y + 5),
        (center_x - 50, center_y - 48),
        (center_x + 20, center_y - 52),
        (center_x + 85, center_y - 25),
        (center_x + 70, center_y - 35),
        (center_x + 10, center_y - 40),
        (center_x - 45, center_y - 38),
        (center_x - 80, center_y),
    ]
    draw.polygon(lash_pts, fill=(15, 20, 25, 255))
    
    # Lower eyelid accent line
    draw.line([(center_x - 45, center_y + 40), (center_x + 45, center_y + 42)], fill=(40, 25, 20, 200), width=4)

draw_anime_eye(draw_face, 390, 780, is_left=True)
draw_anime_eye(draw_face, 634, 780, is_left=False)

# Eyebrows (Blonde with dark core)
# Left Brow: angled down toward center
draw_face.polygon([(300, 680), (460, 695), (465, 715), (310, 705)], fill=(230, 168, 0, 255))
draw_face.line([(305, 692), (460, 705)], fill=(180, 120, 0, 255), width=5)

# Right Brow: angled down toward center
draw_face.polygon([(564, 695), (724, 680), (714, 705), (559, 715)], fill=(230, 168, 0, 255))
draw_face.line([(564, 705), (719, 692)], fill=(180, 120, 0, 255), width=5)

# 3 Whisker Marks on each cheek (Curved tapered black brush strokes)
whiskers_l = [
    [(270, 930), (370, 945)],
    [(260, 980), (380, 990)],
    [(280, 1030), (370, 1035)]
]
for p1, p2 in whiskers_l:
    draw_face.line([p1, p2], fill=(20, 20, 25, 255), width=8)

whiskers_r = [
    [(654, 945), (754, 930)],
    [(644, 990), (764, 980)],
    [(654, 1035), (744, 1030)]
]
for p1, p2 in whiskers_r:
    draw_face.line([p1, p2], fill=(20, 20, 25, 255), width=8)

# Confident Open Smile Mouth
# Mouth Center: X=512, Y=1120
mouth_w = 90
mouth_h = 45
# Oral cavity (Dark wine-red)
draw_face.chord([cx - mouth_w, 1120 - mouth_h, cx + mouth_w, 1120 + mouth_h], 0, 180, fill=(89, 13, 34, 255))
# Pink Tongue at bottom
draw_face.chord([cx - 40, 1120, cx + 40, 1120 + mouth_h], 0, 180, fill=(255, 117, 143, 255))
# Upper Teeth Band (White)
draw_face.rectangle([cx - mouth_w + 12, 1120 - 4, cx + mouth_w - 12, 1120 + 16], fill=(255, 255, 255, 255))
# Vertical tooth divider lines
for tx in range(cx - mouth_w + 30, cx + mouth_w - 20, 20):
    draw_face.line([(tx, 1120 - 4), (tx, 1120 + 16)], fill=(200, 200, 210, 255), width=2)
# Outer black lip contour
draw_face.arc([cx - mouth_w, 1120 - mouth_h, cx + mouth_w, 1120 + mouth_h], 0, 180, fill=(20, 10, 10, 255), width=6)
draw_face.line([(cx - mouth_w, 1120), (cx + mouth_w, 1120)], fill=(20, 10, 10, 255), width=6)

face_path = os.path.join(CONTENT_DIR, "T_Naruto_Face_D.png")
img_face.save(face_path, "PNG")
print(f"Saved: {face_path}")

# =============================================================================
# 2. T_Naruto_Headband_D (1024x1024)
# =============================================================================
print("Authoring T_Naruto_Headband_D (1024x1024)...")
img_hb = Image.new("RGBA", (1024, 1024), (141, 153, 174, 255)) # Polished steel
draw_hb = ImageDraw.Draw(img_hb)

# Subtle metallic horizontal brushing
for y in range(0, 1024, 8):
    c_val = 141 + int(12 * math.sin(y * 0.05))
    draw_hb.line([(0, y), (1024, y)], fill=(c_val, c_val + 12, c_val + 33, 255), width=4)

# 4 Corner Dome Rivets (Circles with highlights)
rivet_centers = [(120, 180), (904, 180), (120, 844), (904, 844)]
for rx, ry in rivet_centers:
    draw_hb.ellipse([rx - 45, ry - 45, rx + 45, ry + 45], fill=(74, 85, 104, 255))
    draw_hb.ellipse([rx - 38, ry - 38, rx + 38, ry + 38], fill=(160, 174, 192, 255))
    draw_hb.ellipse([rx - 18, ry - 18, rx + 10, ry + 10], fill=(240, 245, 255, 255))

# Stamped Konoha Spiral Leaf Crest
# Center: (512, 512)
chx, chy = 512, 512
# Draw Spiral
spiral_pts = []
for deg in range(0, 720, 10):
    rad = math.radians(deg)
    r = 20.0 + 0.28 * deg
    sx = chx + r * math.cos(rad)
    sy = chy + r * math.sin(rad)
    spiral_pts.append((sx, sy))
draw_hb.line(spiral_pts, fill=(20, 25, 35, 255), width=22)

# Leaf triangle tip pointing left
leaf_tip = [(chx - 170, chy - 20), (chx - 90, chy - 90), (chx - 90, chy + 50)]
draw_hb.polygon(leaf_tip, fill=(20, 25, 35, 255))

hb_path = os.path.join(CONTENT_DIR, "T_Naruto_Headband_D.png")
img_hb.save(hb_path, "PNG")
print(f"Saved: {hb_path}")

# =============================================================================
# 3. T_Naruto_Emblem_D (1024x1024) - Uzumaki Clan Spiral
# =============================================================================
print("Authoring T_Naruto_Emblem_D (1024x1024)...")
img_emb = Image.new("RGBA", (1024, 1024), (255, 255, 255, 0))
draw_emb = ImageDraw.Draw(img_emb)

# Red Uzumaki Clan Circle
draw_emb.ellipse([100, 100, 924, 924], fill=(217, 4, 41, 255)) # #D90429 Crimson Red
draw_emb.ellipse([100, 100, 924, 924], outline=(150, 0, 25, 255), width=16)

# White/Black Uzumaki Spiral
uz_pts = []
for deg in range(0, 800, 8):
    rad = math.radians(deg)
    r = 30.0 + 0.40 * deg
    ux = 512 + r * math.cos(rad)
    uy = 512 + r * math.sin(rad)
    uz_pts.append((ux, uy))
draw_emb.line(uz_pts, fill=(255, 255, 255, 255), width=28)

emb_path = os.path.join(CONTENT_DIR, "T_Naruto_Emblem_D.png")
img_emb.save(emb_path, "PNG")
print(f"Saved: {emb_path}")

print("All 3 production textures authored successfully.")
