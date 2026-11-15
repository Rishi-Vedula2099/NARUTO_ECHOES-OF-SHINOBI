import re

with open(r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Content\Characters\Bosses\Zabuza\Meshes\SK_Zabuza_Executioner.uasset", "rb") as f:
    data = f.read()

strings = re.findall(b"/[A-Za-z0-9_/]+", data)
print(f"Total package path candidates: {len(strings)}")
for s in sorted(set(strings)):
    dec = s.decode("latin1", errors="ignore")
    if any(k in dec.lower() for k in ["game", "engine", "mesh", "mat", "skel", "char", "zabuza"]):
        print("  ", dec)

