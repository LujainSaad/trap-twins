
To solve this problem, we need to determine the minimum number of coins required to make an exact amount \( X \) using given coin denominations. The coin denominations are provided in increasing order, and there is an unlimited supply of each coin. The solution involves dynamic programming to efficiently compute the minimum coins needed for each amount up to \( X \).

### Approach
1. **Problem Analysis**: The problem is a classic coin change problem where we aim to find the minimum number of coins required to form a specific amount \( X \) using given denominations. The key observation here is that we can use dynamic programming to build up the solution by solving smaller subproblems.
2. **Dynamic Programming Setup**: We initialize a DP array `dp` of size \( X + 1 \), where `dp[i]` represents the minimum number of coins needed to make the amount \( i \). The initial value for `dp[0]` is 0 (since no coins are needed to make amount 0), and all other values are set to a large number (indicating initially unreachable amounts).
3. **Filling the DP Array**: For each amount from 1 to \( X \), and for each coin denomination, if the coin value is less than or equal to the current amount, we update `dp[i]` to be the minimum of its current value or `dp[i - coin] + 1`. This step checks if using the current coin results in a fewer number of coins for the amount \( i \).
4. **Result Extraction**: After processing all amounts, `dp[X]` will contain the minimum number of coins needed to make the amount \( X \).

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
1. **Reading Input**: The input is read from standard input, where the first line contains the number of coin denominations \( n \) and the target amount \( X \). The second line lists the coin denominations.
2. **Initialization**: The DP array `dp` is initialized with a large value (10^9) to represent infinity, except for `dp[0]` which is set to 0 (base case: zero coins needed for zero amount).
3. **DP Array Processing**: For each amount from 1 to \( X \), the algorithm checks each coin denomination. If the coin value is less than or equal to the current amount, it updates `dp[amount]` by considering the minimum coins required for the amount minus the coin value plus one.
4. **Output Result**: The value at `dp[X]` is printed, which is the minimum number of coins needed to make the amount \( X \).

This approach efficiently computes the solution using dynamic programming, leveraging the fact that each subproblem's solution builds upon previously solved smaller subproblems. The time complexity is \( O(n \times X) \), which is feasible given the constraints.