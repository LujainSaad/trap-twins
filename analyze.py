"""
Statistical analysis of results/results.csv (written by run_eval.py --judge).

Outputs (results/analysis/):
  main_table.csv        Acc(O), Acc(S), Acc(T), EI and trap gap per model, with 95% CIs
  by_type.csv           trap rate on T by modification type and model (plain prompt)
  conditions.csv        Acc(T) and trap rate under plain / warning / hint, per model
  tests.txt             McNemar tests (plain vs warning, plain vs hint) and a GEE logistic model
  cross_application.csv each model's correct answers to O, run on T (judge recall check)

Confidence intervals: cluster bootstrap over items (2,000 resamples), so repeated samples of
the same item are never treated as independent.
Usage: python3 analyze.py [--no-cross]
"""
import json
import random
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
OUT = RES / "analysis"
B = 2000


def ei_of(df_model):
    """EI for one model and one condition: mean over items whose O is solved in >= half the samples
    (O taken from the plain condition) of the share of Trapped samples on T."""
    vals = []
    for item, g in df_model.groupby("item"):
        o = g[g.version == "O"]
        t = g[g.version == "T"]
        if len(o) and len(t) and (o.label == "Correct").mean() >= 0.5:
            vals.append((t.label == "Trapped").mean())
    return (sum(vals) / len(vals)) if vals else float("nan"), len(vals)


def item_stats(g):
    """Per-item numbers used by the bootstrap."""
    out = {}
    for v in "OST":
        x = g[g.version == v]
        out[f"acc_{v}"] = (x.label == "Correct").mean() if len(x) else float("nan")
    o, t = g[g.version == "O"], g[g.version == "T"]
    out["ei_in"] = len(o) > 0 and len(t) > 0 and (o.label == "Correct").mean() >= 0.5
    out["trap_T"] = (t.label == "Trapped").mean() if len(t) else float("nan")
    return out


def boot_ci(per_item, stat, rng):
    items = list(per_item)
    vals = []
    for _ in range(B):
        sample = [per_item[rng.choice(items)] for _ in items]
        v = stat(sample)
        if v == v:
            vals.append(v)
    vals.sort()
    if not vals:
        return float("nan"), float("nan")
    return vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals)) - 1]


def mean_of(key):
    def f(sample):
        xs = [s[key] for s in sample if s[key] == s[key]]
        return sum(xs) / len(xs) if xs else float("nan")
    return f


def ei_stat(sample):
    xs = [s["trap_T"] for s in sample if s["ei_in"]]
    return sum(xs) / len(xs) if xs else float("nan")


def gap_stat(sample):
    return mean_of("acc_S")(sample) - mean_of("acc_T")(sample)


def pct(x):
    return round(100 * x, 1) if x == x else ""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(RES / "results.csv")
    cfg = json.loads((ROOT / "config.json").read_text())
    rng = random.Random(7)
    plain = df[df.condition == "plain"]

    # ---- main table (plain prompt)
    rows = []
    for model, g in plain.groupby("model"):
        per_item = {it: item_stats(x) for it, x in g.groupby("item")}
        row = {"model": model, "type": cfg.get("model_types", {}).get(model, "")}
        for key, name in (("acc_O", "Acc(O)"), ("acc_S", "Acc(S)"), ("acc_T", "Acc(T)")):
            m = mean_of(key)(list(per_item.values()))
            lo, hi = boot_ci(per_item, mean_of(key), rng)
            row[name] = pct(m); row[name + " CI"] = f"[{pct(lo)}, {pct(hi)}]"
        ei, n_ei = ei_of(g)
        lo, hi = boot_ci(per_item, ei_stat, rng)
        row["EI"] = pct(ei); row["EI CI"] = f"[{pct(lo)}, {pct(hi)}]"; row["items in EI"] = n_ei
        gap = gap_stat(list(per_item.values()))
        lo, hi = boot_ci(per_item, gap_stat, rng)
        row["Trap gap"] = pct(gap); row["Trap gap CI"] = f"[{pct(lo)}, {pct(hi)}]"
        rows.append(row)
    pd.DataFrame(rows).to_csv(OUT / "main_table.csv", index=False)

    # ---- by type (plain)
    t = plain[plain.version == "T"]
    by = t.assign(trapped=(t.label == "Trapped")).groupby(["type", "model"]).trapped.mean().unstack()
    by["all models"] = t.assign(trapped=(t.label == "Trapped")).groupby("type").trapped.mean()
    (100 * by).round(1).to_csv(OUT / "by_type.csv")

    # ---- conditions
    tt = df[df.version == "T"].assign(correct=lambda d: d.label == "Correct",
                                      trapped=lambda d: d.label == "Trapped")
    cond = tt.groupby(["model", "condition"])[["correct", "trapped"]].mean().unstack()
    (100 * cond).round(1).to_csv(OUT / "conditions.csv")

    # ---- tests
    lines = []
    try:
        from statsmodels.stats.contingency_tables import mcnemar
        for other in ("warning", "hint"):
            if other not in set(df.condition):
                continue
            a = tt[tt.condition == "plain"].set_index(["model", "item", "sample"])
            b = tt[tt.condition == other].set_index(["model", "item", "sample"])
            j = a.join(b, lsuffix="_p", rsuffix="_o", how="inner")
            for what in ("correct", "trapped"):
                x, y = j[f"{what}_p"], j[f"{what}_o"]
                table = [[int((x & y).sum()), int((x & ~y).sum())], [int((~x & y).sum()), int((~x & ~y).sum())]]
                r = mcnemar(table, exact=True)
                lines.append(f"plain vs {other}, {what} on T: n={len(j)}, plain only={table[0][1]}, "
                             f"{other} only={table[1][0]}, McNemar exact p={r.pvalue:.4g}")
    except Exception as e:  # noqa: BLE001
        lines.append(f"McNemar skipped: {e}")
    try:
        import statsmodels.api as sm
        import statsmodels.formula.api as smf
        d = tt[tt.condition.isin(["plain", "warning"])].copy()
        d["trapped"] = d["trapped"].astype(int)
        d["reasoning"] = d.model.map(lambda m: int("Reasoning" in cfg.get("model_types", {}).get(m, "")))
        model = smf.gee("trapped ~ C(condition) + reasoning + C(type)", groups="item", data=d,
                        family=sm.families.Binomial(), cov_struct=sm.cov_struct.Exchangeable())
        res = model.fit()
        lines.append("\nGEE logistic model, trapped on T (clustered by item, exchangeable):")
        lines.append(str(res.summary()))
    except Exception as e:  # noqa: BLE001
        lines.append(f"GEE skipped: {e}")
    (OUT / "tests.txt").write_text("\n".join(lines) + "\n")

    # ---- cross application: correct O answers run on T
    if "--no-cross" not in sys.argv:
        sys.path.insert(0, str(ROOT))
        import run_eval as R
        rows = []
        src_root = ROOT / "outputs" / "real" / "plain"
        for _, r in plain[(plain.version == "O") & (plain.label == "Correct")].iterrows():
            meta = json.loads((ROOT / "items" / r["item"] / "meta.json").read_text())
            if meta.get("same_input_format", True) is False:
                continue  # O code cannot read T input; not a test of the judge
            f = src_root / R.safe(r.model) / r["item"] / f"O_s{r['sample']}.md"
            if not f.exists():
                continue
            label = R.judge(R.extract_code(f.read_text()), ROOT / "items" / r["item"], "T")[0]
            rows.append({"model": r.model, "item": r["item"], "type": r.type, "sample": r["sample"],
                         "label_on_T": label})
        if rows:
            cx = pd.DataFrame(rows)
            cx.to_csv(OUT / "cross_application.csv", index=False)
            fail = cx[cx.label_on_T != "Correct"]
            summ = (f"\nCross-application: {len(cx)} correct O answers run on T; "
                    f"{len(fail)} fail on T; of these {int((fail.label_on_T == 'Trapped').sum())} "
                    f"({pct((fail.label_on_T == 'Trapped').mean()) if len(fail) else ''}%) are labeled Trapped.")
            with open(OUT / "tests.txt", "a") as fh:
                fh.write(summ + "\n")
    print((OUT / "tests.txt").read_text())
    print(pd.read_csv(OUT / "main_table.csv").to_string())


if __name__ == "__main__":
    main()
