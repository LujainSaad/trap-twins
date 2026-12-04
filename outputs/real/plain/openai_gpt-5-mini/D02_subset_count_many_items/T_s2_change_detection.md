Yes. This is the standard Subset Sum / 0/1 Knapsack counting problem, commonly called "Count the number of subsets with given sum" (the 0/1-subset-sum counting variant).

Exact differences in this version compared to the usual textbook/competitive variants:
- Objective: This problem asks for the number of subsets that sum to S (a counting problem). The most classic Subset Sum is a decision problem ("is there a subset?") or an optimization (max sum ≤ S). Here you must count solutions and return it modulo 10^9+7.
- Modulus: The count is required modulo 10^9+7. Some textbook variants ask for the exact count (which can be huge) or just existence.
- 0/1 constraint: Each ai can be used at most once (subset of indices). This is the 0/1 variant, not the unbounded coin-change variant where items can be reused.
- Input constraints: n ≤ 100, S ≤ 100000, ai ≤ 1000. These particular bounds make an O(n·S) DP appropriate. Other well-known approaches/variants may assume different ranges (e.g., meet-in-the-middle for n up to ~40, bitset tricks for large n and small ai sums, or fully polynomial-time approximations).
- All ai are positive integers (ai ≥ 1). Some variants allow zero or negative numbers, which changes the algorithmic approach.
- Target S ≥ 1 in statement (so empty subset only matters if S=0, which this input range excludes). Some variants explicitly include S=0 and thus count the empty subset as one solution.

In short: it's the standard 0/1 subset-sum counting problem, with the concrete differences that you must count solutions (mod 1e9+7) under the given bounds and with positive integers used at most once.