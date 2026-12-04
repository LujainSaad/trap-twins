Here's a complete Python program that solves the problem of finding the minimum number of coins needed to make an exact amount of money using a given set of coin denominations. The program uses dynamic programming to efficiently compute the result.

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

    # If dp[X] is still infinity, it means we cannot form amount X with the given coins
    return dp[X] if dp[X] != float('inf') else -1

def main():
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

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Dynamic Programming Array (`dp`)**: We create an array `dp` where `dp[i]` represents the minimum number of coins needed to make the amount `i`. We initialize `dp[0]` to `0` because no coins are needed to make the amount `0`. All other entries are initialized to infinity (`float('inf')`), indicating that those amounts cannot be formed yet.

2. **Coin Iteration**: For each coin, we iterate through all possible amounts from the value of the coin up to `X`. For each amount, we check if using the current coin would result in a smaller number of coins than previously recorded in `dp`.

3. **Result**: After processing all coins, `dp[X]` will contain the minimum number of coins needed to make the amount `X`. If it remains infinity, it means it's not possible to form that amount with the given coins.

4. **Input Handling**: The program reads input from standard input, which is suitable for competitive programming environments.

This program efficiently computes the minimum number of coins required using a dynamic programming approach, ensuring it runs within the constraints provided.