Yes — this is the classic sum
S(n) = sum_{i=1}^n floor(n / i),
commonly known in programming-contest circles as the "integer-division summation" or the Divisor Summatory Function (related to Dirichlet's divisor problem). It is also equivalent to the cumulative divisor-count function
S(n) = sum_{k=1}^n d(k) (where d(k) is the number of divisors of k).

Exactly what is different in this version compared to the well-known ones:

- This problem asks exactly S(n) for a single given n (1 ≤ n ≤ 10^12) and requests the exact integer result (no modulo).
- Some contest/library variants are more general: e.g. AtCoder Library's floor_sum computes sum_{i=0}^{n-1} floor((a*i + b) / m) for given a,b,m,n (a 4-parameter generalization). The present problem is the specific simple form S(n).
- Other variants/problems may (a) allow multiple test cases, (b) use a larger bound (e.g. up to 10^18), or (c) require the answer modulo some modulus. This version has a single test case, bound 10^12, and no modulo.
- Mathematical treatments (Dirichlet's divisor problem) study the asymptotic/error term of S(n) rather than asking for an exact computed value — this problem is the straightforward computational instance.