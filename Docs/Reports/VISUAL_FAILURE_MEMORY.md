# NARUTO: ECHOES OF SHINOBI
# VISUAL FAILURE MEMORY & RECTIFICATION ARCHIVE

**Status:** ACTIVE REPOSITORY MEMORY  
**Purpose:** Permanent record of visual failures, root causes, and non-negotiable prevention rules.

---

## VF-001 — Procedural Graybox Map Execution
- **Date:** 2026-10-01
- **Screenshot Evidence:** Mannequin standing among white cylinders and cubes with red Lumen error text.
- **Problem:** Game launched into procedural graybox testbed rather than the authored street.
- **Root Cause:** `RunGame.bat` and `LaunchGame.ps1` default Option 1 was hardcoded to `/Game/Maps/Konoha/L_Konoha_Phase13_District`.
- **Permanent Lesson:** C++ actor existence does not equal visual completion. Launchers must default to authored Golden maps.
- **Prevention Rule:** Option 1 must permanently launch `/Game/Maps/GoldenTest/L_Konoha_GoldenStreet`.

---

## VF-002 — Lumen Ray Tracing Warning & Overexposed Ambient Glare
- **Date:** 2026-10-01
- **Screenshot Evidence:** Red banner: "Lumen is enabled, but has no ray tracing data and won't operate correctly." Scene washed out in blinding white-blue glare.
- **Problem:** Lumen software distance fields failed to generate, destroying indirect lighting and occlusion.
- **Root Cause:** Lumen GI was enabled in `DefaultEngine.ini` while mesh distance fields were disabled.
- **Permanent Lesson:** Visual Style > Technology. High-end GI features must not be enabled when they break the target visual aesthetic or trigger viewport error banners.
- **Prevention Rule:** Use Screen Space GI + 4-cascade high-res shadow maps with locked exposure for GTX 1650 60 FPS anime rendering.

---

## VF-003 — Missing Protagonist Model (White Mannequin Fallback)
- **Date:** 2026-10-01
- **Screenshot Evidence:** Generic cylinder/capsule mannequin with eye visor.
- **Problem:** Naruto character model did not render.
- **Root Cause:** `AEOSCharacterBase::VisualProfile.CharacterID` was uninitialized in constructor, so soft reference to `SK_Naruto_Genin` was left null.
- **Permanent Lesson:** Character runtime validation must explicitly verify `CharacterID != ""` and load production mesh + materials.
- **Prevention Rule:** `AEOSCharacterBase` constructor and `BeginPlay` must default to `CHAR_NARUTO`.

---

## VF-004 — Crushed Dark Void with Blinding White Emissive Wall
- **Date:** 2026-10-01
- **Screenshot Evidence:** Black sky/environment void on left, pitch-black character silhouette in center, and blinding 255,255,255 white glowing rectangular wall on right.
- **Problem:** The scene lacks ambient daylight; point lights on paper lanterns placed next to the shop wall are blowing out the material to pure white, while the sky and sun fail to illuminate the character.
- **Root Cause:**
  1. Directional Sun was not illuminating the street correctly (light angle or obstacle occlusion).
  2. Point lights placed at lanterns had high intensity directly against the wall surface with no light falloff exponent or bad material roughness.
  3. Sky Atmosphere was in a black void because there was no SkyDome / SkyAtmosphere directional sun coupling in the level.
  4. The character in the level was rendered unlit or shadowed in pitch black because ambient fill was missing.
- **Permanent Lesson:** Do not place point lights directly against diffuse/emissive walls. Directional daylight must illuminate both character and street evenly with soft azure sky fill.
- **Prevention Rule:** Test lighting with a dedicated SkyDome + Directional Sun + SkyLight with cast shadows, ensuring ambient light minimum level is never 0 (no crushed black silhouettes).

---

## VF-005 — Phase 1 Rendering Baseline Fix (Root Cause Resolution)
- **Date:** 2026-10-02
- **Problem:** Recurring black void and white blowout scenes across multiple sessions.
- **Root Causes Identified (3):**
  1. **DirectionalLight intensity = 65000.0 lux** in `BuildAnimeDaylightLighting()` — astronomically high, causing white blowout on all materials.
  2. **VillageBuilder disabled ALL lighting** when authored maps had ≥5 StaticMeshActors but the authored map had no dedicated DirectionalLight actors — causing BLACK VOID.
  3. **Lumen GI enabled** (`r.DynamicGlobalIlluminationMethod=1`) without mesh distance fields, causing "Lumen has no ray tracing data" red banner + visual corruption.
  4. **AutoExposure enabled** (`r.DefaultFeature.AutoExposure=True`) causing unstable brightness pumping between frames.
- **Fixes Applied:**
  1. Reduced DirectionalLight intensity from 65000.0 to 8.0 lux.
  2. VillageBuilder now checks if authored map has its own DirectionalLight before disabling builder lighting; provides fallback lighting if map has none.
  3. Disabled Lumen (`r.DynamicGlobalIlluminationMethod=0`), using Screen Space GI instead.
  4. Disabled AutoExposure (`r.DefaultFeature.AutoExposure=False`), using manual exposure control.
  5. Added SkyLight + HeightFog configuration to `BuildAnimeDaylightLighting()` so all lighting components are initialized properly.
- **Prevention Rule:** NEVER set DirectionalLight intensity above 10.0 for anime rendering. NEVER disable lighting without verifying the map has alternative lighting actors. ALWAYS use manual exposure for stable scenes.

---

## VF-006 — Village NPC Mesh Loading in BeginPlay Only (Invisible in Viewport)
- **Date:** 2026-10-19
- **Problem:** `AEOSVillageNPC` actors placed in `L_Konoha_GoldenStreet` had `Mesh=NONE` and `Mat=NONE` in editor inspection and did not visually render in the Unreal Editor viewport without starting PIE.
- **Root Cause:** `NPCVisualMeshComp` was dynamically allocated via `NewObject<UStaticMeshComponent>` only inside `BeginPlay()`, which never executes in the Editor viewport outside of PIE.
- **Fix Applied:**
  1. Initialized `NPCVisualMeshComp = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("NPCVisualMeshComp"));` in `AEOSVillageNPC` constructor and attached to `CapsuleComponent`.
  2. Implemented `OnConstruction(const FTransform& Transform)` and `ApplyNPCTypeVisuals()` to resolve and bind the matching stylized mesh and anime material instance at edit-time and run-time.
  3. Preserved custom authored IDs, names, and dialogue lines when properties are populated.
- **Prevention Rule:** ALL visual components for characters, NPCs, props, and environment actors MUST be created as default subobjects or bound in `OnConstruction()` so production meshes render natively in the Unreal Editor viewport.

---

## VF-007 — Training Dummy /Engine/BasicShapes/Cylinder Fallback Elimination
- **Date:** 2026-10-20
- **Problem:** `AEOSTrainingDummy` constructor was bound to `/Engine/BasicShapes/Cylinder.Cylinder`, emitting continuous `TECHNICAL_DEBUG_ASSET` warnings in every run and rendering an untextured primitive cylinder fallback in editor viewports when unassigned.
- **Root Cause:** Placeholder `/Engine/BasicShapes/Cylinder` was used as constructor fallback pending authoring of `SM_Prop_TargetBoard` and `SM_Prop_TrainingLog_Post`.
- **Fix Applied:**
  1. Authored and imported production `SM_Prop_TargetBoard` static mesh with `MI_AnimeCloth`.
  2. Assigned `MI_AnimeWood` to `SM_Prop_TrainingLog_Post`.
  3. Replaced `CylinderFinder` in `AEOSTrainingDummy` constructor and `OnConstruction` with direct bindings to `SM_Prop_TrainingLog_Post` and `SM_Prop_TargetBoard`.
  4. Fully eradicated `/Engine/BasicShapes` reference from the combat pipeline.
- **Prevention Rule:** NEVER use `/Engine/BasicShapes` primitives in gameplay or combat actor constructors. Always author or bind canonical production meshes directly.

---

## VF-008 — Golden Street Tilted Geometry, Pitch-Black Shadow & Mannequin Monomaterial
- **Date:** 2026-10-21
- **Problem:** Level actors tilted 45°-90° on their sides with a giant pagoda barrel blocking the street; pitch-black shadow over roadway; hero character rendered as a pale single-material silhouette.
- **Root Causes:**
  1. Python `unreal.Rotator(*rot)` positional unpacking mapped the 2nd element to Pitch instead of Yaw, tilting buildings onto their sides.
  2. A 24,000-unit giant Hokage cliff box rotated -90° sliced down the street, casting an enormous shadow and occluding sun/sky.
  3. Directional sun low angle (pitch=-35°, yaw=55°) caused buildings and foliage behind the player to cast long occluding shadows over the avenue.
  4. Hero OBJ lacked `usemtl` tags, causing UE5 to merge all faces into Section 0 and assign pale skin material over the entire character.
- **Fix Applied:**
  1. Rebuilt level using explicit keyword rotators: `unreal.Rotator(pitch=0.0, yaw=yaw, roll=0.0)`.
  2. Removed occluding cliff box and set North Star backdrop at Y=3600 horizon.
  3. Re-authored `SK_Naruto_Genin.obj` with 5 distinct material groups (`Skin`, `Headband`, `Hair`, `Collar`, `Tracksuit`), smoothed vertex normals, and bound all 5 anime material instances.
  4. Aligned high anime sun (pitch=-70°, yaw=90°, 8.5 lux) down avenue axis; boosted SkyLight ambient fill to 8.5 lux (soft azure) and locked PostProcess exposure.
- **Prevention Rule:** Always use explicit keyword rotators (`pitch=0, yaw=Y, roll=0`) in Unreal Python scripts. Always declare `usemtl` per section in authored OBJs. Use high overhead sun (`pitch <= -65°`) aligned with avenue axes to prevent cross-street occlusion.

---

## VF-009 — Master Cel Material Pin Disconnect, Slicing Backdrop & Zero-Irradiance SkyLight
- **Date:** 2026-10-21
- **Problem:** Scene rendered with grey checkerboard materials on road, buildings, and hero character; a giant vertical board sliced down the avenue; shadowed surfaces fell to pitch-black void.
- **Root Causes:**
  1. `MEL.connect_material_expressions(tex_param, "RGB", ...)` failed because TextureSampleParameter2D default output pin is `""` (Color), not `"RGB"`. The unconnected Multiply node caused master shader compilation failure, falling back to WorldGrid checkerboard.
  2. `Backdrop_Konoha_NorthStar_Vista` plane was rotated `Rotator(pitch=0, yaw=90, roll=-90)`, aligning its edge along the street and slicing through the avenue center.
  3. `SkyLight` had `real_time_capture = False` with no pre-baked cubemap, yielding zero indirect irradiance and pitch-black shadows.
- **Fix Applied:**
  1. Rewrote `M_AnimeCel_Textured_Master` with valid default `T_Cobblestones_D` texture, connected using `""` to BaseColor and an Emissive ambient floor (0.22).
  2. Re-parented all material instances (`MI_Road_Cobblestone`, `MI_Bld_Ichiraku_Wood`, `MI_Bld_Ichiraku_Roof`, `MI_Bld_Ichiraku_Noren`, `MI_Naruto_Tracksuit`, etc.) and updated all mesh slot bindings.
  3. Re-aligned backdrop plane to `Rotator(pitch=90.0, yaw=0.0, roll=0.0)` spanning X = -3250 to +3250 at Y = 3600 facing the camera.
  4. Enabled `SkyLight.real_time_capture = True` and set azure lower hemisphere fill.
- **Prevention Rule:**
  - Always use `""` (empty string) for default Color output pins in `unreal.MaterialEditingLibrary`.
  - Always assign a valid default `Texture` to `MaterialExpressionTextureSampleParameter2D` before compiling.
  - Never disable SkyLight real-time capture without an authored high-resolution sky cubemap.

---

## VF-010 — Procedural Box Mannequin & Monolithic Brown Box Architecture Passed as Production Golden Street
- **Date:** 2026-10-23
- **Problem:** Standalone engine captures (`ScreenShot00021.png` / `ScreenShot00023.png`) revealed primitive block limbs on Naruto, monolithic brown box buildings, excessively thick slab roofs, and tunnel corridor perspective.
- **Root Causes:**
  1. **Procedural Geometry Substitute:** Hero character, buildings, and vegetation were generated via procedural Python box/cylinder concatenation scripts (`make_box`, `make_cylinder`) rather than genuine authored 3D stylized models.
  2. **Runtime C++ Slot Array Conflict:** `AEOSCharacterBase::ResolveProductionVisualDefaults` hardcoded a 5-material array for `CHAR_NARUTO`, overriding material slots at runtime without supporting multi-slot models.
  3. **Tight Building Setbacks:** Structures placed at $X = \pm 480$ with eaves reaching $X = \pm 250$ occluded the camera frustum into an unnatural narrow tunnel.
- **Permanent Lesson:** A technical PASS (mesh exists, materials assigned, actor transforms valid, FPS stable) MUST NEVER be treated as an artistic PASS. Scaffolding and procedural boxes are not production assets.
- **Prevention Rule:**
  1. Reject all procedural primitive concatenations for hero characters and hero architecture.
  2. Enforce Phase Gate progression requiring side-by-side reference verification before declaring visual completion.
  3. Character runtime materials must be mapped dynamically by material slot name rather than hardcoded index arrays.

---

## VF-011 — Proving Ground Map Misdirection & Missing C++ Runtime Skeletal Mesh Assignment
- **Date:** 2026-10-30
- **Screenshot Evidence:** `runtime_smoke_test_failure_baseline.jpg` (`media_1793283768094_460b3b9b.jpg`): Grey untextured proxy character standing in front of floating material spheres, wooden training dummy, and reflective test rails under an unpopulated sky in `L_VisualAssetSmokeTest`.
- **Classification:** `DEF-001` (Character Mesh Defect) & `DEF-004` (Scene Misdirection)
- **Root Causes:**
  1. **Map Misdirection:** Standalone automation launcher dispatched to `L_VisualAssetSmokeTest` (calibration testbed) rather than the primary golden map `L_Konoha_GoldenStreet`.
  2. **Missing C++ Skeletal Mesh Assignment:** `AEOSCharacterBase::SetupStylizedVisualMesh()` only set relative transform `(0, 0, -96)` and `(0, -90, 0)` but lacked `SetSkeletalMeshAsset(...)` and `SetAnimInstanceClass(...)`, leaving dynamically spawned pawns with fallback/proxy geometry.
  3. **Unresolved External Linker Symbols:** `ValidateVisualAssetIntegrity`, `ApplyMeshComponentLayout`, `ResolveProductionVisualDefaults`, and `SpawnJutsuVFXAtSocket` were declared in `EOSCharacterBase.h` but lacked function definitions in `EOSCharacterBase.cpp`, breaking UBT compilation.
  4. **Facial Feature Defect:** Character model lacked facial textures, catchlights, whiskers, and blend shapes.
- **Fix Applied:**
  1. Implemented all declared C++ methods in `EOSCharacterBase.cpp`: `ValidateVisualAssetIntegrity(bool)`, `ResolveProductionVisualDefaults()`, `ApplyMeshComponentLayout()`, `SetupStylizedVisualMesh()`, and `SpawnJutsuVFXAtSocket()`.
  2. Bound canonical soft object paths for `SK_Naruto_Genin`, `ABP_Naruto_Genin`, 7 `MI_Naruto_*` materials, and `NS_Rasengan_Orb_Master` Niagara system in `AEOSCharacterBase::AEOSCharacterBase()`.
  3. Recompiled `EchoesOfShinobiEditor Win64 Development` via UBT with 0 errors.
  4. Authored high-resolution 2048x2048 anime facial texture `T_Naruto_Genin_D.tga` and connected to `MI_Naruto_Skin`.
  5. Synchronized the 7-slot production skeletal mesh across all mesh registry paths (`/Game/Characters/Naruto/Meshes/SK_Naruto_Genin_Rigged/SkeletalMeshes/SK_Naruto_Genin`, `/Game/Characters/Naruto/Meshes/SK_Naruto_Genin_Rigged/SkeletalMeshes/SK_Naruto_Genin_Rigged`, and `/Game/Characters/Naruto/Meshes/SK_Naruto_Genin`).
  6. Replaced proxy actor in `L_VisualAssetSmokeTest` and spawned hero Naruto in `L_Konoha_GoldenStreet`.
  7. Rendered native 1080p runtime evidence: `gate2_naruto_face_closeup.png`, `gate2_naruto_three_quarter_fresh.png`, and `gate2_konoha_golden_street_fresh.png`.
- **Permanent Prevention Rule:**
  - Never allow standalone launchers to route default execution to `L_VisualAssetSmokeTest`. Default map must permanently remain `/Game/Maps/GoldenTest/L_Konoha_GoldenStreet`.
  - In `AEOSCharacterBase`, constructor and `SetupStylizedVisualMesh()` must synchronously load and assign production skeletal mesh and material slots.
  - Automation tests must enforce that `Shinobi->ValidateVisualAssetIntegrity()` returns verdicts for all slots and fails if any placeholder/basic shape is detected.

---

## VF-012 — Procedural Primitive Concatenation vs. Refined Anime Geometry Standard
- **Date:** 2026-10-31
- **Screenshot Evidence:** Procedural concentric ellipse lofts, cone hair spikes, and flat box-stacked buildings in `L_Konoha_GoldenStreet`.
- **Classification:** `ASSET_DEFECT` / `PRIMITIVE_SUBSTITUTION_DEFECT`
- **Root Causes:**
  1. Early scripts generated character models via concentric ellipse lofts (`make_profile_loft`) and basic cones for hair spikes rather than anatomical polygonal facial planes, 3D oral cavity with individual teeth, and faceted hair clumps.
  2. Architectural models used stacked rectangular prisms (`make_box`) lacking curved terracotta roof tiles (`kawara`), eaves brackets (`tokyō`), sliding lattice shoji screens, or authentic timber joinery.
  3. The Hokage Monument was placed as a flat 2D plane backdrop instead of an authored 3D sculpted canyon mountain cliff with the four Hokage face reliefs.
- **Fix Applied:**
  1. **Refined Hero Character Model (`SK_Naruto_Genin` / `SK_Naruto_Genin_Rigged.glb`):**
     - Authored `author_refined_production_naruto.py` producing 3,899 clean triangles with 0 degenerate indices and 0 zero-area triangles across 7 production material slots.
     - 3D oral cavity with upper and lower curved dental arches (individual teeth) and tongue in Naruto's open grin.
     - Modeled curved metal forehead plate with stamped Konoha crest and 4 corner dome rivets.
     - 28 faceted anime hair clumps with knife-edge crease ridges catching cel-shading light bands.
     - High stand-up shearling fleece collar with rolled cylindrical rim, zipper track, and silver teardrop slider.
     - Tailored orange windbreaker jacket with navy shoulder yokes, elastic waist hem, and back Uzumaki crest.
     - Rolled-up double-layer wrist cuffs and articulated shinobi hands with palms, thumbs, and knuckles.
     - Right thigh white medical bandage wraps and black kunai holster pouch with buckle.
     - Baggy ninja trousers with knee crease folds and rolled ankle cuffs.
     - Authentic navy sandals with 5 individually sculpted anime toes and rubber tread soles.
  2. **Refined Japanese Timber Architecture (`SM_Bld_IchirakuRamen`, Residences, Monument):**
     - Authored `author_refined_konoha_architecture.py` replacing box primitives with post-and-beam cedar frames, mortise-and-tenon joints, recessed dining counter, 4 turned wooden bar stools, 3-panel split noren fabric curtains with wavy folds ("一楽ラーメン"), hanging paper lanterns, and curved terracotta roof tiles.
     - Authored 3D sculpted canyon cliff with the carved stone face reliefs of Hashirama, Tobirama, Hiruzen, and Minato.
  3. **Refined Valley of the End Benchmark (`SM_Lnd_ValleyOfTheEnd_Statues`):**
     - Authored `author_refined_valley_of_the_end.py` depicting Madara Uchiha and Hashirama Senju forming the confrontation hand seal (`対立の印`) across the roaring river gorge waterfall.
  4. **Runtime Verification:** Captured native 1080p verified frames `ScreenShot00057.png` (`golden_street_runtime_verified.png`) and `ScreenShot00058.png` (`naruto_showcase_runtime_verified.png`).
- **Permanent Prevention Rule:**
  - Never generate production characters or buildings by stacking primitive geometric shapes (boxes, cones, cylinders).
  - Every character must adhere to the 5-component standard (Anatomical Head + Modeled Oral Cavity & Teeth + 4-Rivet Headband + Faceted Anime Hair Clumps + Tailored Cloth Folds & Rolled Cuffs + Exposed Toes Sandals).
  - Every environment must feature authored timber framing, curved roof tiles, and 3D landmark vistas.

---

## VF-013 — Character Soft Object Resolution Typo in C++
- **Date:** 2026-10-31
- **Screenshot Evidence:** Mannequin cylinder mesh rendering in game instead of imported 3,899-triangle Naruto model.
- **Classification:** `C++_ASSET_RESOLVER_DEFECT`
- **Root Cause:**
  - `Source/EchoesOfShinobi/Private/Character/EOSCharacterBase.cpp` line 81 requested `/Game/Characters/Naruto/Meshes/SK_Naruto_Genin_Rigged/SkeletalMeshes/SK_Naruto_Genin`.
  - The actual asset name imported via GLB was `SK_Naruto_Genin_Rigged.SK_Naruto_Genin_Rigged`.
  - The missing `_Rigged` suffix caused `FSoftObjectPath::TryLoad()` to return `nullptr`, triggering a silent fallback to the legacy test cylinder.
- **Fix Applied:**
  - Corrected path in `EOSCharacterBase.cpp` line 81 to include `.SK_Naruto_Genin_Rigged`.
  - Recompiled C++ editor target in 24.7s (`Result: Succeeded`).
  - Verified via runtime resolver probe: loaded `USkeletalMesh`, 7 slots mapped to `MI_Naruto_*`.
- **Permanent Prevention Rule:**
  - Always verify the exact `Package.AssetName` suffix when binding soft object paths in C++.
  - Asset resolvers must log an explicit red error and halt if an asset fails to resolve; silent fallbacks are strictly prohibited.

---

## VF-014 — Procedural Scaffolding vs. Official Anime Production Standard
- **Date:** 2026-10-31
- **Screenshot Evidence:** Faceted crown hair clumps, flat facial planes, untextured peach skin, and blocky cloth volumes in `ScreenShot00058.png` and `ScreenShot00060.png`.
- **Target Reference Authority:** Bandai Namco *Storm Connections* Naruto Genin Card (`media_1793439416706_1640a8b7.jpg`).
- **Classification:** `P0_CRITICAL_ASSET_GAP` / `BLOCKED_ASSET_AUTHORING`
- **Root Cause Analysis:**
  - Does the actual Naruto skeletal mesh have the geometry, UVs, materials, textures, normals, and rig required to achieve the target? **NO.**
  - The current mesh is a 3,899-triangle mathematical procedural loft.
  - It lacks quad-loop facial topology, sculpted eye sockets, 3-tier tapered hair clumps, canonical 2K UV atlas unwrap, hand-painted anime textures, projected spherical facial normals, and a 52-bone articulated anime skeleton.
  - Previous plans attempted to treat procedural scaffolding as production-ready and fix defects through material parameter tweaks or Python texture scripts.
- **Fix Applied:**
  - Formally rejected the procedural mesh as production-ready (`ART_GATE = FAIL`).
  - Designated asset status as `BLOCKED_ASSET_AUTHORING` under Non-Negotiable Rule 4.
  - Authored comprehensive 8-section DCC production contract (`CHARACTER_CONSTRUCTION_SPECIFICATION.md`).
  - Decoupled acceptance into two independent gates: Character Art Gate (`L_Naruto_Showcase`) vs Gameplay Integration Gate (`L_Konoha_GoldenStreet`).
- **Permanent Prevention Rule:**
  - Never declare visual completion on procedural scaffolding geometry.
  - Never attempt to solve geometric, UV, or normal deficiencies through material, lighting, or exposure compensation.

---

## VF-015 — Showcase Physics Simulation & Default Pawn Camera Occlusion
- **Date:** 2026-10-31
- **Screenshot Evidence:** In `ScreenShot00060.png`, standalone hero actor fell flat on the floor while foreground player pawn's back blocked the camera.
- **Classification:** `REVIEW_STAGE_CONFIG_DEFECT`
- **Root Cause:**
  - The art review level `L_Naruto_Showcase` used the gameplay GameMode (`AEOSGameModeBase`), which automatically spawned `AEOSCharacterBase` at `PlayerStart`.
  - The spawned standalone actor had `bSimulatePhysics = True` or default physics asset ragdolling without a locked root.
  - The player's 3rd-person spring arm camera framed the back of the player character rather than the stationary showcase actor.
- **Fix Applied:**
  - Locked hero actor with `skc.set_simulate_physics(False)`, `skc.set_collision_enabled(NoCollision)`.
  - Configured 6 dedicated review camera actors (`CAM_A` through `CAM_F`) at neutral studio distances ($50\text{mm}$ and $85\text{mm}$).
  - Aligned `PlayerStart` directly to `CAM_B` (Front Three-Quarter view) at $(180, -260, 95)$ facing $(0, 0, 95)$.
- **Permanent Prevention Rule:**
  - Art review showcase levels must permanently decouple from gameplay pawn physics and camera collision.
  - Showcase actors must remain kinematic and physics-disabled with neutral, fixed review camera profiles.


## VF-016 — Blinding White Overexposure From Uncalibrated Sun Lux
- **Date:** 2026-11-01
- **Screenshot Evidence:** In `ScreenShot00062.png`, the entire viewport is completely blown out to blinding pure white with no visible geometry or sky.
- **Classification:** `LIGHTING_DEFECT`
- **Root Cause:**
  - `Scripts/fix_sky_and_sun_lighting.py` set the Directional Sun intensity to `65000.0` Lux, attempting to use physical outdoor sunlight values.
  - The project's calibrated post-process exposure volume operates on clamped min/max brightness = 1.0 (calibrated for an authoritative 12.0 Lux key light). Setting 65,000 Lux caused massive 5400x overexposure blowout, violating Core Law 2 ("Scenes with blinding white overexposure are STRICT FAILURES").
- **Fix Applied:**
  - Restored Directional Sun intensity to calibrated 12.0 Lux (5400K, Pitch=-35.0, Yaw=50.0).
  - Maintained SkyLight at 3.0 intensity with Azure fill (`(185, 220, 255)`).
  - Maintained PostProcessVolume clamped histogram EV min/max = 1.0 and bloom intensity = 0.35.
- **Permanent Prevention Rule:**
  - Never set raw physical sun values (e.g. 65,000+ Lux) into levels that use clamped post-process anime exposure.
  - Always enforce the calibrated lighting contract: 12.0 Lux key light, 3.0 SkyLight fill, EV 1.0 clamped.

---

## VF-017 — Mechanical Assembly & Sharp Spike Silhouette in DCC-02D
- **Date:** 2026-11-02
- **Screenshot Evidence:** `DCC02D_Head_Front.png`, `DCC02D_Head_Profile.png`.
- **Classification:** `ASSET_DEFECT` / `CHARACTER_LIKENESS_DEFICIT`
- **Verdict:** `ART APPROVAL DENIED — DCC-03 ON HOLD`
- **Problem:** DCC-02D established clean quad manifold topology and integrated the neck interface, but visually failed to evoke Naruto Genin. Geometry read as sharply pointed geometric spikes and an angular, mechanically assembled face mask without organic anime anatomy.
- **Root Cause:**
  1. Hair spikes were modeled as isolated geometric cones radiating outward without organic clumping, curve flow, or bangs layering.
  2. Face planes lacked juvenile softness; jaw was narrow/pinched without malar fullness.
  3. Eye and mouth features were flat geometry floating on the face rather than integrated into recessed orbital and oral anatomy.
- **Fix Applied:** Formulated Revision 01 Art Direction contract and proceeded to Phase DCC-02E.
- **Permanent Prevention Rule:** Technical mesh cleanliness (manifold quad topology, valid edge loops) is only a technical prerequisite, NOT visual completion. Character likeness requires anatomical anime volume, cohesive hair clustering, and expressive facial staging matching the visual benchmarks.

---

## VF-018 — Elongated Cranium Profile & Starburst Clumping in DCC-02E
- **Date:** 2026-11-02
- **Screenshot Evidence:** `DCC02E_Head_Front.png`, `DCC02E_Head_Profile.png`, `DCC02E_Head_ThreeQuarter.png`, `DCC02E_Head_Rear.png`.
- **Classification:** `ASSET_DEFECT` / `PROFILE_AND_IDENTITY_DEFICIT`
- **Verdict:** `DCC_02E_VISUAL_ACCEPTANCE_DENIED — REVISION REQUIRED`
- **Problem:** Frontal eye readability and whiskers improved, but the model still reads as a stylized prototype rather than a polished Naruto asset. Specific failures:
  1. Profile & Cranium: Elongated, almost bald cranium with headband dominating silhouette; lacked occiput volume, proper nose projection slope, and lip/chin curvature.
  2. Facial Identity: Midface elongated and flat; mouth too small/weak and placed too low; cheeks lacked juvenile anime fullness; nose bridge too narrow/geometric.
  3. Hair Clumps: Looked like isolated radial cones (starburst pattern) rather than connected primary locks framing the head.
  4. Rear Scalp & Headband: Visibly jagged scalp-to-cloth boundary; ribbons read as flat extruded paper strips rather than volumetric fabric with knot depth.
- **Fix Applied:** Paused modeling, preserved DCC-02E baseline, incorporated user's 7 canonical benchmark references, and formulated Phase DCC-02F Master Execution Plan.
- **Permanent Prevention Rule:**
  1. Never evaluate character head models from front orthographic view alone; profile and three-quarter angles must be sculpted against canonical silhouette benchmarks (`Ref_Profile_LineArt.jpg` and `Ref_Naruto_Storm_3D_Production.jpg`).
  2. Hair clumps must be modeled as hierarchical groups (primary masses with secondary tufts) with thickness and volume, not isolated radial cones.
  3. Mouth and cheek volumes must embody youthful anime fullness and expressive smirks rather than diminutive neutral slots.

---

## VF-019 — Procedural Symbolic Assembly vs. Coherent Anime Character Sculpt in DCC-02F
- **Date:** 2026-11-04
- **Screenshot Evidence:** `DCC02F_Head_Front.png`, `DCC02F_Head_Profile.png`, `DCC02F_Head_ThreeQuarter.png`, `DCC02F_Head_Rear.png`, `DCC02F_Comparison_Likeness_Overlay.png`, `DCC02F_Comparison_Profile_Overlay.png`.
- **Classification:** `PIPELINE_ARCHITECTURE_DEFECT` / `PROCEDURAL_SYMBOL_ASSEMBLY_VS_SCULPTED_ANATOMY`
- **Verdict:** `DCC-02F REJECTED — INSPECTION & PIPELINE CORRECTION MANDATED`
- **Problem:** DCC-02F achieved mathematical neck interface precision and quad cleanliness, but completely failed to produce a convincing Naruto character sculpt. The head reads as an assemblage of disconnected symbols: thin needle-like hair spikes, shallow facial planes, floating eye elements, detached brow lines, abrupt headband transitions, and a flat rear silhouette.
- **Root Cause Analysis:**
  1. **Algorithmic/Procedural Over-Reliance:** Constructing geometry via procedural Python scripts using parametric rings (223 vertices for face) and 4-sided wedge cones (165 vertices for hair). Mathematical coordinate alignment produces unnatural planar interpolations between points.
  2. **Spikes vs. Hairstyle:** Hair modeled as 20 individual pointed wedges rooted radially into a hemisphere rather than broad, overlapping sculptural hair masses with volume, depth, and directional flow.
  3. **Symbolic vs. Anatomical Facial Layers:** Features were applied as floating surface markings rather than built upon unified primary skull/facial volumes (Loomis/anime planar head).
- **Fix Applied:** Formally halted modeling; preserved DCC-02F baseline; initiated full forensic visual failure investigation; transitioned modeling architecture to a 3-layer character art pipeline (Layer 1: Primary Skull/Facial Volume, Layer 2: Secondary Facial Anatomy, Layer 3: Hierarchical Hair Silhouette).
- **Permanent Prevention Rule:**
  1. Never treat character art as an automated procedural mesh generation problem.
  2. Character heads must be authored through distinct sculptural layers: Layer 1 (Bald Primary Volume), Layer 2 (Secondary Facial Anatomy), Layer 3 (Hierarchical Hair Volumes).
  3. Hair must be sculpted as overlapping directional masses with broad roots and volume, never as radial needle spikes converging at a point.
  4. Never declare likeness or readiness based on vertex counts, dimensions, or hashes alone. Multi-view neutral clay review (Front, Profile, 3/4, Rear) is strictly mandatory.



---

## VF-020 — Backwards Construction Order & Circumferential Banding in Checkpoint A1
- **Date:** 2026-11-04
- **Screenshot Evidence:** `DCC02G_GateA_A1_Primary_Sculpt_Plate.png` (Initial version), `media_1793809036405_8f654dad.jpg`.
- **Classification:** `PIPELINE_ARCHITECTURE_DEFECT` / `CONSTRUCTION_HIERARCHY_REVERSAL`
- **Verdict:** `MASTER REVIEW PLATE REJECTED AS ART TARGET — ADDENDUM 01 MANDATED`
- **Problem:**
  1. The initial DCC-02G Gate A sculpt prioritized dimensional elevation rings and vertex displacement before establishing primary anatomical cranium and facial masses.
  2. The resulting mesh suffered from vertical cranium elongation ($Z = 139.2\text{ cm}$, total height $35.2\text{ cm}$), cylindrical Moai-like profile, lack of a submental throat notch, and artificial horizontal banding across the face caused by naive latitude ring lofting.
- **Root Cause Analysis:**
  1. Constructing a head via stacked horizontal elevation rings forces edges into circumferential loops around the face, creating visible shaded bands and eliminating the natural vertical/oblique muscle flow of an anime character.
  2. Starting from a tall cylinder rather than a compact juvenile cranium sphere inherently inflates vertical head proportions.
- **Fix Applied:**
  1. Adopted the Art Director's 7-Step Construction Hierarchy: Primary Cranium & Occiput -> Facial Wedge -> Cheek/Jaw Masses -> Orbital Region -> Restrained Nose -> Smirk Mouth -> Surface Blending.
  2. Reconstructed the primary form with a compact juvenile cranium ($Z_{\text{apex}} = 133.5\text{ cm}$, head height $21.0\text{ cm}$), natural $13^\circ$ forehead incline, $38^\circ$ straight nose slope, defined chin pad, and clean $115^\circ$ submental throat notch.
  3. Calibrated studio camera framing (125 cm distance with 85mm portrait lens) to eliminate perspective clipping.
- **Permanent Prevention Rule:**
  1. Never construct facial geometry by lofting horizontal elevation rings.
  2. Always establish primary anatomical masses (cranium sphere + facial wedge) before carving secondary features or adding accessories.
  3. Naruto Genin proportions must be compact and juvenile ($\approx 1:5.3 - 1:5.5$), never an elongated adult cylinder.

---

## VF-021 — Generic Featureless Head Blank & Over-Smoothed Mannequin Syndrome in Checkpoint A1
- **Date:** 2026-11-04
- **Screenshot Evidence:** `DCC02G_GateA_A1_Primary_Sculpt_Plate.png`, `media_1793811052680_ef961b44.png`.
- **Classification:** `ANATOMICAL_DESIGN_DEFECT` / `OVER_SMOOTHED_FEATURELESS_BLANK`
- **Verdict:** `DCC-02G CHECKPOINT A1 REJECTED — VISUAL REVISION REQUIRED (VISUAL FAIL / TECH PASS)`
- **Problem:**
  1. In correcting the banded elevation rings and Moai elongation of previous iterations, Checkpoint A1 over-corrected into a generic, featureless head blank rather than a deliberately designed stylized anime head sculpt.
  2. **Front View Defect:** The temples, cheek width, and lower jaw failed to establish a distinctive anime silhouette; the face tapered directly into the neck without a readable mandibular structure; the central face lacked readable facial planes.
  3. **Profile View Defect:** The forehead-to-brow-to-nose sequence lacked readable anatomical rhythm; the nose, mouth, chin, and submental transition lacked clear silhouette definition.
  4. **Three-Quarter View Defect:** Cheek and muzzle volumes did not turn convincingly in 3D space; transition from temple to cheek to jaw was indistinct; orbital cavity structure was missing.
  5. **Rear View Defect:** A smooth dome failed to provide sufficient evidence of correct cranial shape and parietal width.
- **Root Cause Analysis:**
  1. Substituting one rigid mathematical formulation (quad elevation rings) for another (smoothed convex hull).
  2. Misinterpreting "bald primary form" as "featureless smooth egg".
  3. Failing to carve distinct facial planes (brow shelf, recessed orbital sockets, anterior nasal bridge, muzzle projection, chin pad, and defined mandibular jawline) into the primary form before secondary feature detailing.
- **Permanent Prevention Rule:**
  1. **"Bald does not mean featureless."** The primary head volume must establish deliberate cranial fullness (parietal vault and occiput dome) alongside an articulated facial wedge (forehead slope, brow shelf, recessed eye sockets, acute nose slope, mouth cleft, chin pad, and $115^\circ$ submental notch) *before* secondary detailing.
  2. Cheeks must feature youthful malar fullness that turns distinctly in 3/4 perspective, creating a readable silhouette step on the far cheek contour.
  3. The mandible must form a distinct, readable planar boundary separating the face from the underside of the jaw and neck.
  4. Cranium silhouette review must be verifiable independently of ear geometry (provide cranium-only silhouette alongside complete head view).
  5. Never declare likeness or readiness based on vertex counts, dimensions, or technical passes alone. Human visual art acceptance is the sole determinant of production readiness.

---

## VF-022 — Coordinate Landmark Disconnection, Angular Profile Stepping & Silhouette Invisibility in Checkpoint A2
- **Date:** 2026-11-04
- **Screenshot Evidence:** `DCC02G_GateA_A2_Designed_Sculpt_Plate.png`, `media_1793812884682_74b85cf3.jpg`, `media_1793812892390_d6d4774e.jpg`.
- **Classification:** `ANATOMICAL_MODELING_DEFECT` / `DISCRETE_LANDMARK_DISCONNECTION`
- **Verdict:** `DCC-02G CHECKPOINT A2 REJECTED — REVISION MANDATED (A2R)`
- **Problem:**
  1. **Discrete Landmark Disconnection:** While Checkpoint A2 established coordinate landmarks, connecting them with sparse polygon segments created harsh angular kinks rather than a continuous, organic anime facial contour.
  2. **Elongated / Narrow Front Impression:** The front view appeared vertically stretched through the midface and jaw; temple width failed to produce youthful malar fullness; chin taper was too narrow and sharp.
  3. **Profile Contour Stepping:** Forehead, nasion, nose bridge, lips, chin, and submental notch read as disconnected angular slope changes rather than a fluid, intentionally sculpted anime profile curve.
  4. **Presentation Defect (Invisible Silhouettes):** Silhouette panels were rendered black-on-dark, obscuring the outline against the background.
  5. **Trigonometric Definition Ambiguity:** Nasal slope was reported as $38^\circ$ without clarifying horizontal vs. vertical angular references ($\arctan(4.20/3.10) \approx 53.6^\circ$ relative to horizontal, $36.4^\circ$ relative to vertical).
- **Root Cause Analysis:**
  1. A list of coordinates is not a sculpt. Discrete polygonal ring vertices interpolate linearly, creating faceted planar corners instead of smooth anime curvature.
  2. Attempting to define curvature through too few longitudinal and latitudinal segments.
  3. Presentation canvas color was identical in value to the silhouette color.
- **Permanent Prevention Rule:**
  1. Character facial profiles must be authored with continuous, smooth curvature (spline/subdivision surface flow) where forehead, nasion, dorsum, pronasale, philtrum, vermilion, mental sulcus, chin pad, and submandibular contours transition organically without polygon kinks.
  2. Genin Naruto's face must be compact, wide, and youthfully rounded, with full malar cheeks and a rounded juvenile chin pad, matching canonical references (`Ref_Naruto_Genin_Canon_Front.jpg` and `Ref_Naruto_Genin_Canon_3D_Profile.jpg`).
  3. All silhouette review plates must use high-contrast rendering (solid black silhouette against a light background, e.g. RGB `(0.90, 0.90, 0.90)`).
  4. All geometric angles must be documented with explicit trigonometric landmark vectors and orientation conventions.

---

## VF-024 — Tall Cranial Capsule Silhouette & Angular Profile Stepping in Checkpoint A2R2
- **Date:** 2026-11-04
- **Screenshot Evidence:** `DCC02G_GateA_A2R2_Master_Review_Plate.png`, `DCC02G_GateA_A2R2_Front_Reference_Overlay.png`, `DCC02G_GateA_A2R2_Profile_Reference_Overlay.png`.
- **Classification:** `ANATOMICAL_SILHOUETTE_DEFECT` / `MIDFACE_ANGULAR_TRANSITION`
- **Verdict:** `DCC-02G CHECKPOINT A2R2 REJECTED — REVISION MANDATED (A2R3)`
- **Problem:**
  1. **Front Silhouette Defect:** The head read as a tall, narrow, smooth cranial capsule. The parietal vault narrowed too sharply above the hairline, failing to communicate Naruto's characteristic wide juvenile upper-face and youthful cheek-to-jaw taper.
  2. **Profile Silhouette Defect:** The profile contained visible angular transitions around the mid-face and lower-face regions (between nasion, nasal bridge, subnasale, and chin) rather than a continuous, organic anime arc. The rear cranium transition into the neck also needed smoother resolution.
  3. **Facial Likeness Defect:** While landmark placement was numerically aligned, the visible 3D form did not convincingly articulate the brow shelf, recessed eye beds, malar cheek volumes, and chin pad in 3/4 perspective views.
- **Root Cause Analysis:**
  1. Premature lateral taper of the parietal cranial vault towards apex $Z = 133.50\text{ cm}$ without sufficient lateral fullness across $Z = 128.0 - 132.0\text{ cm}$.
  2. Insufficient lateral ($X$) and anterior ($Y$) projection of the juvenile malar cheek fat pads at $Z = 118.80\text{ cm}$.
  3. Linear polygon edge interpolation along the profile midline creating subtle slope breaks rather than smooth organic anime curvature.
- **Permanent Prevention Rule:**
  1. **Juvenile Cranium Fullness:** The cranium must maintain broad parietal width ($X \approx \pm 8.8\text{ cm}$, total width $17.6\text{ cm}$) and full juvenile cheeks ($X \approx \pm 7.8\text{ cm}$, total width $15.6\text{ cm}$) to support Naruto's canonical diamond-shaped hair envelope and chubby Genin cheeks.
  2. **Organic Profile Curvature:** Midline profile transitions must be authored with continuous organic curvature (forehead incline $\approx 14.0^\circ$, straight $29.4^\circ$ nasal bridge, smooth nasion depression, distinct mouth cleft, compact chin pad, $115^\circ$ submental throat sweep, and deep $-8.90\text{ cm}$ occiput).
  3. **Comparative Verification:** Every revision must provide a side-by-side Before/After comparison plate (e.g. A2R2 vs A2R3) alongside registered 50/50 reference overlays and full landmark residual tables to verify that visual defects are tangibly resolved.

---

## VF-025 — Procedural Mathematical Sculpting Loop & Landmark-Only Verification in Gate R3B
- **Date:** 2026-11-06
- **Screenshot Evidence:** `R3B_15_MASTER_RECONSTRUCTION_REVIEW.png`, `R3B_01_FRONT_ORTHOGRAPHIC.png`, `R3B_02_LEFT_PROFILE_ORTHOGRAPHIC.png`, `R3B_07_FACE_CLOSEUP.png`.
- **Classification:** `METHODOLOGY_FAILURE` / `PROCEDURAL_SCULPTING_LIMITATION` / `LANDMARK_PSEUDO_VERIFICATION`
- **Verdict:** `DCC-03 GATE R3B REJECTED — REPEATED REMEDIATION LOOPS TERMINATED (JANUARY VERTICAL SLICE PIVOT)`
- **Problem:**
  1. **Hair Architecture:** Despite algorithmic lock generation, hair mesh consisted of repeated triangular, sharply pointed wedges reading as a crown of needles rather than broad, layered, sculpted manga locks.
  2. **Facial Likeness:** Head remained a smooth, elongated mass with pale protruding geometric eye pieces rather than integrated, expressive anime features.
  3. **Headband & Accessories:** Plate remained a large, plain rectangular block; collar appeared as a low-detail geometric torus; reference overlays visibly diverged.
  4. **Evidence & Presentation Defect:** Master review plate contained a blank hair-construction panel and failed to provide sufficient visual clarity.
  5. **Core Methodology Failure:** Confused numerical landmark compliance (vertex counts, neck boundary precision $\le 0.000000\text{ cm}$) with visual likeness and art quality.
- **Root Cause Analysis:**
  The IDE was misemployed as a procedural character sculptor via python coordinate math. Procedural code generation can produce primitives and volumetric blockouts, but cannot replace production-grade DCC character sculpting, topology grooming, and stylized anime texturing. Endless remediation passes (A2 -> A2R -> A2R2 -> A2R3 -> R1 -> R2 -> R3 -> R3A -> R3B) consumed development time without reaching visual production quality.
- **Permanent Prevention Rule:**
  1. **No More Procedural Head Remediation Cycles:** Gate R3B is permanently frozen. No further procedural iterations (R3C, R3D, etc.) are authorized.
  2. **IDE Role Re-alignment:** The IDE functions strictly as an **implementation and automation engine**: importing, configuring, testing, and optimizing real production assets, assembling modular systems, and verifying runtime gameplay in Unreal Engine 5.8.
  3. **Reusable Pipeline Architecture:** Transition from bespoke per-asset modeling to reusable character families, modular environment kits, and a standardized jutsu/combat framework.
  4. **Target Re-alignment:** Pivot full project focus to a polished, playable January 2027 Vertical Slice demonstrating actual production gameplay quality.







---

## VF-026 — Camera Collision Clipping, Lambda Use-After-Free Crash, and Packaged Cooking
- **Date:** 2026-11-13
- **Screenshot Evidence:** `Sprint03_01_Ichiraku_Camera_Clearance.png` through `Sprint03_07_Mission_Completion_Composition.png`, `Sprint03_Continuous_Mission_Recording.gif`.
- **Classification:** `CAMERA_COLLISION_DEFECT` / `HEAP_USE_AFTER_FREE_CRASH` / `ASSET_COOKING_VERIFICATION`
- **Verdict:** `RESOLVED — SPRINT 03 STANDALONE PLAYABLE AUTOMATION & PERSISTENCE VERIFIED PASS`
- **Problem:**
  1. **Camera Occlusion & Clipping:** Spring arm camera penetrated shop eaves and wall geometry at Ichiraku Ramen during dialogue and traversal.
  2. **Standalone Crash (Stage 5):** Packaged game suffered `c0000005 EXCEPTION_ACCESS_VIOLATION` in `SetControlRotation` due to dangling lambda capture frame deallocated by `FTimerManager`.
  3. **Asset Cooking Verification:** Required production enemy and boss assets (`SK_Zabuza_Executioner`, `SK_RogueNinja_Melee`, `SK_RogueNinja_Ranged`, `NS_Suiryuudan_WaterVortex`) required package validation in the cooked container.
  4. **Screenshot Dispatch:** Viewport captures were omitted in automation due to `GEngine->Exec(GetWorld(), TEXT("Shot"))` lacking viewport routing.
- **Root Cause Analysis:**
  1. Eight levels of nested lambda timer delegates allocated closures on the heap that were destroyed when intermediate timers finished, corrupting the captured `this` pointer into a recycled `AStaticMeshActor`.
  2. Inadequate SpringArm probe radius and lack of camera mode offsets in dialogue transitions.
  3. Engine command executor did not route `Shot` console commands from `GEngine->Exec`.
- **Permanent Prevention Rule:**
  1. **No Nested Lambda Timer Chaining:** Multi-stage automation sequences must use flat `UObject` member function delegates (`&AEOSPlayerController::ExecuteSprint02StageX`) tracked safely by `FTimerManager`.
  2. **Direct Viewport Screenshot API:** Use `FScreenshotRequest::RequestScreenshot(true)` combined with `ConsoleCommand(TEXT("Shot"))` to guarantee Slate UI and viewport rendering captures to disk.
  3. **Authoritative Verification Standard:** Maintain strict separation between automated standalone test passing (`REPORTED_PASS`) and human playability observation (`HUMAN_TEST_NOT_EXECUTED (0 / 16)`). Production proxy meshes must never be declared as production visual assets (`GATE_P1_BLOCKED`).

---

## VF-027 — Presentation Framing, Kawarimi Decoy Material, and Water Dragon VFX Timing
- **Date:** 2026-11-14
- **Screenshot Evidence:** `Sprint03_01_Ichiraku_Camera_Clearance.png` through `Sprint03_07_Mission_Completion_Composition.png`, `Sprint03_Continuous_Mission_Recording.gif`.
- **Classification:** `CAMERA_FRAMING_DEFECT` / `MATERIAL_ASSIGNMENT_DEFECT` / `VFX_SCALE_TIMING_DEFECT`
- **Verdict:** `RESOLVED — CALIBRATED PRESENTATION RECTIFICATION VERIFIED IN PACKAGED BUILD`
- **Problem:**
  1. **Ichiraku Camera Framing:** Camera appeared pressed against the timber stall awning during dialogue/interaction.
  2. **North Gate Ambush Readability:** Combat camera was too tight (320 cm), failing to frame both Mist Scouts symmetrically in their ambush positions.
  3. **Kawarimi Substitution Decoy:** `SM_Prop_TrainingLog_Post` lacked explicit wood bark material, smoke burst was insufficiently voluminous, and looking South created harsh back-lighting and dark silhouettes.
  4. **Water Dragon Telegraph:** Screenshot was taken prematurely at Phase 1 (100% HP) before Niagara particles unfurled, failing to demonstrate the swirling water vortex attack.
- **Root Cause Analysis:**
  1. `Dialogue` arm length of $180\text{ cm}$ with $8\text{ cm}$ probe size caught on shop awning geometry; player placed at $X = -340$ under the roof overhang.
  2. `Combat` camera arm length of $320\text{ cm}$ and low pitch angle ($-8^\circ$) caused player to occlude scouts.
  3. Decoy log had default untextured material; southern viewing angle placed characters directly against the sun.
  4. Stage 6 capture was dispatched at $0.4\text{s}$ into windup before Niagara particle ramp-up, and prior to Phase 2 HP reduction on HUD.
- **Fix Applied:**
  1. Updated `FEOSCameraProfile`: `Exploration` set to $480\text{ cm}$ ($\approx 28\%$ screen height), `Dialogue` set to $360\text{ cm}$, `Combat` set to $480\text{ cm}$ ($75^\circ\text{ FOV}$), and `Boss` set to $540\text{ cm}$ ($80^\circ\text{ FOV}$). Reduced probe size to $4.0\text{ cm}$. Re-staged Ichiraku interaction to $X = -280, Y = 320$ with open-avenue 3/4 camera angle (`Yaw = 145`).
  2. Elevated ambush camera (`Pitch = -12, Yaw = 90`) and positioned scouts in symmetric flanks ($X = \pm 160$) beneath the North Gate archway.
  3. Bound `MI_AnimeWood` to `SM_Prop_TrainingLog_Post`, scaled `NS_KageBunshin_SmokeBurst` to $2.5\times$, and re-oriented camera to `Yaw = 68` with increased SkyLight ambient floor (`LowerHemisphereColor = (0.42, 0.45, 0.52)`), eliminating dark silhouettes.
  4. Scaled `NS_Suiryuudan_WaterVortex` to $2.5\times$ around Zabuza, updated HUD to Phase 2 ($63\%$ HP) with counter-tactic banner, and scheduled capture at $0.75\text{s}$ into windup.
- **Permanent Prevention Rule:**
  1. Never stage third-person combat or dialogue in tight corners with arm lengths under $350\text{ cm}$.
  2. Always allow $0.6\text{--}0.8\text{s}$ for large-scale Niagara jutsu emitters to reach full visual expression before capturing validation evidence.
  3. Ensure all spawned combat props explicitly bind stylized production material instances (`MI_AnimeWood`, etc.).
  4. Maintain key sunlight alignment with the primary camera axis to prevent crushed black silhouettes.

---

## VF-028 — Stale Boss Health Bar (Dual-Spawn & Ticking HUD) and Skeletal Mesh Cast Defect
- **Date:** 2026-11-14
- **Screenshot Evidence:** `Sprint04_01_Ichiraku_Camera_Clearance.png` through `Sprint04_07_Mission_Completion_Composition.png`, `Sprint04_Continuous_Mission_Recording.gif`.
- **Classification:** `HUD_FSM_DESYNC_DEFECT` / `ACTOR_LIFECYCLE_DUPLICATION` / `MESH_CAST_TYPE_DEFECT`
- **Verdict:** `RESOLVED — SPRINT 04 STAGING & COMPOSITION RECTIFICATION VERIFIED IN STANDALONE BUILD`
- **Problem:**
  1. **Phantom 100% Boss Bar:** In Stage 7 mission turn-in, the HUD continued to display Zabuza Phase 1 100% health bar even though the boss was reported defeated.
  2. **Invisible/Fallback NPC & Enemy Meshes:** Hinata and Mist Scouts did not visually render their authentic 3D character meshes.
  3. **Avenue Staging & Pitch:** Negative camera pitch ($-4^\circ$ to $-10^\circ$) aimed the camera upward, sinking Naruto to the bottom 4% of the viewport and obstructing cobblestones.
  4. **Training Dummy Clutter:** Cylindrical training posts remained visible in the active North Gate combat corridor ($Y \approx 2500$).
- **Root Cause Analysis:**
  1. In `EOSPlayerController.cpp`, `PlayerTick()` contained continuous boundary logic spawning Zabuza at `(0, 2850, 100)` when `Loc.Y >= 2700.0f && !bRematchZabuzaSpawned`. Stage 6 spawned its own Zabuza at `(40, 3120, 100)` without setting `bRematchZabuzaSpawned = true`. Consequently, two Zabuza actors coexisted; combat depleted only the first, leaving the second alive at 100% HP. Furthermore, `AEOSBossCharacter::Tick()` unconditionally called `UpdateHUDState()` every frame regardless of state.
  2. `AEOSVillageNPC` and `AEOSMistScout` had `UStaticMeshComponent` proxies and called `Cast<UStaticMesh>(StaticLoadObject(UStaticMesh::StaticClass(), ...))`. Since `SK_Hinata_Genin`, `SK_RogueNinja_Melee`, and `SK_RogueNinja_Ranged` are `USkeletalMesh`, the cast failed and returned `nullptr`.
  3. In Unreal Engine `FRotator`, positive pitch tilts the camera nose down (elevating actors in the viewport). Negative pitch tilted the camera nose up toward the sky, depressing Naruto to the bottom border ($<4\%$ clearance).
  4. Legacy `AEOSTrainingDummy` instances were spawned in the street corridor between $Y = 2200$ and $Y = 3000$.
- **Fix Applied:**
  1. Locked `bRematchZabuzaSpawned = true` at Stage 6 entry; implemented `AEOSShinobiHUD::ClearTargetBossInfo()`; added state guards in `AEOSBossCharacter::Tick()` to cease HUD updates when Inactive/Defeated; called `Destroy()` on all lingering boss actors at Stage 7 entry.
  2. Bound authentic `USkeletalMesh` assets to `GetMesh()->SetSkeletalMeshAsset()` in both `AEOSVillageNPC.cpp` and `EOSMistScout.cpp`, enabling visibility and shadow casting.
  3. Calibrated `Exploration` camera: `TargetArmLength = 410.0f`, `SocketOffset.Z = 35.0f`, `Pitch = +7.0f`, `Yaw = 90.0f`. Character elevated to lower-middle third ($26.39\%$ screen height, $15.28\%$ bottom clearance).
  4. Flanked Clones 1 & 2 directly against Scouts 1 & 2 at $X = \pm 80\text{ cm}$; surgically destroyed only `AEOSTrainingDummy` instances within $Y \in [2200, 3000]$.
  5. Staged Hinata on open avenue sidewalk ($X = -120, Y = 1150$) facing South, with player at $X = -120, Y = 960$ facing North, completely eliminating building wall occlusion.
- **Permanent Prevention Rule:**
  1. Never allow tick functions to spawn encounter actors based on spatial coordinates without atomic, immediate lifecycle locks.
  2. Always query and clear authoritative boss target state upon encounter completion (`ClearTargetBossInfo()`).
  3. Load and bind `USkeletalMesh` assets through `USkeletalMeshComponent::SetSkeletalMeshAsset()`, never via `UStaticMesh` casts.
  4. For third-person exploration framing in Unreal Engine, positive pitch ($+5^\circ$ to $+8^\circ$) is required to elevate characters into the lower-middle third ($25\%\text{--}30\%$ screen height).

---

## VF-029 — Workstream A HUD Scaling, Boss Presentation, and Dialogue Occlusion Remediation
- **Date:** 2026-11-15
- **Screenshot Evidence:** `Sprint04_01_Ichiraku_Camera_Clearance.png`, `Sprint04_02_NorthGate_Ambush_Framing.png`, `Sprint04_04_ShadowClone_DualTarget_Combat.png`, `Sprint04_05_Zabuza_Packaged_Mesh.png`, `Sprint04_07_Mission_Completion_Composition.png`.
- **Classification:** `HUD_SCALE_LEGIBILITY_DEFECT` / `STAGE_CONVERSATION_OCCLUSION_DEFECT`
- **Verdict:** `RESOLVED — WORKSTREAM A VERIFICATION COMPLETE IN PACKAGED BUILD`
- **Problem:**
  1. **Exploration HUD (Capture A1):** Status card was too small relative to screen; nameplate and support cards lacked legibility; medallion lacked bold anime bezel; ninja-tool wheel was visually crowded.
  2. **Boss Presentation (Capture A2):** Boss bar was thin and text-heavy; boss name and phase were small; stagger indicator lacked distinct alert; combo counter was too small.
  3. **Turn-in Composition (Capture A3):** Hinata was occluded in turn-in capture due to coaxial staging directly behind player model along camera ray; reward banner was small.
- **Root Cause Analysis:**
  1. Status card, nameplate, and tool wheel in `EOSShinobiHUD.cpp` were hardcoded at unscaled pixel sizes without dynamic `UiScale` compensation across resolutions.
  2. Boss health bar was rendered with $14\text{px}$ height and small font scales ($1.05\times$), while stagger meter lacked visual hierarchy. Combo counter font scale ($1.8\times$) was insufficient for fighting game impact.
  3. In Stage 7, player was staged at $(0, 850)$ and Hinata at $(0, 1050)$ facing each other along $X = 0$, with camera at $Y = 510$ looking along $Yaw = 90^\circ$. Because Naruto was directly between camera and Hinata, Naruto's closer mesh ($340\text{cm}$ vs $540\text{cm}$) and the opaque dialogue box completely occluded Hinata.
- **Fix Applied:**
  1. Overhauled `EOSShinobiHUD.cpp`:
     - Enlarged medallion ($Radius = 46\text{px}$ on 1080p, $36\text{px}$ on 720p) with multi-tiered gold anime bezel and `[GENIN]` rank pill.
     - Upscaled `NARUTO UZUMAKI` nameplate to $1.35\times$ with Japanese calligraphy watermark `うずまきナルト` ($1.15\times$).
     - Thickened health bar ($24\text{px}$ height, $14^\circ$ skew) in vibrant emerald green with top gloss and amber damage buffer; thickened chakra bar ($16\text{px}$, $12^\circ$ skew) in bright cyan.
     - 4 glowing amber substitution pills ($36 \times 14\text{px}$) with gold borders and `[Q] SUB [4/4]` text.
     - Team 7 support cards for Sasuke (navy/blue) and Sakura (crimson/pink).
     - Expanded Ninja Tool D-pad ($Radius = 26\text{px}$, $Offset = 46\text{px}$) with generous node spacing, directional badges, and clear quantities.
     - Stylized Mission Objective card with gold border and emerald accent strip.
  2. Overhauled Boss and Combat Presentation:
     - Thickened scarlet boss bar ($26\text{px}$ height, width $620\text{px}$ on 1080p) with prominent gold name (`ZABUZA MOMOCHI`, $1.45\times$), subtitle ($1.05\times$), and dedicated scarlet phase plaque (`[PHASE 2/3]`, $1.05\times$).
     - Thick $9\text{px}$ stagger gauge with flashing vulnerability alert.
     - Massive $2.8\times$ comic typography for combo counter (`%d HITS!`) with triple drop shadows and prominent style rank panel (`RANK [C] 可`, $1.30\times$).
  3. Re-staged Stage 7 dialogue with over-the-shoulder conversation layout:
     - Player at $(-50, 880, 100)$ facing $72^\circ$, Hinata at $(60, 1060, 100)$ facing $-145^\circ$, camera control rotation $Pitch = 3^\circ, Yaw = 72^\circ$ with shoulder offset $(0, -30, 45)$.
     - Eliminates coaxial occlusion: Hinata is clearly visible facing player, player is visible facing Hinata, avenue and Hokage Rock stretch in background, with dialogue box and enlarged $680\text{px}$ mission completion banner.
- **Permanent Prevention Rule:**
  1. Never stage two talking characters along the exact same camera ray ($X_1 = X_2, \text{Yaw}=90^\circ$); use over-the-shoulder or 3/4 conversation framing ($X_1 \ne X_2$).
  2. Scale all HUD elements through viewport resolution ratio (`UiScale`) to ensure consistent visual weight and legibility across 720p, 1080p, and 4K.
  3. Maintain combat readability hierarchy: Boss bar $\ge 24\text{px}$, combo counter $\ge 2.5\times$ font scale with multi-layer drop shadows.

