Yes — this is the classic Longest Increasing Subsequence problem (LIS). More precisely, this version is the Longest Non‑Decreasing Subsequence (LNDS) variant.

Exact differences from the usual textbook LIS statement:
- The usual LIS asks for a strictly increasing subsequence (each element > previous). This problem allows equality (each element >= previous), i.e. non‑decreasing.
- Algorithmic implication: when using the patience‑sorting / tails method, you use bisect_right (place after equal elements) instead of bisect_left (place at equal) for the strict case.

Everything else is the same (subsequence vs subarray, input size and value ranges, goal to maximize length, same O(n log n) solution).