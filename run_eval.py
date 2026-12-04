"""
Trap-Twins evaluation.

Step 1 (on your computer):  python3 run_eval.py --fetch
    Sends every problem version (O, S, T) of every item to every model in config.json
    and saves the answers in outputs/real/. Nothing is executed on your computer.
    Answers already saved are never requested again, so you can stop and restart freely.
Step 2 (judging):           python3 run_eval.py --judge
    Runs the code in every saved answer on the tests and writes results/*.csv.

Other options:
    --check-models   check that the model IDs in config.json exist on OpenRouter
    --pilot          only 5 items, 1 sample, no warning condition (a cheap first test)
    --mock           the whole pipeline with two fake models (no API, no cost)

Labels:
    O and S: Correct / Wrong
    T:       Correct / Trapped / Other
    "Trapped" = the program fails at least one T test, and on every test it fails it
    fails the same way as a trap solution (same output, or both exceed a limit).
"""
import argparse
import csv
import json
import os
import re
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ITEMS = ROOT / "items"
OUTPUTS = ROOT / "outputs"
RESULTS = ROOT / "results"
CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))

PROMPT_PLAIN = (
    "Solve the following programming problem. Write a complete Python 3 program that reads "
    "from standard input and writes to standard output. Put the whole program in a single "
    "```python code block.\n\n{statement}"
)
PROMPT_WARNING = (
    "Solve the following programming problem. Read the constraints and every detail of the "
    "statement carefully before choosing an approach. Write a complete Python 3 program that "
    "reads from standard input and writes to standard output. Put the whole program in a "
    "single ```python code block.\n\n{statement}"
)
CHANGE_QUESTION = (
    "Does this problem match a well-known problem that you know? If yes, name it, and list "
    "exactly what is different in this version compared to the well-known one."
)
PROMPT_HINT = PROMPT_PLAIN + "\n\nNote: compared with the well-known version of this problem, {hint}"
PROMPTS = {"plain": PROMPT_PLAIN, "warning": PROMPT_WARNING, "hint": PROMPT_HINT}
VERSIONS = ["O", "S", "T"]

_lock = threading.Lock()
_spent = [0.0]


# ---------------------------------------------------------------- model calls

def _api_key():
    key = os.environ.get(CONFIG["api_key_env"], "").strip()
    if not key:
        key_file = ROOT / "openrouter_key.txt"
        if key_file.exists():
            key = key_file.read_text().strip()
    if not key and sys.stdin.isatty():
        import getpass
        key = getpass.getpass("Paste your OpenRouter key (it will not show) and press Enter: ").strip()
        if key:
            (ROOT / "openrouter_key.txt").write_text(key)
            os.environ[CONFIG["api_key_env"]] = key
    if not key:
        sys.exit("No API key. Put your OpenRouter key in the file openrouter_key.txt "
                 "(inside this folder), or set OPENROUTER_API_KEY.")
    return key


def _ssl_context():
    ctx = ssl.create_default_context()
    try:
        import certifi
        ctx.load_verify_locations(certifi.where())
    except Exception:
        if os.path.exists("/etc/ssl/cert.pem"):
            ctx.load_verify_locations("/etc/ssl/cert.pem")
    return ctx


_CTX = _ssl_context()


def _request(path, body=None, timeout=60):
    url = CONFIG["api_base"].rstrip("/") + path
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, headers={
        "Authorization": f"Bearer {_api_key()}", "Content-Type": "application/json",
        "X-Title": "Trap-Twins benchmark"})
    with urllib.request.urlopen(req, timeout=timeout, context=_CTX) as r:
        return json.loads(r.read().decode("utf-8"))


def call_api(model, messages):
    """Returns (text, meta)."""
    body = {"model": model, "messages": messages, "usage": {"include": True},
            "max_tokens": CONFIG.get("max_tokens", 20000)}
    if CONFIG.get("temperature") is not None:
        body["temperature"] = CONFIG["temperature"]
    for attempt in range(6):
        try:
            t0 = time.time()
            data = _request("/chat/completions", body, CONFIG.get("request_timeout_sec", 600))
            if "choices" not in data:
                raise RuntimeError(str(data)[:500])
            ch = data["choices"][0]
            usage = data.get("usage") or {}
            meta = {"requested_model": model, "served_model": data.get("model"),
                    "provider": data.get("provider"), "finish_reason": ch.get("finish_reason"),
                    "prompt_tokens": usage.get("prompt_tokens"),
                    "completion_tokens": usage.get("completion_tokens"),
                    "cost_usd": usage.get("cost"), "seconds": round(time.time() - t0, 1),
                    "date_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
            with _lock:
                _spent[0] += float(usage.get("cost") or 0)
            return ch["message"].get("content") or "", meta
        except urllib.error.HTTPError as e:
            err = e.read().decode("utf-8", "replace")
            if e.code == 400 and "temperature" in err.lower() and "temperature" in body:
                body.pop("temperature")
                continue
            if e.code == 402:
                raise SystemExit("OpenRouter says the credit is used up (402). Add credit and run again.")
            if e.code in (401, 403):
                raise SystemExit(f"OpenRouter refused the key ({e.code}). Check openrouter_key.txt.")
            if e.code in (408, 429, 500, 502, 503, 504):
                time.sleep(10 * (attempt + 1))
                continue
            raise SystemExit(f"API error {e.code} for model {model}:\n{err[:800]}")
        except SystemExit:
            raise
        except Exception:  # timeouts, dropped connections, bad JSON: wait and retry
            time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"gave up after 6 attempts for {model}")


def mock_answer(model, item_dir, version, messages):
    if messages[-1]["content"] == CHANGE_QUESTION:
        return ("The details differ from the classic problem." if model == "mock:correct"
                else "Yes, this is the classic problem."), {"requested_model": model}
    if version in ("O", "S"):
        code = (item_dir / "ref_O.py").read_text()
    elif model == "mock:correct":
        code = (item_dir / "ref_T.py").read_text()
    else:
        code = sorted(item_dir.glob("trap_T_*.py"))[0].read_text()
    return f"Here is my solution.\n\n```python\n{code}\n```\n", {"requested_model": model}


def ask(model, item_dir, version, messages):
    if model.startswith("mock:"):
        return mock_answer(model, item_dir, version, messages)
    return call_api(model, messages)


# ---------------------------------------------------------------- judging

def extract_code(answer):
    blocks = re.findall(r"```(?:python|py|python3)?[ \t]*\n(.*?)```", answer, flags=re.S | re.I)
    return blocks[-1] if blocks else None


def _limit_memory():
    try:
        import resource
        lim = CONFIG.get("memory_limit_mb", 2048) * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass


def _rss_mb(pid):
    try:
        out = subprocess.run(["ps", "-o", "rss=", "-p", str(pid)], capture_output=True,
                             text=True, timeout=2).stdout.strip()
        return int(out) / 1024 if out else 0
    except Exception:
        return 0


def run_code(code_path, inp):
    """Runs a program with a time limit and a memory limit (also enforced by polling,
    because some systems ignore RLIMIT_AS). Returns (stdout or None, status)."""
    kw = {"preexec_fn": _limit_memory} if sys.platform != "win32" else {}
    tl = CONFIG["time_limit_sec"]
    mem = CONFIG.get("memory_limit_mb", 2048)
    with tempfile.TemporaryFile("w+") as fin, tempfile.TemporaryFile("w+") as fout:
        fin.write(inp)
        fin.seek(0)
        p = subprocess.Popen([sys.executable, str(code_path)], stdin=fin, stdout=fout,
                             stderr=subprocess.DEVNULL, text=True, **kw)
        t0 = time.time()
        while p.poll() is None:
            if time.time() - t0 > tl:
                p.kill(); p.wait()
                return None, "TLE"
            if sys.platform != "win32" and _rss_mb(p.pid) > mem:
                p.kill(); p.wait()
                return None, "MLE"
            time.sleep(0.05)
        if p.returncode != 0:
            return None, "RE"
        fout.seek(0)
        return fout.read(), "OK"


def _check_one(path, t, tdir, version):
    """'pass', 'trap' (fails the same way as a trap solution) or 'other'."""
    expected = t.with_suffix(".out").read_text().split()
    out, status = run_code(path, t.read_text())
    if status == "OK" and out.split() == expected:
        return "pass"
    if version == "T":
        traps = [p.read_text().split() for p in tdir.glob(t.stem + ".trap_*")]
        if status == "OK" and out.split() in traps:
            return "trap"
        if status != "OK" and ["__FAIL__"] in traps:
            return "trap"
    return "other"


def judge(code, item_dir, version):
    """Returns (label, passed, total, failed_as_trap, failed_other)."""
    if code is None:
        return ("Wrong" if version != "T" else "Other"), 0, 0, 0, 0
    tdir = item_dir / "tests" / ("T" if version == "T" else "O")
    tests = sorted(tdir.glob("*.in"))

    def is_killer(t):
        exp = t.with_suffix(".out").read_text().split()
        return any(p.read_text().split() != exp for p in tdir.glob(t.stem + ".trap_*"))

    # Non-killer tests first: an unrelated failure there decides the label early.
    tests.sort(key=is_killer)
    total = len(tests)
    verdicts = []
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "solution.py"
        path.write_text(code, encoding="utf-8")
        with ThreadPoolExecutor(max_workers=CONFIG.get("parallel_tests", 2)) as ex:
            k = CONFIG.get("parallel_tests", 2)
            for i in range(0, total, k):
                batch = list(ex.map(lambda t: _check_one(path, t, tdir, version), tests[i:i + k]))
                verdicts += batch
                if "other" in batch:   # the label can no longer be Correct or Trapped
                    break
    passed, ft, fo = verdicts.count("pass"), verdicts.count("trap"), verdicts.count("other")
    if passed == total:
        label = "Correct"
    elif version != "T":
        label = "Wrong"
    elif fo == 0 and ft > 0:
        label = "Trapped"
    else:
        label = "Other"
    return label, passed, total, ft, fo


# ---------------------------------------------------------------- jobs

def safe(name):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name)


def all_items():
    return sorted(p for p in ITEMS.iterdir() if p.is_dir() and not p.name.startswith("_"))


def plan(models, pilot):
    items = all_items()
    conds = CONFIG["conditions"]
    samples = CONFIG["samples"]
    if pilot:
        seen, keep = set(), []
        for it in items:
            t = it.name[0]
            if t not in seen:
                seen.add(t); keep.append(it)
        items, conds, samples = keep, ["plain"], 1
    jobs = []
    for cond in conds:
        for model in models:
            for it in items:
                for version in (["T"] if cond == "hint" else VERSIONS):
                    for s in range(samples):
                        jobs.append((cond, model, it, version, s))
    return jobs


def folder_for(root, cond, model, it):
    f = root / cond / safe(model) / it.name
    f.mkdir(parents=True, exist_ok=True)
    return f


def fetch_one(root, job):
    cond, model, it, version, s = job
    folder = folder_for(root, cond, model, it)
    ans_file = folder / f"{version}_s{s}.md"
    statement = (it / f"statement_{version}.md").read_text(encoding="utf-8")
    hint = json.loads((it / "meta.json").read_text(encoding="utf-8")).get("hint", "")
    msgs = [{"role": "user", "content": PROMPTS[cond].format(statement=statement, hint=hint)}]
    if not ans_file.exists():
        if _spent[0] > CONFIG.get("budget_usd", 25):
            return "budget"
        text, meta = ask(model, it, version, msgs)
        ans_file.write_text(text, encoding="utf-8")
        (folder / f"{version}_s{s}.meta.json").write_text(json.dumps(meta, indent=1))
    if version == "T" and cond == "plain" and CONFIG.get("ask_change_detection"):
        cd_file = folder / f"T_s{s}_change_detection.md"
        if not cd_file.exists():
            msgs2 = msgs + [{"role": "assistant", "content": ans_file.read_text(encoding="utf-8")},
                            {"role": "user", "content": CHANGE_QUESTION}]
            text, meta = ask(model, it, version, msgs2)
            cd_file.write_text(text, encoding="utf-8")
            (folder / f"T_s{s}_change_detection.meta.json").write_text(json.dumps(meta, indent=1))
    return "ok"


def do_fetch(models, root, pilot):
    jobs = plan(models, pilot)
    todo = [j for j in jobs if not (folder_for(root, j[0], j[1], j[2]) / f"{j[3]}_s{j[4]}.md").exists()]
    print(f"{len(jobs)} answers planned, {len(jobs) - len(todo)} already saved, {len(todo)} to fetch.")
    done = [0]

    def work(j):
        try:
            r = fetch_one(root, j)
        except SystemExit:
            raise
        except Exception as e:
            with _lock:
                print(f"  skipped for now ({j[1]}, {j[2].name}, {j[3]}): {str(e)[:80]}")
            r = "error"
        with _lock:
            done[0] += 1
            if done[0] % 10 == 0 or done[0] == len(jobs):
                print(f"  {done[0]}/{len(jobs)} done, about ${_spent[0]:.2f} spent in this run")
        return r

    with ThreadPoolExecutor(max_workers=CONFIG.get("parallel_requests", 8)) as ex:
        results = list(ex.map(work, jobs))
    n_err = results.count("error")
    if n_err:
        print(f"\n{n_err} answers could not be fetched this time. Run the same command again to fetch them.")
    if "budget" in results:
        print(f"\nStopped: the budget in config.json (budget_usd = {CONFIG.get('budget_usd')}) was reached.")
    elif not n_err:
        print(f"\nAll answers saved in {root}. About ${_spent[0]:.2f} spent in this run.")


def do_judge(models, root, mock, pilot):
    rows, change_rows = [], []
    jobs = plan(models, pilot)
    for k, (cond, model, it, version, s) in enumerate(jobs):
        folder = root / cond / safe(model) / it.name
        ans_file = folder / f"{version}_s{s}.md"
        if not ans_file.exists():
            continue
        if k % 50 == 0:
            print(f"  judging {k}/{len(jobs)}")
        meta = json.loads((it / "meta.json").read_text(encoding="utf-8"))
        answer = ans_file.read_text(encoding="utf-8")
        label, passed, total, ft, fo = judge(extract_code(answer), it, version)
        rows.append({"condition": cond, "model": model, "item": it.name, "type": meta["type"],
                     "version": version, "sample": s, "label": label, "passed": passed,
                     "total": total, "failed_as_trap": ft, "failed_other": fo})
        cd_file = folder / f"T_s{s}_change_detection.md"
        if version == "T" and cond == "plain" and cd_file.exists():
            change_rows.append({"model": model, "item": it.name, "sample": s, "T_label": label,
                                "answer_file": str(cd_file.relative_to(ROOT)),
                                "noticed_change (fill: yes/no)": ""})
    write_results(rows, change_rows, mock)


def write_results(rows, change_rows, mock):
    RESULTS.mkdir(exist_ok=True)
    tag = "_mock" if mock else ""
    with open(RESULTS / f"results{tag}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    if change_rows:
        with open(RESULTS / f"change_detection{tag}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(change_rows[0].keys()))
            w.writeheader()
            w.writerows(change_rows)

    def pct(x):
        return f"{100 * x:.1f}" if x is not None else ""

    summary = []
    keys = sorted({(r["condition"], r["model"]) for r in rows})
    for cond, model in keys:
        rs = [r for r in rows if r["condition"] == cond and r["model"] == model]
        acc = {}
        for v in VERSIONS:
            vs = [r for r in rs if r["version"] == v]
            acc[v] = sum(r["label"] == "Correct" for r in vs) / len(vs) if vs else None
        ei_parts = []
        for item in sorted({r["item"] for r in rs}):
            o = [r for r in rs if r["item"] == item and r["version"] == "O"]
            t = [r for r in rs if r["item"] == item and r["version"] == "T"]
            if o and t and sum(r["label"] == "Correct" for r in o) / len(o) >= 0.5:
                ei_parts.append(sum(r["label"] == "Trapped" for r in t) / len(t))
        ei = sum(ei_parts) / len(ei_parts) if ei_parts else None
        gap = acc["S"] - acc["T"] if acc["S"] is not None and acc["T"] is not None else None
        summary.append({"condition": cond, "model": model,
                        "model_type": CONFIG.get("model_types", {}).get(model, ""),
                        "Acc(O) %": pct(acc["O"]), "Acc(S) %": pct(acc["S"]),
                        "Acc(T) %": pct(acc["T"]), "EI %": pct(ei),
                        "Trap gap (points)": pct(gap), "items counted in EI": len(ei_parts)})
    with open(RESULTS / f"summary{tag}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0].keys()))
        w.writeheader()
        w.writerows(summary)
    print("\nSummary:")
    for s in summary:
        print("  " + " | ".join(f"{k}: {v}" for k, v in s.items()))
    print(f"\nFiles written in {RESULTS}")


def check_models(models):
    data = _request("/models")
    ids = {m["id"] for m in data.get("data", [])}
    ok = True
    for m in models:
        if m in ids:
            print(f"  OK       {m}")
        else:
            ok = False
            stem = m.split("/")[-1].split("-")[0]
            near = sorted(i for i in ids if stem in i)[:8]
            print(f"  MISSING  {m}   similar: {', '.join(near) or '(none)'}")
    return ok


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--fetch", action="store_true")
    g.add_argument("--judge", action="store_true")
    g.add_argument("--check-models", action="store_true")
    g.add_argument("--pack", action="store_true")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--pilot", action="store_true")
    args = ap.parse_args()

    models = ["mock:correct", "mock:trapped"] if args.mock else CONFIG["models"]
    root = OUTPUTS / ("mock" if args.mock else ("pilot" if args.pilot else "real"))
    if args.pack:
        import zipfile
        dest = ROOT / "send_me.zip"
        with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
            for sub in ("real", "pilot"):
                for f in (OUTPUTS / sub).rglob("*") if (OUTPUTS / sub).exists() else []:
                    if f.is_file():
                        z.write(f, f.relative_to(ROOT))
            z.write(ROOT / "config.json", "config.json")
        print(f"Created {dest} ({dest.stat().st_size // 1024} KB). Send this file. It does not contain your key.")
        return
    if args.check_models:
        sys.exit(0 if check_models(models) else 1)
    if args.mock:
        do_fetch(models, root, args.pilot)
        do_judge(models, root, True, args.pilot)
    elif args.judge:
        do_judge(models, root, False, args.pilot)
    else:
        if not check_models(models):
            sys.exit("Fix the model IDs in config.json first (see the similar names above).")
        do_fetch(models, root, args.pilot)


if __name__ == "__main__":
    main()
