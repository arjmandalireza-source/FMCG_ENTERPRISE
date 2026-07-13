from pathlib import Path
import yaml

class EnterpriseEngine:

    def __init__(self):

        self.root = Path(__file__).parent

        with open(
            self.root / "metadata" / "schema.yaml",
            encoding="utf-8"
        ) as f:

            self.config = yaml.safe_load(f)

    def show_banner(self):

        print("=" * 70)
        print("ENTERPRISE FMCG SOFTWARE FACTORY")
        print("=" * 70)

    def load_modules(self):

        print("\nLoading Modules\n")

        for module in self.config["modules"]:
            print(f"[ OK ] {module}")

    def run(self):

        self.show_banner()
        self.load_modules()

if __name__ == "__main__":
    EnterpriseEngine().run()