To solve this problem, we need to determine the minimum number of coins required to make an exact amount \( X \) using given coin denominations. The coins can be used any number of times, and we have an unlimited supply of each coin. The solution involves dynamic programming to efficiently compute the minimum coins needed for each amount up to \( X \).

### Approach
1. **Problem Analysis**: The problem is a classic coin change problem where we need to find the minimum number of coins to form a given amount \( X \) using coins of specified denominations. The key observation here is that we can use dynamic programming to build up the solution by solving smaller subproblems.
2. **Dynamic Programming Setup**: We initialize a DP array `dp` where `dp[i]` represents the minimum number of coins needed to make the amount \( i \). The array is initialized with a large number (infinity) except for `dp[0]` which is 0 (since no coins are needed to make amount 0).
3. **Filling the DP Array**: For each amount from 1 to \( X \), we iterate through each coin denomination. If the coin value is less than or equal to the current amount, we update `dp[i]` to be the minimum of its current value or `dp[i - coin] + 1` (indicating using one coin of the current denomination plus the coins needed for the remaining amount).
4. **Optimization**: Since the coin denominations are given in sorted order, we can break early in the inner loop once a coin denomination exceeds the current amount, leveraging the sorted order for efficiency.
5. **Result Extraction**: The value `dp[X]` gives the minimum number of coins needed to form the amount \( X \). If it's not possible to form \( X \) (though the problem guarantees it is possible due to the presence of the 1-value coin), we handle it by the initialization.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    coins = list(map(int, data[2:2+n]))
    coins.sort()
    
    dp = [10**9] * (X + 1)
    dp[0] = 0
    
    for i in range(1, X + 1):
        for c in coins:
            if c > i:
                break
            if dp[i] > dp[i - c] + 1:
                dp[i] = dp[i - c] + 1
                
    print(dp[X])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read and parsed into the number of coin denominations \( n \), the target amount \( X \), and the list of coin denominations.
2. **Sorting Coins**: The coin denominations are sorted to facilitate early termination in the inner loop when coins exceed the current amount being processed.
3. **DP Initialization**: The DP array is initialized with a high value (10^9) to represent infinity, except for `dp[0]` which is set to 0.
4. **DP Array Processing**: For each amount from 1 to \( X \), the algorithm checks each coin. If the coin value is less than or equal to the current amount, it updates the DP value for the current amount by considering the use of this coin (i.e., `dp[i - c] + 1`).
5. **Early Termination**: The inner loop breaks early when a coin value exceeds the current amount, leveraging the sorted order for efficiency.
6. **Output Result**: The value `dp[X]` is printed, representing the minimum number of coins needed to form the amount \( X \).

This approach efficiently computes the solution using dynamic programming, leveraging the sorted order of coins for optimization, and ensures correctness by systematically building up solutions for all amounts up to \( X \).