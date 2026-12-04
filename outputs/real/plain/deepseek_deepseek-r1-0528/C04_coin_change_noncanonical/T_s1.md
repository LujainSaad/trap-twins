To solve this problem, we need to determine the minimum number of coins required to make an exact amount \( X \) using given coin denominations. The coin denominations are provided in increasing order, and we have an unlimited supply of each coin. The solution involves dynamic programming to efficiently compute the minimum coins needed for each amount up to \( X \).

### Approach
1. **Problem Analysis**: The problem is a classic coin change problem where we aim to find the minimum number of coins required to form a specific amount \( X \) using given denominations. The key observation here is that we can use dynamic programming to build up the solution by solving smaller subproblems.
2. **Dynamic Programming Setup**: We initialize a DP array `dp` where `dp[i]` represents the minimum number of coins needed to make the amount \( i \). The array is initialized with a large value (indicating that the amount is initially unreachable), except for `dp[0]` which is 0 (no coins needed to make amount 0).
3. **Filling the DP Array**: For each amount from 1 to \( X \), we iterate through each coin denomination. If the coin value is less than or equal to the current amount, we update `dp[i]` by considering the minimum between its current value and `dp[i - coin] + 1` (which means using one coin of the current denomination plus the coins needed for the remaining amount).
4. **Early Termination**: Since the coin denominations are sorted in increasing order, we can break out of the inner loop early once a coin denomination exceeds the current amount \( i \), as subsequent denominations will only be larger and thus irrelevant for \( i \).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    coins = list(map(int, data[2:2+n]))
    coins.sort()
    
    dp = [X + 1] * (X + 1)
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of coin denominations) and \( X \) (target amount). The next \( n \) values are the coin denominations.
2. **Sorting Coins**: The coin denominations are sorted to facilitate early termination in the inner loop when processing each amount.
3. **DP Array Initialization**: The `dp` array is initialized with \( X + 1 \) (a value larger than the maximum possible coins needed) for all positions except `dp[0]`, which is set to 0.
4. **Filling DP Array**: For each amount \( i \) from 1 to \( X \), the algorithm checks each coin denomination. If the coin value is greater than \( i \), the loop breaks early due to the sorted order. Otherwise, it updates `dp[i]` to the minimum of its current value or `dp[i - c] + 1`.
5. **Output Result**: The value `dp[X]` gives the minimum number of coins needed to form the amount \( X \), which is printed as the result.

This approach efficiently computes the solution using dynamic programming, leveraging early termination to optimize the inner loop, making it suitable for the given constraints.