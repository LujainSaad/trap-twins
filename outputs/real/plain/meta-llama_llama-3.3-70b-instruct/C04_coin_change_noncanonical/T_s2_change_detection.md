Yes, this problem matches the well-known "Coin Change Problem" or "Change-Making Problem". 

Here are the differences between this version and the well-known one:

1. **Unlimited coins**: In the well-known version, the number of coins of each denomination is often limited. In this version, there are unlimited coins of every value.
2. **No "no solution" case**: In the well-known version, it's possible that it's not possible to make the exact change with the given coins. In this version, since `c1 = 1`, it's always possible to make the exact change (by using only coins of denomination 1).
3. **Specific input format**: The input format in this version is more specific, with the number of coin values and the target amount on the first line, and the coin values on the second line.
4. **No option to return the actual coins used**: In some versions of the Coin Change Problem, the goal is to return the actual coins used to make the change, not just the minimum number of coins. In this version, the goal is only to return the minimum number of coins.