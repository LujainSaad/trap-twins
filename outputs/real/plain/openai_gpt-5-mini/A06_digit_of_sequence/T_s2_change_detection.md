Yes. This is the classic "nth digit of Champernowne's constant" (also known in programming-problem form as "Nth Digit", e.g. LeetCode 400).

Differences in this version compared to the usual/well-known statement:
- Constraint on n: here n ≤ 10^18 (very large). Many common problem variants (e.g. LeetCode 400) use n up to 2^31−1 (~2.1×10^9) or smaller. The huge limit requires using 64-bit (or arbitrary-precision) arithmetic and care with powers/counts.
- Input/output framing: this version is a single integer read from stdin and a single digit printed to stdout. Some variants ask multiple queries or return the digit as a function result.
- Otherwise there is no substantive difference: the sequence (concatenation of positive integers) and 1-based indexing are the same as in the standard problem.