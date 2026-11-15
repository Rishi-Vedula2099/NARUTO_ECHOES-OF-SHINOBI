#include "../../Public/AI/EOSVillageNPC.h"
#include "Components/CapsuleComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Engine/SkeletalMesh.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "Kismet/GameplayStatics.h"
#include "Kismet/KismetMathLibrary.h"
#include "../../EchoesOfShinobi.h"

AEOSVillageNPC::AEOSVillageNPC()
{
	PrimaryActorTick.bCanEverTick = true;

	GetCapsuleComponent()->InitCapsuleSize(38.0f, 90.0f);
	GetCapsuleComponent()->SetCollisionResponseToChannel(ECC_Camera, ECR_Ignore);

	GetCharacterMovement()->bOrientRotationToMovement = true;
	GetCharacterMovement()->RotationRate = FRotator(0.0f, 360.0f, 0.0f);
	GetCharacterMovement()->MaxWalkSpeed = 160.0f;

	NPCVisualMeshComp = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("NPCVisualMeshComp"));
	if (NPCVisualMeshComp)
	{
		NPCVisualMeshComp->SetupAttachment(GetCapsuleComponent());
		NPCVisualMeshComp->SetRelativeLocationAndRotation(FVector(0.0f, 0.0f, -90.0f), FRotator(0.0f, -90.0f, 0.0f));
		NPCVisualMeshComp->SetCastShadow(true);
	}
}

void AEOSVillageNPC::OnConstruction(const FTransform& Transform)
{
	Super::OnConstruction(Transform);
	ApplyNPCTypeVisuals();
}

void AEOSVillageNPC::ApplyNPCTypeVisuals()
{
	FString MeshPath;
	FString MatPath;

	const bool bNeedsDefaultData = (NPCID.IsEmpty() || NPCID == TEXT("NPC_KONOHA_VILLAGER_01"));

	// Initialize dialogue and ID based on role if not customized
	switch (NPCType)
	{
	case EEOSNPCType::ChuninGuard:
		if (bNeedsDefaultData)
		{
			NPCID = TEXT("NPC_CHUNIN_GUARD_GATE");
			NPCName = FText::FromString("Chunin Gate Guard");
			DialogueText = FText::FromString("Shinobi! Head to the training grounds immediately for the tactical investigation!");
		}
		MeshPath = TEXT("/Game/Characters/NPCs/Guards/Meshes/SK_Chunin_GateGuard");
		MatPath = TEXT("/Game/Characters/Kakashi/Materials/MI_Kakashi_Vest");
		break;
	case EEOSNPCType::Shopkeeper:
		if (bNeedsDefaultData)
		{
			NPCID = TEXT("NPC_ICHIRAKU_TEUCHI");
			NPCName = FText::FromString("Teuchi (Ichiraku Ramen)");
			DialogueText = FText::FromString("Welcome! Try our special Miso Chashu Ramen!");
		}
		MeshPath = TEXT("/Game/Characters/NPCs/Shopkeepers/Meshes/SK_Shopkeeper_Teuchi");
		MatPath = TEXT("/Game/Characters/NPCs/Shopkeepers/Materials/MI_Teuchi_Apron");
		break;
	case EEOSNPCType::AcademyStudent:
		if (bNeedsDefaultData)
		{
			NPCID = TEXT("NPC_ACADEMY_KONOHAMARU");
			NPCName = FText::FromString("Academy Student");
			DialogueText = FText::FromString("One day I'm going to become the greatest Hokage!");
		}
		MeshPath = TEXT("/Game/Characters/NPCs/Students/Meshes/SK_AcademyStudent_Male");
		MatPath = TEXT("/Game/Characters/Naruto/Materials/MI_Naruto_Tracksuit");
		break;
	case EEOSNPCType::NamedShinobi:
		if (bNeedsDefaultData)
		{
			NPCID = TEXT("NPC_HINATA_HYUGA");
			NPCName = FText::FromString("Hinata Hyuga");
			DialogueText = FText::FromString("N-Naruto-kun... please be careful. Zabuza of the Hidden Mist has been sighted in the outskirts.");
		}
		MeshPath = TEXT("/Game/Characters/Hinata/Meshes/SK_Hinata_Genin");
		MatPath = TEXT("/Game/Characters/Naruto/Materials/MI_Naruto_Collar");
		break;
	case EEOSNPCType::Villager:
	default:
		if (bNeedsDefaultData)
		{
			NPCID = TEXT("NPC_LEAF_VILLAGER_01");
			NPCName = FText::FromString("Leaf Villager");
			DialogueText = FText::FromString("Konohagakure is lively today. The cherry blossoms are in full bloom.");
		}
		MeshPath = TEXT("/Game/Characters/NPCs/KonohaVillagers/Meshes/SK_Villager_Male01");
		MatPath = TEXT("/Game/Environment/Konoha/Buildings/Materials/MI_Bld_Residence_A");
		break;
	}

	if (!NPCVisualMeshComp)
	{
		NPCVisualMeshComp = FindComponentByClass<UStaticMeshComponent>();
	}

	// 1. Try static mesh assignment first
	UStaticMesh* LoadedStaticMesh = LoadObject<UStaticMesh>(nullptr, *MeshPath);
	if (LoadedStaticMesh && NPCVisualMeshComp)
	{
		NPCVisualMeshComp->SetStaticMesh(LoadedStaticMesh);
		NPCVisualMeshComp->SetRelativeLocationAndRotation(FVector(0.0f, 0.0f, -90.0f), FRotator(0.0f, -90.0f, 0.0f));
		NPCVisualMeshComp->SetCastShadow(true);
		NPCVisualMeshComp->SetVisibility(true);
		NPCVisualMeshComp->SetHiddenInGame(false);

		UMaterialInterface* LoadedMat = LoadObject<UMaterialInterface>(nullptr, *MatPath);
		if (LoadedMat)
		{
			NPCVisualMeshComp->SetMaterial(0, LoadedMat);
		}

		if (GetMesh())
		{
			GetMesh()->SetVisibility(false);
			GetMesh()->SetHiddenInGame(true);
		}
	}
	// 2. Fall back to Skeletal Mesh assignment on Character GetMesh() (e.g. SK_Hinata_Genin)
	else if (USkeletalMesh* LoadedSkelMesh = LoadObject<USkeletalMesh>(nullptr, *MeshPath))
	{
		if (GetMesh())
		{
			GetMesh()->SetSkeletalMeshAsset(LoadedSkelMesh);
			GetMesh()->SetRelativeLocationAndRotation(FVector(0.0f, 0.0f, -90.0f), FRotator(0.0f, -90.0f, 0.0f));
			GetMesh()->SetVisibility(true);
			GetMesh()->SetHiddenInGame(false);
			GetMesh()->SetCastShadow(true);

			UMaterialInterface* LoadedMat = LoadObject<UMaterialInterface>(nullptr, *MatPath);
			if (LoadedMat)
			{
				GetMesh()->SetMaterial(0, LoadedMat);
			}
		}
		if (NPCVisualMeshComp)
		{
			NPCVisualMeshComp->SetVisibility(false);
			NPCVisualMeshComp->SetHiddenInGame(true);
		}
	}
}

void AEOSVillageNPC::BeginPlay()
{
	Super::BeginPlay();
	ApplyNPCTypeVisuals();
}

void AEOSVillageNPC::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	AccumulatedTime += DeltaTime;
	UpdateDistanceSimulationLOD();

	// Near range: Perform head tracking toward player pawn
	if (CurrentLOD == EEOSNPCSimulationLOD::Near && SimulationProfile.bEnableHeadTrackingInNearRange)
	{
		APawn* PlayerPawn = UGameplayStatics::GetPlayerPawn(GetWorld(), 0);
		if (PlayerPawn)
		{
			const float DistToPlayer = FVector::Dist(GetActorLocation(), PlayerPawn->GetActorLocation());
			if (DistToPlayer < 600.0f)
			{
				FRotator LookRot = UKismetMathLibrary::FindLookAtRotation(GetActorLocation(), PlayerPawn->GetActorLocation());
				LookRot.Pitch = 0.0f;
				LookRot.Roll = 0.0f;
				SetActorRotation(FMath::RInterpTo(GetActorRotation(), LookRot, DeltaTime, 4.0f));
			}
		}
	}
}

void AEOSVillageNPC::UpdateDistanceSimulationLOD()
{
	APawn* PlayerPawn = UGameplayStatics::GetPlayerPawn(GetWorld(), 0);
	if (!PlayerPawn)
	{
		CurrentLOD = EEOSNPCSimulationLOD::Far;
		return;
	}

	const float Distance = FVector::Dist(GetActorLocation(), PlayerPawn->GetActorLocation());

	if (Distance < SimulationProfile.NearDistance)
	{
		CurrentLOD = EEOSNPCSimulationLOD::Near;
		PrimaryActorTick.TickInterval = SimulationProfile.NearTickInterval;
	}
	else if (Distance < SimulationProfile.MediumDistance)
	{
		CurrentLOD = EEOSNPCSimulationLOD::Medium;
		PrimaryActorTick.TickInterval = SimulationProfile.MediumTickInterval;
	}
	else if (Distance < SimulationProfile.FarDistance)
	{
		CurrentLOD = EEOSNPCSimulationLOD::Far;
		PrimaryActorTick.TickInterval = SimulationProfile.FarTickInterval;
	}
	else
	{
		CurrentLOD = EEOSNPCSimulationLOD::VeryFar;
		PrimaryActorTick.TickInterval = 0.5f; // Very low frequency when far
	}
}

FString AEOSVillageNPC::ResolveInteractionForType(EEOSNPCType InType)
{
	return ResolveNPCInteraction(InType);
}

FString AEOSVillageNPC::Interact(AActor* Interactor)
{
	UE_LOG(LogEOSCore, Log, TEXT("NPC Interaction triggered with %s (%s): %s"),
		*NPCID, *NPCName.ToString(), *DialogueText.ToString());

	if (NPCID == TEXT("NPC_HINATA_HYUGA") || NPCType == EEOSNPCType::NamedShinobi)
	{
		return TEXT("QUEST_HINATA_OUTSKIRTS_INVESTIGATION");
	}

	return ResolveInteractionForType(NPCType);
}
