To solve the problem of finding the minimum number of coins needed to pay exactly X using given coin denominations, we can utilize a greedy algorithm. The greedy approach is suitable here because the coin denominations are structured such that each denomination divides the next, which ensures that using the largest denomination possible will always lead to an optimal solution.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the number of coin types `n`, the target amount `X`, and the list of coin denominations.
2. **Greedy Coin Selection**: Starting from the largest denomination, we will determine how many coins of that denomination can fit into the remaining amount. We will subtract the value of these coins from the total and move to the next smaller denomination.
3. **Count Coins**: We will keep a count of the total number of coins used until we reach the target amount `X`.

The following Python code implements this approach:

```python
def min_coins(n, X, coins):
    count = 0
    remaining_amount = X
    
    # Start from the largest coin and work downwards
    for coin in reversed(coins):
        if remaining_amount == 0:
            break
        # Use as many of this coin as possible
        num_coins = remaining_amount // coin
        count += num_coins
        remaining_amount -= num_coins * coin
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and X
    n, X = map(int, data[0].split())
    # Read the coin denominations
    coins = list(map(int, data[1].split()))
    
    # Calculate the minimum number of coins
    result = min_coins(n, X, coins)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
- The `min_coins` function takes the number of coin types `n`, the target amount `X`, and a list of coin denominations `coins`.
- It initializes a counter `count` to keep track of the total number of coins used and a variable `remaining_amount` to track how much of `X` is left to be paid.
- The loop iterates over the coin denominations in reverse order (from largest to smallest). For each coin, it calculates how many of that coin can be used (`num_coins`) and updates the `remaining_amount` accordingly.
- Finally, the function returns the total count of coins used.
- The main part of the program reads input, calls the `min_coins` function, and prints the result.

This solution efficiently computes the minimum number of coins needed to make the exact amount `X` using the given denominations.