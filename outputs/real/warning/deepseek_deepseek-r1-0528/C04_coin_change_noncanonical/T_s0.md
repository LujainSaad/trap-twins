
To solve this problem, we need to determine the minimum number of coins required to make an exact amount \( X \) using coins of given denominations, where each denomination has an unlimited supply. The solution involves dynamic programming to efficiently compute the minimum coins needed for each amount up to \( X \).

### Approach
1. **Problem Analysis**: The problem requires finding the minimum number of coins to form the amount \( X \) using given coin denominations. The key observation here is that the greedy approach (using the largest coins first) does not always yield the optimal solution. For example, with coins [1, 3, 4] and \( X = 6 \), the greedy approach would use 4 + 1 + 1 (3 coins), but the optimal solution is 3 + 3 (2 coins).

2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[i]` represents the minimum number of coins needed to make the amount `i`. Initialize `dp[0]` to 0 (since no coins are needed for amount 0) and all other entries to a large number (indicating initially unreachable amounts).

3. **Filling the DP Array**: For each amount from 1 to \( X \), iterate through each coin denomination. If the coin value is less than or equal to the current amount, update `dp[i]` to the minimum of its current value or `dp[i - c] + 1`, where `c` is the coin value. This step checks if using the current coin results in a fewer number of coins for the amount `i`.

4. **Optimization with Sorting**: Since the coin denominations are given in increasing order, we sort them to ensure we can break early in the inner loop once a coin larger than the current amount is encountered. This optimization reduces unnecessary iterations.

5. **Result Extraction**: After processing all amounts up to \( X \), the value `dp[X]` gives the minimum number of coins needed to form the amount \( X \).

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
2. **Sorting Coins**: The coin denominations are sorted in ascending order to facilitate early termination in the inner loop when coins exceed the current amount.
3. **Dynamic Programming Initialization**: The `dp` array is initialized with a large value (10^9) to represent initially unreachable amounts, except for `dp[0]` which is set to 0.
4. **DP Array Processing**: For each amount from 1 to \( X \), the algorithm checks each coin. If the coin is usable (i.e., its value is ≤ the current amount), it updates the `dp` array by considering the minimum coins needed for the current amount minus the coin value plus one.
5. **Output Result**: The value at `dp[X]` is printed, representing the minimum coins needed to form the amount \( X \).

This approach efficiently computes the solution using dynamic programming, leveraging sorting for optimization, and ensures correctness by systematically evaluating all possible coin combinations for each amount up to \( X \).