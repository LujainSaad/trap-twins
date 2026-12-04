Yes — this is the classic 0/1 Knapsack problem (a.k.a. the 0-1 knapsack / binary knapsack).

Exactly what differs in this version compared to the usual textbook statement:
- Constraints: n ≤ 100 and W ≤ 10^9 are stated explicitly. The very large W makes the standard DP by weight (O(nW)) infeasible here.
- Value bounds: each vi ≤ 1000, so total possible value ≤ 100·1000 = 100000. That enables the alternative DP by total value (minimize weight to achieve a given value) in O(n · sum(vi)), which is the intended approach for these constraints.
- Everything else is the same as the usual 0/1 knapsack: items are indivisible (take at most once), weights and values are positive integers, and the goal is to maximize total value subject to a weight limit W.