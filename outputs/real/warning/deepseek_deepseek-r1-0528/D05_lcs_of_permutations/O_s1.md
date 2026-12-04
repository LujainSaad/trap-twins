To solve this problem, we need to find the length of the longest common subsequence (LCS) between two given sequences. The LCS is defined as the longest sequence that can be derived from both sequences by deleting some elements without changing the order of the remaining elements. 

### Approach
1. **Problem Analysis**: The problem requires us to compute the LCS of two sequences. The sequences can be up to 3000 elements long, so an efficient solution is necessary. The classic approach to solve LCS is using dynamic programming (DP) with a time complexity of O(n*m), which is feasible given the constraints.
2. **Dynamic Programming Setup**: We use a DP table where `dp[i][j]` represents the length of the LCS of the first `i` elements of the first sequence and the first `j` elements of the second sequence. The recurrence relation is:
   - If the current elements of both sequences match, then `dp[i][j] = dp[i-1][j-1] + 1`.
   - Otherwise, `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`.
3. **Optimization**: To optimize space, we use only two rows of the DP table at any time (since each row only depends on the previous row). This reduces the space complexity from O(n*m) to O(m), which is efficient for the given constraints.
4. **Implementation**: We initialize two arrays, `dp_prev` and `dp_curr`, to store the previous and current rows of the DP table. For each element in the first sequence, we compute the current row based on the previous row. After processing each element, we swap the rows to prepare for the next iteration.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+n+m]))
    
    if n == 0 or m == 0:
        print(0)
        return
        
    dp_prev = [0] * (m+1)
    dp_curr = [0] * (m+1)
    
    for i in range(n):
        dp_curr[0] = 0
        for j in range(m):
            if a[i] == b[j]:
                dp_curr[j+1] = dp_prev[j] + 1
            else:
                dp_curr[j+1] = max(dp_prev[j+1], dp_curr[j])
        dp_prev, dp_curr = dp_curr, dp_prev
        
    print(dp_prev[m])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the sizes of the two sequences and the sequences themselves.
2. **Edge Handling**: If either sequence is empty, the LCS length is immediately 0.
3. **DP Initialization**: Two arrays, `dp_prev` and `dp_curr`, are initialized to store the previous and current rows of the DP table. Both arrays are of size `m+1` (to accommodate the base case where no elements are considered).
4. **Processing Sequences**: For each element in the first sequence:
   - The first element of the current row is set to 0 (base case).
   - For each element in the second sequence, if the current elements of both sequences match, the corresponding DP value is updated to the value from the previous row's diagonal element plus one. Otherwise, it takes the maximum value from the element above or the element to the left in the current row.
5. **Swapping Rows**: After processing each element of the first sequence, the current row becomes the previous row for the next iteration, and the previous row is reused for the next current row (after resetting its first element).
6. **Output Result**: The result, stored in `dp_prev[m]` (the last element of the previous row after processing all elements), is printed as the length of the LCS.

This approach efficiently computes the LCS using dynamic programming with optimized space, making it suitable for large input sizes.