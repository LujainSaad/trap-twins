Yes. This is the standard competitive-programming problem usually called "Count pairs with product divisible by K" (often also titled "Divisible Pairs" on some sites).

Exactly what is different (compared to the canonical/typical statement of that problem):

- Naming/statement: none — the core task is identical: count unordered pairs (i < j) with ai * aj divisible by k.
- Pair ordering: this version explicitly asks for unordered pairs with i < j (the typical CP version also uses i < j; some variants ask ordered pairs, which would double-count).
- Domain of inputs: here ai and k are positive integers with ai ≥ 1 (no zeros, no negatives). Some variants allow zeros (which require special handling) or negatives.
- Constraints: n ≤ 2·10^5 and ai, k ≤ 10^9. Many textbook/competition variants use similar n but sometimes smaller bounds on ai or k; these bounds imply you should work with gcds/divisors of k rather than, e.g., counting by value frequency over a small range.
- k can be any positive integer up to 1e9 (not necessarily prime); you must handle arbitrary divisor enumeration of k (the typical solution uses gcd(ai, k) and counts divisor pairs whose product is a multiple of k).
- No modulus for the answer: the exact count is required (some problems ask for the count modulo a number).

So overall the problem is the standard "product divisible by K" problem; the only real differences are the explicit input constraints and the prohibition of zeros/negatives (ai ≥ 1).