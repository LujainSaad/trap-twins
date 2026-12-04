To solve this problem, we need to find the length of the longest common subsequence (LCS) between two given sequences. The LCS is defined as the longest sequence that can be derived from both sequences by deleting some elements without changing the order of the remaining elements. 

### Approach
1. **Problem Analysis**: The problem requires us to compute the LCS of two sequences. The classic solution involves dynamic programming, where we build a 2D array `dp` where `dp[i][j]` represents the length of the LCS of the first `i` elements of the first sequence and the first `j` elements of the second sequence.
2. **Dynamic Programming Setup**: We initialize a 2D array `dp` with dimensions `(n+1) x (m+1)`, where `n` and `m` are the lengths of the two sequences. The base case is `dp[0][j] = 0` and `dp[i][0] = 0` for all `i` and `j`, indicating that the LCS length is zero if either sequence is empty.
3. **Filling the DP Table**: For each element in the first sequence (from 1 to `n`), and each element in the second sequence (from 1 to `m`), we check if the current elements of both sequences match. If they do, we set `dp[i][j] = dp[i-1][j-1] + 1`. Otherwise, we set `dp[i][j]` to the maximum of `dp[i-1][j]` and `dp[i][j-1]`.
4. **Optimization**: To optimize space, we use only two 1D arrays (`dp0` and `dp1`) instead of a full 2D array. `dp0` keeps track of the previous row, and `dp1` is used to compute the current row. After processing each row, we swap `dp0` and `dp1` for the next iteration.
5. **Result Extraction**: The result is found in `dp0[m]` after processing all elements of the first sequence, as `dp0` will hold the last computed row after the final swap.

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
        dp1[0] = 0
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
1. **Reading Input**: The input is read from standard input, which includes the lengths of the two sequences and the sequences themselves.
2. **Initialization**: Two arrays `dp0` and `dp1` are initialized to store the previous and current rows of the dynamic programming table, respectively. Both arrays are of size `m+1` (where `m` is the length of the second sequence) and initialized to zero.
3. **Processing Sequences**: For each element in the first sequence (`a`), the current row (`dp1`) is computed. The first element of `dp1` is set to zero at the start of each row. For each element in the second sequence (`b`), if the current elements of `a` and `b` match, the corresponding value in `dp1` is set to one more than the value from the previous row's diagonal element (`dp0[j]`). If they do not match, it is set to the maximum of the value above (`dp0[j+1]`) or to the left (`dp1[j]`) in the current row.
4. **Swapping Rows**: After processing each row, `dp0` and `dp1` are swapped so that the current row becomes the previous row for the next iteration.
5. **Output Result**: The result, which is the length of the LCS, is found in `dp0[m]` after processing all elements of the first sequence, as `dp0` holds the last computed row after the final swap.

This approach efficiently computes the LCS using dynamic programming with optimized space complexity, making it suitable for large input sizes.