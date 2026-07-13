from pathlib import Path
import yaml

ROOT = Path(__file__).parent

mods = yaml.safe_load(open(ROOT/"metadata/enterprise_modules.yaml", encoding="utf8"))

rules = yaml.safe_load(open(ROOT/"metadata/naming_rules.yaml", encoding="utf8"))

print("=" * 70)

for module, info in mods["modules"].items():

    print(f"\nMODULE : {module}")

    for i in range(1, info["dimensions"] + 1):
        print(f"{rules['dimension_prefix']}{module}_{i:03}")

    for i in range(1, info["facts"] + 1):
        print(f"{rules['fact_prefix']}{module}_{i:03}")