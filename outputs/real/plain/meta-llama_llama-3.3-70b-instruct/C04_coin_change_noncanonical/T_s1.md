```python
import sys

def min_coins(n, X, coins):
    # Create a list to store the minimum number of coins for each amount from 0 to X
    min_coins = [float('inf')] * (X + 1)
    min_coins[0] = 0  # We need 0 coins to make 0 amount

    # For each coin value
    for coin in coins:
        # For each amount from the coin value to X
        for i in range(coin, X + 1):
            # Update the minimum number of coins for the current amount
            min_coins[i] = min(min_coins[i], min_coins[i - coin] + 1)

    # Return the minimum number of coins for the amount X
    return min_coins[X]

# Read input from standard input
n, X = map(int, input().split())
coins = list(map(int, input().split()))

# Calculate and print the minimum number of coins
print(min_coins(n, X, coins))
```