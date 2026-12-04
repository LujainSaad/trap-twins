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
    # Initialize a list to store the minimum number of coins for each amount
    min_coins = [float('inf')] * (X + 1)
    min_coins[0] = 0  # We need 0 coins to pay 0 amount

    # Calculate the minimum number of coins for each amount
    for i in range(1, X + 1):
        for coin in coins:
            if i >= coin:
                min_coins[i] = min(min_coins[i], min_coins[i - coin] + 1)

    return min_coins[X]

def main():
    # Read input from standard input
    n, X = map(int, input().split())
    coins = list(map(int, input().split()))

    # Calculate and print the minimum number of coins
    print(min_coins(n, X, coins))

if __name__ == "__main__":
    main()
```