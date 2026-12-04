Here's a complete Python 3 program that solves the "Exact Change" problem as described. The program uses dynamic programming to find the minimum number of coins needed to make the exact amount `X` using the given coin denominations.

```python
def min_coins(n, X, coins):
    # Initialize a list to store the minimum coins needed for each amount up to X
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 coins are needed to make amount 0

    # Iterate over each coin
    for coin in coins:
        # Update the dp array for each amount that can be formed with the current coin
        for amount in range(coin, X + 1):
            dp[amount] = min(dp[amount], dp[amount - coin] + 1)

    # The answer is in dp[X], if it is still infinity, it means we cannot form that amount
    return dp[X] if dp[X] != float('inf') else -1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and X
    n, X = map(int, data[0].split())
    # Read the coin values
    coins = list(map(int, data[1].split()))
    
    # Get the minimum number of coins needed
    result = min_coins(n, X, coins)
    
    # Print the result
    print(result)
```

### Explanation of the Code:

1. **Input Reading**: The program reads the input directly from standard input. It expects the first line to contain `n` (number of coin types) and `X` (the target amount). The second line contains the coin values.

2. **Dynamic Programming Array**: The `dp` array is initialized to store the minimum number of coins needed for each amount from `0` to `X`. Initially, `dp[0]` is set to `0` because no coins are needed to make the amount `0`. All other entries are initialized to infinity (`float('inf')`), indicating that those amounts cannot be formed yet.

3. **Coin Processing**: For each coin, the program updates the `dp` array. For each possible amount that can be formed using the current coin, it checks if using the coin results in a smaller number of coins than previously recorded.

4. **Result Output**: Finally, the program checks the value of `dp[X]`. If it remains infinity, it means that the amount `X` cannot be formed with the given coins, and it returns `-1`. Otherwise, it prints the minimum number of coins needed.

### Example Usage:
To run the program, you can provide input in the specified format. For example:
```
3 6
1 3 4
```
The output will be:
```
2
```
This indicates that the minimum number of coins needed to make `6` using the denominations `1`, `3`, and `4` is `2` (using two `3` coins).