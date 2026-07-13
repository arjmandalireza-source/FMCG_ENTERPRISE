from pathlib import Path
import yaml

ROOT = Path(__file__).parent

with open(ROOT/"metadata"/"modules.yaml","r",encoding="utf-8") as f:
    data=yaml.safe_load(f)

total=0

print("="*70)
print("ENTERPRISE ROADMAP")
print("="*70)

for name,info in data.items():

    t=info["tables"]

    total+=t

    print(f"{name:20} {t:3}")

print("="*70)
print("TOTAL TABLES :",total)
print("="*70)