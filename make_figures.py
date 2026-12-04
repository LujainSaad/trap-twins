"""Figures for the paper from results/results.csv. Usage: python3 make_figures.py OUT_DIR"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "results" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(ROOT / "results" / "results.csv")

NAMES = {"openai/gpt-4o-mini": "GPT-4o mini", "meta-llama/llama-3.3-70b-instruct": "Llama 3.3 70B",
         "openai/gpt-5-mini": "GPT-5 mini", "deepseek/deepseek-r1-0528": "DeepSeek R1"}
ORDER = list(NAMES)
COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600"]
HATCH = ["", "//", "..", "xx"]
TYPES = {"A": "A. Scaling", "B": "B. Operator", "C": "C. Domain", "D": "D. Inversion", "E": "E. Structure"}
INK, INK2, GRID = "#1f1f1f", "#5c5c5c", "#e4e4e4"

plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.spines.top": False, "axes.spines.right": False})

# ---- Figure 1: outcome of every T answer, per model (plain prompt)
t = df[(df.condition == "plain") & (df.version == "T")].copy()
t["outcome"] = t.label.where(~((t.label == "Other") & (t.total == 0)), "No code")
t["outcome"] = t.outcome.replace({"Other": "Other error"})
cats = ["Correct", "Trapped", "Other error", "No code"]
ccol = ["#257de0", "#f47230", "#bdbdbd", "#e9e9e9"]
share = (t.groupby("model").outcome.value_counts(normalize=True).unstack(fill_value=0)
         .reindex(columns=cats, fill_value=0).loc[ORDER] * 100)
share.round(1).to_csv(OUT / "fig_outcomes.csv")
fig, ax = plt.subplots(figsize=(4.8, 1.75))
for j, m in enumerate(ORDER):
    y = len(ORDER) - 1 - j
    left = 0
    for c, col in zip(cats, ccol):
        v = share.loc[m, c]
        if v > 0:
            ax.barh(y, v - 0.6, left=left + 0.3, height=0.62, color=col, linewidth=0)
            if v >= 6:
                ax.text(left + v / 2, y, f"{v:.0f}", ha="center", va="center", fontsize=6.5,
                        color="white" if c in ("Correct", "Trapped") else INK)
        left += v
ax.set_yticks(range(len(ORDER)))
ax.set_yticklabels([NAMES[m] for m in ORDER][::-1])
ax.set_xlim(0, 100)
ax.set_xlabel("Answers to trap twins, plain prompt (%)")
ax.spines["left"].set_visible(False)
ax.tick_params(axis="y", length=0)
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in ccol]
ax.legend(handles, cats, ncol=4, frameon=False, fontsize=7, loc="upper center", bbox_to_anchor=(0.45, 1.27),
          handlelength=1.0, columnspacing=1.2)
fig.tight_layout()
fig.savefig(OUT / "fig_outcomes.pdf", bbox_inches="tight")
fig.savefig(OUT / "fig_outcomes.png", dpi=200, bbox_inches="tight")

# trap rate by type is kept as a table (most cells are zero)
rate = t.assign(tr=t.label == "Trapped").groupby(["type", "model"]).tr.mean().unstack()[ORDER] * 100
rate.round(1).to_csv(OUT / "trap_by_type.csv")

# ---- Figure 2: accuracy on O and on T under three conditions
rows = []
for m in ORDER:
    d = df[df.model == m]
    rows.append({"model": NAMES[m],
                 "Acc(O)": (d[(d.condition == "plain") & (d.version == "O")].label == "Correct").mean() * 100,
                 "T plain": (d[(d.condition == "plain") & (d.version == "T")].label == "Correct").mean() * 100,
                 "T warning": (d[(d.condition == "warning") & (d.version == "T")].label == "Correct").mean() * 100,
                 "T hint": (d[(d.condition == "hint") & (d.version == "T")].label == "Correct").mean() * 100})
acc = pd.DataFrame(rows).set_index("model")
acc.round(1).to_csv(OUT / "fig_conditions.csv")
fig, ax = plt.subplots(figsize=(4.8, 1.9))
marks = [("Acc(O)", "o", "none", INK), ("T plain", "s", "#9c9c9c", "#9c9c9c"),
         ("T warning", "^", "#f47230", "#f47230"), ("T hint", "D", "#257de0", "#257de0")]
for j, m in enumerate(acc.index):
    y = len(acc) - 1 - j
    lo, hi = acc.loc[m].min(), acc.loc[m].max()
    ax.plot([lo, hi], [y, y], color=GRID, linewidth=2, zorder=1)
    for col, mk, fc, ec in marks:
        ax.scatter(acc.loc[m, col], y, marker=mk, s=34 if col != "Acc(O)" else 46, facecolor=fc, edgecolor=ec,
                   linewidth=1.1, zorder=4 if col == "Acc(O)" else 3, alpha=1 if col == "Acc(O)" else 0.95,
                   label=col if j == 0 else None)
ax.set_yticks(range(len(acc)))
ax.set_yticklabels(list(acc.index)[::-1])
ax.set_xlim(0, 100)
ax.set_xlabel("Correct answers (%)")
ax.xaxis.grid(True, color=GRID, linewidth=0.6)
ax.set_axisbelow(True)
ax.legend(ncol=4, frameon=False, fontsize=7, loc="upper center", bbox_to_anchor=(0.5, 1.25),
          handletextpad=0.2, columnspacing=1.0)
fig.tight_layout()
fig.savefig(OUT / "fig_conditions.pdf", bbox_inches="tight")
fig.savefig(OUT / "fig_conditions.png", dpi=200, bbox_inches="tight")
print(rate.round(1)); print(acc.round(1))
