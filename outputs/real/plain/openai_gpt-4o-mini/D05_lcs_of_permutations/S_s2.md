To solve the problem of finding the longest common subsequence (LCS) between two playlists, we can use dynamic programming. The idea is to create a 2D table where each cell `(i, j)` represents the length of the longest common subsequence of the first `i` songs from the first playlist and the first `j` songs from the second playlist.

Here's the complete Python program that implements this approach:

```python
def longest_common_subsequence(n, m, playlist_a, playlist_b):
    # Create a 2D DP array with (n+1) x (m+1) dimensions
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # Fill the DP table
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if playlist_a[i - 1] == playlist_b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # The length of the longest common subsequence will be in dp[n][m]
    return dp[n][m]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Read the playlists
    playlist_a = list(map(int, data[1].split()))
    playlist_b = list(map(int, data[2].split()))
    
    # Get the length of the longest common subsequence
    result = longest_common_subsequence(n, m, playlist_a, playlist_b)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
1. **Input Handling**: The program reads the input directly from standard input. The first line contains the sizes of the two playlists, and the subsequent lines contain the playlists themselves.

2. **Dynamic Programming Table**: A 2D list `dp` is initialized with dimensions `(n+1) x (m+1)` to store the lengths of the longest common subsequences for different prefixes of the playlists.

3. **Filling the DP Table**:
   - If the current songs from both playlists match (`playlist_a[i-1] == playlist_b[j-1]`), we take the value from the top-left diagonal cell and add 1.
   - If they do not match, we take the maximum value from either the left cell or the top cell.

4. **Result Extraction**: The length of the longest common subsequence is found in `dp[n][m]`.

5. **Output**: Finally, the result is printed.

### Complexity:
- **Time Complexity**: O(n * m), where `n` and `m` are the lengths of the two playlists.
- **Space Complexity**: O(n * m) for the DP table. 

This solution efficiently computes the longest common subsequence for the given constraints.