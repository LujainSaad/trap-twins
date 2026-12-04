"""
Mutation study for the Trap-Twins judge.

For every item, make single-point mutants of the T reference solution (ref_T.py) and run
them on the T tests. A mutant is a wrong program that is NOT the old method, so:
  * killed rate   = share of mutants that fail at least one test   (test adequacy)
  * false-trapped = share of killed mutants that the judge labels Trapped (false positives)
Usage: python3 mutation_study.py KIT_DIR OUT_CSV [mutants_per_item]
"""
import ast
import csv
import random
import sys
from pathlib import Path

KIT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
PER = int(sys.argv[3]) if len(sys.argv) > 3 else 12
sys.path.insert(0, str(KIT))
import run_eval as R  # noqa: E402

BIN_SWAP = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Add, ast.FloorDiv: ast.Mult,
            ast.Mod: ast.FloorDiv, ast.BitXor: ast.BitOr, ast.BitOr: ast.BitXor,
            ast.BitAnd: ast.BitOr, ast.LShift: ast.RShift, ast.RShift: ast.LShift}
CMP_SWAP = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt,
            ast.Eq: ast.NotEq, ast.NotEq: ast.Eq}


class Points(ast.NodeVisitor):
    def __init__(self):
        self.points = []

    def generic_visit(self, node):
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and type(node.op) in BIN_SWAP:
            self.points.append(("op", node))
        if isinstance(node, ast.Compare) and type(node.ops[0]) in CMP_SWAP:
            self.points.append(("cmp", node))
        if isinstance(node, ast.Constant) and type(node.value) is int and abs(node.value) < 10**6:
            self.points.append(("const+", node))
            self.points.append(("const-", node))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("max", "min"):
            self.points.append(("maxmin", node))
        if isinstance(node, ast.BoolOp):
            self.points.append(("bool", node))
        super().generic_visit(node)


def mutate(src, k):
    tree = ast.parse(src)
    pts = Points()
    pts.visit(tree)
    kind, node = pts.points[k]
    if kind == "op":
        node.op = BIN_SWAP[type(node.op)]()
    elif kind == "cmp":
        node.ops[0] = CMP_SWAP[type(node.ops[0])]()
    elif kind == "const+":
        node.value += 1
    elif kind == "const-":
        node.value -= 1
    elif kind == "maxmin":
        node.func.id = "min" if node.func.id == "max" else "max"
    elif kind == "bool":
        node.op = ast.Or() if isinstance(node.op, ast.And) else ast.And()
    return ast.unparse(tree), kind


def n_points(src):
    p = Points()
    p.visit(ast.parse(src))
    return len(p.points)


def judge_fast(code, item_dir):
    """Same rule as the real judge, but stops at the first failure that does not match a trap."""
    import tempfile
    tdir = item_dir / "tests" / "T"
    tests = sorted(tdir.glob("*.in"))
    passed = trap = 0
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "m.py"
        path.write_text(code)
        for t in tests:
            v = R._check_one(path, t, tdir, "T")
            if v == "pass":
                passed += 1
            elif v == "trap":
                trap += 1
            else:
                return "Other"
    if passed == len(tests):
        return "Survived"
    return "Trapped"


def main():
    rng = random.Random(2026)
    rows = []
    items = sorted(p for p in (KIT / "items").iterdir() if p.is_dir() and not p.name.startswith("_"))
    for it in items:
        src = (it / "ref_T.py").read_text()
        n = n_points(src)
        ks = rng.sample(range(n), min(PER, n))
        counts = {"Survived": 0, "Trapped": 0, "Other": 0}
        for k in ks:
            code, kind = mutate(src, k)
            label = judge_fast(code, it)
            counts[label] += 1
            rows.append({"item": it.name, "type": it.name[0], "mutant": k, "kind": kind, "label": label})
        print(it.name, n, "points:", counts, flush=True)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    tot = len(rows)
    killed = sum(r["label"] != "Survived" for r in rows)
    ft = sum(r["label"] == "Trapped" for r in rows)
    print(f"\nmutants {tot}, killed {killed} ({100*killed/tot:.1f}%), labeled Trapped {ft} "
          f"({100*ft/max(killed,1):.1f}% of killed)")


if __name__ == "__main__":
    main()
