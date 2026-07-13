from pathlib import Path
import yaml

ROOT = Path(__file__).parent

data = yaml.safe_load(
    open(ROOT/"metadata/enterprise_modules.yaml", encoding="utf-8")
)

dim = 0
fact = 0

print("=" * 70)
print("ENTERPRISE DATABASE PLAN")
print("=" * 70)

for module, info in data["modules"].items():

    d = info["dimensions"]
    f = info["facts"]

    dim += d
    fact += f

    print(f"{module:20} DIM={d:3} FACT={f:3}")

print("=" * 70)
print("TOTAL DIMENSIONS :", dim)
print("TOTAL FACTS      :", fact)
print("TOTAL TABLES     :", dim + fact)
print("=" * 70)