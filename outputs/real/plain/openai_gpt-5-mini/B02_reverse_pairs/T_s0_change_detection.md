Yes — this is the well-known "Reverse Pairs" problem (also called "Important Reverse Pairs"), e.g. LeetCode 493.

Exactly what differs in this version compared to related well-known problems:
- Compared to the classic inversion-count problem (e.g. SPOJ INVCNT) the condition is different: here you count pairs with ai > 2·aj (not simply ai > aj).
- Compared to the common online-statement LeetCode 493 this problem is essentially the same problem logically, but the limits/format differ:
  - n here can be up to 2·10^5 (larger than typical LeetCode bounds), so implementations must handle that size efficiently.
  - ai range is given as −10^9 … 10^9 (ensure 64-bit for intermediate multiplications if needed).
  - Input/output is plain stdin/stdout text format used in competitive programming (not function call format).
- Implementation detail: the answer may be up to ~n(n−1)/2 so use a 64-bit integer type to store the count.