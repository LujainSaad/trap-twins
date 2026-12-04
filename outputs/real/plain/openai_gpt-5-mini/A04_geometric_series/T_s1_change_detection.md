Yes. This is the classic "geometric series sum modulo m" problem (also called "sum of powers" or "geometric progression sum"). In competitive programming it is commonly solved either by using the closed form S = (a^n−1)/(a−1) together with a modular inverse when the modulus is prime, or by the divide-and-conquer (binary splitting / doubling) method that computes (S(n), a^n) recursively for arbitrary modulus.

Exactly what is different in this version compared to the usual/standard variants:

- The sum to compute here is sum_{i=0}^{n−1} a^i (i.e. n terms starting from a^0). Some statements use sum_{i=1}^n a^i instead — that is just an index shift but matters for edge cases (a^0 = 1).
- The modulus m is arbitrary (1 ≤ m ≤ 10^9), not necessarily prime. Many textbook/CP variants fix m to a prime like 10^9+7 so you can use modular inverse; here the inverse of (a−1) may not exist, so you must use the doubling method.
- n can be very large (up to 10^18), so you need logarithmic-time exponent/sum algorithms (binary splitting).
- a can be up to 10^9 and may be 0, and m can be 1 (edge cases to handle explicitly).
- Input is a single test case with those bounds (some variants allow multiple test cases or different bounds).

In short: the problem is the standard geometric-series-sum modulo problem; the key difference is that m is arbitrary (not necessarily prime) and n is very large, forcing the divide-and-conquer approach rather than relying on modular inverse.