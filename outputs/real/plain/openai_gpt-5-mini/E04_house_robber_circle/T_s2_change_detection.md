Yes — this is the well-known "House Robber" problem, specifically the circular variant usually called "House Robber II" (the usual linear version is "House Robber I").

Exactly what is different in this statement compared to the common/standard versions:
- It is the circular variant (House Robber II) rather than the linear House Robber I: houses 1 and n are neighbors.
- Constraints: here n ≤ 2·10^5 and ai ≤ 10^9, so you must handle large n and 64-bit sums; many textbook/LeetCode examples use much smaller bounds (e.g. n up to 100).
- Input format / I/O: this is given as a contest-style stdin/stdout problem (not a function signature as on LeetCode).
- Domain restrictions: this version guarantees n ≥ 1 (some variants explicitly allow n = 0).

Functionally (the core objective and allowed moves) the problem is the same as the standard House Robber II.