Yes — this is the classic "count subarrays with sum at most K" (a standard two‑pointers / sliding‑window problem).

Exactly how this version compares to the well‑known problem:
- Same: array elements are non‑negative, we count non‑empty contiguous subarrays whose sum ≤ K, so the standard O(n) two‑pointer solution applies directly.
- Differences: none — the statement, constraints and intended solution match the standard formulation.

(For context, common related variants that are different: "subarray sum equals K" (LeetCode 560) allows negatives and needs prefix sums + hashmap; "subarray product less than K" (LeetCode 713) uses a similar sliding window but for products; "sum < K" is just an off‑by‑one variant.)