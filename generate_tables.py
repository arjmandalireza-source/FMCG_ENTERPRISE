from pathlib import Path
import yaml

ROOT=Path(__file__).parent

mods=yaml.safe_load(open(ROOT/"metadata/modules.yaml",encoding="utf8"))

print("="*70)

for module,data in mods["modules"].items():

    print(f"\nMODULE : {module}")

    for d in data["dimensions"]:
        print("DIM  :",f"dim_{d}")

    for f in data["facts"]:
        print("FACT :",f"fact_{f}")