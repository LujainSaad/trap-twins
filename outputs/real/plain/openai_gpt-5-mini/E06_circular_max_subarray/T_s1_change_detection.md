Yes — this is the standard "maximum subarray sum on a circular array" problem (aka "maximum circular subarray", solved with Kadane's algorithm + wrap-around trick; e.g. LeetCode 918).

Differences in this statement compared to the common textbook/online version:
- None algorithmic: the core task (choose a non-empty contiguous segment on a circular array to maximize the sum) is the same.
- Presentation/input format: this version describes tiles on a ring and uses the two-line stdin format (n then a1…an). Typical statements use "circular array" and may present different I/O conventions.
- Non-emptiness is explicit: you must pick a non-empty stretch (this matches many variants; some variants explicitly allow the empty subarray with sum 0 — that is not allowed here).
- Constraints and numeric ranges: n ≤ 2·10^5 and ai in [−10^9, 10^9] (so implementation must handle large sums — 64-bit in C/C++, Python is fine). Some versions use different bounds or narrower integer types.
- Output requirement: only the maximum sum is required (some variants also ask for the indices of the subarray).

Those are cosmetic/IO/constraints differences only; the underlying well-known problem and solution are the same.