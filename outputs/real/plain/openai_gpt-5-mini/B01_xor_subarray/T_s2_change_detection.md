Yes — this is the standard "Maximum XOR Subarray" problem (also seen under names like "Maximum subarray XOR" or "Maximum XOR of a subarray").

Exact differences in this statement versus the usual textbook/online versions:
- The array elements are constrained to 0 ≤ ai < 2^30 (i.e. 30 bits). Many statements just say 32-bit integers; here the bit bound is 30.
- n is limited to ≤ 2·10^5 (a common competitive-programming constraint; some versions use other limits).
- It explicitly says a non-empty contiguous subarray (the classic problem is also about contiguous subarrays; some related problems ask for maximum XOR of any subset/pair which would be different).
- Otherwise there is no substantive algorithmic difference: the task (maximize XOR of al ⊕ ... ⊕ ar) and the standard solutions (prefix-XOR + binary trie or greedy bit-by-bit using masked prefixes) apply directly.