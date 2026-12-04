Yes, this problem matches the well-known **Coin Change Problem** (specifically the minimum coins variant). 

### Key Differences in This Version:
1. **Guaranteed Coin Value of 1**:  
   The smallest coin denomination `c1` is always 1, ensuring that every amount `X` can be formed (no need to handle impossible cases).

2. **Strictly Increasing Denominations**:  
   Input coin denominations are guaranteed to be in strictly increasing order (`c1 < c2 < ... < cn`), allowing early termination during processing.

3. **Constraints**:  
   - Small `n` (up to 10 coin types)  
   - Moderate `X` (up to 100,000)  
   This makes a DP approach feasible with O(nX) complexity.

### Solution Code:
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    coins = list(map(int, data[2:2+n]))
    
    dp = [X + 1] * (X + 1)
    dp[0] = 0
    
    for amount in range(1, X + 1):
        for c in coins:
            if c > amount:
                break
            if dp[amount] > dp[amount - c] + 1:
                dp[amount] = dp[amount - c] + 1
                
    print(dp[X])

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Reading Input**:  
   The first line gives `n` (number of coin types) and `X` (target amount). The second line lists coin denominations.

2. **DP Initialization**:  
   - `dp[i]` stores the minimum coins needed for amount `i`.
   - Initialize `dp[0] = 0` (0 coins for amount 0) and other values to `X + 1` (an unattainable upper bound).

3. **Filling DP Array**:  
   - For each amount from `1` to `X`:
     - For each coin (in increasing order):
       - If the coin value exceeds the current amount, break early (coins are sorted).
       - Otherwise, update `dp[amount]` by considering `dp[amount - coin] + 1`.

4. **Output Result**:  
   The value `dp[X]` gives the minimum coins needed for amount `X`.

The solution efficiently leverages the problem constraints (sorted coins with `c1 = 1`) to compute the result in O(nX) time.