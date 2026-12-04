To solve the problem of finding the longest common subsequence (LCS) between two playlists, we can use dynamic programming. The idea is to create a 2D table where each entry `dp[i][j]` represents the length of the longest common subsequence of the first `i` songs from the first playlist and the first `j` songs from the second playlist.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Create a 2D list `dp` of size `(n+1) x (m+1)` initialized to zero. This accounts for the base case where one of the playlists is empty.

2. **Filling the DP Table**:
   - Iterate through each song in the first playlist (indexed by `i`) and each song in the second playlist (indexed by `j`).
   - If the songs match (`a[i-1] == b[j-1]`), then the value at `dp[i][j]` will be `dp[i-1][j-1] + 1`.
   - If they do not match, the value will be the maximum of the values from the left (`dp[i][j-1]`) or above (`dp[i-1][j]`).

3. **Result Extraction**: The length of the longest common subsequence will be found in `dp[n][m]`, where `n` and `m` are the lengths of the two playlists.

Here is the complete Python program implementing this approach:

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
    
    # The answer is in the bottom-right cell of the DP table
    return dp[n][m]

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

# First line contains n and m
n, m = map(int, data[0].split())
# Second line contains the first playlist
a = list(map(int, data[1].split()))
# Third line contains the second playlist
b = list(map(int, data[2].split()))

# Calculate the length of the longest common subsequence
result = longest_common_subsequence(n, m, a, b)

# Print the result
print(result)
```

### Explanation of the Code:
- The `longest_common_subsequence` function implements the dynamic programming approach to find the LCS.
- We read the input directly from standard input, which is useful for competitive programming.
- The final result is printed, which is the length of the longest common subsequence between the two playlists. 

This solution efficiently computes the result in O(n * m) time complexity, which is feasible given the constraints (n, m ≤ 3000).