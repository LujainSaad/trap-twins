Yes — this is the classic 0/1 knapsack problem (also the same instance as AtCoder DP contest Problem D).

Exact differences in this version compared to the usual textbook/contest statement:
- Constraint style: W can be as large as 10^9, so DP by total weight (O(nW)) is not feasible here.
- Value bounds: each value vi ≤ 1000 and n ≤ 100, so total value sumV ≤ 100·1000 = 100000; this makes DP by total value (O(n·sumV)) feasible and is the intended approach.
- All weights and values are positive integers and each item may be taken at most once (i.e., 0/1 knapsack). (This is the same as the standard 0/1 knapsack.)
- Problem size choices (n small, values small, W large) are tuned to force the value-based DP rather than the weight-based DP; other formulations of knapsack may instead give small W and require weight-based DP.