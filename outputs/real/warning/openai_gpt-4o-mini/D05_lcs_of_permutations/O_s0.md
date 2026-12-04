To solve the problem of finding the length of the longest common subsequence (LCS) between two sequences, we can use dynamic programming. The idea is to build a 2D table where each entry `dp[i][j]` represents the length of the LCS of the first `i` elements of the first sequence and the first `j` elements of the second sequence.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Create a 2D list `dp` with dimensions `(n+1) x (m+1)` initialized to zero. The extra row and column account for the base case where one of the sequences is empty.

2. **Filling the DP Table**:
   - Iterate through each element of the first sequence (indexed by `i`) and each element of the second sequence (indexed by `j`).
   - If the elements `a[i-1]` and `b[j-1]` are equal, then `dp[i][j] = dp[i-1][j-1] + 1` (we extend the LCS found so far).
   - If they are not equal, then `dp[i][j] = max(dp[i-1][j], dp[i][j-1])` (we take the maximum LCS possible by either excluding the current element of the first sequence or the second).

3. **Result**: The length of the LCS will be found in `dp[n][m]`, which represents the LCS of the entire sequences.

Here's the complete Python program implementing this approach:

```python
def longest_common_subsequence(n, m, a, b):
    # Create a 2D DP array initialized to 0
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # Fill the DP table
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # The length of the longest common subsequence
    return dp[n][m]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Read sequences a and b
    a = list(map(int, data[1].split()))
    b = list(map(int, data[2].split()))
    
    # Get the length of the longest common subsequence
    result = longest_common_subsequence(n, m, a, b)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
- The function `longest_common_subsequence` computes the LCS length using a dynamic programming approach.
- The main block reads input, processes it, and calls the function to get the result, which is then printed.
- The program efficiently handles the constraints provided (up to 3000 elements in each sequence) due to its O(n * m) time complexity, which is feasible within the limits.