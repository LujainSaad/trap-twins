Yes — this is the well-known "House Robber II" problem (the circular version of the classic "House Robber").

Exactly what differs in this statement compared to the usual textbook/online versions:
- Representation / I/O: this is given as a contest problem with input on stdin and output on stdout (whereas many canonical descriptions present it as a function to implement).
- Explicit numeric bounds: here n ≤ 2·10^5 and ai ≤ 10^9 are stated (so you must use 64-bit integers for the sum and an O(n) time, O(1) extra space algorithm).  
- Wording / story: houses are described as "in a circle around a square" rather than simply "in a circle" — no algorithmic difference.

There is no other algorithmic difference: same circular adjacency constraint (1 and n are neighbors) and same objective (maximize sum without taking adjacent houses).