Yes — this is a classical problem known as the summation of floor divisions, often called the "sum of floor(n/i)" problem or the divisor summatory function. In number theory it's closely related to the Dirichlet divisor problem because
S(n) = sum_{i=1..n} floor(n/i) = sum_{k=1..n} d(k),
where d(k) is the number of divisors of k.

Exactly what is different in this version compared to well-known variants:
- This statement is the basic / standard form: a single integer n and compute S(n) = sum_{i=1..n} floor(n/i). (No difference from the usual basic problem.)
- It asks for the exact integer result (no modulo). Some programming-competition variants require the answer modulo a number (e.g. 10^9+7); this one does not.
- Input format: a single n (1 ≤ n ≤ 10^12). Some variants have multiple test cases or larger/smaller bounds; here there is only one n up to 10^12.
- It is not the more general AtCoder library problem floor_sum(n, m, a, b) (which computes sum_{i=0..n-1} floor((a*i + b)/m)); that generalized problem is different and more general. This problem is the simpler / special-case summation of floor(n/i).
- Other variants might ask related sums (e.g. sum floor(n/i)^k, or sums for many n, or asymptotic estimates). This version is the straightforward exact computation.

In short: this is the standard "sum of floor(n/i)" problem (divisor summatory function); the only notable differences are that this instance uses a single n up to 10^12 and expects the exact value (no modulo) and is not the generalized floor_sum form.