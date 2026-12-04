Yes, this problem matches the well-known "Coin Change Problem" or "Change-Making Problem". 

Here's what is different in this version compared to the well-known one:

1. **Unlimited coins**: In the classic Coin Change Problem, each coin type has a limited number of coins. In this version, there are unlimited coins of every value.
2. **Guaranteed solution**: Since the smallest coin value is 1, there is always a solution to make the exact change. In the classic problem, it's possible that no combination of coins can sum up to the target amount.
3. **No need to consider the "no solution" case**: Due to the guaranteed solution, the algorithm doesn't need to handle the case where no combination of coins can make the exact change.

These differences simplify the problem and allow for a more straightforward dynamic programming solution.