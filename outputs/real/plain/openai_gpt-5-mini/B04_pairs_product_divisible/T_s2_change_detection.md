Yes — this is the standard competitive-programming problem usually called "Count pairs with product divisible by k" (sometimes phrased "pairs (i,j) such that ai·aj is divisible by k" or "Divisible Product Pairs"). A common solution uses g_i = gcd(ai, k) and counts frequencies of gcd-values, then counts pairs of gcds whose product is divisible by k.

Exactly what is different in this version compared to the usual/well-known statement:
- Nothing essential algorithmically — this is the standard form of the problem.  
- Concrete problem-specific details (that some other statements may vary):
  - This version specifies unordered pairs with i < j (some variants ask for ordered pairs or i ≠ j).
  - ai are positive integers (other versions might allow zeros or negatives; zeros require special handling).
  - k and ai are up to 1e9 here (some versions impose smaller k so one can enumerate divisors of k more easily).
  - Output is the exact count (no modulo); some problems ask for the count modulo a number.
  - n is up to 2·10^5 (typical constraint; some variants use different bounds).

So in short: it is the canonical problem; the only differences are minor specification/constraint details (positivity, i<j, no modulo, ranges for n, ai, k).