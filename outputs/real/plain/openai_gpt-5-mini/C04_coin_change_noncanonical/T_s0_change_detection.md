Yes. This is the classic "Coin Change" problem (a.k.a. the minimum coin change problem / unbounded knapsack in the special case of unit weights). It is the same as LeetCode 322 ("Coin Change") and the standard dynamic-programming coin-change formulation: given unlimited coins of given values, find the minimum number of coins to make exactly amount X.

Differences (this version vs the usual canonical statement):
- It explicitly requires c1 = 1, so a solution is always possible for every X (no need to handle unreachable amounts).
- n is very small here (n ≤ 10). Many general statements do not bound n so tightly.
- Coin values are given sorted strictly increasing (c1 < c2 < ... < cn).
- Value bounds are specified: X ≤ 10^5 and coin values ≤ 10^5, so an O(n·X) DP is easily feasible.
- This statement asks only for the minimum number of coins (not the coin combination or the number of ways to make X).
- The input/output format is the usual competitive-programming style (single test, read from stdin, print a single integer).

(Conceptually the problem and standard DP solution are identical aside from the above input/constraint guarantees.)