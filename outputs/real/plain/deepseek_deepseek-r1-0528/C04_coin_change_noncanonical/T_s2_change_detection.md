This problem is indeed a well-known classic: the **Coin Change Problem** (specifically, the minimum number of coins variant).

### Key Differences from the Classic Version:
1. **Guaranteed Coin of Value 1**:  
   The problem explicitly states that the smallest coin value \( c_1 = 1 \). This ensures that every amount \( X \) can be formed exactly, eliminating the need to handle cases where no solution exists. In the classic problem, coin denominations may not include 1, requiring additional checks for feasibility.

2. **Input Constraints**:  
   - \( n \) (number of coin denominations) is small (\( 1 \leq n \leq 10 \)).  
   - \( X \) (target amount) is moderate (\( 1 \leq X \leq 10^5 \)).  
   These constraints allow an \( O(n \times X) \) dynamic programming solution to be efficient, whereas the classic problem might have broader constraints requiring more optimized approaches.

3. **Strictly Increasing Denominations**:  
   The input guarantees coins are sorted in increasing order (\( c_1 < c_2 < \dots < c_n \)). The classic problem may not enforce sorted input, requiring explicit sorting if order matters for the solution.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    coins = list(map(int, data[2:2+n]))
    
    dp = [10**9] * (X + 1)
    dp[0] = 0
    
    for amount in range(1, X + 1):
        for coin in coins:
            if coin <= amount:
                if dp[amount - coin] + 1 < dp[amount]:
                    dp[amount] = dp[amount - coin] + 1
    
    print(dp[X])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line provides \( n \) (number of coins) and \( X \) (target amount). The second line lists coin denominations.
2. **DP Initialization**: 
   - `dp[0] = 0` (0 coins needed for amount 0).
   - All other `dp[i]` initialized to a large value (\( 10^9 \)), representing "impossible" until proven otherwise.
3. **DP Array Processing**:
   - For each amount from 1 to \( X \), check each coin.
   - If the coin value is ≤ current amount, update `dp[amount]` to the minimum between its current value and `dp[amount - coin] + 1`.
4. **Output**: `dp[X]` holds the minimum coins needed for \( X \), leveraging the guarantee that \( c_1 = 1 \) ensures a solution exists.