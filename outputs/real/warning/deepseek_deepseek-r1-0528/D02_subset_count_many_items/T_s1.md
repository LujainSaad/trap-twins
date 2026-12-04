To solve this problem, we need to count the number of subsets of indices from a given list of integers such that the sum of the elements at those indices equals exactly a target sum \( S \). The solution involves dynamic programming to efficiently compute the number of valid subsets without resorting to brute-force methods, which would be computationally infeasible for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting subsets of indices where the sum of corresponding elements equals \( S \). Given constraints \( n \leq 100 \) and \( S \leq 10^5 \), a dynamic programming approach is suitable.
2. **Dynamic Programming Setup**: We use a 1D array `dp` where `dp[j]` represents the number of ways to achieve the sum \( j \) using the elements processed so far. Initialize `dp[0]` to 1 because there's exactly one way to achieve sum 0 (the empty subset).
3. **Iterative Processing**: For each element in the list, update the `dp` array in reverse order (from \( S \) down to the element value). This ensures each element is only considered once per subset, preventing overcounting.
4. **Modulo Operation**: Since the result can be very large, all operations are performed modulo \( 10^9 + 7 \) to handle overflow and meet the problem requirements.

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
    
    print(dp[S])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The `dp` array is initialized with zeros, except for `dp[0]` which is set to 1. This accounts for the empty subset contributing to sum 0.
2. **Processing Elements**: For each number in the input list, the algorithm updates the `dp` array from \( S \) down to the current number. This backward iteration ensures that each element is only considered once in the current pass, thus counting distinct subsets correctly.
3. **State Update**: For each valid sum \( j \) (from \( S \) down to the current number), the value `dp[j]` is updated by adding `dp[j - num]`, which represents the number of ways to form the sum \( j \) by including the current number.
4. **Output**: After processing all elements, `dp[S]` contains the number of subsets that sum to \( S \), printed modulo \( 10^9 + 7 \).

This approach efficiently computes the solution using dynamic programming with a time complexity of \( O(n \times S) \) and space complexity of \( O(S) \), which is optimal for the given constraints.