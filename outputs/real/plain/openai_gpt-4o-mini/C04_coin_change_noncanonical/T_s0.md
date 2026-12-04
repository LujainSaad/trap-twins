Here's a complete Python program that solves the "Exact Change" problem using a dynamic programming approach. The program reads the number of coin types and the target amount, then calculates the minimum number of coins needed to make that amount.

```python
def min_coins(n, X, coins):
    # Initialize a list to store the minimum coins needed for each amount from 0 to X
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 coins are needed to make amount 0

    # Iterate over each coin
    for coin in coins:
        # Update the dp array for all amounts that can be reached with this coin
        for amount in range(coin, X + 1):
            dp[amount] = min(dp[amount], dp[amount - coin] + 1)

    # If dp[X] is still infinity, it means we cannot make the amount X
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
1. **Input Handling**: The program reads input from standard input. The first line contains the number of coin types `n` and the target amount `X`. The second line contains the coin values.
  
2. **Dynamic Programming Array**: An array `dp` is initialized where `dp[i]` will hold the minimum number of coins needed to make the amount `i`. It is initialized to infinity for all amounts except `dp[0]`, which is set to 0 (since no coins are needed to make 0).

3. **Coin Processing**: For each coin, the program updates the `dp` array for all amounts that can be formed using that coin. It checks if using the current coin results in a smaller number of coins than previously recorded.

4. **Output**: Finally, the program checks the value of `dp[X]`. If it remains infinity, it means it's impossible to form the amount `X` with the given coins, and it returns -1. Otherwise, it prints the minimum number of coins needed.

### Example Usage:
To run this program, you would typically provide input in the specified format, and it will output the minimum number of coins required to make the amount `X`.