#include "../../Public/UI/EOSShinobiHUD.h"
#include "../../Public/Character/EOSCharacterBase.h"
#include "../../Public/Ability/EOSAttributeSet.h"
#include "../../Public/AI/EOSVillageNPC.h"
#include "../../Public/Combat/EOSTrainingDummy.h"
#include "../../Public/Combat/EOSMistScout.h"
#include "Engine/Canvas.h"
#include "CanvasItem.h"
#include "Engine/Texture2D.h"
#include "EngineUtils.h"
#include "Kismet/GameplayStatics.h"
#include "Blueprint/UserWidget.h"
#include "../../EchoesOfShinobi.h"

AEOSShinobiHUD::AEOSShinobiHUD()
{
}

void AEOSShinobiHUD::BeginPlay()
{
	Super::BeginPlay();

	// Load Authentic Naruto Textures if cooked in package
	NarutoFaceTexture = Cast<UTexture2D>(StaticLoadObject(UTexture2D::StaticClass(), nullptr, TEXT("/Game/Characters/Naruto/Textures/T_Naruto_Face_D")));
	NarutoEmblemTexture = Cast<UTexture2D>(StaticLoadObject(UTexture2D::StaticClass(), nullptr, TEXT("/Game/Characters/Naruto/Textures/T_Naruto_Emblem_D")));

	if (ShinobiHUDWidgetClass && GetOwningPlayerController())
	{
		ActiveHUDWidget = CreateWidget<UUserWidget>(GetOwningPlayerController(), ShinobiHUDWidgetClass);
		if (ActiveHUDWidget)
		{
			ActiveHUDWidget->AddToViewport();
		}
	}
}

void AEOSShinobiHUD::SetTargetBossInfo(const FString& InBossName, float InHealthPercent)
{
	ActiveTargetName = InBossName;
	ActiveTargetHealthPercent = FMath::Clamp(InHealthPercent, 0.0f, 1.0f);
	bHasActiveTarget = true;
}

void AEOSShinobiHUD::ClearTargetBossInfo()
{
	ActiveTargetName.Empty();
	ActiveTargetHealthPercent = 0.0f;
	bHasActiveTarget = false;
}

void AEOSShinobiHUD::SetBossPhaseInfo(int32 CurrentPhase, int32 TotalPhases, float StaggerPercent, bool bIsStaggered)
{
	BossCurrentPhase = CurrentPhase;
	BossTotalPhases = FMath::Max(1, TotalPhases);
	BossStaggerPercent = FMath::Clamp(StaggerPercent, 0.0f, 1.0f);
	bBossStaggered = bIsStaggered;
}

void AEOSShinobiHUD::SetTargetBossExtendedInfo(const FString& InBossName, const FString& InSubtitle, float InHealthPercent, int32 InPhase, int32 InTotalPhases, float InStaggerPercent, bool bInStaggered)
{
	ActiveTargetName = InBossName;
	ActiveBossSubtitle = InSubtitle;
	ActiveTargetHealthPercent = FMath::Clamp(InHealthPercent, 0.0f, 1.0f);
	BossCurrentPhase = InPhase;
	BossTotalPhases = FMath::Max(1, InTotalPhases);
	BossStaggerPercent = FMath::Clamp(InStaggerPercent, 0.0f, 1.0f);
	bBossStaggered = bInStaggered;
	bHasActiveTarget = true;
}

void AEOSShinobiHUD::RegisterHit(int32 HitCount, float HitScore)
{
	CurrentComboHits += HitCount;
	CurrentComboScore += HitScore;
	ComboDecayTimer = 3.5f; // 3.5s combo decay window

	if (CurrentComboHits >= 30) StyleRank = TEXT("S");
	else if (CurrentComboHits >= 20) StyleRank = TEXT("A");
	else if (CurrentComboHits >= 10) StyleRank = TEXT("B");
	else StyleRank = TEXT("C");
}

FString AEOSShinobiHUD::GetCurrentStyleRank() const
{
	if (CurrentComboHits >= 30) return TEXT("S");
	if (CurrentComboHits >= 20) return TEXT("A");
	if (CurrentComboHits >= 10) return TEXT("B");
	return TEXT("C");
}

void AEOSShinobiHUD::SetInteractionPrompt(const FString& InPromptText, bool bShow)
{
	ActiveInteractionPrompt = InPromptText;
	bShowInteractionPrompt = bShow;
}

void AEOSShinobiHUD::SetMissionInfo(const FString& InTitle, const FString& InObjective, const FString& InProgress)
{
	ActiveMissionTitle = InTitle;
	ActiveMissionObjective = InObjective;
	ActiveMissionProgress = InProgress;
}

void AEOSShinobiHUD::ShowJutsuBanner(const FString& InJutsuName, float DurationSeconds)
{
	ActiveBannerText = InJutsuName;
	BannerTimer = FMath::Max(0.5f, DurationSeconds);
}

void AEOSShinobiHUD::ApplyCombatViewModel(const FEOSCombatHUDViewModel& InViewModel)
{
	SubstitutionStock = InViewModel.SubstitutionStock;
	CurrentComboHits = InViewModel.ComboHitCount;
	StyleRank = InViewModel.StyleRank.IsEmpty() ? TEXT("C") : InViewModel.StyleRank;
	Jutsu1Cooldown = InViewModel.Jutsu1CooldownPercent;
	Jutsu2Cooldown = InViewModel.Jutsu2CooldownPercent;
	Jutsu3Cooldown = InViewModel.Jutsu3CooldownPercent;
	UltimateGauge = InViewModel.UltimateGaugePercent;
	ActivePartyIndex = InViewModel.ActivePartyIndex;
}

void AEOSShinobiHUD::ApplyBossViewModel(const FEOSBossHUDViewModel& InViewModel)
{
	ActiveTargetName = InViewModel.BossDisplayName.ToString();
	ActiveBossSubtitle = InViewModel.BossSubtitle.ToString();
	ActiveTargetHealthPercent = InViewModel.MaxHP > 0.0f ? FMath::Clamp(InViewModel.CurrentHP / InViewModel.MaxHP, 0.0f, 1.0f) : 0.0f;
	BossCurrentPhase = InViewModel.CurrentPhase;
	BossTotalPhases = InViewModel.TotalPhases;
	BossStaggerPercent = InViewModel.StaggerGaugePercent;
	bBossStaggered = InViewModel.bIsStaggered;
	bHasActiveTarget = true;
}

void AEOSShinobiHUD::ShowDialogueBox(const FText& InSpeakerName, const FText& InPromptText, const TArray<FString>& InChoices)
{
	DialogueSpeakerName = InSpeakerName;
	DialoguePromptText = InPromptText;
	DialogueChoiceTexts = InChoices;
	bIsDialogueActive = true;
}

void AEOSShinobiHUD::HideDialogueBox()
{
	bIsDialogueActive = false;
	DialogueChoiceTexts.Empty();
}

void AEOSShinobiHUD::DrawAnimePanel(float X, float Y, float W, float H, const FLinearColor& BgColor, const FLinearColor& BorderColor, float BorderThickness)
{
	DrawRect(BgColor, X, Y, W, H);
	if (BorderThickness > 0.0f)
	{
		DrawRect(BorderColor, X, Y, W, BorderThickness); // Top
		DrawRect(BorderColor, X, Y + H - BorderThickness, W, BorderThickness); // Bottom
		DrawRect(BorderColor, X, Y, BorderThickness, H); // Left
		DrawRect(BorderColor, X + W - BorderThickness, Y, BorderThickness, H); // Right
	}
}

void AEOSShinobiHUD::DrawSlantedQuad(float X, float Y, float W, float H, float SkewX, const FLinearColor& Color)
{
	if (!Canvas || W <= 0.0f || H <= 0.0f)
	{
		return;
	}

	FVector2D P0(X + SkewX, Y);         // Top-Left
	FVector2D P1(X + W + SkewX, Y);     // Top-Right
	FVector2D P2(X + W, Y + H);         // Bottom-Right
	FVector2D P3(X, Y + H);             // Bottom-Left

	TArray<FCanvasUVTri> Triangles;
	Triangles.Reserve(2);

	FCanvasUVTri Tri1;
	Tri1.V0_Pos = P0; Tri1.V0_Color = Color; Tri1.V0_UV = FVector2D::ZeroVector;
	Tri1.V1_Pos = P1; Tri1.V1_Color = Color; Tri1.V1_UV = FVector2D::ZeroVector;
	Tri1.V2_Pos = P2; Tri1.V2_Color = Color; Tri1.V2_UV = FVector2D::ZeroVector;

	FCanvasUVTri Tri2;
	Tri2.V0_Pos = P0; Tri2.V0_Color = Color; Tri2.V0_UV = FVector2D::ZeroVector;
	Tri2.V1_Pos = P2; Tri2.V1_Color = Color; Tri2.V1_UV = FVector2D::ZeroVector;
	Tri2.V2_Pos = P3; Tri2.V2_Color = Color; Tri2.V2_UV = FVector2D::ZeroVector;

	Triangles.Add(Tri1);
	Triangles.Add(Tri2);

	Canvas->K2_DrawTriangle(nullptr, Triangles);
}

void AEOSShinobiHUD::DrawSlantedPanel(float X, float Y, float W, float H, float SkewX, const FLinearColor& BgColor, const FLinearColor& BorderColor, float BorderThickness)
{
	if (BorderThickness > 0.0f)
	{
		DrawSlantedQuad(X - BorderThickness, Y - BorderThickness, W + (BorderThickness * 2.0f), H + (BorderThickness * 2.0f), SkewX, BorderColor);
	}
	DrawSlantedQuad(X, Y, W, H, SkewX, BgColor);
}

void AEOSShinobiHUD::DrawSlantedBar(float X, float Y, float W, float H, float SkewX, float Percent, const FLinearColor& FillColor, const FLinearColor& GhostColor, float GhostPercent, const FLinearColor& BgColor, const FLinearColor& BorderColor)
{
	// 1. Background Slot & Gold Anime Border
	DrawSlantedPanel(X, Y, W, H, SkewX, BgColor, BorderColor, 1.5f);

	// 2. Trailing Damage Ghost Bar
	if (GhostPercent > Percent && GhostPercent > 0.001f)
	{
		const float GhostW = W * FMath::Clamp(GhostPercent, 0.0f, 1.0f);
		DrawSlantedQuad(X, Y, GhostW, H, SkewX, GhostColor);
	}

	// 3. Active Fill Bar
	if (Percent > 0.001f)
	{
		const float FillW = W * FMath::Clamp(Percent, 0.0f, 1.0f);
		DrawSlantedQuad(X, Y, FillW, H, SkewX, FillColor);

		// Glossy Top Highlight Line (top 40%)
		const FLinearColor ShineColor = FLinearColor(1.0f, 1.0f, 1.0f, 0.35f * FillColor.A);
		DrawSlantedQuad(X, Y, FillW, H * 0.40f, SkewX * 0.40f, ShineColor);
	}
}

void AEOSShinobiHUD::DrawAnimeCircle(float CenterX, float CenterY, float Radius, const FLinearColor& FillColor, const FLinearColor& BorderColor, float BorderThickness, int32 Sides)
{
	if (!Canvas || Radius <= 0.0f)
	{
		return;
	}

	if (BorderThickness > 0.0f)
	{
		Canvas->K2_DrawPolygon(nullptr, FVector2D(CenterX, CenterY), FVector2D(Radius + BorderThickness, Radius + BorderThickness), Sides, BorderColor);
	}
	Canvas->K2_DrawPolygon(nullptr, FVector2D(CenterX, CenterY), FVector2D(Radius, Radius), Sides, FillColor);
}

void AEOSShinobiHUD::DrawHUD()
{
	Super::DrawHUD();

	if (!Canvas || HUDOpacity <= 0.001f)
	{
		return;
	}

	const float ScreenW = Canvas->ClipX;
	const float ScreenH = Canvas->ClipY;

	AEOSCharacterBase* Shinobi = Cast<AEOSCharacterBase>(GetOwningPawn());

	// Update Combo Decay
	if (ComboDecayTimer > 0.0f)
	{
		ComboDecayTimer -= GetWorld()->GetDeltaSeconds();
		if (ComboDecayTimer <= 0.0f)
		{
			CurrentComboHits = 0;
			CurrentComboScore = 0.0f;
			StyleRank = TEXT("C");
			UE_LOG(LogEOSCombat, Log, TEXT("[COMBO] 3.5s decay window expired -> Reset Hits=0, Rank=C"));
		}
	}

	// Update Jutsu Banner Timer
	if (BannerTimer > 0.0f)
	{
		BannerTimer -= GetWorld()->GetDeltaSeconds();
	}

	// Smoothly Lerp Ghost Health Bars
	float CurrentPlayerHPPercent = 1.0f;
	if (Shinobi)
	{
		if (UEOSAttributeSet* Attr = Shinobi->GetAttributeSet())
		{
			const float MaxHP = Attr->GetMaxHealth();
			CurrentPlayerHPPercent = MaxHP > 0.0f ? FMath::Clamp(Attr->GetHealth() / MaxHP, 0.0f, 1.0f) : 0.0f;
		}
	}
	GhostPlayerHealthPercent = FMath::FInterpTo(GhostPlayerHealthPercent, CurrentPlayerHPPercent, GetWorld()->GetDeltaSeconds(), 2.8f);
	GhostTargetHealthPercent = FMath::FInterpTo(GhostTargetHealthPercent, ActiveTargetHealthPercent, GetWorld()->GetDeltaSeconds(), 3.5f);

	// 1. Top-Center Boss Bar & Phase / Stagger Meter (Zabuza Rematch)
	DrawTargetBossBar(ScreenW, ScreenH);

	// 2. Top-Left Player Status Card (Storm-style Medallion, Slanted HP, Chakra, 4 Kawarimi Stock Pills, Team 7 Support Cards)
	DrawHealthAndChakraBars(ScreenW, ScreenH, Shinobi);

	// 3. Top-Right Dynamic Radar Minimap
	DrawDataDrivenMinimap(ScreenW, ScreenH, Shinobi);

	// 4. Right-Side Mission / Quest Tracker
	DrawMissionTracker(ScreenW, ScreenH);

	// 5. Bottom-Left 4-Way D-Pad Ninja Tool Wheel
	DrawNinjaToolSlots(ScreenW, ScreenH);

	// 6. Bottom-Right 4-Way Jutsu & Ultimate Diamond Cluster
	DrawJutsuAndUltimateSlots(ScreenW, ScreenH, Shinobi);

	// 7. Center-Right Japanese Calligraphy Style-Rank Combo Counter
	DrawComboDisplay(ScreenW, ScreenH);

	// 8. Center-Bottom Contextual Interaction Prompt
	DrawContextualInteractionPrompt(ScreenW, ScreenH, Shinobi);

	// 9. Upper-Center Cinematic Jutsu / Awakening Banner
	DrawJutsuBanner(ScreenW, ScreenH);

	// 10. Narrative Dialogue Panel & Choice Selection (consumes input when active)
	if (bIsDialogueActive)
	{
		DrawDialogueBox(ScreenW, ScreenH);
	}

	// 11. Overhead Enemy Minion Health Bars & Name Badges (Mist Scouts)
	DrawOverheadEnemyHealthBars(ScreenW, ScreenH);
}

void AEOSShinobiHUD::DrawTargetBossBar(float ScreenW, float ScreenH)
{
	if (!bHasActiveTarget)
	{
		return;
	}

	// Responsive Boss Bar width to guarantee zero overlap with player HUD across 720p and 1080p
	const float BarW = (ScreenW >= 1600.0f) ? 620.0f : 460.0f;
	const float BarH = 26.0f;
	const float SkewX = -14.0f; // Slanted towards center
	const float BarX = (ScreenW - BarW) * 0.5f;
	const float BarY = 32.0f;

	// Dark Border / Shadow with gold accent panel
	DrawSlantedPanel(BarX - 14.0f, BarY - 26.0f, BarW + 28.0f, BarH + 54.0f, SkewX,
		FLinearColor(0.02f, 0.02f, 0.05f, 0.92f * HUDOpacity),
		FLinearColor(0.85f, 0.65f, 0.15f, 0.85f * HUDOpacity), 2.0f);

	// Scarlet lacquer header banner stripe
	DrawSlantedQuad(BarX - 14.0f, BarY - 26.0f, BarW + 28.0f, 3.0f, SkewX, FLinearColor(0.95f, 0.20f, 0.15f, HUDOpacity));

	// Boss Name in prominent gold typography with drop shadow
	DrawText(ActiveTargetName, FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), BarX + 7.0f, BarY - 21.0f, nullptr, 1.45f);
	DrawText(ActiveTargetName, FLinearColor(1.0f, 0.88f, 0.25f, HUDOpacity), BarX + 6.0f, BarY - 22.0f, nullptr, 1.45f);

	// Prominent Scarlet Phase Plaque on the right
	const FString PhaseString = FString::Printf(TEXT("[PHASE %d/%d]"), BossCurrentPhase, BossTotalPhases);
	const float PlaqueW = 118.0f;
	const float PlaqueH = 22.0f;
	const float PlaqueX = BarX + BarW - PlaqueW - 4.0f;
	const float PlaqueY = BarY - 24.0f;
	DrawAnimePanel(PlaqueX, PlaqueY, PlaqueW, PlaqueH,
		FLinearColor(0.85f, 0.15f, 0.15f, 0.95f * HUDOpacity),
		FLinearColor(0.96f, 0.78f, 0.20f, HUDOpacity), 1.5f);
	DrawText(PhaseString, FLinearColor::White, PlaqueX + 12.0f, PlaqueY + 3.0f, nullptr, 1.05f);

	// Subtitle: e.g. "Demon of the Hidden Mist — Adaptive Swordsman"
	DrawText(ActiveBossSubtitle, FLinearColor(0.80f, 0.88f, 0.98f, 0.85f * HUDOpacity), BarX + 6.0f, BarY - 6.0f, nullptr, 1.05f);

	// -------------------------------------------------------------------------
	// Slanted Scarlet Boss Health Bar with Trailing Damage Ghost Bar
	// -------------------------------------------------------------------------
	const FLinearColor BossBgColor = FLinearColor(0.18f, 0.03f, 0.03f, 0.95f * HUDOpacity);
	const FLinearColor BossGhostColor = FLinearColor(1.0f, 0.90f, 0.55f, 0.75f * HUDOpacity);
	const FLinearColor BossFillColor = FLinearColor(0.92f, 0.14f, 0.14f, HUDOpacity);
	const FLinearColor BossBorder = FLinearColor(0.96f, 0.76f, 0.18f, 0.95f * HUDOpacity);

	DrawSlantedBar(BarX, BarY + 8.0f, BarW, BarH, SkewX, ActiveTargetHealthPercent, BossFillColor, BossGhostColor, GhostTargetHealthPercent, BossBgColor, BossBorder);

	// Health percentage text centered inside the bar
	const FString HPText = FString::Printf(TEXT("%.0f%%"), ActiveTargetHealthPercent * 100.0f);
	DrawText(HPText, FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), BarX + (BarW * 0.5f) - 15.0f, BarY + 13.0f, nullptr, 1.15f);
	DrawText(HPText, FLinearColor::White, BarX + (BarW * 0.5f) - 16.0f, BarY + 12.0f, nullptr, 1.15f);

	// -------------------------------------------------------------------------
	// Stagger / Guard Break Gauge (Prominent and Thick)
	// -------------------------------------------------------------------------
	const float StaggerY = BarY + 8.0f + BarH + 4.0f;
	const float StaggerH = 9.0f;
	DrawSlantedPanel(BarX, StaggerY, BarW, StaggerH, SkewX,
		FLinearColor(0.06f, 0.05f, 0.02f, 0.88f * HUDOpacity),
		FLinearColor(0.45f, 0.35f, 0.15f, 0.80f * HUDOpacity), 1.2f);

	const float StaggerFillW = BarW * FMath::Clamp(BossStaggerPercent, 0.0f, 1.0f);
	if (bBossStaggered)
	{
		DrawSlantedQuad(BarX, StaggerY, BarW, StaggerH, SkewX, FLinearColor(1.0f, 0.88f, 0.15f, HUDOpacity));
		DrawText(TEXT("★ GUARD BROKEN — ENEMY VULNERABLE! ★"), FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), BarX + (BarW * 0.5f) - 119.0f, StaggerY + 11.0f, nullptr, 1.15f);
		DrawText(TEXT("★ GUARD BROKEN — ENEMY VULNERABLE! ★"), FLinearColor(1.0f, 0.95f, 0.20f, HUDOpacity), BarX + (BarW * 0.5f) - 120.0f, StaggerY + 10.0f, nullptr, 1.15f);
	}
	else
	{
		DrawSlantedQuad(BarX, StaggerY, StaggerFillW, StaggerH, SkewX, FLinearColor(0.96f, 0.70f, 0.15f, 0.95f * HUDOpacity));
		DrawText(TEXT("GUARD / STAGGER GAUGE"), FLinearColor(0.90f, 0.80f, 0.45f, 0.85f * HUDOpacity), BarX + 4.0f, StaggerY + 11.0f, nullptr, 0.95f);
	}
}

void AEOSShinobiHUD::DrawHealthAndChakraBars(float ScreenW, float ScreenH, AEOSCharacterBase* Shinobi)
{
	float Health = 1000.0f;
	float MaxHealth = 1000.0f;
	float Chakra = 500.0f;
	float MaxChakra = 500.0f;

	if (Shinobi)
	{
		if (UEOSAttributeSet* Attr = Shinobi->GetAttributeSet())
		{
			Health = Attr->GetHealth();
			MaxHealth = Attr->GetMaxHealth();
			Chakra = Attr->GetChakra();
			MaxChakra = Attr->GetMaxChakra();
		}
	}

	const float HealthPercent = MaxHealth > 0.0f ? FMath::Clamp(Health / MaxHealth, 0.0f, 1.0f) : 0.0f;
	const float ChakraPercent = MaxChakra > 0.0f ? FMath::Clamp(Chakra / MaxChakra, 0.0f, 1.0f) : 0.0f;

	// -------------------------------------------------------------------------
	// 1. Circular Ornate Gold Naruto Portrait Medallion (Top-Left)
	// -------------------------------------------------------------------------
	const float PortCenterX = (ScreenW >= 1600.0f) ? 68.0f : 56.0f;
	const float PortCenterY = (ScreenW >= 1600.0f) ? 68.0f : 56.0f;
	const float PortRadius = (ScreenW >= 1600.0f) ? 46.0f : 36.0f;

	// Drop shadow behind medallion
	Canvas->K2_DrawPolygon(nullptr, FVector2D(PortCenterX + 3.0f, PortCenterY + 3.0f), FVector2D(PortRadius + 4.0f, PortRadius + 4.0f), 32, FLinearColor(0.01f, 0.01f, 0.03f, 0.75f * HUDOpacity));

	// Outer Gold Medallion Ring with Flame Accents
	DrawAnimeCircle(PortCenterX, PortCenterY, PortRadius,
		FLinearColor(0.98f, 0.80f, 0.22f, 0.98f * HUDOpacity),
		FLinearColor(0.35f, 0.20f, 0.04f, 0.95f * HUDOpacity), 3.0f, 32);

	// Inner Charcoal Frame Ring
	DrawAnimeCircle(PortCenterX, PortCenterY, PortRadius - 4.5f,
		FLinearColor(0.06f, 0.06f, 0.09f, 0.95f * HUDOpacity),
		FLinearColor(0.98f, 0.80f, 0.22f, 0.85f * HUDOpacity), 1.2f, 32);

	// Inner Portrait Core (Warm Naruto Orange)
	DrawAnimeCircle(PortCenterX, PortCenterY, PortRadius - 7.5f,
		FLinearColor(0.98f, 0.52f, 0.10f, 0.95f * HUDOpacity),
		FLinearColor::White, 1.0f, 32);

	// Draw Authentic Naruto Face or Emblem if available, otherwise stylish Konoha Leaf insignia
	if (NarutoEmblemTexture && Canvas)
	{
		const float EmbSize = (PortRadius - 8.0f) * 2.0f;
		Canvas->K2_DrawTexture(NarutoEmblemTexture, FVector2D(PortCenterX - (EmbSize * 0.5f), PortCenterY - (EmbSize * 0.5f)), FVector2D(EmbSize, EmbSize), FVector2D::ZeroVector, FVector2D::UnitVector, FLinearColor::White, BLEND_Translucent);
	}
	else
	{
		DrawText(TEXT("木ノ葉"), FLinearColor::White, PortCenterX - 18.0f, PortCenterY - 9.0f, nullptr, 1.15f);
	}

	// Level / Shinobi Rank Pill at bottom of medallion
	const float BadgeW = (ScreenW >= 1600.0f) ? 52.0f : 44.0f;
	const float BadgeH = 16.0f;
	DrawAnimePanel(PortCenterX - (BadgeW * 0.5f), PortCenterY + PortRadius - 8.0f, BadgeW, BadgeH,
		FLinearColor(0.98f, 0.80f, 0.22f, HUDOpacity),
		FLinearColor(0.08f, 0.05f, 0.02f, HUDOpacity), 1.2f);
	DrawText(TEXT("GENIN"), FLinearColor(0.05f, 0.02f, 0.02f, 1.0f), PortCenterX - 16.0f, PortCenterY + PortRadius - 7.0f, nullptr, 0.95f);

	// -------------------------------------------------------------------------
	// 2. Character Nameplate & Japanese Calligraphy
	// -------------------------------------------------------------------------
	const float BarsX = (ScreenW >= 1600.0f) ? 134.0f : 110.0f;

	// Character Nameplate: "NARUTO UZUMAKI" in bold anime typography with drop shadow
	DrawText(TEXT("NARUTO UZUMAKI"), FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), BarsX + 2.0f, 15.0f, nullptr, 1.35f);
	DrawText(TEXT("NARUTO UZUMAKI"), FLinearColor(1.0f, 0.98f, 0.92f, HUDOpacity), BarsX, 14.0f, nullptr, 1.35f);

	// Japanese Kanji Watermark (translucent gold)
	DrawText(TEXT("うずまきナルト"), FLinearColor(0.98f, 0.80f, 0.22f, 0.40f * HUDOpacity), BarsX + 175.0f, 14.0f, nullptr, 1.15f);

	// -------------------------------------------------------------------------
	// 3. Slanted Anime Health Bar (Storm 4 Emerald-Green with Damage Buffer)
	// -------------------------------------------------------------------------
	const float HP_Y = 37.0f;
	const float HP_W = (ScreenW >= 1600.0f) ? 360.0f : 260.0f;
	const float HP_H = (ScreenW >= 1600.0f) ? 24.0f : 18.0f;
	const float SkewX = 14.0f;

	// Health Fill Color dynamically reacts to critical health
	FLinearColor HP_FillColor = FLinearColor(0.18f, 0.88f, 0.32f, HUDOpacity); // Emerald Shinobi Green
	if (HealthPercent < 0.25f)
	{
		HP_FillColor = FLinearColor(0.92f, 0.18f, 0.14f, HUDOpacity); // Critical Crimson
	}
	else if (HealthPercent < 0.50f)
	{
		HP_FillColor = FLinearColor(0.96f, 0.65f, 0.12f, HUDOpacity); // Low HP Amber-Orange
	}

	const FLinearColor HP_GhostColor = FLinearColor(1.0f, 0.85f, 0.20f, 0.80f * HUDOpacity); // Yellow damage buffer
	const FLinearColor HP_BgColor = FLinearColor(0.04f, 0.08f, 0.04f, 0.92f * HUDOpacity);    // Dark moss backing
	const FLinearColor GoldBorder = FLinearColor(0.98f, 0.80f, 0.22f, 0.95f * HUDOpacity);   // Antique Anime Gold

	DrawSlantedBar(BarsX, HP_Y, HP_W, HP_H, SkewX, HealthPercent, HP_FillColor, HP_GhostColor, GhostPlayerHealthPercent, HP_BgColor, GoldBorder);

	// HP Text Labels with Drop Shadow
	DrawText(TEXT("HP"), FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), BarsX + 11.0f, HP_Y + 4.0f, nullptr, 1.05f);
	DrawText(TEXT("HP"), FLinearColor::White, BarsX + 10.0f, HP_Y + 3.0f, nullptr, 1.05f);

	const FString HP_PercentStr = FString::Printf(TEXT("%.0f%%"), HealthPercent * 100.0f);
	DrawText(HP_PercentStr, FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), BarsX + HP_W - 44.0f, HP_Y + 4.0f, nullptr, 1.05f);
	DrawText(HP_PercentStr, FLinearColor::White, BarsX + HP_W - 45.0f, HP_Y + 3.0f, nullptr, 1.05f);

	// -------------------------------------------------------------------------
	// 4. Slanted Anime Chakra Bar (Vibrant Azure Cyan)
	// -------------------------------------------------------------------------
	const float CK_Y = HP_Y + HP_H + 4.0f;
	const float CK_W = (ScreenW >= 1600.0f) ? 310.0f : 230.0f;
	const float CK_H = (ScreenW >= 1600.0f) ? 16.0f : 13.0f;
	const float CK_SkewX = 12.0f;

	const FLinearColor CK_FillColor = FLinearColor(0.08f, 0.75f, 1.0f, 0.98f * HUDOpacity);
	const FLinearColor CK_BgColor = FLinearColor(0.01f, 0.05f, 0.16f, 0.92f * HUDOpacity);
	const FLinearColor CyanBorder = FLinearColor(0.35f, 0.80f, 1.0f, 0.90f * HUDOpacity);

	DrawSlantedBar(BarsX, CK_Y, CK_W, CK_H, CK_SkewX, ChakraPercent, CK_FillColor, FLinearColor::Transparent, 0.0f, CK_BgColor, CyanBorder);

	// Chakra Text Labels
	DrawText(TEXT("CHAKRA"), FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), BarsX + 10.0f, CK_Y + 1.5f, nullptr, 0.95f);
	DrawText(TEXT("CHAKRA"), FLinearColor(0.88f, 0.96f, 1.0f, HUDOpacity), BarsX + 9.0f, CK_Y + 0.5f, nullptr, 0.95f);

	const FString CK_PercentStr = FString::Printf(TEXT("%.0f%%"), ChakraPercent * 100.0f);
	DrawText(CK_PercentStr, FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), BarsX + CK_W - 41.0f, CK_Y + 1.5f, nullptr, 0.95f);
	DrawText(CK_PercentStr, FLinearColor(0.88f, 0.96f, 1.0f, HUDOpacity), BarsX + CK_W - 42.0f, CK_Y + 0.5f, nullptr, 0.95f);

	// -------------------------------------------------------------------------
	// 5. Substitution Gauge (4 Kawarimi Stock Segments) - Storm 4 Style
	// -------------------------------------------------------------------------
	const float SubY = CK_Y + CK_H + 6.0f;
	const float SubTriggerW = 24.0f;
	const float SubTriggerH = 15.0f;

	// Trigger Key Badge: "[Q]" / "[LT]"
	DrawAnimePanel(BarsX, SubY, SubTriggerW, SubTriggerH,
		FLinearColor(0.98f, 0.80f, 0.22f, 0.98f * HUDOpacity),
		FLinearColor(0.10f, 0.06f, 0.02f, 0.95f * HUDOpacity), 1.2f);
	DrawText(TEXT("Q"), FLinearColor::Black, BarsX + 6.0f, SubY + 1.0f, nullptr, 0.95f);

	// 4 Segment Pills (Bold & Punchy)
	const float SegStartX = BarsX + SubTriggerW + 6.0f;
	const float SegW = (ScreenW >= 1600.0f) ? 36.0f : 28.0f;
	const float SegH = 14.0f;
	const float SegSpacing = 5.0f;
	const float SegSkew = 6.0f;

	for (int32 i = 0; i < 4; ++i)
	{
		const float SegX = SegStartX + (i * (SegW + SegSpacing));
		const bool bIsStocked = (i < SubstitutionStock);

		const FLinearColor SegFill = bIsStocked
			? FLinearColor(1.0f, 0.58f, 0.10f, 0.98f * HUDOpacity)   // Bright Glowing Amber
			: FLinearColor(0.12f, 0.08f, 0.06f, 0.65f * HUDOpacity);  // Depleted Charcoal

		const FLinearColor SegBorder = bIsStocked
			? FLinearColor(0.98f, 0.82f, 0.25f, 0.95f * HUDOpacity)  // Gold Ring
			: FLinearColor(0.35f, 0.25f, 0.15f, 0.50f * HUDOpacity);  // Muted Ring

		DrawSlantedPanel(SegX, SubY + 0.5f, SegW, SegH, SegSkew, SegFill, SegBorder, 1.2f);

		// Gloss highlight for active stock
		if (bIsStocked)
		{
			DrawSlantedQuad(SegX, SubY + 0.5f, SegW, SegH * 0.40f, SegSkew * 0.40f, FLinearColor(1.0f, 0.92f, 0.70f, 0.50f * HUDOpacity));
		}
	}

	// Label: "SUB [4/4]"
	const FString SubText = FString::Printf(TEXT("SUB [%d/4]"), FMath::Clamp(SubstitutionStock, 0, 4));
	DrawText(SubText, FLinearColor(0.98f, 0.82f, 0.22f, 0.95f * HUDOpacity), SegStartX + (4 * (SegW + SegSpacing)) + 8.0f, SubY + 1.0f, nullptr, 0.95f);

	// -------------------------------------------------------------------------
	// 6. Support Ninja Cards (Team 7: Sasuke & Sakura)
	// -------------------------------------------------------------------------
	const float SupY = SubY + 22.0f;
	const float SupW = (ScreenW >= 1600.0f) ? 120.0f : 100.0f;
	const float SupH = 24.0f;
	const float SupSpacing = 8.0f;

	// Sasuke Uchiha Support Slot
	const float SasX = BarsX;
	DrawSlantedPanel(SasX, SupY, SupW, SupH, 6.0f,
		FLinearColor(0.04f, 0.06f, 0.14f, 0.90f * HUDOpacity),
		FLinearColor(0.25f, 0.60f, 1.0f, 0.90f * HUDOpacity), 1.5f);
	DrawRect(FLinearColor(0.25f, 0.60f, 1.0f, HUDOpacity), SasX, SupY, 3.5f, SupH);
	DrawText(TEXT("[1] SASUKE"), FLinearColor::White, SasX + 10.0f, SupY + 4.0f, nullptr, 0.95f);

	// Sakura Haruno Support Slot
	const float SakX = BarsX + SupW + SupSpacing;
	DrawSlantedPanel(SakX, SupY, SupW, SupH, 6.0f,
		FLinearColor(0.14f, 0.04f, 0.09f, 0.90f * HUDOpacity),
		FLinearColor(1.0f, 0.45f, 0.70f, 0.90f * HUDOpacity), 1.5f);
	DrawRect(FLinearColor(1.0f, 0.45f, 0.70f, HUDOpacity), SakX, SupY, 3.5f, SupH);
	DrawText(TEXT("[2] SAKURA"), FLinearColor::White, SakX + 10.0f, SupY + 4.0f, nullptr, 0.95f);
}

void AEOSShinobiHUD::DrawNinjaToolSlots(float ScreenW, float ScreenH)
{
	// -------------------------------------------------------------------------
	// 4-Way Diamond D-Pad Ninja Tool Palette (Storm 4 Bottom-Left)
	// -------------------------------------------------------------------------
	const float CenterX = (ScreenW >= 1600.0f) ? 120.0f : 100.0f;
	const float CenterY = ScreenH - ((ScreenW >= 1600.0f) ? 125.0f : 110.0f);
	const float SlotRadius = (ScreenW >= 1600.0f) ? 26.0f : 22.0f;
	const float Offset = (ScreenW >= 1600.0f) ? 46.0f : 38.0f;

	// Center Hub Medallion with Gold Konoha Crest
	DrawAnimeCircle(CenterX, CenterY, 15.0f,
		FLinearColor(0.04f, 0.04f, 0.07f, 0.95f * HUDOpacity),
		FLinearColor(0.98f, 0.80f, 0.22f, 0.95f * HUDOpacity), 1.8f, 24);
	DrawText(TEXT("忍"), FLinearColor(0.98f, 0.80f, 0.22f, HUDOpacity), CenterX - 6.0f, CenterY - 8.0f, nullptr, 1.05f);

	// 4 Tool Slots in Diamond: Up, Left, Right, Down
	struct FEOSNinjaToolUIDef
	{
		FVector2D Pos;
		const TCHAR* Key;
		const TCHAR* Kanji;
		int32 Count;
		FLinearColor Accent;
	};

	FEOSNinjaToolUIDef Tools[4] = {
		{ FVector2D(CenterX, CenterY - Offset),        TEXT("↑"), TEXT("クナイ"), ToolCount_Kunai,      FLinearColor(0.75f, 0.88f, 1.0f, 1.0f) }, // Steel Cyan (Kunai)
		{ FVector2D(CenterX - Offset, CenterY),        TEXT("←"), TEXT("起爆札"), ToolCount_PaperBomb,  FLinearColor(0.98f, 0.32f, 0.15f, 1.0f) }, // Crimson Tag (Bomb)
		{ FVector2D(CenterX + Offset, CenterY),        TEXT("→"), TEXT("兵糧丸"), ToolCount_ChakraPill, FLinearColor(0.18f, 0.88f, 1.0f, 1.0f) }, // Chakra Azure (Pill)
		{ FVector2D(CenterX, CenterY + Offset),        TEXT("↓"), TEXT("一楽"),   ToolCount_Ramen,       FLinearColor(1.0f, 0.75f, 0.15f, 1.0f) }  // Amber Recovery (Ramen)
	};

	for (int32 i = 0; i < 4; ++i)
	{
		const float SX = Tools[i].Pos.X;
		const float SY = Tools[i].Pos.Y;

		// Outer Ring & Slot Fill
		DrawAnimeCircle(SX, SY, SlotRadius,
			FLinearColor(0.03f, 0.04f, 0.07f, 0.94f * HUDOpacity),
			Tools[i].Accent * (0.90f * HUDOpacity), 2.0f, 24);

		// Inner Accent Ring
		DrawAnimeCircle(SX, SY, SlotRadius - 3.5f,
			FLinearColor(0.07f, 0.08f, 0.13f, 0.88f * HUDOpacity),
			Tools[i].Accent * (0.50f * HUDOpacity), 1.0f, 24);

		// Kanji / Name
		DrawText(Tools[i].Kanji, Tools[i].Accent, SX - 12.0f, SY - 10.0f, nullptr, 0.85f);

		// Quantity Pill Badge (bottom of slot)
		const FString QtyStr = FString::Printf(TEXT("x%d"), Tools[i].Count);
		DrawText(QtyStr, FLinearColor::White, SX - 9.0f, SY + 1.0f, nullptr, 0.90f);

		// Directional Keybind Badge
		DrawAnimePanel(SX + SlotRadius - 10.0f, SY - SlotRadius + 2.0f, 14.0f, 14.0f,
			FLinearColor(0.98f, 0.80f, 0.22f, HUDOpacity), FLinearColor::Black, 1.0f);
		DrawText(Tools[i].Key, FLinearColor::Black, SX + SlotRadius - 7.0f, SY - SlotRadius + 2.0f, nullptr, 0.90f);
	}

	// Tool Palette Title
	DrawText(TEXT("NINJA TOOLS [D-PAD]"), FLinearColor(0.98f, 0.82f, 0.22f, 0.90f * HUDOpacity), CenterX - 44.0f, CenterY + Offset + SlotRadius + 5.0f, nullptr, 0.95f);
}

void AEOSShinobiHUD::DrawSquadSelectionSlots(float ScreenW, float ScreenH, AEOSCharacterBase* Shinobi)
{
	// Integrated into DrawHealthAndChakraBars as Support Cards (Sasuke & Sakura)
}

void AEOSShinobiHUD::DrawDataDrivenMinimap(float ScreenW, float ScreenH, AEOSCharacterBase* Shinobi)
{
	const float Radius = (ScreenW >= 1600.0f) ? 65.0f : 55.0f;
	const float CenterX = ScreenW - Radius - 35.0f;
	const float CenterY = Radius + 25.0f;

	// Warm Parchment Map Disc Background (matching North Star reference)
	DrawAnimeCircle(CenterX, CenterY, Radius,
		FLinearColor(0.86f, 0.80f, 0.66f, 0.92f * HUDOpacity),
		FLinearColor(0.22f, 0.18f, 0.14f, 0.95f * HUDOpacity), 2.5f, 32);

	// Stylized street blocks (Warm earthen village geometry)
	DrawRect(FLinearColor(0.72f, 0.65f, 0.52f, 0.85f * HUDOpacity), CenterX - (Radius * 0.65f), CenterY - (Radius * 0.45f), Radius * 0.45f, Radius * 0.35f);
	DrawRect(FLinearColor(0.72f, 0.65f, 0.52f, 0.85f * HUDOpacity), CenterX + (Radius * 0.20f), CenterY - (Radius * 0.50f), Radius * 0.45f, Radius * 0.38f);
	DrawRect(FLinearColor(0.72f, 0.65f, 0.52f, 0.85f * HUDOpacity), CenterX - (Radius * 0.60f), CenterY + (Radius * 0.15f), Radius * 0.40f, Radius * 0.35f);
	DrawRect(FLinearColor(0.72f, 0.65f, 0.52f, 0.85f * HUDOpacity), CenterX + (Radius * 0.15f), CenterY + (Radius * 0.15f), Radius * 0.48f, Radius * 0.38f);

	// "KONOHA VILLAGE" Curved Ribbon Banner below disc
	DrawAnimePanel(CenterX - 65.0f, CenterY + Radius - 6.0f, 130.0f, 22.0f,
		FLinearColor(0.10f, 0.08f, 0.08f, 0.92f * HUDOpacity),
		FLinearColor(0.80f, 0.65f, 0.22f, 0.90f * HUDOpacity), 1.5f);
	DrawText(TEXT("KONOHA VILLAGE"), FLinearColor(1.0f, 0.98f, 0.92f, HUDOpacity), CenterX - 54.0f, CenterY + Radius - 3.0f);

	if (!Shinobi || !GetWorld())
	{
		DrawRect(FLinearColor(0.10f, 0.85f, 1.0f, HUDOpacity), CenterX - 3.5f, CenterY - 3.5f, 7.0f, 7.0f);
		return;
	}

	const FVector PlayerLoc = Shinobi->GetActorLocation();
	const FRotator PlayerRot = Shinobi->GetActorRotation();

	// Dynamic NPC Radar Scanning (50m world radius = 5000 units)
	const float WorldRadius = 5000.0f;

	for (TActorIterator<AEOSVillageNPC> It(GetWorld()); It; ++It)
	{
		AEOSVillageNPC* NPC = *It;
		if (!NPC) continue;

		FVector Delta = NPC->GetActorLocation() - PlayerLoc;
		float Dist2D = FVector2D(Delta.X, Delta.Y).Size();

		if (Dist2D <= WorldRadius)
		{
			float BlipX = CenterX + (Delta.Y / WorldRadius) * (Radius - 4.0f);
			float BlipY = CenterY - (Delta.X / WorldRadius) * (Radius - 4.0f);

			FLinearColor BlipColor = FLinearColor(0.25f, 0.85f, 0.35f, HUDOpacity); // Green (Villager)
			if (NPC->NPCType == EEOSNPCType::Shopkeeper)
			{
				BlipColor = FLinearColor(1.0f, 0.65f, 0.10f, HUDOpacity); // Amber (Teuchi)
			}
			else if (NPC->NPCType == EEOSNPCType::ChuninGuard)
			{
				BlipColor = FLinearColor(0.20f, 0.55f, 1.0f, HUDOpacity); // Blue (Guard)
			}
			else if (NPC->NPCType == EEOSNPCType::AcademyStudent)
			{
				BlipColor = FLinearColor(0.20f, 0.90f, 0.85f, HUDOpacity); // Cyan (Student)
			}

			DrawRect(BlipColor, BlipX - 2.5f, BlipY - 2.5f, 5.0f, 5.0f);
		}
	}

	// Dynamic Interactive Training Dummy Radar Blip
	for (TActorIterator<AEOSTrainingDummy> It(GetWorld()); It; ++It)
	{
		AEOSTrainingDummy* Dummy = *It;
		if (!Dummy) continue;

		FVector Delta = Dummy->GetActorLocation() - PlayerLoc;
		float Dist2D = FVector2D(Delta.X, Delta.Y).Size();

		if (Dist2D <= WorldRadius)
		{
			float BlipX = CenterX + (Delta.Y / WorldRadius) * (Radius - 4.0f);
			float BlipY = CenterY - (Delta.X / WorldRadius) * (Radius - 4.0f);
			DrawRect(FLinearColor(1.0f, 0.40f, 0.10f, HUDOpacity), BlipX - 3.0f, BlipY - 3.0f, 6.0f, 6.0f);
		}
	}

	// Landmark Objective Pin (Hokage Monument at X = -3500, Y = 0)
	FVector HokageMonumentLoc(-3500.0f, 0.0f, 0.0f);
	FVector HokageDelta = HokageMonumentLoc - PlayerLoc;
	FVector2D HokageDir(HokageDelta.Y, -HokageDelta.X);
	HokageDir.Normalize();

	float ObjBlipX = CenterX + (HokageDir.X * (Radius - 8.0f));
	float ObjBlipY = CenterY + (HokageDir.Y * (Radius - 8.0f));

	// Flashing Gold Objective Star
	DrawRect(FLinearColor(1.0f, 0.88f, 0.15f, HUDOpacity), ObjBlipX - 4.0f, ObjBlipY - 4.0f, 8.0f, 8.0f);
	DrawRect(FLinearColor::White, ObjBlipX - 2.0f, ObjBlipY - 2.0f, 4.0f, 4.0f);

	// Central Player Arrow (Oriented with Player Yaw)
	const float YawRad = FMath::DegreesToRadians(PlayerRot.Yaw - 90.0f);
	const float FwdX = FMath::Cos(YawRad) * 7.0f;
	const float FwdY = FMath::Sin(YawRad) * 7.0f;

	DrawRect(FLinearColor(0.06f, 0.85f, 1.0f, HUDOpacity), CenterX - 3.0f, CenterY - 3.0f, 6.0f, 6.0f);
	DrawRect(FLinearColor(1.0f, 1.0f, 1.0f, HUDOpacity), CenterX + FwdX - 2.0f, CenterY + FwdY - 2.0f, 4.0f, 4.0f);
}

void AEOSShinobiHUD::DrawMissionTracker(float ScreenW, float ScreenH)
{
	float TitleW = 0.0f, TitleH = 0.0f;
	float ObjW = 0.0f, ObjH = 0.0f;
	float ProgW = 0.0f, ProgH = 0.0f;
	GetTextSize(ActiveMissionTitle, TitleW, TitleH);
	GetTextSize(ActiveMissionObjective, ObjW, ObjH);
	GetTextSize(ActiveMissionProgress, ProgW, ProgH);

	const float MaxTextW = FMath::Max3(TitleW, ObjW, ProgW);
	const float PanelW = FMath::Clamp(MaxTextW + 40.0f, 320.0f, 460.0f);
	const float PanelH = 84.0f;
	const float X = ScreenW - PanelW - 24.0f;
	const float Y = 195.0f; // Positioned cleanly below minimap disc

	// Dark anime card with golden border
	DrawAnimePanel(X, Y, PanelW, PanelH,
		FLinearColor(0.02f, 0.03f, 0.07f, 0.88f * HUDOpacity),
		FLinearColor(0.96f, 0.78f, 0.22f, 0.80f * HUDOpacity), 1.8f);

	// Emerald shinobi green accent strip on left
	DrawRect(FLinearColor(0.18f, 0.88f, 0.32f, 0.95f * HUDOpacity), X, Y, 4.5f, PanelH);

	// Mission Header
	DrawText(TEXT("✦ MISSION OBJECTIVE ✦"), FLinearColor(1.0f, 0.85f, 0.22f, HUDOpacity), X + 14.0f, Y + 7.0f, nullptr, 1.05f);
	DrawText(ActiveMissionTitle, FLinearColor::White, X + 14.0f, Y + 24.0f, nullptr, 1.05f);

	// Objective
	DrawText(ActiveMissionObjective, FLinearColor(0.85f, 0.88f, 0.96f, 0.90f * HUDOpacity), X + 14.0f, Y + 42.0f, nullptr, 0.95f);

	// Progress
	DrawText(ActiveMissionProgress, FLinearColor(0.98f, 0.80f, 0.22f, 0.95f * HUDOpacity), X + 14.0f, Y + 61.0f, nullptr, 0.95f);
}

void AEOSShinobiHUD::DrawJutsuAndUltimateSlots(float ScreenW, float ScreenH, AEOSCharacterBase* Shinobi)
{
	// -------------------------------------------------------------------------
	// 4-Way Diamond Cross Ninja Jutsu Wheel (Bottom-Right)
	// -------------------------------------------------------------------------
	const float CenterX = ScreenW - ((ScreenW >= 1600.0f) ? 130.0f : 110.0f);
	const float CenterY = ScreenH - ((ScreenW >= 1600.0f) ? 135.0f : 120.0f);
	const float SlotRadius = (ScreenW >= 1600.0f) ? 28.0f : 24.0f;
	const float Offset = (ScreenW >= 1600.0f) ? 48.0f : 40.0f;

	// Central Cross Hub Backing
	DrawAnimeCircle(CenterX, CenterY, 18.0f,
		FLinearColor(0.06f, 0.06f, 0.10f, 0.92f * HUDOpacity),
		FLinearColor(0.98f, 0.80f, 0.22f, 0.90f * HUDOpacity), 1.8f, 24);
	DrawText(TEXT("術"), FLinearColor(0.98f, 0.80f, 0.22f, HUDOpacity), CenterX - 6.0f, CenterY - 8.0f, nullptr, 1.10f);

	// Slot Coordinates in 4-Way Diamond:
	// 0: Top (Q - Kawarimi), 1: Left (E - Rasengan), 2: Right (R - Shadow Clones), 3: Bottom (G - Massive Rasengan)
	const FVector2D SlotPositions[] = {
		FVector2D(CenterX, CenterY - Offset),        // Q (Top)
		FVector2D(CenterX - Offset, CenterY),        // E (Left)
		FVector2D(CenterX + Offset, CenterY),        // R (Right)
		FVector2D(CenterX, CenterY + Offset)         // G (Bottom)
	};

	const TCHAR* JutsuKeys[] = { TEXT("Q"), TEXT("E"), TEXT("R"), TEXT("G") };
	const TCHAR* JutsuKanji[] = { TEXT("替"), TEXT("螺旋"), TEXT("分身"), TEXT("大玉") };
	const FLinearColor SlotColors[] = {
		FLinearColor(1.0f, 0.58f, 0.10f, 0.98f),  // Kawarimi Amber-Orange
		FLinearColor(0.12f, 0.75f, 1.0f, 0.98f),  // Rasengan Cyan/Azure Glow
		FLinearColor(0.98f, 0.80f, 0.22f, 0.98f), // Shadow Clone Gold
		FLinearColor(0.95f, 0.20f, 0.12f, 0.98f)  // Massive Rasengan Crimson
	};

	const float Cooldowns[] = { 0.0f, Jutsu1Cooldown, Jutsu2Cooldown, Jutsu3Cooldown };

	for (int32 i = 0; i < 4; ++i)
	{
		const float SX = SlotPositions[i].X;
		const float SY = SlotPositions[i].Y;

		// Outer Ring
		DrawAnimeCircle(SX, SY, SlotRadius,
			FLinearColor(0.04f, 0.05f, 0.08f, 0.92f * HUDOpacity),
			SlotColors[i] * HUDOpacity, 2.2f, 24);

		// Inner Orb Fill
		DrawAnimeCircle(SX, SY, SlotRadius - 4.0f,
			SlotColors[i] * (0.85f * HUDOpacity),
			FLinearColor::White, 1.2f, 24);

		// Cooldown Overlay (if on cooldown)
		if (Cooldowns[i] > 0.001f)
		{
			DrawAnimeCircle(SX, SY, SlotRadius - 2.0f,
				FLinearColor(0.02f, 0.02f, 0.04f, 0.75f * HUDOpacity),
				FLinearColor(0.9f, 0.2f, 0.2f, 0.8f * HUDOpacity), 1.0f, 24);
			DrawText(FString::Printf(TEXT("%.1f"), Cooldowns[i]), FLinearColor::White, SX - 9.0f, SY - 7.0f, nullptr, 0.95f);
		}
		else
		{
			// Keybind Label Pill
			DrawAnimePanel(SX - 9.0f, SY - 9.0f, 18.0f, 18.0f,
				FLinearColor(0.02f, 0.02f, 0.04f, 0.92f * HUDOpacity),
				FLinearColor::White, 1.0f);
			DrawText(JutsuKeys[i], FLinearColor::White, SX - 6.0f, SY - 8.0f, nullptr, 1.0f);
		}
	}

	// Active Ability Subtitle
	DrawText(TEXT("ACTIVE JUTSU: RASENGAN"), FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), CenterX - 84.0f, CenterY + Offset + SlotRadius + 11.0f, nullptr, 1.05f);
	DrawText(TEXT("ACTIVE JUTSU: RASENGAN"), FLinearColor(1.0f, 0.98f, 0.92f, HUDOpacity), CenterX - 85.0f, CenterY + Offset + SlotRadius + 10.0f, nullptr, 1.05f);
}

void AEOSShinobiHUD::DrawComboDisplay(float ScreenW, float ScreenH)
{
	if (CurrentComboHits <= 0)
	{
		return;
	}

	const float X = ScreenW - 260.0f;
	const float Y = ScreenH * 0.34f;

	// Dynamic comic typography color based on hits
	FLinearColor HitColor = FLinearColor(1.0f, 0.78f, 0.15f, HUDOpacity); // Amber
	if (CurrentComboHits >= 30)
	{
		HitColor = FLinearColor(1.0f, 0.22f, 0.10f, HUDOpacity); // Radiant Golden Red (S Rank)
	}
	else if (CurrentComboHits >= 20)
	{
		HitColor = FLinearColor(1.0f, 0.50f, 0.10f, HUDOpacity); // Fiery Orange (A Rank)
	}
	else if (CurrentComboHits >= 10)
	{
		HitColor = FLinearColor(1.0f, 0.68f, 0.12f, HUDOpacity); // Golden Amber (B Rank)
	}

	const FString HitsStr = FString::Printf(TEXT("%d HITS!"), CurrentComboHits);

	// Layered comic drop shadows for extreme pop (2.8x scale)
	DrawText(HitsStr, FLinearColor(0.01f, 0.01f, 0.02f, 0.98f * HUDOpacity), X + 4.0f, Y + 4.0f, nullptr, 2.8f);
	DrawText(HitsStr, FLinearColor(0.25f, 0.04f, 0.02f, 0.95f * HUDOpacity), X + 2.0f, Y + 2.0f, nullptr, 2.8f);
	DrawText(HitsStr, HitColor, X, Y, nullptr, 2.8f);

	// Style Rank Badge Panel
	const float BadgeX = X;
	const float BadgeY = Y + 42.0f;
	const float BadgeW = 170.0f;
	const float BadgeH = 32.0f;

	DrawSlantedPanel(BadgeX, BadgeY, BadgeW, BadgeH, 8.0f,
		FLinearColor(0.04f, 0.04f, 0.08f, 0.90f * HUDOpacity),
		HitColor, 1.8f);

	// Style Rank text + Kanji calligraphic watermark
	const TCHAR* RankKanji = TEXT("可");
	if (StyleRank == TEXT("S")) RankKanji = TEXT("極");
	else if (StyleRank == TEXT("A")) RankKanji = TEXT("秀");
	else if (StyleRank == TEXT("B")) RankKanji = TEXT("良");

	const FString RankStr = FString::Printf(TEXT("RANK [%s] %s"), *StyleRank, RankKanji);
	DrawText(RankStr, FLinearColor::White, BadgeX + 14.0f, BadgeY + 5.0f, nullptr, 1.30f);

	// Combo Score
	if (CurrentComboScore > 0.0f)
	{
		const FString ScoreStr = FString::Printf(TEXT("+%.0f PTS"), CurrentComboScore);
		DrawText(ScoreStr, FLinearColor(0.98f, 0.80f, 0.22f, 0.90f * HUDOpacity), BadgeX + 14.0f, BadgeY + 34.0f, nullptr, 1.05f);
	}
}

void AEOSShinobiHUD::DrawContextualInteractionPrompt(float ScreenW, float ScreenH, AEOSCharacterBase* Shinobi)
{
	// Suppress prompt when dialogue box is actively consuming interaction
	if (bIsDialogueActive)
	{
		return;
	}

	FString PromptText;
	bool bShouldShow = bShowInteractionPrompt;

	if (bShouldShow)
	{
		PromptText = ActiveInteractionPrompt;
	}
	else if (Shinobi && GetWorld())
	{
		const FVector PlayerLoc = Shinobi->GetActorLocation();
		float BestDist = 250.0f; // Proximity threshold (2.5 meters)

		// Check nearby NPCs
		for (TActorIterator<AEOSVillageNPC> It(GetWorld()); It; ++It)
		{
			AEOSVillageNPC* NPC = *It;
			if (!NPC) continue;

			float Dist = FVector::Dist(PlayerLoc, NPC->GetActorLocation());
			if (Dist < BestDist)
			{
				BestDist = Dist;
				bShouldShow = true;
				if (NPC->NPCType == EEOSNPCType::Shopkeeper)
				{
					PromptText = TEXT("[F] TALK — Teuchi (Ichiraku Ramen)");
				}
				else if (NPC->NPCID == TEXT("NPC_HINATA_HYUGA") || NPC->NPCType == EEOSNPCType::NamedShinobi)
				{
					PromptText = TEXT("[F] TALK — Hinata Hyuga");
				}
				else if (NPC->NPCType == EEOSNPCType::ChuninGuard)
				{
					PromptText = TEXT("[F] TALK — Leaf Chunin Guard");
				}
				else
				{
					PromptText = TEXT("[F] TALK — Leaf Villager");
				}
			}
		}

		// Check nearby Training Dummy
		for (TActorIterator<AEOSTrainingDummy> It(GetWorld()); It; ++It)
		{
			AEOSTrainingDummy* Dummy = *It;
			if (!Dummy) continue;

			float Dist = FVector::Dist(PlayerLoc, Dummy->GetActorLocation());
			if (Dist < BestDist)
			{
				BestDist = Dist;
				bShouldShow = true;
				PromptText = TEXT("[F] STRIKE — Training Dummy (Target Board)");
			}
		}
	}

	if (!bShouldShow || PromptText.IsEmpty())
	{
		return;
	}

	const float PromptW = 420.0f;
	const float PromptH = 36.0f;
	const float PromptX = (ScreenW - PromptW) * 0.5f;
	const float PromptY = ScreenH - 130.0f;

	// Translucent Pill
	DrawAnimePanel(PromptX, PromptY, PromptW, PromptH,
		FLinearColor(0.02f, 0.03f, 0.06f, 0.88f * HUDOpacity),
		FLinearColor(0.98f, 0.80f, 0.22f, 0.90f * HUDOpacity), 2.0f);

	// Key badge
	DrawAnimePanel(PromptX + 8.0f, PromptY + 5.0f, 28.0f, 26.0f,
		FLinearColor(0.98f, 0.80f, 0.22f, HUDOpacity), FLinearColor::White, 1.0f);
	DrawText(TEXT("F"), FLinearColor::Black, PromptX + 18.0f, PromptY + 8.0f, nullptr, 1.05f);

	// Prompt Action Text
	DrawText(PromptText, FLinearColor::White, PromptX + 46.0f, PromptY + 9.0f, nullptr, 1.05f);
}

void AEOSShinobiHUD::DrawJutsuBanner(float ScreenW, float ScreenH)
{
	if (BannerTimer <= 0.0f || ActiveBannerText.IsEmpty())
	{
		return;
	}

	const float BannerW = (ScreenW >= 1600.0f) ? 680.0f : 540.0f;
	const float BannerH = 56.0f;
	const float BannerX = (ScreenW - BannerW) * 0.5f;
	const float BannerY = ScreenH * 0.17f;
	const float BannerAlpha = FMath::Clamp(BannerTimer / 0.5f, 0.0f, 1.0f) * HUDOpacity;

	// Cinematic Calligraphy Banner Panel
	DrawAnimePanel(BannerX, BannerY, BannerW, BannerH,
		FLinearColor(0.03f, 0.02f, 0.03f, 0.92f * BannerAlpha),
		FLinearColor(0.98f, 0.80f, 0.22f, BannerAlpha), 2.2f);

	// Scarlet header stripes
	DrawRect(FLinearColor(0.95f, 0.25f, 0.12f, BannerAlpha), BannerX, BannerY, BannerW, 2.5f);
	DrawRect(FLinearColor(0.95f, 0.25f, 0.12f, BannerAlpha), BannerX, BannerY + BannerH - 2.5f, BannerW, 2.5f);

	// Bold Banner Text with drop shadow
	const FString FormattedText = FString::Printf(TEXT("✦ %s ✦"), *ActiveBannerText);
	DrawText(FormattedText, FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * BannerAlpha), BannerX + 26.0f, BannerY + 16.0f, nullptr, 1.30f);
	DrawText(FormattedText, FLinearColor(1.0f, 0.90f, 0.25f, BannerAlpha), BannerX + 24.0f, BannerY + 15.0f, nullptr, 1.30f);
}

void AEOSShinobiHUD::DrawDialogueBox(float ScreenW, float ScreenH)
{
	const float BoxW = FMath::Clamp(ScreenW * 0.58f, 760.0f, 1020.0f);
	const float BoxH = 170.0f;
	const float BoxX = (ScreenW - BoxW) * 0.5f;
	const float BoxY = ScreenH - BoxH - 35.0f; // Sits safely above the screen edge inside 1920x1080

	// 1. Semi-translucent dark slate anime panel with golden border
	DrawAnimePanel(BoxX, BoxY, BoxW, BoxH,
		FLinearColor(0.015f, 0.02f, 0.04f, 0.92f * HUDOpacity),
		FLinearColor(0.95f, 0.75f, 0.20f, 0.95f * HUDOpacity), 2.0f);

	// 2. Speaker Name Header Pill
	const float NameW = 200.0f;
	const float NameH = 26.0f;
	const float NameX = BoxX + 24.0f;
	const float NameY = BoxY - 14.0f;
	DrawAnimePanel(NameX, NameY, NameW, NameH,
		FLinearColor(0.95f, 0.70f, 0.15f, 0.95f * HUDOpacity),
		FLinearColor::White, 1.5f);
	const FString SpeakerStr = DialogueSpeakerName.IsEmpty() ? TEXT("Hinata Hyuga") : DialogueSpeakerName.ToString();
	DrawText(SpeakerStr, FLinearColor(0.02f, 0.02f, 0.02f, 1.0f), NameX + 12.0f, NameY + 5.0f);

	// 3. Prompt Text with word wrap / safe character split to guarantee safe rendering inside 1920x1080
	FString PromptStr = DialoguePromptText.IsEmpty() ? TEXT("Naruto-kun... please be careful in the outskirts.") : DialoguePromptText.ToString();
	const int32 MaxLineChars = 72;
	float TextY = BoxY + 22.0f;
	while (!PromptStr.IsEmpty())
	{
		FString Line;
		if (PromptStr.Len() <= MaxLineChars)
		{
			Line = PromptStr;
			PromptStr.Empty();
		}
		else
		{
			int32 SplitIdx = PromptStr.Find(TEXT(" "), ESearchCase::IgnoreCase, ESearchDir::FromEnd, MaxLineChars);
			if (SplitIdx <= 0) SplitIdx = MaxLineChars;
			Line = PromptStr.Left(SplitIdx);
			PromptStr = PromptStr.Mid(SplitIdx).TrimStart();
		}
		DrawText(Line, FLinearColor(0.95f, 0.95f, 0.95f, HUDOpacity), BoxX + 24.0f, TextY);
		TextY += 18.0f;
	}

	// 4. Choices rendered as distinct interactive options with [1] and [2] key badges
	const float ChoiceY = BoxY + BoxH - 46.0f;
	const float ChoiceH = 34.0f;
	const int32 NumChoices = FMath::Min(DialogueChoiceTexts.Num(), 2);
	const float ChoiceW = (BoxW - 48.0f - (NumChoices > 1 ? 16.0f : 0.0f)) / (NumChoices > 0 ? NumChoices : 1);

	for (int32 i = 0; i < NumChoices; ++i)
	{
		const float CX = BoxX + 24.0f + i * (ChoiceW + 16.0f);
		DrawAnimePanel(CX, ChoiceY, ChoiceW, ChoiceH,
			FLinearColor(0.05f, 0.08f, 0.14f, 0.88f * HUDOpacity),
			(i == 0) ? FLinearColor(0.95f, 0.75f, 0.20f, 0.85f * HUDOpacity) : FLinearColor(0.60f, 0.65f, 0.75f, 0.65f * HUDOpacity), 1.5f);

		// Key badge
		DrawAnimePanel(CX + 6.0f, ChoiceY + 5.0f, 24.0f, 24.0f,
			(i == 0) ? FLinearColor(0.95f, 0.75f, 0.20f, HUDOpacity) : FLinearColor(0.60f, 0.65f, 0.75f, HUDOpacity),
			FLinearColor::White, 1.0f);
		DrawText(FString::Printf(TEXT("%d"), i + 1), FLinearColor::Black, CX + 14.0f, ChoiceY + 8.0f);

		// Choice Label
		FString ChoiceText = DialogueChoiceTexts[i];
		if (ChoiceText.Len() > 42)
		{
			ChoiceText = ChoiceText.Left(39) + TEXT("...");
		}
		DrawText(ChoiceText, FLinearColor::White, CX + 36.0f, ChoiceY + 8.0f);
	}
}

void AEOSShinobiHUD::DrawOverheadEnemyHealthBars(float ScreenW, float ScreenH)
{
	UWorld* World = GetWorld();
	if (!World || HUDOpacity <= 0.001f)
	{
		return;
	}

	for (TActorIterator<AEOSMistScout> It(World); It; ++It)
	{
		AEOSMistScout* Scout = *It;
		if (!Scout || Scout->bIsDefeated || Scout->IsHidden())
		{
			continue;
		}

		// 105cm above capsule center = directly above head
		const FVector WorldHeadLoc = Scout->GetActorLocation() + FVector(0.0f, 0.0f, 105.0f);
		const FVector ScreenPos = Project(WorldHeadLoc);
		if (ScreenPos.Z <= 0.0f)
		{
			continue; // Behind camera
		}

		const float SX = ScreenPos.X;
		const float SY = ScreenPos.Y;
		if (SX < -150.0f || SX > ScreenW + 150.0f || SY < -50.0f || SY > ScreenH + 50.0f)
		{
			continue;
		}

		const float BarW = (ScreenW >= 1600.0f) ? 220.0f : 160.0f;
		const float BarH = 14.0f;
		const float BarX = SX - (BarW * 0.5f);
		const float BarY = SY;
		const float SkewX = -6.0f;

		// 1. Plaque background and name typography
		const FString ScoutName = (Scout->GetScoutRole() == EEOSMistScoutRole::MeleeScout)
			? TEXT("MIST SCOUT (MELEE)")
			: TEXT("MIST SCOUT (RANGED)");

		// Semi-translucent dark name plaque
		DrawSlantedPanel(BarX - 4.0f, BarY - 22.0f, BarW + 8.0f, 18.0f, SkewX,
			FLinearColor(0.02f, 0.04f, 0.08f, 0.88f * HUDOpacity),
			FLinearColor(0.85f, 0.65f, 0.15f, 0.75f * HUDOpacity), 1.0f);

		// Name drop shadow and text
		DrawText(ScoutName, FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), BarX + 6.0f, BarY - 20.0f, nullptr, 0.90f);
		DrawText(ScoutName, FLinearColor(1.0f, 0.88f, 0.35f, HUDOpacity), BarX + 5.0f, BarY - 21.0f, nullptr, 0.90f);

		// 2. Health Bar: Dark background + Scarlet/Cyan fill + Gold border
		const float HealthPercent = Scout->GetHealthPercent();
		const FLinearColor BgColor = FLinearColor(0.12f, 0.02f, 0.02f, 0.92f * HUDOpacity);
		const FLinearColor BorderColor = FLinearColor(0.96f, 0.76f, 0.18f, 0.95f * HUDOpacity);
		const FLinearColor FillColor = (Scout->GetScoutRole() == EEOSMistScoutRole::MeleeScout)
			? FLinearColor(0.88f, 0.18f, 0.18f, HUDOpacity)
			: FLinearColor(0.20f, 0.65f, 0.95f, HUDOpacity);

		DrawSlantedBar(BarX, BarY, BarW, BarH, SkewX, HealthPercent, FillColor, FillColor, HealthPercent, BgColor, BorderColor);

		// 3. HP Text inside bar
		const FString HPText = FString::Printf(TEXT("%.0f / %.0f"), Scout->CurrentHealth, Scout->MaxHealth);
		DrawText(HPText, FLinearColor(0.01f, 0.01f, 0.02f, 0.95f * HUDOpacity), BarX + (BarW * 0.5f) - 27.0f, BarY + 2.0f, nullptr, 0.80f);
		DrawText(HPText, FLinearColor::White, BarX + (BarW * 0.5f) - 28.0f, BarY + 1.0f, nullptr, 0.80f);
	}
}
