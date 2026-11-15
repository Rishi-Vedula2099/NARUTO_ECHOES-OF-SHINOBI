# NARUTO: ECHOES OF SHINOBI
# 02 — ANIME MATERIAL BIBLE
## *Authoritative Material System Specification (Revision 2)*
**Project:** NARUTO: ECHOES OF SHINOBI (Unreal Engine 5.8)  
**Document ID:** `VBI-MAT-002-REV2`  
**Master Shaders:** `M_AnimeCel_Master` (`/Game/Materials/Master/M_AnimeCel_Master`), `M_Anime_Outline` (`/Game/Materials/Master/M_Anime_Outline`)

---

## 1. CORE ARCHITECTURAL PRINCIPLE

A master material system must **never treat skin, hair, cloth, metal, wood, stone, foliage, and chakra VFX as if they are one surface type**. 

While all materials participate in the project's unified Stylized 3D Anime aesthetic, each material family requires a dedicated **Shading Profile** with distinct light-banding mathematical formulas, specular responses, normal interactions, and shadow floor clamps.

---

## 2. SURFACE-SPECIFIC SHADING PROFILES

```
M_AnimeCel_Master ARCHITECTURE
│
├── PROFILE 0: ANIME SKIN (Subsurface Warmth + Soft 2-Band Cel Ramp)
├── PROFILE 1: ANIME HAIR (Anisotropic Halo Highlight + Crisp Cel Split)
├── PROFILE 2: ANIME CLOTH (Micro-Velvet Sheen + Stepped Fold Shadows)
├── PROFILE 3: ANIME METAL (Sharp Specular Highlight + Stepped Cel Reflections)
├── PROFILE 4: ANIME EYES & CORNEA (High-Gloss Parallax + Catchlight Response)
├── PROFILE 5: PAINTERLY ENVIRONMENT (Wood, Stone, Clay Tiles + AO Bleed)
└── PROFILE 6: CHAKRA & JUTSU (Flow-Mapped Distortion + Controlled Emissive)
```

### Profile 0: Anime Skin (`MI_Naruto_Skin`)
* **Cel Band Formula:**
  $$\text{DiffuseFactor} = \text{saturate}\left(\frac{\mathbf{N} \cdot \mathbf{L} - \text{ShadowBias}}{\text{ShadowSoftness}}\right)$$
  $$\text{FinalDiffuse} = \text{lerp}(\text{ShadowColor}, \text{BaseColor}, \text{DiffuseFactor})$$
* **Shadow Floor Clamp:** Minimum luminance $\ge 0.20$ (peach/amber undertone `#E0A985`). Crushed black shadows on skin are strictly prohibited.
* **Subsurface Warmth:** A warm crimson/amber fringe is injected along the shadow terminator ($\mathbf{N} \cdot \mathbf{L} \approx \text{ShadowBias}$) to simulate light scattering through juvenile epidermis.
* **Roughness & Specular:** Roughness = $0.65$, Specular = $0.08$. Zero metallic. No harsh rim light (RimIntensity $\le 0.15$).

### Profile 1: Anime Hair (`MI_Naruto_Hair`)
* **Cel Band Formula:** Sharp 2-band step with minimal transition width ($\text{ShadowSoftness} = 0.05$).
* **Anisotropic Hair Highlight (Angelic Halo / 天使の輪):**
  $$\text{HairSpecular} = \left(\sin(\mathbf{T} \cdot \mathbf{H})\right)^{\text{SpecularPower}} \times \text{SpecularIntensity}$$
  Calculated using tangent vectors ($\mathbf{T}$) aligned along hair clump growth directions, producing a horizontal highlight ring across the blonde crown.
* **Shadow Floor:** Golden amber `#E5A800` (multiplier $0.68\times$).
* **Roughness & Specular:** Roughness = $0.40$, Specular = $0.35$. Controlled golden rim light.

### Profile 2: Anime Cloth & Bandages (`MI_Naruto_Tracksuit`, `MI_Naruto_Collar`, `MI_Naruto_Navy`)
* **Cel Band Formula:** Stepped 2-band response with broad shadow coverage to emphasize fabric folds.
* **Micro-Velvet Sheen:** Restrained Fresnel falloff tinted to cloth lit color to simulate fabric weave fuzz without washing out dark tones.
* **Shadow Floor:**
  - Vibrant Orange Bodice: Deep burnt orange `#D65A00` ($0.65\times$).
  - Midnight Navy Yokes: Dark indigo `#070D14` ($0.60\times$, never pure black `#000000`).
  - Fleece Collar: Warm shearling `#D8D2B4` ($0.75\times$).
* **Roughness & Specular:** Roughness = $0.55 – 0.85$, Specular = $0.05 – 0.15$. Zero metallic.

### Profile 3: Anime Metal & Plate (`MI_Naruto_Metal`)
* **Cel Band Formula:** High-contrast 3-band stepped response.
* **Specular Behavior:** Blinn-Phong specular with high exponent ($\text{Power} = 64.0$, $\text{Intensity} = 0.80$).
* **Roughness & Metallic:** Roughness = $0.25$, Metallic = $0.85$.
* **Shadow Floor:** Cool slate gray `#4A5568` ($0.50\times$).
* **Engraving Normal Integration:** Normal map depth $= 1.0$ for the stamped Leaf emblem and corner rivet domes.

### Profile 4: Anime Eyes & Cornea (`MI_Naruto_Eyes`)
* **Rendering Method:** Unlit or Semi-Lit emissive blend.
* **Iris Depth:** Deep cyan-to-navy gradient with pupil centered.
* **Catchlights:** Dual fixed white specular dots located at top-left quadrant ($10:30$ clock position) unaffected by sun movement to preserve anime expression.
* **Roughness:** $0.05$, Specular = $1.00$.

### Profile 5: Painterly Environment (Wood, Stone, Clay Tiles)
* **Diffuse Formula:** Painterly brushed albedo texture blended with soft-stepped ambient occlusion.
* **Shadow Color:** Warm violet-slate for architectural timber; cool moss-tinted gray for stone masonry.
* **Roughness:** $0.75 – 0.90$, Specular = $0.05$.

### Profile 6: Chakra & Jutsu VFX (`MI_AnimeJutsu`)
* **Material Domain:** Translucent / Additive.
* **Distortion:** Dynamic UV flow-map with scrolling Perlin noise.
* **Emissive Control:** Core luminance $2.5 – 4.0\text{ cd/m}^2$, soft outer fringe falloff, zero bloom blowout.

---

## 3. STRICT PROHIBITIONS & ANTI-BURNOUT RULES

1. **No Fresnel-to-Emissive Hacks:** Never connect a Fresnel node to the Emissive Color pin to brighten an untextured or dark mesh. This causes the character to glow like a ghost in shadows and washes out anime colors.
2. **No Pure Black Shadows:** All shadow floors must enforce a minimum luminance $\ge 0.15$ ($\ge 0.20$ on skin).
3. **No Blinding Emissive Overexposure:** Emissive intensity on characters is strictly restricted to active Jutsu/Chakra states ($0.0$ during normal gameplay).
4. **No Uncalibrated Auto-Exposure Compensation:** Materials must be tuned to physical daylight ($5400\text{K}$, $75,000\text{ Lux}$, EV $9.5 – 10.0$).
