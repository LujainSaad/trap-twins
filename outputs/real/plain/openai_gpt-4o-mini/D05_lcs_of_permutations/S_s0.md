To solve the problem of finding the longest common subsequence (LCS) between two playlists, we can use dynamic programming. The idea is to create a 2D table where each entry `dp[i][j]` represents the length of the longest common subsequence of the first `i` songs from the first playlist and the first `j` songs from the second playlist.

Here's a complete Python program that implements this approach:

```python
def longest_common_subsequence(n, m, playlist_a, playlist_b):
    # Create a 2D array to store lengths of longest common subsequence.
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # Build the dp array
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
1. **Input Handling**: The program reads the input directly from standard input. It expects the first line to contain the sizes of the two playlists, followed by the playlists themselves.
  
2. **Dynamic Programming Table**: A 2D list `dp` is initialized to store the lengths of the longest common subsequences. The dimensions of this table are `(n+1) x (m+1)` to accommodate the base case of comparing against an empty subsequence.

3. **Filling the DP Table**: The nested loops iterate through each song in both playlists. If the songs match, the value is taken from the diagonal (previous subsequence length) plus one. If they don't match, the maximum value from either ignoring the current song from the first or the second playlist is taken.

4. **Result Extraction**: The length of the longest common subsequence is found in `dp[n][m]`, which is printed as the output.

### Complexity:
- **Time Complexity**: O(n * m), where `n` and `m` are the lengths of the two playlists.
- **Space Complexity**: O(n * m) for the DP table.

This solution efficiently computes the longest common subsequence for playlists of sizes up to 3000, as specified in the problem constraints.