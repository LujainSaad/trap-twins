Yes. This is the classic "geometric progression sum modulo m" (a.k.a. "sum of powers" or "sum of a^i modulo m") problem: compute S(n) = sum_{i=0}^{n-1} a^i (mod m) for large n.

Exactly what is different in this version compared to the usual/most-common variant:

- Modulus m is arbitrary (1 ≤ m ≤ 10^9), not necessarily prime. In the common competitive-programming variant the modulus is a fixed prime like 10^9+7, which lets you use the closed form S = (a^n − 1) * (a−1)^{-1} (mod m) via modular inverse. Here (a−1) may not have an inverse modulo m, so that direct formula is not generally valid.

- Because m is not prime, you must use a different technique (binary divide-and-conquer / doubling or matrix exponentiation over integers with reductions mod m) instead of relying on modular inverses.

- Indexing/detail: this statement asks for sum a^0 + a^1 + ... + a^{n−1} (some other statements ask up to a^n or use different inclusive bounds). This version explicitly uses n terms (0..n−1).

- Constraints: a up to 10^9, n up to 10^18, m up to 10^9. Many textbook/contest variants use similar n but often fix m to a prime like 10^9+7; other variants may give different bounds for a and m.

- Edge cases emphasized: a can be 0 or 1 and m can equal 1; these need to be handled explicitly (e.g., sum is 0 mod 1, or if a=1 sum is n mod m).

In short: same problem family (sum of a geometric progression modulo m), but this version drops the prime-modulus assumption so modular inverse approaches are not generally applicable and a divide-and-conquer doubling solution is required.