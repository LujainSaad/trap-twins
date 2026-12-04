
To solve this problem, we need to find the length of the longest common subsequence (LCS) between two given sequences. The LCS is defined as the longest sequence that can be derived from both sequences by deleting some elements without changing the order of the remaining elements. 

### Approach
The solution involves using dynamic programming to efficiently compute the LCS length. The key idea is to build a dynamic programming table where each entry `dp[j]` represents the length of the LCS of the first sequence up to the current element and the second sequence up to the j-th element. 

1. **Initialization**: We initialize a dynamic programming array `dp` of size `m+1` (where `m` is the length of the second sequence) with all zeros. This array will store intermediate results as we process each element of the first sequence.
2. **Processing Each Element**: For each element in the first sequence, we iterate through each element in the second sequence:
   - **If the elements match**: We update the current `dp[j+1]` to be the value of the diagonal element (from the previous row and previous column) plus one. This diagonal element is stored in a variable `prev` which is updated in each iteration.
   - **If the elements do not match**: We set `dp[j+1]` to the maximum value between the current value (from the previous row) and the value from the left (from the current row, which might have been updated in a previous iteration).
3. **Updating Previous Value**: After processing each element in the second sequence, we update the `prev` variable to the value of `dp[j+1]` from the previous row (stored in `tmp` before any updates) for use in the next iteration.

This approach efficiently computes the LCS length by leveraging dynamic programming with optimized space complexity, using only a single array to store intermediate results.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+n+m]))
    
    dp = [0] * (m+1)
    
    for x in a:
        prev = 0
        for j in range(m):
            tmp = dp[j+1]
            if x == b[j]:
                dp[j+1] = prev + 1
            else:
                dp[j+1] = max(tmp, dp[j])
            prev = tmp
            
    print(dp[m])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the lengths of the sequences `n` and `m`, followed by the sequences `a` and `b`.
2. **Dynamic Programming Array**: The array `dp` is initialized to store intermediate results. Its size is `m+1` to accommodate the length of the second sequence.
3. **Processing Sequences**: For each element in the first sequence `a`, we iterate through each element in the second sequence `b`:
   - **Matching Elements**: If the current elements from both sequences match, the value at `dp[j+1]` is updated to the value of the diagonal element (stored in `prev`) plus one.
   - **Non-matching Elements**: If the elements do not match, the value at `dp[j+1]` is updated to the maximum of its current value (from the previous row) or the value to its left (from the current row).
4. **Updating Previous Value**: The variable `prev` is updated to the value of `dp[j+1]` from the previous row (stored in `tmp`) before any updates for the current element, ensuring correct diagonal value usage in subsequent iterations.
5. **Output Result**: After processing all elements, the result is found in `dp[m]`, representing the length of the longest common subsequence.

This approach efficiently computes the solution with a time complexity of O(n*m) and a space complexity of O(m), making it suitable for the given constraints.