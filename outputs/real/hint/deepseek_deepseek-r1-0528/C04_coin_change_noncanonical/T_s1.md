To solve this problem, we need to determine the minimum number of coins required to make an exact amount \( X \) using coins of given denominations. The coin denominations are provided in increasing order, and we have an unlimited supply of each coin. The solution involves dynamic programming to efficiently compute the minimum coins needed for each amount up to \( X \).

### Approach
1. **Problem Analysis**: The problem is a classic coin change problem where we aim to find the minimum number of coins to make a given amount. The key observation here is that we can use dynamic programming to build up the solution by solving smaller subproblems.
2. **Dynamic Programming Setup**: We initialize a DP array `dp` of size \( X + 1 \) where `dp[i]` represents the minimum number of coins needed to make the amount \( i \). We set `dp[0]` to 0 because no coins are needed to make amount 0. All other entries are initialized to a large number (infinity) to represent that initially, those amounts cannot be formed.
3. **Filling the DP Array**: For each amount from 1 to \( X \), we iterate through each coin denomination. For each coin, if the coin value is less than or equal to the current amount, we update `dp[i]` to be the minimum of its current value or `dp[i - coin] + 1`. This step checks if using the current coin results in a fewer number of coins for the amount \( i \).
4. **Result Extraction**: After processing all amounts, `dp[X]` will contain the minimum number of coins needed to make the amount \( X \). If \( X \) cannot be formed with the given coins (though the problem guarantees it can since \( c1 = 1 \)), we would return -1, but here we assume it's always possible.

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
        for c in coins:
            if c <= amount:
                if dp[amount - c] + 1 < dp[amount]:
                    dp[amount] = dp[amount - c] + 1
    
    print(dp[X])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains \( n \) (number of coin denominations) and \( X \) (target amount). The second line contains the coin denominations.
2. **Initialization**: The DP array `dp` is initialized with a large number (10^9) to represent an initially unreachable state for all amounts except 0, which is set to 0.
3. **DP Array Processing**: For each amount from 1 to \( X \), and for each coin denomination, the algorithm checks if the coin can be used to form the current amount. If so, it updates the DP value for the current amount by considering the minimum coins needed for the amount minus the coin value plus one.
4. **Output Result**: The value `dp[X]` is printed, which holds the minimum number of coins required to form the amount \( X \).

This approach efficiently computes the solution using dynamic programming, leveraging the fact that each subproblem's solution builds upon previously solved smaller subproblems. The time complexity is \( O(n \times X) \), which is feasible given the constraints \( n \leq 10 \) and \( X \leq 10^5 \).