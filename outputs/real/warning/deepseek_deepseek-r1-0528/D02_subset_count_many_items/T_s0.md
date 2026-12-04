To solve this problem, we need to count the number of subsets of the given integers that sum up to exactly a target value \( S \). The solution involves using dynamic programming to efficiently compute the number of valid subsets without resorting to brute-force methods, which would be computationally infeasible for larger inputs.

### Approach
1. **Problem Analysis**: The problem requires counting subsets of indices from a list of positive integers such that the sum of the elements in each subset equals \( S \). Given the constraints (1 ≤ n ≤ 100 and 1 ≤ S ≤ 10^5), a brute-force approach checking all possible subsets (which would be \( 2^n \)) is impractical. Instead, we use dynamic programming to solve this efficiently.

2. **Dynamic Programming Setup**: We use a 1D array `dp` where `dp[j]` represents the number of ways to achieve the sum \( j \) using the elements processed so far. The array is initialized with `dp[0] = 1` (the empty subset sums to 0) and all other entries set to 0.

3. **Processing Elements**: For each number in the input list, we update the `dp` array in reverse order (from \( S \) down to the current number). This ensures that each element is only considered once in the subset sum calculation, adhering to the 0-1 knapsack principle.

4. **Modulo Operation**: Since the result can be very large, we take modulo \( 10^9 + 7 \) at each update step to prevent integer overflow and ensure the result fits within standard data types.

### Solution Code
```python
mod = 10**9 + 7

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    S = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    dp = [0] * (S + 1)
    dp[0] = 1
    
    for num in arr:
        for j in range(S, num - 1, -1):
            dp[j] = (dp[j] + dp[j - num]) % mod
    
    print(dp[S] % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The `dp` array is initialized to store the number of ways to achieve each sum from 0 to \( S \). Initially, `dp[0]` is set to 1 because there is exactly one way to achieve a sum of 0 (the empty subset).

2. **Processing Each Number**: For each number in the input list, the algorithm updates the `dp` array in reverse order. This reverse iteration ensures that each number is only used once in the current subset being considered. Specifically, for each number `num`, the algorithm updates `dp[j]` by adding the value of `dp[j - num]` (the number of ways to form the sum \( j - num \) without including `num`).

3. **Modulo Handling**: After each update, the result is taken modulo \( 10^9 + 7 \) to manage large numbers and prevent overflow.

4. **Result Extraction**: After processing all numbers, the value `dp[S]` contains the number of subsets that sum exactly to \( S \), which is printed as the result.

This approach efficiently computes the solution using dynamic programming, leveraging the 0-1 knapsack technique to handle each element exactly once, and processes the sums in reverse to avoid overcounting. The complexity is \( O(n \times S) \), which is feasible given the problem constraints.