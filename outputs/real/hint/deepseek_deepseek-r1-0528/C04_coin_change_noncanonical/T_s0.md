To solve this problem, we need to find the minimum number of coins required to make an exact amount \( X \) using given coin denominations. The coin denominations are provided in increasing order, and we have an unlimited supply of each coin. The solution involves dynamic programming to efficiently compute the minimum coins needed for each amount up to \( X \).

### Approach
1. **Problem Analysis**: The problem is a classic coin change problem where we aim to find the minimum number of coins required to form a given amount \( X \) using coins of specified denominations. The key observation here is that we can use dynamic programming to build up the solution for smaller amounts and use those solutions to solve for larger amounts.
2. **Dynamic Programming Setup**: We initialize a dynamic programming array `dp` where `dp[i]` represents the minimum number of coins needed to make the amount \( i \). The size of this array is \( X + 1 \) (from 0 to \( X \)).
3. **Initialization**: The base case is `dp[0] = 0` because no coins are needed to make amount 0. For all other amounts, we initialize `dp[i]` to a large number (indicating initially that the amount cannot be formed).
4. **Filling the DP Array**: For each amount from 1 to \( X \), we iterate through each coin denomination. If the coin value is less than or equal to the current amount, we update `dp[i]` to be the minimum of its current value or `1 + dp[i - coin]`. This step checks if using the current coin reduces the number of coins needed for the amount \( i \).
5. **Result Extraction**: After processing all amounts, `dp[X]` will contain the minimum number of coins needed to form the amount \( X \). If \( X \) cannot be formed (though the problem guarantees it can since \( c1 = 1 \)), we would handle it, but here it's not necessary.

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
1. **Reading Input**: The input is read from standard input. The first line contains the number of coin denominations \( n \) and the target amount \( X \). The second line contains the coin denominations.
2. **Initialization**: The `dp` array is initialized with a large number (10^9) to represent an initially unreachable state for all amounts except 0, which is set to 0.
3. **DP Array Processing**: For each amount from 1 to \( X \), the algorithm checks each coin denomination. If the coin value is less than or equal to the current amount, it checks whether using this coin results in a fewer number of coins compared to the current value in `dp[amount]`.
4. **Output Result**: After processing all amounts, the value at `dp[X]` is printed, which is the minimum number of coins needed to form the amount \( X \).

This approach efficiently computes the solution using dynamic programming, leveraging the fact that each subproblem (smaller amount) is solved only once, leading to an optimal solution for the given constraints.