To solve this problem, we need to count the number of subsets of given integers that sum up to exactly a target value \( S \). The solution involves dynamic programming to efficiently compute the number of valid subsets without resorting to brute-force methods, which would be computationally infeasible for larger inputs.

### Approach
1. **Problem Analysis**: The problem requires counting subsets of indices from a list of integers such that their elements sum exactly to \( S \). Given the constraints (up to 100 integers and \( S \) up to 100,000), a brute-force approach is impractical. Instead, we use dynamic programming to build up the solution incrementally.
2. **Dynamic Programming Setup**: We initialize a DP array `dp` where `dp[j]` represents the number of subsets that sum to `j`. The array is initialized with `dp[0] = 1` (the empty subset sums to 0) and all other entries set to 0.
3. **Iterative Update**: For each number in the input list, we update the DP array in reverse order (from \( S \) down to the current number). This ensures each number is only considered once in the subset sums, preventing multiple uses of the same element.
4. **Modulo Operation**: Since the result can be very large, we take modulo \( 10^9 + 7 \) at each update to keep the numbers manageable and avoid overflow.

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
        if num > S:
            continue
        for j in range(S, num - 1, -1):
            dp[j] = (dp[j] + dp[j - num]) % mod
    
    print(dp[S] % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of integers) and \( S \) (target sum). The subsequent values form the list of integers.
2. **DP Array Initialization**: The `dp` array is initialized to store counts of subsets that sum to each possible value up to \( S \). The initial value `dp[0] = 1` accounts for the empty subset.
3. **Processing Each Number**: For each number in the list, if the number is larger than \( S \), it is skipped as it cannot contribute to any valid subset sum. Otherwise, the DP array is updated in reverse order (from \( S \) down to the current number) to ensure each number is only considered once per subset.
4. **Updating DP Values**: For each valid position \( j \) in the DP array, the value `dp[j]` is updated by adding the count of subsets that sum to `j - num` (indicating inclusion of the current number in those subsets).
5. **Output Result**: The value `dp[S]` gives the count of subsets that sum exactly to \( S \), printed modulo \( 10^9 + 7 \).

This approach efficiently computes the solution using dynamic programming with a time complexity of \( O(n \times S) \), which is feasible given the problem constraints.