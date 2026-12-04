
To solve this problem, we need to determine the minimum number of coins required to make an exact amount \( X \) using coins of given denominations. The coin denominations are provided in ascending order, with the smallest coin always being 1, ensuring that it's always possible to form the amount \( X \).

### Approach
1. **Problem Analysis**: The problem is a classic example of the coin change problem, where we aim to find the minimum number of coins needed to make a specific amount. Given the constraints (with \( X \) up to \( 10^5 \) and \( n \) up to 10), a dynamic programming approach is efficient and feasible.
2. **Dynamic Programming Setup**: We use a 1D array `dp` where `dp[i]` represents the minimum number of coins needed to make the amount \( i \). Initialize `dp[0]` to 0 (since no coins are needed to make amount 0) and all other entries to a large number (indicating initially unreachable states).
3. **Filling the DP Array**: For each amount from 1 to \( X \), iterate through each coin denomination. For each coin, if the coin value is less than or equal to the current amount, update `dp[i]` to be the minimum of its current value or `dp[i - coin] + 1` (indicating the use of one coin of the current denomination plus the coins needed for the remaining amount).
4. **Result Extraction**: The value `dp[X]` will contain the minimum number of coins needed to make the amount \( X \).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    coins = list(map(int, data[2:2+n]))
    
    dp = [10**6] * (X + 1)
    dp[0] = 0
    
    for amount in range(1, X + 1):
        for c in coins:
            if c <= amount:
                if dp[amount - c] + 1 < dp[amount]:
                    dp[amount] = dp[amount - c] + 1
    
    print(dp[X])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of coin denominations) and \( X \) (target amount). The subsequent values are the coin denominations.
2. **Initialization**: The `dp` array is initialized with a large number (indicating that initially, most amounts are unreachable) except for `dp[0]` which is set to 0 (base case: zero coins needed for zero amount).
3. **DP Array Processing**: For each amount from 1 to \( X \), the algorithm checks each coin denomination. If the coin value is less than or equal to the current amount, it checks if using this coin results in a fewer number of coins than previously recorded.
4. **Output Result**: After processing all amounts, `dp[X]` holds the minimum number of coins needed to form \( X \), which is printed as the result.

This approach efficiently computes the solution using dynamic programming, leveraging the fact that each subproblem (smaller amount) can be solved independently and combined to solve the larger problem. The complexity is \( O(n \times X) \), which is optimal for the given constraints.