To solve the problem of finding the length of the longest common subsequence (LCS) between two sequences, we can use a dynamic programming approach. The idea is to create a 2D table where each entry `dp[i][j]` represents the length of the LCS of the first `i` elements of the first sequence and the first `j` elements of the second sequence.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Create a 2D list `dp` of size `(n+1) x (m+1)` initialized to zero. The extra row and column (the first row and column) are used to handle the base case where one of the sequences is empty.

2. **Filling the DP Table**:
   - Iterate through each element of both sequences.
   - If the elements at the current indices of both sequences are equal, then the value of `dp[i][j]` will be `dp[i-1][j-1] + 1`.
   - If they are not equal, then `dp[i][j]` will be the maximum of `dp[i-1][j]` and `dp[i][j-1]`.

3. **Result**: The length of the longest common subsequence will be found in `dp[n][m]`, where `n` and `m` are the lengths of the two sequences.

Here is the complete Python program implementing the above logic:

```python
def longest_common_subsequence(n, m, a, b):
    # Create a 2D DP array with (n+1) x (m+1)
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

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

# First line contains n and m
n, m = map(int, data[0].split())
# Second line contains the first sequence
a = list(map(int, data[1].split()))
# Third line contains the second sequence
b = list(map(int, data[2].split()))

# Get the result
result = longest_common_subsequence(n, m, a, b)

# Print the result
print(result)
```

### Explanation of the Code:
- The function `longest_common_subsequence` computes the LCS length using a dynamic programming table.
- The input is read from standard input, which is suitable for competitive programming environments.
- The final result is printed, which is the length of the longest common subsequence between the two sequences.

### Complexity:
- **Time Complexity**: O(n * m), where `n` and `m` are the lengths of the two sequences.
- **Space Complexity**: O(n * m) for the DP table. This can be optimized to O(min(n, m)) if needed, but for the given constraints, this is acceptable.