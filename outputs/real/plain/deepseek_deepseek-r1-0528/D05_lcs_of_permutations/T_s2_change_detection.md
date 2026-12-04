Yes, this problem matches a well-known problem: **Longest Common Subsequence (LCS)**. Specifically, it is a special case where both input sequences are permutations of the same set (integers 1 to n).

### Key Differences from the Classic LCS Problem:
1. **Permutation Constraint**:  
   - **Classic LCS**: Input sequences can contain arbitrary elements (with possible repetitions) from any alphabet.  
   - **This Version**: Both sequences are permutations of the same set (1 to n), meaning all elements are distinct and cover identical values.

2. **Efficient Solvability**:  
   - **Classic LCS**: Requires O(n²) dynamic programming, which is infeasible for large inputs (n ≤ 10⁵).  
   - **This Version**: Leverages the permutation property to reduce the problem to finding the **Longest Increasing Subsequence (LIS)** in a transformed sequence, solvable in O(n log n) time.

### Transformation Insight:
The permutation constraint allows a key optimization:  
1. Map positions of elements from the first sequence.  
2. Transform the second sequence into a sequence of positions from the first sequence.  
3. The LCS length equals the LIS length in this transformed sequence, since common elements must appear in increasing index order.

### Why This Matters:
The classic O(n²) LCS algorithm would time out for n ≈ 10⁵, but the O(n log n) LIS approach efficiently solves this constrained variant. This optimization is only possible because both sequences are permutations of the same set.