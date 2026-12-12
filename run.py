"""Check each notebook or run all stages sequentially with isolated namespaces."""
import argparse
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run_stage(path, check):
    namespace = {"__name__": "__main__", "display": print}
    cells = json.loads(path.read_text(encoding="utf-8"))["cells"]
    for index, cell in enumerate(cells, start=1):
        if cell["cell_type"] != "code":
            continue
        code = compile("".join(cell["source"]), f"{path.name} cell {index}", "exec")
        if not check:
            exec(code, namespace)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check syntax offline")
    args = parser.parse_args()
    os.chdir(ROOT)
    os.environ.setdefault("MPLBACKEND", "Agg")
    for step in range(1, 5):
        path = ROOT / f"Energy_Grid_Step{step}.ipynb"
        print(path.name, flush=True)
        run_stage(path, args.check)
        if not args.check:
            import matplotlib.pyplot as plt
            plt.close("all")


if __name__ == "__main__":
    main()
