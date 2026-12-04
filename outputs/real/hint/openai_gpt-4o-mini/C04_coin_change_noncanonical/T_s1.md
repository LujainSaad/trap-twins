Here's a complete Python program that solves the "Exact Change" problem using dynamic programming. The program reads the number of coin types and the target amount, then computes the minimum number of coins needed to make that amount.

```python
def min_coins(n, X, coins):
    # Create a list to store the minimum coins needed for each amount from 0 to X
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 coins are needed to make the amount 0

    # Iterate through each coin
    for coin in coins:
        # Update the dp array for all amounts that can be reached with the current coin
        for amount in range(coin, X + 1):
            dp[amount] = min(dp[amount], dp[amount - coin] + 1)

    # If dp[X] is still infinity, it means we cannot make that amount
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

### Explanation:
1. **Dynamic Programming Array (`dp`)**: We create an array `dp` where `dp[i]` represents the minimum number of coins needed to make the amount `i`. We initialize `dp[0]` to `0` because no coins are needed to make the amount `0`, and all other entries are initialized to infinity (`float('inf')`).

2. **Coin Iteration**: For each coin, we iterate through all possible amounts from the coin value up to `X`. For each amount, we update the `dp` array to reflect the minimum coins needed by considering the current coin.

3. **Final Result**: After processing all coins, `dp[X]` will contain the minimum number of coins needed to make the amount `X`. If it remains infinity, it means it's not possible to form that amount with the given coins.

### Input/Output:
- The program reads from standard input, so you can provide input in the specified format directly when running the program.
- The output is the minimum number of coins needed, printed directly to standard output.