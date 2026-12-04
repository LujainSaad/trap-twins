```python
import sys

def min_coins(n, X, coins):
    # Create a list to store the minimum number of coins for each amount from 0 to X
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # We need 0 coins to make 0 amount

    # For each coin value
    for coin in coins:
        # For each amount from the coin value to X
        for i in range(coin, X + 1):
            # Update the minimum number of coins for the current amount
            dp[i] = min(dp[i], dp[i - coin] + 1)

    # Return the minimum number of coins for the amount X
    return dp[X] if dp[X] != float('inf') else -1

def main():
    # Read input from standard input
    n, X = map(int, sys.stdin.readline().split())
    coins = list(map(int, sys.stdin.readline().split()))

    # Calculate and print the minimum number of coins
    print(min_coins(n, X, coins))

if __name__ == "__main__":
    main()
```