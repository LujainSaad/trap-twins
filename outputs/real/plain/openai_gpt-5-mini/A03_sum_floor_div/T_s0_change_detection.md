Yes. This is the classical "sum of floor(n/i)" problem, also known as the divisor summatory function (sum_{i=1}^n floor(n/i)) or the Dirichlet divisor problem in analytic number theory. It is also commonly presented in algorithmic problem sets as "Summation of floor(n / i)" or "Floor sum" (not to be confused with AtCoder's more general floor_sum(a,b,m,n)).

Exactly what is different in this version compared to the well‑known one:
- Nothing substantive: this statement asks exactly for sum_{i=1}^n floor(n/i) with a single integer n and no extra twists.
- Concrete details of this instance:
  - Input: one integer n (1 ≤ n ≤ 10^12).
  - Output: the exact sum (no modulo).
  - Example: n = 5 -> output 10.
- Variants that are commonly seen but are different from this version (not used here):
  - AtCoder's floor_sum problem which computes sum_{i=0}^{n-1} floor((a*i + b)/m) (a more general linear floor sum).
  - Versions with multiple test cases, or requiring the answer modulo some modulus.
  - Problems that ask for related quantities (e.g., count of divisors for each number, or asymptotic estimates) rather than this exact sum.

So the given problem is the standard known problem, with the usual single‑input, exact‑output formulation and n up to 10^12.