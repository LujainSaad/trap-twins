To solve this problem, we need to determine the minimum number of coins required to make an exact amount \( X \) using given coin denominations. The coin denominations are provided in ascending order, and the smallest coin is always 1, ensuring that it's possible to make any amount \( X \).

### Approach
1. **Problem Analysis**: The problem is a classic example of the coin change problem where we need to find the minimum number of coins to make a given amount. The solution involves dynamic programming to efficiently compute the solution by breaking down the problem into smaller subproblems.
2. **Dynamic Programming Setup**: We initialize a DP array `dp` where `dp[i]` represents the minimum number of coins needed to make the amount `i`. The array is initialized with a large number (infinity) for all positions except `dp[0]`, which is set to 0 because no coins are needed to make amount 0.
3. **Filling the DP Array**: For each amount from 1 to \( X \), we iterate through each coin denomination. If the coin value is less than or equal to the current amount, we update `dp[i]` to be the minimum of its current value or `dp[i - coin] + 1`, where `coin` is the current denomination.
4. **Result Extraction**: After processing all amounts up to \( X \), the value at `dp[X]` gives the minimum number of coins needed to make the amount \( X \).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    coins = list(map(int, data[2:2+n]))
    
    dp = [float('inf')] * (X + 1)
    dp[0] = 0
    
    for i in range(1, X + 1):
        for coin in coins:
            if coin <= i:
                if dp[i - coin] + 1 < dp[i]:
                    dp[i] = dp[i - coin] + 1
    
    print(dp[X])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the number of coin denominations \( n \) and the target amount \( X \). The second line contains the coin denominations.
2. **Initialization**: A DP array `dp` of size \( X + 1 \) is initialized with infinity to represent that initially, all amounts are unreachable. The base case `dp[0] = 0` is set because zero coins are needed to make amount 0.
3. **DP Array Processing**: For each amount from 1 to \( X \), and for each coin denomination, if the coin value is less than or equal to the current amount, the algorithm checks if using this coin results in a smaller number of coins than previously recorded. If so, it updates the DP array.
4. **Output Result**: After processing all amounts, the value at `dp[X]` is printed, representing the minimum number of coins needed to make the amount \( X \).

This approach efficiently computes the solution using dynamic programming, leveraging the fact that each subproblem's solution builds upon previously solved subproblems, ensuring optimality and correctness. The time complexity is \( O(n \times X) \), which is feasible given the constraints \( n \leq 10 \) and \( X \leq 10^5 \).