Yes — this is the classic 0/1 knapsack problem (also known as "Knapsack" or the "0/1 Knapsack problem", and in competitive programming often the AtCoder Educational DP problem "C - Knapsack").

Exact differences in this version compared to the generic / canonical statement:

- It is the 0/1 knapsack variant (each item can be taken at most once) — same as the canonical 0/1 knapsack.
- Constraints: n ≤ 100 (small), W ≤ 10^9 (very large). The large W makes the standard DP by weight (O(nW)) infeasible here.
- Item values vi are bounded by 1 ≤ vi ≤ 1000, so total value sum_v ≤ 100 · 1000 = 100000. This allows the alternative DP by total value (O(n · sum_v)) to be used efficiently. That bound on values is the crucial special feature of this instance.
- Item weights satisfy 1 ≤ wi ≤ W (standard), and values/weights are integers (standard).
- Objective and input/output format are the same as usual: maximize total value with total weight ≤ W.

So the problem is the standard 0/1 knapsack, but with parameters chosen so DP by value (or other value-based approaches) is the intended/feasible method because W can be huge while sum of values is reasonably small.