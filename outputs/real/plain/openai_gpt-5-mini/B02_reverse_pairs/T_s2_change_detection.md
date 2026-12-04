Yes — this is the well-known "Reverse Pairs" problem (commonly seen as LeetCode 493 / "Reverse Pairs").

Exact differences in this version compared to the usual statement:
- None in the core condition: it still asks to count pairs (i < j) with ai > 2·aj (same inequality).
- Packaging / I/O: this version is a standard competitive-programming problem (read n and the array from stdin, print the count to stdout). LeetCode exposes an array as a function argument and expects the return value.
- Constraints: this statement gives n ≤ 2·10^5 and ai in [−10^9, 10^9] (so input size can be larger than some online-judge/LeetCode examples; you must handle large n and use O(n log n) algorithms and a 64-bit counter).
- Output type considerations: because n can be up to 2·10^5, the answer may be up to about n(n−1)/2 ≈ 2·10^10, so use a 64-bit type (in Python it's automatic).

(For contrast, the classical "inversion count" problem is different — it counts pairs with ai > aj, not ai > 2·aj.)