with open(r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\Maps\GoldenTest\L_Konoha_GoldenStreet.umap", "rb") as f:
    data = f.read()
print("VillageBuilder in umap:", b"KonohaVillageBuilder" in data)
print("PlayerController in umap:", b"PlayerController" in data)
print("GameMode in umap:", b"GameMode" in data)
print("EOSCharacterBase in umap:", b"EOSCharacterBase" in data)
print("EOSShinobiHUD in umap:", b"EOSShinobiHUD" in data)
print("EOSMistScout in umap:", b"EOSMistScout" in data)
print("EOSBossCharacter in umap:", b"EOSBossCharacter" in data)

