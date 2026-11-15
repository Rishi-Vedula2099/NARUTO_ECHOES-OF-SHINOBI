import os
import math
import struct

CONTENT_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\Characters\Naruto\Textures"
os.makedirs(CONTENT_DIR, exist_ok=True)

def write_tga_rgba(filepath, width, height, pixels):
    header = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, width, height, 32, 0x28)
    with open(filepath, "wb") as f:
        f.write(header)
        buf = bytearray(width * height * 4)
        idx = 0
        for r, g, b, a in pixels:
            buf[idx]   = b
            buf[idx+1] = g
            buf[idx+2] = r
            buf[idx+3] = a
            idx += 4
        f.write(buf)

# =============================================================================
# 1. T_Naruto_Face_D.tga (1024x1024)
# =============================================================================
print("Authoring T_Naruto_Face_D.tga (1024x1024)...")
W, H = 1024, 1024
# Grid initialized to Peach Skin (249, 213, 186, 255)
grid = [[(249, 213, 186, 255) for _ in range(W)] for _ in range(H)]

def set_pixel(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        grid[y][x] = color

def draw_circle(cx, cy, r, color, fill=True):
    for y in range(max(0, cy - r), min(H, cy + r + 1)):
        for x in range(max(0, cx - r), min(W, cx + r + 1)):
            d2 = (x - cx)**2 + (y - cy)**2
            if fill:
                if d2 <= r**2:
                    grid[y][x] = color
            else:
                if (r - 2)**2 <= d2 <= r**2:
                    grid[y][x] = color

def draw_ellipse(cx, cy, rx, ry, color):
    for y in range(max(0, int(cy - ry)), min(H, int(cy + ry + 1))):
        for x in range(max(0, int(cx - rx)), min(W, int(cx + rx + 1))):
            if ((x - cx)/rx)**2 + ((y - cy)/ry)**2 <= 1.0:
                grid[y][x] = color

def draw_line(x0, y0, x1, y1, color, thickness=1):
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    while True:
        draw_circle(x0, y0, thickness, color, fill=True)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy

# Center of face in cylindrical UV is at U=0.25 -> X=256 in 1024 canvas
fcx = 256
eye_y = 390
eye_offset = 62

# Left & Right Eyes
for is_left in [True, False]:
    ecx = fcx - eye_offset if is_left else fcx + eye_offset
    # White Sclera
    draw_ellipse(ecx, eye_y, 38, 22, (255, 255, 255, 255))
    # Outer Dark Blue Iris
    draw_circle(ecx, eye_y, 18, (30, 96, 145, 255))
    # Mid Azure Iris
    draw_circle(ecx, eye_y, 14, (78, 168, 222, 255))
    # Black Pupil
    draw_circle(ecx, eye_y, 7, (10, 15, 30, 255))
    # Specular Highlights
    draw_circle(ecx - 6, eye_y - 6, 4, (255, 255, 255, 255))
    draw_circle(ecx + 4, eye_y + 4, 2, (255, 255, 255, 230))
    # Upper Lash Line (Thick black curve)
    for lx in range(ecx - 42, ecx + 43):
        t = (lx - ecx) / 42.0
        ly = int(eye_y - 18 - 8 * (1.0 - t**2))
        draw_circle(lx, ly, 3, (15, 20, 25, 255))
    # Lower Eyelid Line
    for lx in range(ecx - 22, ecx + 23):
        t = (lx - ecx) / 22.0
        ly = int(eye_y + 20 + 3 * (1.0 - t**2))
        draw_circle(lx, ly, 1, (40, 25, 20, 200))

# Eyebrows (Angled Golden Blonde)
# Left Brow: (150, 340) -> (230, 350)
draw_line(150, 335, 230, 348, (230, 168, 0, 255), thickness=4)
draw_line(155, 337, 225, 346, (180, 120, 0, 255), thickness=2)
# Right Brow: (282, 350) -> (362, 340)
draw_line(282, 348, 362, 335, (230, 168, 0, 255), thickness=4)
draw_line(287, 346, 357, 337, (180, 120, 0, 255), thickness=2)

# 3 Whisker Marks on each cheek
whisker_y = [460, 485, 510]
for wy in whisker_y:
    # Left cheek whiskers
    draw_line(fcx - 125, wy - 5, fcx - 70, wy + 2, (20, 20, 25, 255), thickness=3)
    # Right cheek whiskers
    draw_line(fcx + 70, wy + 2, fcx + 125, wy - 5, (20, 20, 25, 255), thickness=3)

# Confident Open Smile Mouth
mouth_y = 560
# Oral cavity (Dark Wine Red)
for my in range(mouth_y - 2, mouth_y + 28):
    for mx in range(fcx - 45, fcx + 46):
        t = (mx - fcx) / 45.0
        if 1.0 - t**2 >= ((my - mouth_y) / 28.0)**2:
            grid[my][mx] = (89, 13, 34, 255)
# Pink Tongue at base
for my in range(mouth_y + 12, mouth_y + 28):
    for mx in range(fcx - 22, fcx + 23):
        t = (mx - fcx) / 22.0
        if 1.0 - t**2 >= ((my - (mouth_y + 12)) / 16.0)**2:
            grid[my][mx] = (255, 117, 143, 255)
# Upper White Teeth Band
for my in range(mouth_y - 1, mouth_y + 9):
    for mx in range(fcx - 38, fcx + 39):
        grid[my][mx] = (255, 255, 255, 255)
# Vertical tooth dividers
for tx in range(fcx - 30, fcx + 35, 10):
    for ty in range(mouth_y - 1, mouth_y + 9):
        grid[ty][tx] = (190, 195, 205, 255)
# Outer black smile curve
draw_line(fcx - 45, mouth_y, fcx + 45, mouth_y, (20, 10, 10, 255), thickness=3)
for mx in range(fcx - 45, fcx + 46):
    t = (mx - fcx) / 45.0
    my = int(mouth_y + 28 * math.sqrt(max(0.0, 1.0 - t**2)))
    draw_circle(mx, my, 2, (20, 10, 10, 255))

pixels_face = [grid[y][x] for y in range(H) for x in range(W)]
face_path = os.path.join(CONTENT_DIR, "T_Naruto_Face_D.tga")
write_tga_rgba(face_path, W, H, pixels_face)
print(f"Saved: {face_path}")

# =============================================================================
# 2. T_Naruto_Headband_D.tga (1024x1024)
# =============================================================================
print("Authoring T_Naruto_Headband_D.tga (1024x1024)...")
grid_hb = [[(141, 153, 174, 255) for _ in range(W)] for _ in range(H)]

# Subtle horizontal steel brushing
for y in range(H):
    val = int(141 + 10 * math.sin(y * 0.1))
    for x in range(W):
        grid_hb[y][x] = (val, val + 12, val + 33, 255)

# Corner Rivets
for rcx, rcy in [(120, 180), (904, 180), (120, 844), (904, 844)]:
    for y in range(rcy - 45, rcy + 46):
        for x in range(rcx - 45, rcx + 46):
            d = math.sqrt((x - rcx)**2 + (y - rcy)**2)
            if d <= 45:
                # Beveled rivet rim
                if d > 36:
                    grid_hb[y][x] = (60, 70, 85, 255)
                elif d < 18:
                    grid_hb[y][x] = (240, 245, 255, 255)
                else:
                    grid_hb[y][x] = (160, 174, 192, 255)

# Stamped Konoha Leaf Insignia (Spiral + Leaf Tip)
hcx, hcy = 512, 512
# Draw Archimedean Spiral
for deg in range(0, 720, 2):
    rad = math.radians(deg)
    r = 20.0 + 0.28 * deg
    sx = int(hcx + r * math.cos(rad))
    sy = int(hcy + r * math.sin(rad))
    for dy in range(-8, 9):
        for dx in range(-8, 9):
            if dx*dx + dy*dy <= 64:
                nx, ny = sx + dx, sy + dy
                if 0 <= nx < W and 0 <= ny < H:
                    grid_hb[ny][nx] = (20, 25, 35, 255)

# Leaf Tip Triangle (pointing left)
for y in range(hcy - 70, hcy + 50):
    for x in range(hcx - 170, hcx - 70):
        # triangle check
        if x - (hcx - 170) >= abs(y - hcy) * 1.2:
            grid_hb[y][x] = (20, 25, 35, 255)

pixels_hb = [grid_hb[y][x] for y in range(H) for x in range(W)]
hb_path = os.path.join(CONTENT_DIR, "T_Naruto_Headband_D.tga")
write_tga_rgba(hb_path, W, H, pixels_hb)
print(f"Saved: {hb_path}")

# =============================================================================
# 3. T_Naruto_Emblem_D.tga (1024x1024)
# =============================================================================
print("Authoring T_Naruto_Emblem_D.tga (1024x1024)...")
grid_emb = [[(255, 255, 255, 0) for _ in range(W)] for _ in range(H)]

ecx, ecy = 512, 512
r_outer = 410

# Circular Crimson Red Badge
for y in range(ecy - r_outer, ecy + r_outer + 1):
    for x in range(ecx - r_outer, ecx + r_outer + 1):
        d = math.sqrt((x - ecx)**2 + (y - ecy)**2)
        if d <= r_outer:
            if d > r_outer - 14:
                grid_emb[y][x] = (150, 0, 25, 255) # Dark edge
            else:
                grid_emb[y][x] = (217, 4, 41, 255) # Crimson red

# White Uzumaki Spiral
for deg in range(0, 800, 2):
    rad = math.radians(deg)
    r = 25.0 + 0.38 * deg
    ux = int(ecx + r * math.cos(rad))
    uy = int(ecy + r * math.sin(rad))
    for dy in range(-12, 13):
        for dx in range(-12, 13):
            if dx*dx + dy*dy <= 144:
                nx, ny = ux + dx, uy + dy
                if 0 <= nx < W and 0 <= ny < H:
                    grid_emb[ny][nx] = (255, 255, 255, 255)

pixels_emb = [grid_emb[y][x] for y in range(H) for x in range(W)]
emb_path = os.path.join(CONTENT_DIR, "T_Naruto_Emblem_D.tga")
write_tga_rgba(emb_path, W, H, pixels_emb)
print(f"Saved: {emb_path}")

print("All 3 TGA production textures authored successfully.")
