To solve this problem, we need to find the length of the longest common subsequence (LCS) between two playlists. The LCS is defined as the longest sequence of songs that appear in both playlists in the same order, though not necessarily consecutively. 

### Approach
1. **Problem Analysis**: The problem requires finding the longest sequence of songs that appear in both playlists in the same relative order. This is a classic LCS problem, which can be efficiently solved using dynamic programming.
2. **Dynamic Programming Setup**: We use a dynamic programming approach where we maintain two arrays, `dp0` and `dp1`, to store the LCS lengths for the previous and current rows, respectively. This optimization reduces the space complexity from O(n*m) to O(m), which is crucial given the constraints (n and m can be up to 3000).
3. **Algorithm**:
   - Initialize two arrays, `dp0` and `dp1`, of size `m+1` with zeros.
   - Iterate over each song in the first playlist (size `n`).
   - For each song in the first playlist, iterate over each song in the second playlist (size `m`).
   - If the current songs from both playlists match, update `dp1[j+1]` to `dp0[j] + 1`.
   - If they do not match, set `dp1[j+1]` to the maximum of `dp0[j+1]` (value from the previous row) and `dp1[j]` (value from the current row).
   - After processing each row, swap `dp0` and `dp1` to reuse the arrays for the next iteration.
4. **Result Extraction**: After processing all songs, the result is found in `dp0[m]`, which holds the length of the LCS.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+n+m]))
    
    dp0 = [0] * (m + 1)
    dp1 = [0] * (m + 1)
    
    for i in range(n):
        dp1[0] = 0
        for j in range(m):
            if a[i] == b[j]:
                dp1[j + 1] = dp0[j] + 1
            else:
                dp1[j + 1] = max(dp0[j + 1], dp1[j])
        dp0, dp1 = dp1, dp0
    
    print(dp0[m])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of songs in the first playlist) and `m` (number of songs in the second playlist). The next `n` values form the first playlist, and the following `m` values form the second playlist.
2. **Dynamic Programming Arrays**: `dp0` and `dp1` are initialized to store intermediate results. `dp0` keeps track of the previous row's results, and `dp1` is used to compute the current row's results.
3. **Processing Rows**: For each song in the first playlist, the algorithm processes each song in the second playlist:
   - If the songs match, the LCS length is incremented by 1 from the value at the previous diagonal (stored in `dp0[j]`).
   - If they do not match, the LCS length is the maximum of the value from the previous row (`dp0[j+1]`) or the current row's previous value (`dp1[j]`).
4. **Swapping Arrays**: After processing each row, `dp0` and `dp1` are swapped to reuse the arrays for the next iteration, optimizing space.
5. **Output Result**: The result, stored in `dp0[m]` after processing all rows, is printed. This value represents the length of the longest common subsequence between the two playlists. 

This approach efficiently computes the solution using dynamic programming with optimized space complexity, making it suitable for large input sizes.