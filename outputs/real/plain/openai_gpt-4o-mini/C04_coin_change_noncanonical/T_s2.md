Here's a complete Python program that solves the "Exact Change" problem using a dynamic programming approach. This program reads the input values, processes them to find the minimum number of coins needed to make the exact amount, and then outputs the result.

```python
def min_coins(n, X, coins):
    # Create a list to store the minimum coins needed for each amount up to X
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 coins are needed to make the amount 0

    # Iterate over each coin
    for coin in coins:
        # Update the dp array for all amounts that can be formed with the current coin
        for amount in range(coin, X + 1):
            dp[amount] = min(dp[amount], dp[amount - coin] + 1)

    # If dp[X] is still infinity, it means we cannot form the amount X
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
1. **Function Definition**: The `min_coins` function takes the number of coin types `n`, the target amount `X`, and a list of coin values `coins`.
2. **Dynamic Programming Array**: We initialize a list `dp` where `dp[i]` will hold the minimum number of coins needed to make the amount `i`. We set `dp[0]` to 0 because no coins are needed to make the amount 0.
3. **Coin Iteration**: For each coin, we iterate through all possible amounts from the coin's value up to `X`. We update the `dp` array to reflect the minimum coins needed for each amount.
4. **Final Result**: After processing all coins, we check `dp[X]`. If it remains infinity, it means it's not possible to form the amount `X` with the given coins; otherwise, we return the value.
5. **Input Handling**: The program reads from standard input, processes the input to extract `n`, `X`, and the list of coins, and then calls the `min_coins` function to get and print the result.

### Usage:
To run this program, you would typically provide input in the specified format, and it will output the minimum number of coins needed to make the exact amount.