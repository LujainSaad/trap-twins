Yes, this problem matches the well-known "Coin Change Problem," which is a classic problem in computer science and dynamic programming.

### Similarities:
- Both problems involve determining the minimum number of coins needed to make a specific amount of money.
- Both problems allow for an unlimited supply of each coin denomination.
- The goal is to find the minimum number of coins that sum up to a target value.

### Differences:
1. **Input Constraints**:
   - In this specific version, it is explicitly stated that the smallest coin value is always 1 (`c1 = 1`). This guarantees that any amount can be formed, which is not always the case in the general coin change problem where coin denominations may not include 1.
   - The problem specifies that the coin values are strictly increasing and that the maximum value for `X` is \(10^5\), which may not be explicitly stated in all variations of the coin change problem.

2. **Output Requirement**:
   - This version requires the output to be the minimum number of coins needed, while some variations of the coin change problem may ask for the number of ways to make the amount or may not specify the minimum.

3. **Guaranteed Solution**:
   - Since one of the coins is always 1, it guarantees that a solution exists for any non-negative target amount `X`. In contrast, in the general coin change problem, there may be cases where it is impossible to form the target amount with the given denominations.

These differences make this version of the coin change problem slightly more constrained and easier to solve, as it guarantees that a solution exists for any valid input.