Yes. This is the classic problem of finding the nth digit of Champernowne's constant (the infinite decimal 0.123456789101112...), commonly posed as "Nth Digit" (e.g. LeetCode 400).

Exactly what is different in this version compared to the usual/well-known statement:
- Input bound: here n ≤ 10^18 (very large). Many common variants (e.g. LeetCode 400) use smaller bounds (e.g. up to 2^31−1 ≈ 2.1×10^9). The algorithm is the same but you must use 64-bit integers.
- Single query: this statement expects a single n read from stdin. Some variants allow multiple queries or interactive input.
- Otherwise there is no substantive difference: it's the same 1-indexed sequence of concatenated positive integers in base 10 and you must output the single digit at position n.