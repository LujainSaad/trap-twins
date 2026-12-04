To solve this problem, we need to find the length of the longest common subsequence (LCS) between two given sequences. The LCS is defined as the longest sequence that can be obtained from both sequences by deleting some elements without changing the order of the remaining elements. 

### Approach
The approach involves using dynamic programming to efficiently compute the LCS length. The key idea is to use a dynamic programming array that stores the length of the LCS for subproblems, which allows us to build up the solution incrementally. 

1. **Problem Analysis**: Given two sequences, `a` of length `n` and `b` of length `m`, we need to find the longest sequence that appears in both sequences in the same order. The solution must efficiently handle sequences up to 3000 elements in length.
2. **Dynamic Programming Setup**: We use a 1D array `dp` of size `m+1` initialized to zero. This array will store the LCS lengths for subproblems as we iterate through the sequences.
3. **Iterative Processing**: For each element in sequence `a`, we iterate through each element in sequence `b`. 
   - If the current elements of `a` and `b` match, we update the current `dp` value to be one more than the value from the previous matching position (stored in `prev`).
   - If the elements do not match, we take the maximum value from either the previous value in the same row (which corresponds to excluding the current element in `a`) or the previous value in the same column (which corresponds to excluding the current element in `b`).
4. **Efficiency**: The algorithm runs in O(n*m) time complexity, which is feasible given the constraints (n, m ≤ 3000). The space complexity is O(m) due to the use of a single 1D array, optimized from the traditional O(n*m) 2D array approach.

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
        for j in range(1, m + 1):
            temp = dp[j]
            if a[i] == b[j - 1]:
                dp[j] = prev + 1
            else:
                dp[j] = max(dp[j], dp[j - 1])
            prev = temp
            
    print(dp[m])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the lengths of sequences `a` and `b`, followed by the elements of `a` and `b`.
2. **Initialization**: The `dp` array is initialized to store intermediate results. Its size is `m+1` to accommodate all positions in sequence `b`.
3. **Processing Sequences**: For each element in `a`, we iterate through each element in `b`:
   - **Matching Elements**: When elements from both sequences match, the current `dp` value is updated to one more than the value stored in `prev` (which holds the result from the previous matching position).
   - **Non-matching Elements**: If elements do not match, the current `dp` value is updated to the maximum of the value from the previous row (same column) or the current row (previous column).
4. **Output Result**: After processing all elements, the value at `dp[m]` gives the length of the LCS, which is printed as the result.

This approach efficiently computes the LCS length using dynamic programming with optimized space complexity, making it suitable for large input sizes.