Yes — this is the standard "sum of digits from 1 to n" problem (a common digit-DP / positional-counting problem). Variants of it also appear on online judges under names like "Sum of Digits", "Sum of Digits from 1 to n", SPOJ problems with similar titles, or as a subtask in many digit-DP tutorials.

Exactly what differs in this version compared to the canonical/well-known formulation:

- Modulo: this version requires the answer modulo 10^9+7. Many textbook statements ask for the exact sum (no modulo) or do not specify a modulus.
- Range: this problem asks for numbers 1..n only. Some common variants ask for the sum on a range [L, R] (i.e. sum for 1..R minus 1..(L-1)), or allow multiple queries.
- Input size/form: here n is given as a single 64-bit integer (1 ≤ n ≤ 10^18). Other variants sometimes allow n as an arbitrarily large decimal string (much larger than 64-bit) or have different bounds.
- Inclusive endpoints / zero: this version is explicitly 1..n. Some statements consider 0..n or include 0 implicitly (which only changes trivial corner cases).
- Base: this version is decimal (base 10). The general problem can be posed for any base, but most canonical instances use base 10 as here.

(Algorithmic approach is the same: positional counting of digit contributions or digit-DP.)