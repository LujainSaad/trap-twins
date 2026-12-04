```python
import sys

def min_coins(n, X, coins):
    """
    Calculate the minimum number of coins needed to pay exactly X.

    Args:
    n (int): The number of coin values.
    X (int): The amount to pay.
    coins (list): A list of coin values.

    Returns:
    int: The minimum number of coins needed.
    """
    # Create a list to store the minimum number of coins for each amount from 0 to X
    min_coins = [float('inf')] * (X + 1)
    min_coins[0] = 0  # We need 0 coins to pay 0

    # For each coin value
    for coin in coins:
        # For each amount from the coin value to X
        for i in range(coin, X + 1):
            # Update the minimum number of coins for the current amount
            min_coins[i] = min(min_coins[i], min_coins[i - coin] + 1)

    # Return the minimum number of coins for the amount X
    return min_coins[X] if min_coins[X] != float('inf') else -1

def main():
    # Read the input
    n, X = map(int, sys.stdin.readline().split())
    coins = list(map(int, sys.stdin.readline().split()))

    # Calculate and print the minimum number of coins
    print(min_coins(n, X, coins))

if __name__ == "__main__":
    main()
```