Yes. This is the well-known "segmented sieve" problem, commonly seen as SPOJ PRIME1 (Prime Generator).

Differences in this version compared to the classic SPOJ PRIME1 statement (and the usual Prime Generator formulation):
- Output: here you must print the number of primes in [L, R]; SPOJ PRIME1 prints the primes themselves.
- Single test case: this problem gives one L R pair on a single line; SPOJ PRIME1 accepts multiple test cases.
- Value bounds: here R can be up to 10^12; SPOJ PRIME1 typically has R ≤ 10^9.
- Segment width: here R − L ≤ 10^6; SPOJ PRIME1 uses R − L ≤ 10^5 (smaller segment).
- Output formatting: this problem expects a single integer (the count); SPOJ PRIME1 prints each prime on its own line and blank lines between test cases.