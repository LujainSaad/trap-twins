To solve the problem of finding the minimum number of coins needed to make an exact amount \( X \) using given coin denominations, we can use a dynamic programming approach. This method is efficient and well-suited for problems involving combinations of items to reach a specific total.

Here's a step-by-step breakdown of the approach:

1. **Dynamic Programming Array**: We'll create an array `dp` where `dp[i]` represents the minimum number of coins needed to make the amount \( i \). The size of this array will be \( X + 1 \) to accommodate all amounts from 0 to \( X \).

2. **Initialization**: We'll initialize `dp[0]` to 0 because no coins are needed to make the amount 0. All other entries will be initialized to infinity (or a large number) since we haven't computed them yet.

3. **Filling the DP Array**: For each coin denomination, we'll iterate through all amounts from the coin's value up to \( X \). For each amount, we'll update the `dp` array to reflect the minimum coins needed by considering the current coin.

4. **Result**: The value at `dp[X]` will give us the minimum number of coins needed to make the amount \( X \). If it remains infinity, it means it's not possible to form that amount with the given coins (though in this problem, since \( c1 = 1 \), it should always be possible).

Here's the complete Python program implementing this logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and X
    n, X = map(int, data[0].split())
    
    # Read coin values
    coins = list(map(int, data[1].split()))
    
    # Initialize the dp array
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 coins are needed to make amount 0
    
    # Fill the dp array
    for coin in coins:
        for amount in range(coin, X + 1):
            dp[amount] = min(dp[amount], dp[amount - coin] + 1)
    
    # The answer is in dp[X]
    print(dp[X])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input values for the number of coin types \( n \) and the target amount \( X \).
- We initialize a dynamic programming array `dp` with a size of \( X + 1 \), setting `dp[0]` to 0 and all other values to infinity.
- We iterate through each coin and update the `dp` array for all amounts that can be formed using that coin.
- Finally, we print the minimum number of coins needed to form the amount \( X \), which is stored in `dp[X]`.

### Complexity:
- **Time Complexity**: \( O(n \times X) \), where \( n \) is the number of coin types and \( X \) is the target amount.
- **Space Complexity**: \( O(X) \) for the `dp` array.

This solution efficiently computes the result within the given constraints.