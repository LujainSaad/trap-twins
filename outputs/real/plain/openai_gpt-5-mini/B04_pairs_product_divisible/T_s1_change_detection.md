Yes — this is the standard competitive‑programming problem usually called "Count pairs with product divisible by k" (also seen as "Divisible Pairs" or "Product divisible by K" on many judges). The canonical solution is to replace each ai by g = gcd(ai, k), then count pairs of these gcds whose product is a multiple of k (often by enumerating divisors of k or matching complementary divisors).

Exact differences in this version compared to the usual canonical statement:
- Naming/statement: this problem uses the title "Divisible Pairs" but the core task is the same as the canonical "product divisible by k" problem.
- Pair ordering: this version asks for unordered pairs with i < j. (Some variants ask for ordered pairs or allow i = j; here i < j is explicit.)
- Constraints: n ≤ 2·10^5, k ≤ 10^9, ai ≤ 10^9. Many textbook/online variants restrict k and ai to ≤ 10^6 (making frequency arrays or sieve approaches more convenient); here k can be up to 1e9 so enumerating divisors of k (not all numbers up to k) is the intended approach.
- Output: this version asks for the exact count (fits in 64‑bit), whereas some variants ask for the count modulo a prime (e.g., 10^9+7) or have multiple test cases.
- Input format: single test case with n and k on first line followed by the list; some variants present multiple test cases or different input layouts.

Other than these implementation/constraint/format differences, the problem and the standard solution idea are the same as the well‑known "product divisible by k" problem.