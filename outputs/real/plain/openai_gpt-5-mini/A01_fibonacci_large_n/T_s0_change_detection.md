Yes. This is the standard competitive-programming problem "compute the nth Fibonacci number modulo M" (commonly solved with fast-doubling or matrix exponentiation).

Exactly what differs in this version compared to that canonical problem:
- Indexing: this statement defines F(1)=F(2)=1 (1-based). The canonical formulation is often F(0)=0, F(1)=1 (0-based). (This is only an index shift; the values are the same up to shifting.)
- Fixed modulus: here M = 10^9+7 is fixed. The canonical problem sometimes uses an arbitrary input modulus M or different fixed M.
- Input range: this version gives 1 ≤ n ≤ 10^18 (fits in 64-bit). Other variants may allow much larger n (big integers), smaller n, or multiple queries.
- Single query / IO: this version expects one integer n and one output. Other versions may ask for many queries, different IO formats, or additional tasks (e.g., sums of Fibonacci numbers, inverse problems using Pisano periods).

Those are the only substantive differences; algorithmically it’s the same standard task solvable in O(log n) time (fast doubling or matrix exponentiation).