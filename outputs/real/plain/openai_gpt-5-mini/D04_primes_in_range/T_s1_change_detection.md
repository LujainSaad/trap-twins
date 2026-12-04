Yes. This is the standard "segmented sieve" / prime-in-interval problem, most famously posed on SPOJ as "PRIME1 - Prime Generator".

Exact differences in this version vs SPOJ PRIME1 (and the usual statement):

- Output: this version asks for the number of primes in [L, R]; PRIME1 asks you to print all primes in the interval.
- Test cases / input format: this version gives a single line with L and R; PRIME1 accepts multiple test cases (an initial T and then T intervals) and requires a blank line between outputs for test cases.
- Bounds: this version allows R up to 10^12 and R−L ≤ 10^6; PRIME1 typically uses R ≤ 10^9 and R−L ≤ 10^5 (100000).
- Output volume: because this version asks for a count, the output is constant-size (an integer) rather than potentially large lists of primes per interval.

Otherwise the algorithmic approach is the same: use a segmented sieve (sieving by primes up to sqrt(R)).