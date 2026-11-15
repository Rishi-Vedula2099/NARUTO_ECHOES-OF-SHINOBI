# GLOBAL VISUAL ACCEPTANCE STANDARD (REV 2.0)
**Project:** NARUTO: ECHOES OF SHINOBI (Unreal Engine 5.8)  
**Governance Authority:** `GEMINI.md`, `AGENTS.md`, and Approved `EOS_MASTER_PRODUCTION_PLAN.md`  
**Reference Authority:** Bandai Namco *Naruto x Boruto Ultimate Ninja STORM CONNECTIONS* Visual Benchmark  
**Verification Protocol:** Decoupled Dual-Gate Inspection & Objective Binary Acceptance  

---

## 1. THE SUPREME DECOUPLED DUAL-GATE ARCHITECTURE

Character and environmental acceptance is permanently separated into two independent, non-interchangeable evaluation gates:

```
GLOBAL ACCEPTANCE ARCHITECTURE
│
├── GATE A: CHARACTER ART GATE (GATE_CHAR_ART)
│   ├── Target: Static 3D Anime Asset Fidelity vs 2D Official Reference Card
│   ├── Location: L_Naruto_Showcase (Neutral Studio Stage, 18% Reflectance Cyclorama)
│   ├── Cameras: 6 Standardized Fixed Ortho/Beauty Cameras (CAM_A - CAM_F)
│   └── Evaluates: 12-Point Morphological Translation, Hair Clumps, Quad Face Loops, UV Atlas, Surface Shaders
│
└── GATE B: GAMEPLAY INTEGRATION GATE (GATE_GAMEPLAY_INT)
    ├── Target: In-Engine Dynamic Playability & 60 FPS Performance
    ├── Location: L_Konoha_GoldenStreet (Living Konoha Central Avenue)
    ├── Camera: Dynamic 3rd-Person Follow Camera (SpringArm 380cm, FOV 48°)
    └── Evaluates: 52-Bone Rigging, Locomotion Cycles, Combat Combos, Rasengan VFX, Frame Time (<=16.67ms)
```

> [!IMPORTANT]
> **Supreme Invariance Rule:**
> **Passing Gate A does NOT pass Gate B. Passing Gate B does NOT pass Gate A.**
> A compiling character that moves and casts Rasengan at 60 FPS is a **STRICT FAILURE** if its hair is a chunky crown block or its face lacks hand-painted anime eyes and whiskers.
> Conversely, a high-detail 3D model that looks beautiful in static showcase is a **STRICT FAILURE** if it tears at the deltoids or drops below 60 FPS on the target GTX 1650.

---

## 2. GATE A: CHARACTER ART ACCEPTANCE STANDARD (`L_Naruto_Showcase`)

### 12-Point Morphological Translation Matrix (Reference: *Storm Connections* Card):
Every candidate character model must pass all 12 checkpoints:

| Checkpoint # | Morphological Feature | Target Specification | Allowable Variance | Verification Method |
|---|---|---|---|---|
| **CP-01** | **Total Height & Ratio** | $145.3\text{ cm}$ total height; exactly $1:5.4$ Genin head-to-body proportion. | $\pm 1.0\%$ | Orthographic measurement in `CAM_A` |
| **CP-02** | **Hair Clump Structure** | 28 distinct starburst clumps in 3 tiers with diamond cross-sections and knife-edge creases; tapered tips. | $\pm 0$ clump count; zero solid crowns | Hair close-up `CAM_F` inspection |
| **CP-03** | **Forehead Protector** | Curved metal plate ($0.4\text{ cm}$ thick), 4 corner dome rivets, stamped Leaf emblem, cloth knot + 2 dangling ribbon tails. | Zero plate distortion; cloth knot flush | Face close-up `CAM_E` inspection |
| **CP-04** | **Facial Anatomy** | Sculpted almond eye sockets, angled nose prism ($1.2\text{ cm}$ protrusion), full 3D oral cavity with upper white dental arch and tongue. | Anatomical quad loop topology | Close-up `CAM_E` wireframe inspection |
| **CP-05** | **Eye & Brow Features** | Large almond eyes, azure chakra blue gradient iris, black pupil, dual crisp white catchlights, angled blonde anime brows. | Non-distorted UV unwrap; 0% mirror seam | High-res diffuse texture audit |
| **CP-06** | **Cheek Whisker Marks** | 3 curved, tapered whisker stripes per cheek conforming to cheekbone curve. | Vector-clean resolution; organic taper | Close-up `CAM_E` texture inspection |
| **CP-07** | **Collar Construction** | High stand-up shearling fleece collar ($8.0\text{ cm}$ height, $4.5\text{ cm}$ roll dia); front split with silver zipper slider. | Physical thickness from all angles | Profile `CAM_C` and `CAM_B` inspection |
| **CP-08** | **Bodice & Yokes** | Tailored orange windbreaker; midnight navy shoulder yokes with $0.2\text{ cm}$ physical stepped seam along $45^\circ$ diagonal; elastic waist hem. | Seams modeled as geometric recesses | Three-quarter `CAM_B` inspection |
| **CP-09** | **Crests & Badges** | Circular crimson red Uzumaki crest with white spiral on upper back ($22\text{ cm}$ dia) and on left sleeve ($7.5\text{ cm}$ dia). | Zero distortion during arm rotation | Rear `CAM_D` and Side `CAM_C` inspection |
| **CP-10** | **Right Thigh Holster** | 6 overlapping white medical bandage tape wraps; charcoal leather kunai holster pouch with dual retaining straps and buckles. | Bandages must overlap physically | Side `CAM_C` and Three-Quarter `CAM_B` |
| **CP-11** | **Trousers & Cuffs** | Baggy orange shinobi trousers with knee bend crease folds; rolled cylindrical cuffs above ankles ($6.0\text{ cm}$ cuff roll). | Fabric billow above ankles | Full-body `CAM_A` and `CAM_B` |
| **CP-12** | **Sandals & Toes** | Midnight navy shinobi sandals with open toe box revealing 5 individually sculpted anime toes with nail bed creases; rubber tread sole. | 5 distinct sculpted toes | Low-angle foot inspection |

### Shading & Normal Protocols:
* **Projected Spherical Face Normals:** Vertex normals across the forehead, cheeks, and nose must be projected from a cranial proxy sphere, completely eliminating harsh polygonal shadow stair-stepping under direct sunlight.
* **Controlled Shadow Floors:** Minimum shadow luminance on skin $\ge 0.20$ (warm peach/amber `#E0A985`). Zero crushed black clipping.
* **Zero Fresnel-to-Emissive Burnout:** Emissive intensity on character materials must be locked to $0.0$ in review stages.

---

## 3. GATE B: GAMEPLAY INTEGRATION ACCEPTANCE STANDARD (`L_Konoha_GoldenStreet`)

### Locomotion & Combat Verification:
* [ ] **Idle Breathing:** Subtle natural sway of head, shoulders, and chest without jitter or foot sliding.
* [ ] **Walk & Run:** Foot planted firmly to cobblestones with zero ground sliding; arm swing cadence matches movement velocity.
* [ ] **Shinobi Low Sprint:** Forward torso lean, trailing arms, reactive cloth compression.
* [ ] **Jump & Landing Arc:** Anticipation crouch, explosive upward thrust, apex hang, and impact compression landing on ninja sandals.
* [ ] **Dodge Dash:** Rapid evasive dash with controlled camera lag and zero mesh tearing.
* [ ] **Combat Combos:** 3-hit melee strike sequence with clear anticipation, impact stop, and recovery frames.
* [ ] **Handsigns & Seals:** Articulated 5-finger deformation forming authentic shinobi seals (Tiger, Boar, Dragon).
* [ ] **Rasengan Execution:** Chakra sphere formation, swirling particle vortex, forward charge, and impact dissipation.

### Rigging & Deformation Integrity:
* [ ] **Deltoid Articulation:** Zero volume collapse or mesh tearing across shoulder clavicle joints during high-angle arm raises.
* [ ] **Pelvis & Hip Flexion:** Trousers maintain volume without crotch seam tearing during deep combat stances.
* [ ] **Collar Clearance:** High fleece collar clears jawline and chin during head turns without mesh clipping.
* [ ] **Ribbon Physics:** Headband ribbon tails sway naturally in reaction to character inertia.

---

## 4. ARCHITECTURAL & LANDMARK ACCEPTANCE STANDARD

### Konoha Golden Street Vertical Slice (`L_Konoha_GoldenStreet`):
* [ ] **Timber Construction:** Visible post-and-beam cedar frames ($25\times 25\text{ cm}$), mortise-and-tenon joints, structural corner columns, and exposed rafters.
* [ ] **Roof Tile Architecture:** Multi-tiered gabled roofs lined with curved terracotta clay tiles (`kawara`), carved eaves brackets (`tokyō`), and ridge end caps (`onigawara`).
* [ ] **Ichiraku Ramen Shopfront:** Open-front dining alcove, recessed cedar dining counter, 4 rounded stools, authentic 3-panel split noren fabric curtains ("一楽ラーメン") with wave folds, and hanging paper lanterns ($120\text{ cd/m}^2$ warm amber glow).
* [ ] **Central Avenue:** Broad paved stone cobblestone central avenue flanked by drainage curbs at $X = \pm 680\text{ cm}$. Zero default gray checkerboard panels.
* [ ] **Stylized Foliage:** Japanese Cedars (*cryptomeria*) and flowering pink Sakura cherry blossoms with particle petal drift; zero 2D billboard cross-quads in foreground.
* [ ] **Hokage Monument Vista:** Completely unobstructed central vanishing point framing the towering Hokage Rock cliff monument (Hashirama, Tobirama, Hiruzen, Minato face reliefs) under an azure painterly sky. Zero pitch-black voids.

### Valley of the End Landmark Benchmark (`L_Landmark_ValleyOfTheEnd`):
* [ ] **Confrontation Statues:** Massive carved stone statues of Hashirama Senju and Madara Uchiha forming the seal of confrontation (`対立の印`) across the river gorge waterfall, matching the official *Storm Connections* benchmark.
* [ ] **River Gorge Waterfall:** Stylized anime water cascade with foaming spray base, rising mist volume, and wet rock cliff reflections.

---

## 5. PERFORMANCE & HARDWARE BUDGET GATE

* [ ] **Target Hardware:** NVIDIA GeForce GTX 1650 4GB VRAM.
* [ ] **Native Resolution:** Native $1920 \times 1080$ locked.
* [ ] **Target Framerate:** $\ge 60\text{ FPS}$ locked (Total Frame Time $\le 16.67\text{ ms}$).
* [ ] **Game Thread Budget:** $\le 6.0\text{ ms}$.
* [ ] **Render Thread Budget:** $\le 5.5\text{ ms}$.
* [ ] **GPU Time Budget:** $\le 14.0\text{ ms}$.
* [ ] **1% Low Framerate:** $\ge 45\text{ FPS}$ under active combat combos and particle VFX.
* [ ] **VRAM Allocation:** $\le 3,400\text{ MB}$ total VRAM consumption.
