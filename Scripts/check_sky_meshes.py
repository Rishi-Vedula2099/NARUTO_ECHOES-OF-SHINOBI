import unreal
p1 = unreal.load_asset("/Engine/EngineSky/SM_SkySphere")
p2 = unreal.load_asset("/Engine/BasicShapes/Sphere")
with open("C:/Projects/NARUTO_ECHOES-OF-SHINOBI/Scripts/check_sky_meshes_out.txt", "w") as f:
    f.write(f"SM_SkySphere: {p1 != None}\n")
    f.write(f"BasicShapes Sphere: {p2 != None}\n")
