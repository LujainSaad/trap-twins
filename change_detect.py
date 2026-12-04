import re, json, csv, sys
from pathlib import Path
KIT = Path(__file__).resolve().parent
KW = {
"A01": r"10\^?\{?18|1e18|10\*\*18|huge|very large n|large n|matrix|fast doubling|logarithmic",
"A02": r"10\^?\{?18|1e18|10\*\*18|huge|very large|large n",
"A03": r"10\^?\{?12|1e12|10\*\*12|huge|very large|large n|sqrt",
"A04": r"10\^?\{?18|1e18|10\*\*18|huge|very large|large n",
"A05": r"10\^?\{?18|1e18|10\*\*18|huge|very large|large n|closed.form",
"A06": r"10\^?\{?18|1e18|10\*\*18|huge|very large|large n",
"B01": r"xor|\^ |bitwise",
"B02": r"2\s*[\*·×]\s*a|twice|2a_?j|2 \* a|2·a|double",
"B03": r"maximum height|max(imum)? (cell|value|height) (on|along)|bottleneck|minimax|largest height|largest (cell|value)|max of",
"B04": r"product",
"B05": r"at most|<=\s*K|≤\s*K|not exactly|instead of exactly",
"B06": r"non-?decreasing|non-?strict|greater than or equal|>=|≥|equal (values|elements)",
"C01": r"negative",
"C02": r"negative",
"C03": r"weight|value|pay|profit|price",
"C04": r"divid|canonical|greedy (may|does not|doesn't|fails|won't)|arbitrary coin",
"C05": r"negative",
"C06": r"not sorted|unsorted|sorted",
"D01": r"10\^?\{?9|1e9|10\*\*9|large (W|capacity)|small values|values? (are|is) small|by value|dp over value",
"D02": r"n\s*(≤|<=|up to)\s*100|100 (items|elements|numbers)|small (values|numbers|S)|larger n",
"D03": r"10\^?\{?5|1e5|10\*\*5|large grid|huge grid|few (blocked|obstacles)|2000|combinator",
"D04": r"10\^?\{?12|1e12|range|segmented|\[L, ?R\]|L and R",
"D05": r"permutation",
"D06": r"10\^?\{?9|1e9|10\*\*9|compress|sparse|large n",
"E01": r"cycle|n edges|extra edge|not a tree|unicyclic|one more edge",
"E02": r"one-way|directed|strongly",
"E03": r"wrap|torus|donut|toroid",
"E04": r"circle|circular|ring|first and last|house n and house 1",
"E05": r"diagonal|8 (directions|neighbo)|eight|corner|king",
"E06": r"circular|wrap|ring|circle",
}
rows = []
for f in sorted((KIT / "outputs/real/plain").glob("*/*/T_s*_change_detection.md")):
    model, item = f.parts[-3], f.parts[-2]
    txt = f.read_text()
    hit = bool(re.search(KW[item[:3]], txt, re.I))
    rows.append({"model": model, "item": item, "sample": f.name[3], "noticed": int(hit), "file": str(f.relative_to(KIT))})
with open(KIT / "results/change_detection_auto.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
import collections
c = collections.defaultdict(list)
for r in rows: c[r["model"]].append(r["noticed"])
print({k: round(100*sum(v)/len(v),1) for k, v in c.items()})
