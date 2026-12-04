Yes. This is the standard "count subarrays with sum at most K" problem, usually solved with a two-pointers / sliding-window technique for non-negative numbers.

Differences (exactly):
- This version asks for subarrays with sum "at most K" (<= K). Some common variants ask for "sum < K" or "sum = K".
- The array elements are guaranteed non-negative (ai ≥ 0), which is the usual assumption that enables the two‑pointer method; other well-known variants (e.g. "subarray sum equals K") allow negative numbers and require different algorithms.
- Constraints here are n ≤ 2·10^5, ai ≤ 10^4, and K ≤ 10^9 (practical bounds for choosing an O(n) solution). Some problem statements may use different limits but the algorithmic idea is the same.
- This statement explicitly excludes the empty subarray (counts only non-empty contiguous subarrays). Some formulations might mention this implicitly.