# NARUTO: ECHOES OF SHINOBI
# VISUAL REGRESSION LOG
## *Permanent Engineering State Record*

> **Purpose:** Record all visual failures, incorrect fixes, and permanent prevention rules so that future agent sessions learn from previous mistakes.

---

## How To Use This Document

Before touching any visual system, the agent MUST:
1. Read this document
2. Check if the proposed change matches a known failure pattern
3. If it does: follow the CORRECT FIX, not the INCORRECT FIX
4. After any visual change: add a new entry if the change caused a regression

---

## REGRESSION #001

| Field | Value |
|---|---|
| Date | 2026-10-01 |
| Problem | Scene became black/cyan void |
| Expected | Warm stylized anime daylight |
| Root Cause | Incorrect lighting/exposure configuration. Lumen enabled without mesh distance fields. |
| Secondary Cause | Missing production materials on environment meshes |
| INCORRECT Fix | Increasing emissive intensity on materials |
| CORRECT Fix | 1. Restore lighting baseline (DirectionalLight + SkyAtmosphere + SkyLight). 2. Replace placeholder materials with M_AnimeCel_Master instances. 3. Validate exposure (EV 9.5-10.0). 4. Validate sky (blue/cyan, NOT black). 5. Validate directional light (warm 5400K). |
| DO NOT REPEAT | YES |
| Status | RESOLVED |

---

## REGRESSION #009

| Field | Value |
|---|---|
| Date | 2026-11-02 |
| Problem | DCC-02E head mesh rejected at Art Direction Review (DCC_02E_VISUAL_ACCEPTANCE_DENIED). Model reads as a generic stylized prototype with elongated cranium profile, weak mouth, radial starburst hair clumps, and jagged rear scalp boundary. |
| Expected | Authentic, expressive, canonical Naruto Genin head with juvenile cheek fullness, recessed anime eye sockets, confident smirk, volumetric layered hair silhouette matching Bandai Namco Storm and canonical anime references. |
| Root Cause | 1. Sculpting focused primarily on frontal planar quad rings without checking side-profile cranium and jaw-to-neck arc. 2. Hair authored as radial conical spikes instead of hierarchical primary/secondary interlocking clumps. 3. Mouth authored as a small closed slot rather than a wide expressive anime smirk. |
| INCORRECT Fix | Modifying cel shaders, eye texture brightness, or camera FOV to disguise geometric likeness flaws. |
| CORRECT Fix | 1. Preserve DCC-02E baseline. 2. Anchor modeling directly to the 7 canonical benchmark references (Ref_Profile_LineArt.jpg, Ref_Naruto_Storm_3D_Production.jpg, Ref_Canonical_CloseUp_Smirk.jpg). 3. Remodel cranium occiput curve and profile slope. 4. Author wide malar cheek volume and expressive smirk mouth. 5. Restructure hair into 7 cohesive primary clumps + 5 front bangs + 2 sideburn tufts. 6. Rebuild volumetric rear ribbons and smooth cloth transition. |
| DO NOT REPEAT | YES |
| Status | RESOLVED (Superseded by DCC-02F Investigation) |

---

## REGRESSION #010

| Field | Value |
|---|---|
| Date | 2026-11-04 |
| Problem | DCC-02F head mesh rejected at Art Direction Review. Model constructed as a collection of disconnected mathematical symbols (thin pointed spikes, floating eyes, shallow planes, abrupt headband edges) rather than a cohesive sculpted anime character. |
| Expected | Unified anime character sculpt where hair is treated as a hairstyle with broad overlapping masses, face has sculpted orbital depth and malar transition into mouth, and skull forms a natural anatomical silhouette in front, profile, 3/4, and rear. |
| Root Cause | Pipeline over-reliance on procedural Python BMesh scripting (generating 223 face vertices from 13 planar rings and 165 hair vertices from 20 4-sided wedge cones). Mathematical coordinates produce unnatural planar interpolations without anatomical volume or cross-contour flow. |
| INCORRECT Fix | Adding more vertices, subdividing thin spikes, generating more strands, or modifying materials/lighting to hide disconnected geometry. |
| CORRECT Fix | Transition to a 3-layer character art pipeline: Layer 1 (Bald Primary Skull/Facial Volume), Layer 2 (Secondary Facial Anatomy: brow shelf, integrated lids, nasal bridge, lip/chin transitions), Layer 3 (Hierarchical Sculpted Hair Silhouette: broad overlapping primary masses, controlled secondary locks). |
| DO NOT REPEAT | YES |
| Status | INVESTIGATION & PIPELINE CORRECTION MANDATED |


---

## REGRESSION #011

| Field | Value |
|---|---|
| Date | 2026-11-04 |
| Problem | DCC-02G Checkpoint A2R rejected at Human Art Direction Review (`DCC_02G_GATE_A_A2R_VISUAL_FAIL_REVISION_REQUIRED`). Bald primary head reads as an elongated cylindrical mannequin blank with stacked horizontal rings, weak facial rhythm, and disconnected 3/4 cheek volume. |
| Expected | Authentic stylized 3D anime head form faithful to Kishimoto's canonical model sheet (Settei) and Boruto character catalogue reference: compact juvenile Genin proportions, wide temples, volumetric parietal vault and rounded occiput, articulated orbital sockets, delicate triangular nose, expressive mouth/philtrum, full malar cheeks, and clean jawline tapering to a rounded chin pad. |
| Root Cause | Generating geometry via procedural trigonometric ring lofting (32 sectors across 22 elevation levels). Circumferential rings inherently create horizontal bands and cylindrical elongation, preventing organic anime facial edge loop flow. |
| INCORRECT Fix | Tweaking ring radii, adding more elevation levels, or adjusting scalar multiplier factors. |
| CORRECT Fix | 1. Permanently retire procedural ring lofting. 2. Establish Checkpoint A2R2 in `SK_Naruto_Genin_DCC_02G_GateA_A2R2_Working.blend`. 3. Construct the head using reference-registered polygonal modeling with proper anime edge loops (orbital loop, muzzle loop, jawline ridge, cranial vault) matching Kishimoto's canonical turnaround settei (`Ref_Naruto_Canon_Settei_Turnaround.jpg`) and canonical profile/front references. 4. Preserve the frozen 16-vertex neck contract ($Z = 104.0\text{ cm}, R = 5.2\text{ cm}$). 5. Generate high-contrast review suite and master plate for Human Art Director approval. |
| DO NOT REPEAT | YES |
| Status | SUPERSEDED BY A2R2 |

---

## REGRESSION #012

| Field | Value |
|---|---|
| Date | 2026-11-04 |
| Problem | DCC-02G Checkpoint A2R2 rejected at Human Art Direction Review (`A2R2 NOT ACCEPTED / REVIEW REQUIRED`, `VF-024`). Front silhouette read as a tall, narrow, smooth cranial capsule. Profile contained visible angular transitions around mid-face and lower-face. Midface volumes did not convincingly turn in 3D. |
| Expected | Authentic wide juvenile Genin anime cranium compatible with diamond-shaped hair silhouette, plump malar cheeks, recessed orbital eye sockets, continuous organic profile curvature, and clean $115^\circ$ submental throat sweep. |
| Root Cause | Premature lateral taper of the parietal vault toward apex $Z = 133.50\text{ cm}$, insufficient malar cheek projection at $Z = 118.80\text{ cm}$, and linear edge interpolation along the profile midline. |
| INCORRECT Fix | Modifying camera focal length, adding hair/accessories to mask cranium, or tweaking lighting/materials. |
| CORRECT Fix | 1. Author Checkpoint A2R3 in `SK_Naruto_Genin_DCC_02G_A2R3_Working.blend`. 2. Broaden parietal cranial vault to $17.60\text{ cm}$ ($X = \pm 8.8\text{ cm}$) and malar cheeks to $15.60\text{ cm}$ ($X = \pm 7.8\text{ cm}, Y = +5.10\text{ cm}$). 3. Reconstruct profile midline as a continuous organic curve with $14.04^\circ$ forehead incline, $29.36^\circ$ nasal bridge, smooth nasion notch, and $115^\circ$ submental throat notch. 4. Preserve 16-vertex neck contract ($0.000000\text{ cm}$ deviation). 5. Generate high-contrast Before/After comparison plate and registered 50/50 reference overlays. |
| DO NOT REPEAT | YES |
| Status | ACTIVE IN A2R3 (SUBMITTED FOR HUMAN ART DIRECTION REVIEW) |



---

## REGRESSION #013

| Field | Value |
|---|---|
| Date | 2026-11-13 |
| Problem | Sprint 03 camera collision clipping at Ichiraku Ramen stall, third-person spring arm penetration into shop canopy, standalone packaged build crashes at Stage 5 (`c0000005 EXCEPTION_ACCESS_VIOLATION` in `SetControlRotation`), missing screenshot artifacts in test automation. |
| Expected | 1. Collision-safe SpringArm with proper probe radius and clearance at Ichiraku Ramen and North Gate. 2. Stable, crash-free standalone mission execution. 3. Native 1280×720 viewport captures of all 7 combat rectification stages. 4. Cooked enemy/boss production assets rendering in packaged runtime. |
| Root Cause | 1. 8 levels of nested lambda timer callbacks in `RunAutomatedSprint02MissionSequence()`. When intermediate timers expired, `FTimerManager` deallocated the enclosing closure frame, resulting in use-after-free memory corruption (`this` pointer resolving to an `AStaticMeshActor` vtable). 2. Viewport screenshot dispatch relied on `GEngine->Exec(GetWorld(), TEXT("Shot"))`, which is not handled by the engine command executor. 3. Camera spring arm collided with shop alcove interior without adequate standoff distance. |
| INCORRECT Fix | Attempting to crank lights, modify exposure, bypass timers with sleeps, or wrap lambdas in further heap closures. |
| CORRECT Fix | 1. Refactor `RunAutomatedSprint02MissionSequence()` into flat, modular `UObject` member functions (`ExecuteSprint02Stage1` through `Stage8`) using `FTimerManager::SetTimer(StageTimerHandle, this, &AEOSPlayerController::ExecuteSprint02StageX)`. 2. Integrate `FScreenshotRequest::RequestScreenshot(true)` via `#include "UnrealClient.h"`. 3. Verify cooked presence of `SK_Zabuza_Executioner`, `SK_RogueNinja_Melee`, `SK_RogueNinja_Ranged`, and `NS_Suiryuudan_WaterVortex` in packaged UTOC container. 4. Capture and verify 7 authoritative 1280×720 PNG screenshots and continuous animated GIF. |
| DO NOT REPEAT | YES |
| Status | RESOLVED (Sprint 03 Standalone Automated Execution & Persistence 100% PASS) |

---

## REGRESSION #014

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Problem | Sprint 03 human review verdict `NOT YET VISUALLY ACCEPTED`: 1. Ichiraku camera clearance obstructed by stall awning. 2. North Gate ambush lacking clear flanking framing of both scouts. 3. Kawarimi log untextured, weak smoke plume, and crushed dark silhouettes. 4. Water Dragon telegraph captured at Phase 1 100% HP without visible water vortex. |
| Expected | 1. Unobstructed wide-avenue Ichiraku camera staging (`TargetArmLength = 360 cm`, 3/4 angle `Yaw = 145`). 2. Elevated combat framing (`TargetArmLength = 480 cm`, `Pitch = -12`) showing Naruto centered and both scouts in symmetric ambush flanks. 3. `SM_Prop_TrainingLog_Post` textured with authentic `MI_AnimeWood`, voluminous $2.5\times$ `NS_KageBunshin_SmokeBurst`, front-fill daylight (`Yaw = 68`) with zero crushed silhouettes. 4. Phase 2 ($63\%$ HP) Water Dragon telegraph showing $2.5\times$ `NS_Suiryuudan_WaterVortex` churning around Zabuza with HUD alert. |
| Root Cause | 1. `ProbeSize = 8.0 cm` and `Dialogue` arm length $180\text{ cm}$ caught on awning collision. 2. `Combat` arm length $320\text{ cm}$ was too tight. 3. `AEOSKawarimiLog` lacked explicit material binding to `MI_AnimeWood`; camera facing South looked into back-lit shadow. 4. Stage 6 telegraph screenshot was captured at $0.4\text{s}$ before particle ramp-up and before Phase 2 damage was reflected on HUD. |
| INCORRECT Fix | Attempting to crank point lights, bloom, or exposure to compensate for missing textures or tight camera spring arms. |
| CORRECT Fix | 1. Updated `FEOSCameraProfile` (`Exploration = 480 cm`, `Combat = 480 cm`, `Dialogue = 360 cm`, `Boss = 540 cm`). 2. Reduced `ProbeSize` to $4.0\text{ cm}$ in `EOSCharacterBase.cpp`. 3. Assigned `MI_AnimeWood` and $2.5\times$ smoke burst in `EOSKawarimiLog.cpp`. 4. Re-oriented camera angles to daylight axis (`Yaw = 68–75`). 5. Scaled `NS_Suiryuudan_WaterVortex` to $2.5\times$ in `EOSBossCharacter.cpp` and timed capture to $0.75\text{s}$ under Phase 2 HP ($63\%$). 6. Re-compiled C++ and executed fresh standalone packaged test harness: all 7 native PNG captures and continuous GIF regenerated with 100% PASS. |
| DO NOT REPEAT | YES |
| Status | RESOLVED & VERIFIED IN PACKAGED RUNTIME |

---

## REGRESSION #015

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Problem | Sprint 04 staging and audit defects: 1. Stale Phase 1 100% Zabuza Boss health bar persisting on HUD during Stage 7 Hinata mission turn-in. 2. Hinata and Mist Scouts failing to render authentic 3D skeletal meshes (invisible or static fallback). 3. Avenue camera negative pitch depressing Naruto to the bottom 4% of the viewport. 4. Legacy cylindrical training posts cluttering the North Gate combat avenue. |
| Expected | 1. Authoritative dismissal of boss target info and health bar upon defeat. 2. Hinata (`SK_Hinata_Genin`) and Mist Scouts (`SK_RogueNinja_Melee`, `SK_RogueNinja_Ranged`) rendering authentic 3D skeletal meshes with shadows. 3. Naruto centered in lower-middle third ($25\%\le \text{Ratio} \le 30\%$) with $\ge 15\%$ bottom clearance and unobstructed sightline to Hokage Rock. 4. Symmetrical Shadow Clone flanking ($X = \pm 80\text{ cm}$) with active combat corridor freed of training dummy posts. |
| Root Cause | 1. `PlayerTick()` boundary check ($Y \ge 2700$) spawned an unmanaged duplicate Zabuza at 100% HP, while `AEOSBossCharacter::Tick()` unconditionally pushed `UpdateHUDState()` every frame regardless of encounter state. 2. `AEOSVillageNPC` and `AEOSMistScout` called `Cast<UStaticMesh>` on `USkeletalMesh` assets, causing null cast failures. 3. Negative camera pitch ($-4^\circ$ to $-10^\circ$) aimed upward toward the sky, depressing character to screen bottom. 4. Legacy training dummies remained in the $Y \in [2200, 3000]$ corridor. |
| INCORRECT Fix | Silently disabling HUD rendering, forcing arbitrary camera offsets, or hacking material opacity. |
| CORRECT Fix | 1. Set `bRematchZabuzaSpawned = true` at Stage 6 start; implemented `ClearTargetBossInfo()` on defeat; ceased HUD calls in `AEOSBossCharacter::Tick()` when Defeated/Inactive; destroyed all boss actors in world at Stage 7 entry. 2. Bound `USkeletalMesh` to `GetMesh()->SetSkeletalMeshAsset()` in `EOSVillageNPC.cpp` and `EOSMistScout.cpp`. 3. Calibrated `Exploration` camera: `TargetArmLength = 410.0f`, `SocketOffset.Z = 35.0f`, `Pitch = +7.0f`, raising Naruto to $26.39\%$ screen height and $15.28\%$ ($110\text{ px}$) bottom clearance. 4. Flanked Clones 1 & 2 directly against Scouts 1 & 2 at $X = \pm 80\text{ cm}$ and surgically destroyed only `AEOSTrainingDummy` instances within $Y \in [2200, 3000]$. 5. Staged Hinata on open avenue sidewalk ($X = -120, Y = 1150$) facing South, with player at $X = -120, Y = 960$ facing North, completely eliminating building wall occlusion. |
| DO NOT REPEAT | YES |
| Status | RESOLVED & VERIFIED IN SPRINT 04 PACKAGED RUNTIME |

---

## REGRESSION #016

| Field | Value |
|---|---|
| Date | 2026-11-15 |
| Problem | Workstream A HUD presentation and Stage 7 conversation defects: 1. Status card, nameplate, and support cards were undersized and lacked legibility. 2. Ninja-tool wheel nodes were visually crowded. 3. Boss health bar was thin ($14\text{px}$) and text-heavy without distinct stagger indicator. 4. Combo counter was too small ($1.8\times$) for fighting game impact. 5. Stage 7 Hinata turn-in capture had coaxial character occlusion, hiding Hinata behind player model. |
| Expected | 1. Bold Ultimate Ninja Storm-style HUD hierarchy: enlarged gold bezel Uzumaki medallion, bold `NARUTO UZUMAKI` with Japanese watermark, thick skewed emerald/cyan health/chakra bars, glowing amber Kawarimi capsules, distinct Team 7 support cards. 2. Generously spaced ninja-tool nodes ($Radius = 26\text{px}$, $Offset = 46\text{px}$) with high-contrast text and directional badges. 3. Thick scarlet boss bar ($26\text{px}$ height, $620\text{px}$ width on 1080p), large gold boss name ($1.45\times$), dedicated scarlet phase badge, and prominent stagger/vulnerability meter. 4. Enormous comic combo typography ($2.8\times$ font scale) with style rank panel (`RANK [C] 可`, $1.30\times$). 5. Over-the-shoulder dialogue framing showing both Naruto and Hinata with clear sightlines, active dialogue box, and $680\text{px}$ reward banner. |
| Root Cause | 1. Fixed small pixel dimensions in `EOSShinobiHUD.cpp` without resolution-proportional `UiScale`. 2. Collinear character placement in Stage 7: both Naruto $(0, 850)$ and Hinata $(0, 1050)$ placed along $X = 0, \text{Yaw}=90^\circ$, causing the foreground player model to occlude the background NPC. |
| INCORRECT Fix | Attempting to crank lighting or emissive bloom to make small HUD text readable, or moving the camera so far back that characters become silhouettes. |
| CORRECT Fix | 1. Implemented resolution-adaptive `UiScale` system in `EOSShinobiHUD.cpp` with enlarged geometry, thick skewed bars, bold typography, and generous node offsets. 2. Re-staged Stage 7 dialogue with over-the-shoulder conversation layout: Naruto at $(-50, 880, 100)$ facing $72^\circ$, Hinata at $(60, 1060, 100)$ facing $-145^\circ$, camera control rotation $Pitch = 3^\circ, Yaw = 72^\circ$ with shoulder offset $(0, -30, 45)$. 3. Re-compiled C++ and executed fresh packaged standalone test: all 8 canonical captures regenerated with 100% PASS. |
| DO NOT REPEAT | YES |
| Status | RESOLVED & VERIFIED IN PACKAGED RUNTIME |



