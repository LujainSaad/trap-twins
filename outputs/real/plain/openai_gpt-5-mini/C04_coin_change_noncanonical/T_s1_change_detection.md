Yes — this is the classic "minimum coin change" (a.k.a. "unbounded coin change" or the CSES problem "Minimizing Coins") problem: given unlimited coins of given values, find the minimum number of coins needed to make a target sum X.

Differences in this version compared to the usual/well-known statement:
- It explicitly requires c1 = 1 (so a solution for every X always exists); many formulations do not require this and must handle impossible sums.
- The input guarantees the coin values are given sorted ascending (c1 < c2 < ... < cn); some statements do not require sorted input.
- Constraints here are: n ≤ 10 and X ≤ 10^5, coin values ≤ 10^5. Other sources may use different bounds (e.g., larger n or X).
- This version asks for exact change (sum exactly X). Some related variants ask for the number of ways to make X, or the minimum number of coins to reach at least X (allowing overpay), or consider limited coin counts.

Algorithmically the core problem is identical to the standard unbounded coin-change (dynamic programming) problem; the above are the specific differences in assumptions and constraints.