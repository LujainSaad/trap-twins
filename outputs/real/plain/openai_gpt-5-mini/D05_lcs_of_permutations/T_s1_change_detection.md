Yes. This is the classic Longest Common Subsequence (LCS) problem, and for permutations it is the well-known reduction to the Longest Increasing Subsequence (LIS) problem.

Differences from the general/well-known LCS formulation:
- Both input sequences here are permutations of {1,...,n} (every value appears exactly once). In general LCS inputs may have repeated values or arbitrary alphabets.
- The two sequences have equal length m = n and contain the same set of elements. In general LCS the lengths can differ and elements need not match up as a set.
- Because of uniqueness and identical value sets you can map each value in the second sequence to its index in the first, turning the LCS problem into finding an LIS on that index sequence.
- Algorithmic consequence: this version can be solved in O(n log n) time (LIS/patience sorting), whereas general LCS typically requires O(n·m) dynamic programming (quadratic) and cannot be reduced to LIS when duplicates or differing alphabets are allowed.
- Values are bounded 1..n enabling direct array indexing for the mapping step; general inputs may not have such a simple mapping.