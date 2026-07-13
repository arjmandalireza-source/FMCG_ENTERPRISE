from pathlib import Path
import yaml

ROOT = Path(__file__).parent

with open(ROOT/"metadata"/"fields.yaml","r",encoding="utf-8") as f:
    meta=yaml.safe_load(f)

print("="*70)

for table,info in meta["tables"].items():

    print(f"\nTABLE : {table}")

    print("-"*70)

    sql=f"CREATE TABLE {table} (\n"

    cols=[]

    for field in info["fields"]:

        k,v=list(field.items())[0]

        cols.append(f"    {k} {v}")

    sql+=",\n".join(cols)

    sql+="\n);"

    print(sql)