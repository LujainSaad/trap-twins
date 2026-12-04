To solve the problem of finding the longest common subsequence (LCS) between two playlists, we can use dynamic programming. The idea is to create a 2D table where each entry `dp[i][j]` represents the length of the longest common subsequence of the first `i` songs from the first playlist and the first `j` songs from the second playlist.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Create a 2D list `dp` with dimensions `(n+1) x (m+1)` initialized to zero. This accounts for the case where one of the playlists is empty.

2. **Filling the DP Table**:
   - Iterate through each song in both playlists.
   - If the songs match (`a[i-1] == b[j-1]`), then `dp[i][j]` will be `dp[i-1][j-1] + 1`.
   - If they do not match, then `dp[i][j]` will be the maximum of `dp[i-1][j]` and `dp[i][j-1]`.

3. **Result**: The value at `dp[n][m]` will give the length of the longest common subsequence.

Here is the complete Python program implementing this logic:

```python
def longest_common_subsequence(n, m, a, b):
    # Create a 2D DP array with dimensions (n+1) x (m+1)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # Fill the DP table
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # The length of the longest common subsequence is in dp[n][m]
    return dp[n][m]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Read the playlists
    a = list(map(int, data[1].split()))
    b = list(map(int, data[2].split()))
    
    # Get the result
    result = longest_common_subsequence(n, m, a, b)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
- We define a function `longest_common_subsequence` that takes the lengths of the playlists and the playlists themselves as input.
- We initialize the DP table and fill it according to the rules of LCS.
- Finally, we read input from standard input, process it, and print the length of the longest common subsequence.

### Complexity:
- **Time Complexity**: O(n * m), where `n` and `m` are the lengths of the two playlists.
- **Space Complexity**: O(n * m) for the DP table. 

This solution is efficient given the constraints (up to 3000 songs in each playlist).