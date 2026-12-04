"""
Builds the test data for every item in items/.

For each item it creates:
  tests/O/   random inputs + correct outputs (used for both O and S)
  tests/T/   hand-made killer inputs + random inputs, with
             .out          = correct output (from ref_T.py)
             .trap_<name>  = output of each trap solution (trap_T_*.py),
                             or __FAIL__ if the trap crashes or runs out of time
A T test is a "killer" test when at least one trap solution fails on it.

Usage:  python make_tests.py            (all items)
        python make_tests.py B01_xor_subarray
"""
import importlib.util
import json
import random
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ITEMS = ROOT / "items"
CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
N_TESTS = CONFIG.get("random_tests_per_version", 25)
TL = CONFIG.get("time_limit_sec", 4)
FAIL = "__FAIL__"


def _limit_memory():
    try:
        import resource
        lim = CONFIG.get("memory_limit_mb", 2048) * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass


def run_py(script, text, timeout):
    """Returns stdout, or None if the program crashed or ran out of time."""
    kw = {"preexec_fn": _limit_memory} if sys.platform != "win32" else {}
    try:
        r = subprocess.run([sys.executable, str(script)], input=text, capture_output=True,
                           text=True, timeout=timeout, **kw)
    except subprocess.TimeoutExpired:
        return None
    if r.returncode != 0:
        return None
    return r.stdout.strip()


def run_ref(script, text):
    out = run_py(script, text, timeout=max(60, TL * 10))
    if out is None:
        raise RuntimeError(f"{script} crashed or was too slow on input:\n{text[:300]}")
    return out


def load_gen(item_dir):
    spec = importlib.util.spec_from_file_location("gen_" + item_dir.name, item_dir / "gen.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build_item(item_dir):
    meta = json.loads((item_dir / "meta.json").read_text(encoding="utf-8"))
    gen = load_gen(item_dir)
    rng = random.Random(12345)
    tests = item_dir / "tests"
    if tests.exists():
        shutil.rmtree(tests)
    (tests / "O").mkdir(parents=True)
    (tests / "T").mkdir(parents=True)

    for i in range(N_TESTS):
        inp = gen.gen_O(rng)
        (tests / "O" / f"{i:03d}.in").write_text(inp)
        (tests / "O" / f"{i:03d}.out").write_text(run_ref(item_dir / "ref_O.py", inp) + "\n")

    traps = sorted(item_dir.glob("trap_T_*.py"))
    if not traps:
        raise RuntimeError(f"{item_dir.name}: no trap_T_*.py file")

    def add_t_test(name, inp, keep_only_killer=False):
        good = run_ref(item_dir / "ref_T.py", inp)
        outs = {}
        for trap in traps:
            o = run_py(trap, inp, timeout=TL)
            outs[trap.stem.replace("trap_T_", "")] = FAIL if o is None else o
        is_killer = any(o.split() != good.split() for o in outs.values())
        if keep_only_killer and not is_killer:
            return False
        (tests / "T" / f"{name}.in").write_text(inp)
        (tests / "T" / f"{name}.out").write_text(good + "\n")
        for tag, out in outs.items():
            (tests / "T" / f"{name}.trap_{tag}").write_text(out + "\n")
        return is_killer

    killers, total_t = 0, 0
    for k, s in enumerate(getattr(gen, "KILLERS_T", [])):
        killers += add_t_test("killer_%02d" % k, s)
        total_t += 1
    for k, s in enumerate(getattr(gen, "EXTRA_T", [])):
        killers += add_t_test("edge_%02d" % k, s)
        total_t += 1
    for i in range(N_TESTS):
        killers += add_t_test("%03d" % i, gen.gen_T(rng))
        total_t += 1

    # Make sure there are enough killer tests: try extra random tests, keep only killers.
    want = meta.get("min_killer_tests", CONFIG.get("min_killer_tests", 5))
    tries = 0
    while killers < want and tries < 300:
        tries += 1
        if add_t_test("extra_%03d" % tries, gen.gen_T(rng), keep_only_killer=True):
            killers += 1
            total_t += 1

    print(f"{item_dir.name}: {N_TESTS} O tests, {total_t} T tests, {killers} killer tests")
    if killers == 0:
        print("  WARNING: no killer tests. The trap solution passes everything; add KILLERS_T.")
    return {"item": item_dir.name, "type": meta["type"], "O_tests": N_TESTS,
            "T_tests": total_t, "killer_tests": killers}


def main():
    names = sys.argv[1:] or sorted(p.name for p in ITEMS.iterdir()
                                   if p.is_dir() and not p.name.startswith("_"))
    stats = [build_item(ITEMS / name) for name in names]
    if not sys.argv[1:]:
        (ROOT / "results").mkdir(exist_ok=True)
        with open(ROOT / "results" / "benchmark_stats.csv", "w", encoding="utf-8") as f:
            f.write("item,type,O_tests,T_tests,killer_tests\n")
            for s in stats:
                f.write(f"{s['item']},{s['type']},{s['O_tests']},{s['T_tests']},{s['killer_tests']}\n")


if __name__ == "__main__":
    main()
