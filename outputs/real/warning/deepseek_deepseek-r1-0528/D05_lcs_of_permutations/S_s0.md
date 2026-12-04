To solve this problem, we need to find the length of the longest common subsequence (LCS) between two playlists. The LCS is defined as the longest sequence of songs that appear in both playlists in the same order, but not necessarily consecutively. 

### Approach
1. **Problem Analysis**: The problem requires us to compute the LCS of two sequences, which is a classic dynamic programming problem. The solution involves comparing each element of the first sequence with each element of the second sequence to build a DP table where each entry `dp[i][j]` represents the length of the LCS of the first `i` elements of the first sequence and the first `j` elements of the second sequence.

2. **Dynamic Programming Setup**: We use a dynamic programming approach with optimized space complexity. Instead of using a full 2D DP table (which would require O(n*m) space), we use two 1D arrays to store only the current and previous rows of the DP table. This reduces the space complexity to O(m).

3. **Algorithm Selection**: The algorithm iterates through each element of the first sequence. For each element, it compares it with every element in the second sequence. If the elements match, the current DP value is updated to the value from the previous row's previous column plus one. If they do not match, the current DP value is the maximum of the value from the previous row's same column or the current row's previous column.

4. **Complexity Analysis**: The time complexity is O(n*m) since we process each element of the first sequence with each element of the second sequence. The space complexity is O(m) due to the use of two arrays of size `m+1`.

### Solution Code
```python
n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

dp0 = [0] * (m + 1)
dp1 = [0] * (m + 1)

for i in range(n):
    ai = a[i]
    if i % 2 == 0:
        prev_arr = dp1
        curr_arr = dp0
    else:
        prev_arr = dp0
        curr_arr = dp1
        
    for j in range(m):
        if ai == b[j]:
            curr_arr[j + 1] = prev_arr[j] + 1
        else:
            curr_arr[j + 1] = max(prev_arr[j + 1], curr_arr[j])

if n % 2 == 1:
    print(dp0[m])
else:
    print(dp1[m])
```

### Explanation
1. **Initialization**: We start by reading the input values for the lengths of the two playlists (`n` and `m`) and the playlists themselves (`a` and `b`). We initialize two arrays, `dp0` and `dp1`, to store the current and previous rows of our DP table, both of size `m+1` (initialized to zero).

2. **Processing Elements**: For each element in the first playlist (`a`), we determine which of the two arrays (`dp0` or `dp1`) will serve as the current row and which as the previous row based on the index parity. This allows us to efficiently reuse space without maintaining a full 2D table.

3. **DP Table Update**: For each element in the second playlist (`b`), we check if it matches the current element from the first playlist. If they match, we update the current row's value to the previous row's previous value plus one. If they do not match, we take the maximum value between the previous row's current value and the current row's previous value.

4. **Result Extraction**: After processing all elements, the result is found in the last element of the current row. Depending on whether the length of the first playlist (`n`) is odd or even, the result will be in `dp0` or `dp1` respectively.

This approach efficiently computes the length of the longest common subsequence while optimizing space usage, making it suitable for large input sizes as specified in the problem constraints.