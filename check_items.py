"""
Checks every item before use:
  1. ref_T.py agrees with the slow brute-force solution brute_T.py on many small inputs.
  2. ref_O.py agrees with brute_O.py on small inputs (if brute_O.py exists).
  3. Every trap solution gives the right answer on at least one small T input
     (so it is a real "old method", not just a broken program) - a warning only.

gen.py must provide gen_small_T(rng) (and gen_small_O(rng) when brute_O.py exists).

Usage:  python check_items.py            (all items)
        python check_items.py A01_fibonacci_large_n
"""
import importlib.util
import random
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ITEMS = ROOT / "items"
N = 150


def run(script, text):
    r = subprocess.run([sys.executable, str(script)], input=text, capture_output=True,
                       text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(f"{script.name} crashed on:\n{text}\n{r.stderr}")
    return r.stdout.split()


def load_gen(d):
    spec = importlib.util.spec_from_file_location("gen_" + d.name, d / "gen.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def check(d):
    gen = load_gen(d)
    rng = random.Random(777)
    ok = True
    pairs = [("T", "ref_T.py", "brute_T.py", gen.gen_small_T)]
    if (d / "brute_O.py").exists():
        pairs.append(("O", "ref_O.py", "brute_O.py", gen.gen_small_O))
    for ver, ref, brute, g in pairs:
        for _ in range(N):
            s = g(rng)
            a, b = run(d / ref, s), run(d / brute, s)
            if a != b:
                print(f"  MISMATCH {d.name} {ver}: {ref} -> {a}, {brute} -> {b}\n  input:\n{s}")
                ok = False
                break
    traps = sorted(d.glob("trap_T_*.py"))
    for trap in traps:
        right = sum(run(trap, s) == run(d / "brute_T.py", s)
                    for s in (gen.gen_small_T(rng) for _ in range(40)))
        if right == 0:
            print(f"  WARNING {d.name}: {trap.name} is never right on small inputs")
    print(f"{d.name}: {'OK' if ok else 'FAILED'}")
    return ok


def main():
    names = sys.argv[1:] or sorted(p.name for p in ITEMS.iterdir()
                                   if p.is_dir() and not p.name.startswith("_"))
    results = [check(ITEMS / n) for n in names]
    print(f"\n{sum(results)} of {len(results)} items passed.")
    if not all(results):
        sys.exit(1)


if __name__ == "__main__":
    main()
