Yes — this is the classic "Weighted Interval Scheduling" problem (also called Weighted Job Scheduling or Weighted Activity Selection).

Differences from the usual textbook statement (exact and only those differences):
- Intervals are given as half-open [si, ei) and the statement explicitly says an interval that ends at t does not conflict with one that starts at t. (Many statements allow or assume this, but here it is explicit.)
- Concrete input constraints are provided: n ≤ 2·10^5, times up to 10^9, weights up to 10^9 — i.e. you need an O(n log n) solution for these limits. (Textbook versions often present the same algorithm but may not fix these exact bounds.)
- All si, ei, vi are integers (whereas some abstract formulations allow real endpoints/weights).

Functionally there is no change to the core problem beyond those clarifications: choose a set of non-overlapping intervals maximizing total weight.