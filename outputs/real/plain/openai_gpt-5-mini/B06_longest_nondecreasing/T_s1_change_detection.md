Yes — this is the classic Longest Increasing Subsequence (LIS) problem. More precisely this instance is the Longest Non‑Decreasing Subsequence (LNDS) variant.

Exactly what is different compared to the “standard” LIS formulation:
- Strictness: the standard LIS usually asks for strictly increasing elements (ai < aj). This version asks for non‑decreasing elements (ai ≤ aj), i.e., equality is allowed.
- Algorithmic detail: to handle non‑decreasing you use upper_bound (bisect_right) when maintaining tails; for strictly increasing you use lower_bound (bisect_left).
- Everything else is the same: subsequence (not necessarily contiguous), you only need the length, and constraints (n up to 2·10^5, ai up to 10^9) are typical.