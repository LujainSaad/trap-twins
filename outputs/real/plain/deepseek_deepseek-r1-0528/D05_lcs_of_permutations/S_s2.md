To solve this problem, we need to find the length of the longest common subsequence (LCS) between two playlists. The LCS is defined as the longest sequence of songs that appear in both playlists in the same order, though not necessarily consecutively. 

### Approach
1. **Problem Analysis**: The problem requires finding the longest sequence of songs that appear in both playlists in the same order. This is a classic LCS problem, which can be efficiently solved using dynamic programming.
2. **Dynamic Programming Setup**: We use a dynamic programming approach where we maintain two arrays, `dp0` and `dp1`, to store the LCS lengths for the current and previous rows, respectively. This optimizes space complexity to O(min(n, m)).
3. **Algorithm Selection**: The algorithm iterates through each song in the first playlist and compares it with each song in the second playlist. For each pair of songs:
   - If the songs match, the LCS length is incremented by 1 from the value at the previous diagonal element.
   - If the songs do not match, the LCS length is the maximum of the values from the top or left elements in the DP table.
4. **Space Optimization**: By using only two arrays (`dp0` and `dp1`) and swapping them after processing each row, we reduce the space complexity from O(n*m) to O(m), which is efficient for large inputs (n, m ≤ 3000).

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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` and `m`, representing the number of songs in each playlist. The next `n` values are the songs of the first playlist, followed by `m` values for the second playlist.
2. **Initialization**: Two arrays, `dp0` and `dp1`, are initialized to store intermediate results. These arrays help in maintaining the LCS lengths for the current and previous rows during processing.
3. **Processing Playlists**: For each song in the first playlist, the algorithm checks all songs in the second playlist:
   - **Match Found**: If songs match, the LCS length is updated to the value from the previous diagonal element plus one.
   - **No Match**: If songs do not match, the LCS length is the maximum of the values from the top (`dp0[j+1]`) or left (`dp1[j]`) elements in the DP table.
4. **Swapping Rows**: After processing each row, the current row (`dp1`) becomes the previous row (`dp0`) for the next iteration, and the previous row is reused for the next current row to optimize space.
5. **Output Result**: The result, stored in `dp0[m]` after processing all rows, is printed. This value represents the length of the longest common subsequence between the two playlists.

This approach efficiently computes the LCS using dynamic programming with optimized space, making it suitable for large input sizes.