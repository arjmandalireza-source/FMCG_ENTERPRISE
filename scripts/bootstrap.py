from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

folders = [
    "database",
    "database/schema",
    "database/data",
    "database/migrations",
    "database/seeds",
    "builders",
    "generators",
    "modules",
    "api",
    "ai",
    "dashboards",
    "docs",
    "tests",
    "config",
    "logs",
    "reports",
    "metadata",
    "backups",
    "temp"
]

for folder in folders:
    p = ROOT / folder
    p.mkdir(parents=True, exist_ok=True)

print("=" * 60)
print("Enterprise FMCG Project Structure Created Successfully")
print("=" * 60)

for folder in folders:
    print(folder)