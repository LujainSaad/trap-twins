Yes.

Name(s):
- Longest Common Subsequence (LCS) — the general well‑known problem.
- Longest Increasing Subsequence (LIS) — the well‑known problem that this instance reduces to.

Exact differences in this version compared to the general LCS:
1. Both input sequences are permutations of 1..n (every element 1..n appears exactly once).  
2. m = n (the two sequences have equal length n).  
3. Because of (1), you can map elements of the second sequence to their positions in the first sequence and the LCS question becomes the LIS question on that mapped sequence (strictly increasing sequence because elements are distinct).  
4. Consequently the asymptotic complexity improves: the general LCS requires O(n^2) DP, whereas this permutation case reduces to LIS solvable in O(n log n).  

(So this is the LCS problem specialized to permutations, equivalently the LIS problem on the position-mapped sequence.)