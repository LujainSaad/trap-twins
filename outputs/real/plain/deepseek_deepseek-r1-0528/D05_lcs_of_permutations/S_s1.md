To solve this problem, we need to find the length of the longest common subsequence (LCS) between two playlists. The LCS is defined as the longest sequence of songs that appear in both playlists in the same order, though not necessarily consecutively. 

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence common to both sequences. A subsequence is derived by deleting zero or more elements from a sequence without changing the order of the remaining elements. The solution involves dynamic programming to efficiently compute the LCS length.
2. **Dynamic Programming Setup**: We use a dynamic programming approach where we maintain two arrays, `dp0` and `dp1`, to store the current and previous rows of the DP table. This optimizes space complexity from O(n*m) to O(m).
3. **DP State Transition**: For each element in the first playlist, we iterate through each element in the second playlist. If the elements match, we increment the LCS length from the previous state (without including the current elements). If they don't match, we take the maximum LCS length from either excluding the current element of the first playlist or the current element of the second playlist.
4. **Efficiency**: The algorithm runs in O(n*m) time complexity, which is efficient given the constraints (n and m up to 3000). The space complexity is O(m) due to the use of two arrays for storing DP states.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+n+m]))
    
    dp0 = [0] * (m+1)
    dp1 = [0] * (m+1)
    
    for i in range(n):
        for j in range(m):
            if a[i] == b[j]:
                dp1[j+1] = dp0[j] + 1
            else:
                dp1[j+1] = max(dp0[j+1], dp1[j])
        dp0, dp1 = dp1, dp0
        
    print(dp0[m])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the sizes of the two playlists (`n` and `m`) and the playlists themselves (`a` and `b`).
2. **Initialization**: Two arrays, `dp0` and `dp1`, are initialized to store the DP states. These arrays help in tracking the LCS lengths for the current and previous rows.
3. **Processing Playlists**: For each song in the first playlist (`a`), the algorithm checks each song in the second playlist (`b`). If the songs match, the LCS length is updated by incrementing the value from the previous state (stored in `dp0`). If they don't match, the algorithm takes the maximum LCS length from either excluding the current song in `a` (using `dp0`) or excluding the current song in `b` (using `dp1`).
4. **Swapping Rows**: After processing each row, the roles of `dp0` and `dp1` are swapped to reuse the arrays for the next iteration, optimizing space.
5. **Output Result**: The result, stored in `dp0[m]` after processing all elements, is printed. This value represents the length of the longest common subsequence between the two playlists.

This approach efficiently computes the LCS length using dynamic programming with optimized space, making it suitable for large input sizes.