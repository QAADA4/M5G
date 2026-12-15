"""Write learner and solution notebooks plus solutions/nbN.txt from nbsrc.py.

usage: python make.py OUTDIR
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from nbsrc import NOTEBOOKS

out = sys.argv[1]
os.makedirs(os.path.join(out, "solutions"), exist_ok=True)

def cell(kind, text):
    lines = text.splitlines(keepends=True)
    c = {"cell_type": kind, "metadata": {}, "source": lines}
    if kind == "code":
        c.update(execution_count=None, outputs=[])
    return c

def notebook(cells):
    return {"nbformat": 4, "nbformat_minor": 0,
            "metadata": {"colab": {"provenance": []},
                         "kernelspec": {"name": "python3", "display_name": "Python 3"},
                         "language_info": {"name": "python"}},
            "cells": cells}

RULE = "#" + "-" * 86 + "\n"
for name, src in NOTEBOOKS.items():
    learner, solution, txt = [], [], []
    for item in src:
        kind = item[0]
        if kind == "task":
            learner.append(cell("code", item[1]))
            solution.append(cell("code", item[2]))
            first, _, rest = item[2].partition("\n")
            txt.append(RULE + "# SOLUTION ~ " + first.lstrip("# ") + "\n" + RULE + rest.strip("\n") + "\n")
        elif kind == "try":
            learner.append(cell("code", item[1]))      # practice blank: answer in the solution notebook only
            solution.append(cell("code", item[2]))
        elif kind == "md" and item[1].startswith("### ✅"):
            learner.append(cell("markdown", item[1]))   # trainer pastes the solution in below this heading
        else:
            learner.append(cell("markdown" if kind == "md" else "code", item[1]))
            solution.append(cell("markdown" if kind == "md" else "code", item[1]))
    for path, cells in [(f"{name}_learner.ipynb", learner), (f"solutions/{name}_solution.ipynb", solution)]:
        with open(os.path.join(out, path), "w") as f:
            json.dump(notebook(cells), f, indent=1, ensure_ascii=False)
            f.write("\n")
    with open(os.path.join(out, "solutions", f"{name}.txt"), "w") as f:
        f.write("\n\n".join(txt))
    print(name, len(learner), "learner cells,", len(solution), "solution cells,", len(txt), "solutions")
