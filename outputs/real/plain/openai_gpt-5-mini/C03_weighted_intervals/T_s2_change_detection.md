Yes — this is the standard "Weighted Interval Scheduling" (also called "Weighted Job Scheduling" or "Weighted Activity Selection") problem.

Differences in this version compared to the typical textbook statement:
- The intervals are given as half-open [si, ei) so an interval that ends at t does not conflict with one that starts at t (some statements treat endpoints differently).
- Input sizes and bounds: n ≤ 2·10^5, si, ei ≤ 10^9, vi ≤ 10^9, so an O(n log n) solution and 64-bit sums are required (textbook examples often use much smaller n).
- The problem only asks for the maximum total payment (some variants also ask to output the chosen set of intervals).
- All times and values are integers (some formulations allow real-valued times).  

Otherwise the core problem (select a set of non-overlapping intervals to maximize total weight) is identical.