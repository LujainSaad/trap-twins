To solve this problem, we need to find the length of the longest common subsequence (LCS) between two playlists. The LCS is defined as the longest sequence of songs that appear in both playlists in the same order, though not necessarily consecutively. 

### Approach
1. **Problem Analysis**: The problem requires finding the longest sequence of songs that appear in both playlists in the same order. This is a classic LCS problem where dynamic programming is efficiently applied.
2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` of size `m+1` (where `m` is the length of the second playlist). The array `dp` is initialized to zero. The value `dp[j]` at any step represents the length of the LCS up to the current song in the first playlist and the `j-th` song in the second playlist.
3. **Iterative Processing**: For each song in the first playlist, we iterate through each song in the second playlist. If the current songs from both playlists match, we update `dp[j+1]` to be `prev + 1`, where `prev` holds the value of the diagonal element from the previous state (indicating the LCS length before including the current matching songs). If they don't match, `dp[j+1]` is updated to the maximum of its current value (from the previous row) or the value from the left (from the current row).
4. **Space Optimization**: By using a single array `dp` and a temporary variable `prev` to store the diagonal value, we optimize the space complexity to O(m), which is efficient given the constraints.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+n+m]))
    
    dp = [0] * (m + 1)
    
    for i in range(n):
        prev = 0
        for j in range(m):
            temp = dp[j + 1]
            if a[i] == b[j]:
                dp[j + 1] = prev + 1
            else:
                dp[j + 1] = max(dp[j + 1], dp[j])
            prev = temp
            
    print(dp[m])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` and `m`, representing the lengths of the two playlists. The next `n` values form the first playlist, and the following `m` values form the second playlist.
2. **Initialization**: The `dp` array is initialized to store intermediate results. Its size is `m+1` to accommodate all positions in the second playlist.
3. **Processing Playlists**: For each song in the first playlist (`i` from `0` to `n-1`), we process each song in the second playlist (`j` from `0` to `m-1`):
   - **Matching Songs**: If the current songs from both playlists match, the value at `dp[j+1]` is updated to `prev + 1`, where `prev` is the value from the previous diagonal (indicating the LCS length before the current match).
   - **Non-Matching Songs**: If the songs do not match, `dp[j+1]` is updated to the maximum of its current value (from the previous row) or the value from the left in the current row (indicating the best LCS length so far without the current song in the second playlist).
4. **Updating `prev`**: The variable `prev` is updated to the value of `dp[j+1]` before it was modified (stored in `temp`), ensuring it holds the correct diagonal value for the next iteration.
5. **Output Result**: After processing all songs, the value `dp[m]` gives the length of the longest common subsequence, which is printed as the result.

This approach efficiently computes the LCS using dynamic programming with optimized space complexity, making it suitable for large input sizes as specified.