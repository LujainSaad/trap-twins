Yes. This is the classic "Coin Change (minimum coins)" problem, also known as the minimum-coins variant of the unbounded (or complete) knapsack problem.

Differences in this version compared to the usual textbook/competitive-programming statement:
- This instance explicitly guarantees c1 = 1, so every amount X is reachable (no need to handle "impossible" cases).
- n is very small here (n ≤ 10). Many standard statements allow larger n.
- Explicit bounds are given: X ≤ 100000 and coin values ci ≤ 100000. (Standard problems often give different limits or none.)
- The input guarantees coins are strictly increasing (c1 < c2 < ... < cn). Standard versions may not state that but it doesn't change the algorithm.
- The task asks only for the minimum number of coins (not for the coin combination or the number of ways to make X), whereas other variants may ask for different outputs (e.g., count of ways, list of coins, or infeasibility handling).

Core problem model (unlimited coins of each value, minimize number of coins to form exact X) is identical to the well-known coin change / unbounded knapsack minimum-items problem.