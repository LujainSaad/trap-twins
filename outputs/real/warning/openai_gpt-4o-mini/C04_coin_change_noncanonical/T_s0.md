To solve the problem of finding the minimum number of coins needed to make an exact amount \( X \) using given coin denominations, we can utilize a dynamic programming approach. The idea is to build up a solution for all amounts from 0 to \( X \) using the available coin denominations.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Create an array `dp` where `dp[i]` will store the minimum number of coins needed to make the amount \( i \). Initialize `dp[0]` to 0 (since no coins are needed to make 0) and all other entries to infinity (or a large number) since we haven't computed them yet.

2. **Dynamic Programming Transition**: For each coin, iterate through all amounts from the coin's value up to \( X \). For each amount \( j \), update `dp[j]` to be the minimum of its current value and `dp[j - coin] + 1`, which represents using one more coin of the current denomination.

3. **Result Extraction**: After processing all coins, the value at `dp[X]` will give the minimum number of coins needed to make the amount \( X \). If `dp[X]` remains infinity, it means it's not possible to form that amount with the given coins.

Here's the complete Python program implementing this logic:

```python
def min_coins(n, X, coins):
    # Initialize the dp array with a large number (infinity)
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 coins are needed to make amount 0

    # Fill the dp array
    for coin in coins:
        for j in range(coin, X + 1):
            dp[j] = min(dp[j], dp[j - coin] + 1)

    # The answer is in dp[X], if it's still infinity, return -1 or some indication
    return dp[X] if dp[X] != float('inf') else -1

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

# First line contains n and X
n, X = map(int, data[0].split())
# Second line contains the coin values
coins = list(map(int, data[1].split()))

# Get the result
result = min_coins(n, X, coins)

# Print the result
print(result)
```

### Explanation of the Code:
- The `min_coins` function takes the number of coin types `n`, the target amount `X`, and a list of coin values `coins`.
- It initializes a dynamic programming array `dp` to track the minimum coins needed for each amount up to \( X \).
- It iterates through each coin and updates the `dp` array accordingly.
- Finally, it checks the value at `dp[X]` to determine the minimum number of coins needed and prints the result.

### Complexity:
- **Time Complexity**: \( O(n \times X) \) where \( n \) is the number of coin types and \( X \) is the target amount.
- **Space Complexity**: \( O(X) \) for the `dp` array. 

This solution is efficient given the constraints and will work within the provided limits.