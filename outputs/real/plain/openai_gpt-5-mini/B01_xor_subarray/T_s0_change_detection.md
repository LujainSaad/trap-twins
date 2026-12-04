Yes — this is the classic "Maximum XOR Subarray" problem (also called "maximum subarray XOR" or "maximum XOR of a contiguous subarray"). The standard solution is to use prefix XORs and a binary trie to find, for each prefix, the best previous prefix to maximize their XOR.

Exactly what differs in this version compared to the usual statement:
- There is no conceptual difference: it asks for the maximum XOR of a non-empty contiguous subarray, the same as the standard problem.
- Only the concrete parameters are specified here: n ≤ 2·10^5 and 0 ≤ ai < 2^30 (i.e. 30-bit non-negative integers). Some other versions may use 31/32-bit bounds or different limits on n.
- This statement asks only for the maximum XOR value (not the subarray indices). Some variants additionally require returning the indices of the subarray.
- It explicitly forbids the empty subarray (so the subarray must be non-empty); many standard formulations make the same requirement, but a few variants might allow empty subarray (which would produce XOR = 0).