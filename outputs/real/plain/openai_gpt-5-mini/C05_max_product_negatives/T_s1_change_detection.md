Yes. This is the classic "Maximum Pairwise Product" problem (also called "Maximum Product of Two Numbers" or "Best Pair").

What is different in this version compared to the well‑known one:
- Nothing substantive — the statement is the standard form: given n integers, pick two different indices to maximize their product. The input ranges (n up to 2·10^5, ai in [−10^9,10^9]) are typical; the only practical note is to use a 64‑bit integer type for the product (values can reach ±10^18).