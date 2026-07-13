from pathlib import Path
import sys

ROOT = Path(__file__).parent


def make_module(name):
    path = ROOT / "modules" / name

    path.mkdir(parents=True, exist_ok=True)

    (path / "__init__.py").touch()

    print(f"[OK] Module created: {name}")


def make_builder(name):
    path = ROOT / "builders"

    path.mkdir(exist_ok=True)

    file = path / f"{name}_builder.py"

    if not file.exists():
        file.write_text(
'''"""
Auto Generated Builder
"""

class Builder:

    def run(self):
        print("Builder:", __file__)
''',
encoding="utf-8")

    print(f"[OK] Builder created: {file.name}")


def help_menu():

    print("""

Usage

python dev.py make module sales

python dev.py make builder database

""")


def main():

    if len(sys.argv) < 4:
        help_menu()
        return

    if sys.argv[1] != "make":
        help_menu()
        return

    obj = sys.argv[2]

    name = sys.argv[3]

    if obj == "module":
        make_module(name)

    elif obj == "builder":
        make_builder(name)

    else:
        help_menu()


if __name__ == "__main__":
    main()