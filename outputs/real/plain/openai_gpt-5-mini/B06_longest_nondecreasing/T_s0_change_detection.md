Yes — this is the classic Longest Increasing Subsequence (LIS) problem, more precisely the variant Longest Non‑Decreasing Subsequence (LNDS).

Exact differences from the usual (strictly) LIS statement:
- Relation: this version asks for non‑decreasing subsequences (ai >= previous) instead of strictly increasing (ai > previous).
- Implementation detail: in the O(n log n) "patience sorting" method you must use upper_bound (bisect_right) to place equal elements after existing equals; the strict LIS uses lower_bound (bisect_left).
- Everything else is the same: subsequence (order preserved), same complexity O(n log n), and same input constraints.