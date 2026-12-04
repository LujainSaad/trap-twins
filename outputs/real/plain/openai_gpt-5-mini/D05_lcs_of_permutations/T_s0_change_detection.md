Yes. This is the well-known Longest Common Subsequence (LCS) problem specialized to permutations, which is equivalent to the Longest Increasing Subsequence (LIS) problem after a simple mapping.

Exactly what is different in this version compared to the general/well-known problems:
- Both sequences are permutations of 1..n (every value appears exactly once in each sequence). In general LCS inputs can have repeated values and need not be permutations.
- The two input lengths are equal (m = n) and both contain the same set of elements (1..n). In general LCS, lengths can differ and element sets need not match.
- Because elements are distinct and come from the same set, you can map each value in the second sequence to its index in the first sequence and reduce LCS to finding LIS on that mapped index sequence. This reduction does not hold for general LCS with repeated or differing elements.
- Algorithmic consequence: the general LCS typically requires O(n·m) dynamic programming, while this permutation-specialized version can be solved in O(n log n) time via the LIS algorithm on the mapped indices.