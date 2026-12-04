To solve this problem, we need to count the number of subsets of indices from a given list of integers such that the sum of the elements in the subset equals exactly a target value \( S \). The solution should efficiently compute this count modulo \( 10^9 + 7 \).

### Approach
1. **Problem Analysis**: The problem is a variation of the classic subset sum problem, where we need to find the number of subsets that sum to a specific target. Given the constraints (n ≤ 100 and S ≤ 10^5), a brute-force approach is infeasible due to the exponential time complexity. Instead, we use dynamic programming (DP) to efficiently compute the solution.

2. **Dynamic Programming Setup**: We use a DP array `dp` where `dp[s]` represents the number of ways to achieve the sum `s` using the elements processed so far. The array is initialized with `dp[0] = 1` (the empty subset sums to 0) and all other entries set to 0.

3. **DP Array Update**: For each number in the input array, we update the DP array in reverse order (from \( S \) down to the current number). This ensures that each number is only considered once in the subset sum calculation, preventing multiple uses of the same element. Specifically, for each number `num`, we iterate from \( S \) down to `num`, updating `dp[s]` by adding `dp[s - num]` to it. This step effectively counts the new subsets formed by including the current number.

4. **Modulo Operation**: Since the result can be very large, all updates are performed modulo \( 10^9 + 7 \) to keep the numbers manageable and avoid overflow.

5. **Result Extraction**: After processing all numbers, the value `dp[S]` gives the number of subsets that sum exactly to \( S \), which is printed as the result.

### Solution Code
```python
mod = 10**9 + 7

def main():
    import sys
    input = sys.stdin.read().split()
    n = int(input[0])
    S = int(input[1])
    arr = list(map(int, input[2:2+n]))
    
    dp = [0] * (S + 1)
    dp[0] = 1
    
    for num in arr:
        for s in range(S, num - 1, -1):
            dp[s] = (dp[s] + dp[s - num]) % mod
    
    print(dp[S] % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The `dp` array is initialized to store the number of ways to achieve each sum from 0 to \( S \). Initially, `dp[0]` is set to 1 because there is one way to achieve a sum of 0 (the empty subset).

2. **Processing Elements**: For each number in the input array, the algorithm updates the `dp` array in reverse order. This reverse iteration ensures that each element is only considered once per subset, maintaining the correctness of the 0-1 knapsack approach.

3. **Updating DP Array**: For each number `num`, the algorithm iterates from \( S \) down to `num`. For each sum `s` in this range, it updates `dp[s]` by adding the value of `dp[s - num]` (the number of ways to achieve the sum `s - num` without the current number). This addition is performed modulo \( 10^9 + 7 \) to handle large numbers.

4. **Result**: After processing all numbers, `dp[S]` contains the number of subsets that sum exactly to \( S \). This value is printed as the result, also taken modulo \( 10^9 + 7 \).

This approach efficiently computes the solution using dynamic programming, leveraging the constraints to optimize both time and space complexity. The algorithm runs in \( O(n \times S) \) time, which is feasible given the problem constraints.