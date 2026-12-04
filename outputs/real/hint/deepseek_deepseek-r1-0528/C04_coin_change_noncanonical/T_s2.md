To solve this problem, we need to find the minimum number of coins required to make an exact amount \( X \) using coins of given denominations, where each coin can be used any number of times. The coin denominations are provided in increasing order, and the first denomination is always 1, ensuring that any amount \( X \) can be formed.

### Approach
1. **Problem Analysis**: The problem is a classic example of the unbounded knapsack problem, where we need to minimize the number of coins used to form a given amount \( X \). The coin denominations are unlimited, and we can use any coin multiple times.
2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[i]` represents the minimum number of coins needed to make the amount \( i \). Initialize `dp[0]` to 0 (since no coins are needed to make amount 0) and all other entries to a large number (initially set to \( X + 1 \), which is more than the maximum possible coins needed).
3. **Filling the DP Array**: For each amount from 1 to \( X \), iterate through each coin denomination. If the coin value is less than or equal to the current amount, update `dp[i]` to be the minimum of its current value or `dp[i - coin] + 1` (which means using one coin of the current denomination and the minimum coins needed for the remaining amount).
4. **Early Termination**: Since the coin denominations are sorted in increasing order, we can break out of the inner loop early once a coin denomination exceeds the current amount \( i \), optimizing the solution slightly.
5. **Result Extraction**: The value `dp[X]` will contain the minimum number of coins needed to form the amount \( X \).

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
    
    for i in range(1, X + 1):
        for c in coins:
            if c > i:
                break
            dp[i] = min(dp[i], dp[i - c] + 1)
    
    print(dp[X])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the number of coin denominations \( n \), the target amount \( X \), and the list of coin denominations.
2. **Initialization**: The `dp` array is initialized with a large value (10^9) to represent an initially unreachable state for all amounts except 0, which is set to 0 (no coins needed for amount 0).
3. **Dynamic Programming Processing**: For each amount \( i \) from 1 to \( X \), the algorithm checks each coin denomination. If the coin value is less than or equal to \( i \), it updates `dp[i]` to the minimum of its current value or `dp[i - c] + 1` (indicating the use of one coin of denomination `c` and the solution for the remaining amount \( i - c \)).
4. **Early Termination**: The inner loop breaks early when a coin denomination exceeds the current amount \( i \), leveraging the sorted order of coins to optimize the solution.
5. **Output Result**: After processing all amounts, the value `dp[X]` holds the minimum number of coins needed to form the amount \( X \), which is printed as the result.

This approach efficiently computes the solution using dynamic programming, leveraging the properties of the coin denominations to optimize the process. The complexity is \( O(n \times X) \), which is feasible given the constraints \( n \leq 10 \) and \( X \leq 10^5 \).