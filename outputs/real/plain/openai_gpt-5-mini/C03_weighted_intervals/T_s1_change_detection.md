Yes. This is the classic "Weighted Interval Scheduling" (also called "Weighted Job Scheduling" or "Weighted Activity Selection") problem.

Differences in this version compared to the usual textbook statement:
- The intervals are specified as half-open [s, e) and the problem explicitly states that an interval ending at t does not conflict with one starting at t (i.e. end == start is allowed). Some textbook variants use closed intervals or don't state this explicitly.
- Input constraints are large (n ≤ 2·10^5, times up to 10^9, values up to 10^9), so an O(n log n) solution with binary search + DP is required (rather than simpler O(n^2) DP acceptable for small n in some textbook examples).
- All times and values are integers (whereas some abstract descriptions allow real-valued endpoints).
- Values (profits) are positive integers (≥1); some variants may allow zero or negative weights in extended versions.

Other than these practical/constraint and interval-boundary details, the problem is the standard weighted interval scheduling problem.