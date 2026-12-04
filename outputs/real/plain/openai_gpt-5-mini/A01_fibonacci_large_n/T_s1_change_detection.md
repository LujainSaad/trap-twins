Yes — this is the classic "compute the N‑th Fibonacci number modulo M" problem (often solved with fast doubling or matrix exponentiation). Variants of it appear on many judges (e.g. SPOJ FIB, AtCoder/Codeforces tasks asking F(n) mod M).

Exact differences in this version compared to the usual/well‑known statement:
- Modulus is fixed to M = 10^9+7 (some variants allow arbitrary M or ask for the exact big integer).
- Input range: n is a single integer with 1 ≤ n ≤ 10^18. (Many variants give multiple queries, smaller/larger bounds, or n as a huge decimal string.)
- Indexing/base cases are given as F(1)=F(2)=1 (equivalently the common convention F(0)=0, F(1)=1 shifted by one).
- Single test case (one n) rather than multiple test cases or interactive input.

Algorithmic requirement and solution approach remain the same (use fast doubling or exponentiation in O(log n) time).