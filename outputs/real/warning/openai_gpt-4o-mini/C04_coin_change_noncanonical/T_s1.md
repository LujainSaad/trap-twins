To solve the problem of finding the minimum number of coins needed to make an exact amount \( X \) using given coin denominations, we can utilize a dynamic programming approach. This method is efficient and well-suited for problems involving combinations of items (in this case, coins) to achieve a specific target.

Here's a step-by-step breakdown of the approach:

1. **Dynamic Programming Array**: We'll create an array `dp` where `dp[i]` will represent the minimum number of coins needed to make the amount \( i \). The size of this array will be \( X + 1 \) to accommodate all amounts from 0 to \( X \).

2. **Initialization**: We initialize `dp[0]` to 0 because no coins are needed to make the amount 0. For all other amounts, we initialize them to infinity (or a large number) since we haven't computed them yet.

3. **Filling the DP Array**: For each coin, we iterate through all amounts from the coin's value up to \( X \). For each amount, we check if using the current coin would result in a smaller number of coins than previously recorded in `dp`.

4. **Result**: After processing all coins, the value at `dp[X]` will give us the minimum number of coins needed to make the amount \( X \). If `dp[X]` remains infinity, it means it's not possible to form that amount with the given coins.

Here's the complete Python program implementing this logic:

```python
def min_coins(n, X, coins):
    # Initialize the dp array with a large number
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 coins needed to make amount 0

    # Fill the dp array
    for coin in coins:
        for amount in range(coin, X + 1):
            if dp[amount - coin] != float('inf'):
                dp[amount] = min(dp[amount], dp[amount - coin] + 1)

    # The answer is in dp[X]
    return dp[X] if dp[X] != float('inf') else -1  # Return -1 if X cannot be formed

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

# First line contains n and X
n, X = map(int, data[0].split())
# Second line contains the coin values
coins = list(map(int, data[1].split()))

# Get the minimum number of coins
result = min_coins(n, X, coins)

# Print the result
print(result)
```

### Explanation of the Code:
- We define a function `min_coins` that takes the number of coin types `n`, the target amount `X`, and the list of coin values `coins`.
- We initialize the `dp` array and set the base case.
- We iterate through each coin and update the `dp` array for all possible amounts.
- Finally, we check the value of `dp[X]` to determine the minimum number of coins needed and print the result.

### Complexity:
- **Time Complexity**: \( O(n \times X) \) where \( n \) is the number of coin types and \( X \) is the target amount.
- **Space Complexity**: \( O(X) \) for the `dp` array.

This approach efficiently computes the minimum number of coins needed to make the exact amount \( X \) using the given denominations.